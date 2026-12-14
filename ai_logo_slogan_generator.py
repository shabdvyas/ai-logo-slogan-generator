#!/usr/bin/env python3
"""AI Logo Slogan Generator - template + scoring engine."""
import random, itertools
random.seed(42)

TONES={
 "bold":["Dare to {verb}","{verb} Beyond Limits","Built to {verb}","No Limits. Just {noun}."],
 "friendly":["Your Friend in {noun}","Made with Love, Made for You","{verb} Happy, Live Happy","Together We {verb}"],
 "premium":["The Art of {noun}","Excellence in Every {noun}","Crafted for the Finest","Where {noun} Meets Luxury"],
 "tech":["{verb} Smarter, Faster","Powered by Innovation","The Future of {noun}","Code. Create. {verb}."],
 "trust":["Trusted {noun}, Every Day","Quality You Can Trust","{verb} with Confidence","Honest {noun}, Honest Prices"],
}
INDUSTRY={
 "bakery":({"verbs":["Bake","Rise","Taste"],"nouns":["Freshness","Flavour","Happiness"],"colours":["Warm Orange","Cream","Chocolate Brown"],"fonts":["Playfair Display","Poppins Bold"],"icons":["wheat stalk","chef hat","cupcake"]}),
 "tech":({"verbs":["Build","Innovate","Launch"],"nouns":["Technology","Software","Innovation"],"colours":["Electric Blue","Deep Navy","Cyan"],"fonts":["Inter","Montserrat ExtraBold"],"icons":["circuit node","rocket","hexagon bolt"]}),
 "fitness":({"verbs":["Train","Sweat","Conquer"],"nouns":["Strength","Fitness","Power"],"colours":["Neon Green","Charcoal","Red"],"fonts":["Bebas Neue","Archivo Black"],"icons":["dumbbell","flame","lightning"]}),
 "fashion":({"verbs":["Shine","Wear","Own"],"nouns":["Style","Elegance","Fashion"],"colours":["Rose Gold","Black","Ivory"],"fonts":["Cormorant Garamond","Jost"],"icons":["hanger","crown","needle thread"]}),
 "education":({"verbs":["Learn","Grow","Achieve"],"nouns":["Knowledge","Learning","Success"],"colours":["Royal Blue","Gold","Teal"],"fonts":["Merriweather","Nunito ExtraBold"],"icons":["open book","graduation cap","owl"]}),
}
def score(slogan, brand):
    s=50
    words=slogan.split()
    if 2<=len(words)<=5: s+=20
    if brand.lower() in slogan.lower(): s+=10
    if slogan[0].isupper(): s+=5
    if any(c in slogan for c in ".!"): s+=5
    return min(100,s)
def generate(brand, industry, tone, count=6):
    data=INDUSTRY.get(industry, INDUSTRY["tech"])
    combos=list(itertools.product(TONES[tone], data["verbs"], data["nouns"]))
    random.shuffle(combos)
    seen=[]; out=[]
    for tpl,verb,noun in combos:
        slogan=tpl.format(verb=verb,noun=noun)
        if slogan in seen: continue
        seen.append(slogan); out.append((score(slogan,brand),slogan))
        if len(out)>=count: break
    out.sort(reverse=True)
    return out, data
def demo():
    for brand,ind,tone in [("Shin Craft Motion","tech","tech"),("Golden Crust","bakery","friendly"),("IronPulse","fitness","bold")]:
        slogans,data=generate(brand,ind,tone)
        print(f"=== {brand} ({ind}, {tone}) ===")
        for sc,s in slogans: print(f"  [{sc}/100] {s}")
        print(f"  Colours: {', '.join(data['colours'])} | Fonts: {', '.join(data['fonts'])} | Icon: {data['icons'][0]}\n")
if __name__=="__main__": demo()
