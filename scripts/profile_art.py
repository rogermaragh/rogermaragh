#!/usr/bin/env python3
"""Draws the profile page's pictures: light and dark, wide and phone. Standard library only.

live_status.py calls draw() when a check changed something. A README on GitHub can't run scripts or
load fonts, so each picture is a self-contained SVG: lettering is outlines (art/glyphs.json, from
Bricolage Grotesque, art/FONT-LICENSE.txt), app icons are embedded, movement is CSS and stops for
people who ask their device for less motion. The same input always draws the same bytes.
"""
import base64
import json
import math
import random
from html import escape
from pathlib import Path

ART = Path(__file__).resolve().parents[1] / 'art'
G = json.loads((ART / 'glyphs.json').read_text(encoding='utf-8'))
USED = {}          # glyphs the picture being drawn needs: id -> path

T={'light':dict(sky=['#bfe3ea','#fbe3c8','#ffc79a'],sun=['#ff9a3d','#f0543c'],ink='#10303a',soft='#37565f',water='#7fc2c9',water2='#4c9fac',back='#a9cdd0',
     up='#1d7d7a',down='#d9573b',win='#ffe9b8',card='#ffffff',line='#d3dde0',ok='#1a7f5a',fwd='#9a6400',star='#b45309',bad='#b42318',dot='#ff7a3d',panel='#f5f9f9'),
   'dark':dict(sky=['#0b1424','#1b2542','#70404a'],sun=['#ffbf6b','#ec5f3f'],ink='#fdf3e4',soft='#c9d1dc',water='#152c44',water2='#e98a59',back='#2a3354',
     up='#2f9a95',down='#e0684a',win='#ffd98a',card='#121a26',line='#2a3646',ok='#4cc38a',fwd='#e3b341',star='#f2b84b',bad='#ff7b72',dot='#ff9a5c',panel='#0f1622')}
def width(s,size,w=400,ls=0):
    f=G[str(w)]; return sum(f['g'].get(c,f['g']['?'])[0]*size/f['upm']+ls for c in s)
def text(s,x,y,size,fill,w=400,anchor='start',ls=0,cls=''):
    f=G[str(w)]; k=size/f['upm']; W=width(s,size,w,ls)
    x-= {'start':0,'middle':W/2,'end':W}[anchor]; o=[]
    for c in s:
        a,d=f['g'].get(c,f['g']['?'])
        if d:
            i='g%s%x'%(str(w)[0],ord(c)); USED[i]=d; o.append('<use href="#%s" x="%d"/>'%(i,round(x/k)))
        x+=a*k+ls
    return '<g fill="%s"%s transform="translate(0 %.1f) scale(%.5f %.5f)">%s</g>'%(fill,cls and ' class="%s"'%cls,y,k,-k,''.join(o))
def wrap(s,size,w,mx):
    L=['']
    for t in s.split():
        n=(L[-1]+' '+t).strip()
        if width(n,size,w)>mx and L[-1]: L.append(t)
        else: L[-1]=n
    return L
def svg(W,Ht,title,body,css='',defs=''):
    defs+=''.join('<path id="%s" d="%s"/>'%g for g in sorted(USED.items())); USED.clear()
    css+='@media (prefers-reduced-motion:reduce){*{animation:none!important}}'
    return '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 %g %g" width="%g" height="%g" role="img"><title>%s</title><style>%s</style><defs>%s</defs>%s</svg>'%(W,Ht,W,Ht,escape(title),css,defs,body)
def save(n,s):
    p=ART_OUT/n
    if not p.exists() or p.read_text(encoding='utf-8')!=s: p.write_text(s,encoding='utf-8')

TAG='I design, build and run iPhone apps, web platforms and Windows tools from Sunrise, Florida.'
def hero(mode,phone):
    t=T[mode]; W,Ht=(420,400) if phone else (880,330); hz=Ht-62; r=random.Random(11)
    cx,cy,R=(W*.70,hz-34,78) if phone else (W*.735,hz-40,104)
    d='<linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset=".62" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'%tuple(t['sky'])
    d+='<linearGradient id="u" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'%tuple(t['sun'])
    d+='<radialGradient id="h"><stop offset=".35" stop-color="%s" stop-opacity=".5"/><stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient>'%(t['sun'][0],t['sun'][0])
    d+='<clipPath id="c"><rect width="%g" height="%g" rx="14"/></clipPath><clipPath id="a"><rect width="%g" height="%g"/></clipPath>'%(W,Ht,W,hz)
    css=('@keyframes rise{from{transform:translateY(%dpx)}to{transform:none}}@keyframes glow{50%%{opacity:.55}}@keyframes grow{from{transform:scaleY(0)}to{transform:none}}'
      '@keyframes sway{50%%{transform:translateX(9px)}}@keyframes lamp{0%%,72%%,100%%{opacity:1}80%%,92%%{opacity:.15}}@keyframes fly{0%%{opacity:0;transform:translate(-90px,14px)}8%%,88%%{opacity:1}100%%{opacity:0;transform:translate(%dpx,-22px)}}'
      '.sun{animation:rise 3.6s cubic-bezier(.16,.8,.3,1) both}.halo{animation:glow 7s ease-in-out infinite}.b{transform-box:fill-box;transform-origin:50%% 100%%;animation:grow .9s cubic-bezier(.2,.9,.3,1.15) both}'
      '.w{animation:sway 6s ease-in-out infinite}.l{animation:lamp 9s linear infinite}.f{animation:fly 38s linear infinite}')%(int(R*1.9),70 if phone else 210)
    b='<g clip-path="url(#c)"><rect width="%g" height="%g" fill="url(#s)"/>'%(W,Ht)
    if mode=='dark':
        for _ in range(46): b+='<circle cx="%.0f" cy="%.0f" r="%.1f" fill="#fff" opacity="%.2f"/>'%(r.uniform(0,W),r.uniform(0,hz*.55),r.uniform(.5,1.2),r.uniform(.25,.8))
    b+='<g clip-path="url(#a)"><g class="sun"><circle class="halo" cx="%g" cy="%g" r="%g" fill="url(#h)"/>'%(cx,cy,R*1.9)
    b+='<mask id="m"><circle cx="%g" cy="%g" r="%g" fill="#fff"/>'%(cx,cy,R)
    for i in range(5): b+='<rect x="%g" y="%.1f" width="%g" height="%.1f" fill="#000"/>'%(cx-R,cy+R*(-.02+.2*i),2*R,2+i*1.7)
    b+='</mask><circle cx="%g" cy="%g" r="%g" fill="url(#u)" mask="url(#m)"/></g>'%(cx,cy,R)
    b+='<g class="f" fill="none" stroke="%s" stroke-width="1.6" stroke-linecap="round">'%t['soft']+''.join('<path d="M%d %dq5 -5 9 0q4 -5 9 0"/>'%p for p in(((300,40),(322,33),(342,43)) if phone else ((560,52),(584,44),(606,55))))+'</g>'
    # far skyline
    x=0
    while x<W:
        w=r.uniform(16,34); h=r.uniform(14,46 if phone else 62); b+='<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" opacity=".75"/>'%(x,hz-h,w+.6,h,t['back']); x+=w
    # candlestick towers
    x,i,level=(-6 if phone else 6),0,40.
    top=118 if phone else 150
    while x<W-8:
        w=r.uniform(15,22); q=max(0,x/W); aim=30+(top-30)*(q**1.5); op=level; level=max(24,aim+r.uniform(-24,24)); up=level>=op
        lo,hi=sorted((op,level)); hi=max(hi,lo+16); wick=r.uniform(9,24)
        col=t['up'] if up else t['down']; dl=.35+i*.045
        b+='<g class="b" style="animation-delay:%.2fs"><rect x="%.1f" y="%.1f" width="2" height="%.1f" fill="%s"/><rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="1.5" fill="%s"/>'%(dl,x+w/2-1,hz-hi-wick,wick+4,col,x,hz-hi,w,hi,col)
        for yy in range(int(hz-hi+7),int(hz-6),10):
            for xx in (x+w*.26,x+w*.62):
                if r.random()<.5: b+='<rect%s x="%.1f" y="%d" width="2.8" height="4" fill="%s" opacity=".9"/>'%(' class="l" style="animation-delay:-%.1fs"'%r.uniform(0,9) if r.random()<.25 else '',xx,yy,t['win'])
        b+='</g>'; x+=w+r.uniform(4,8); i+=1
    b+='</g><rect y="%g" width="%g" height="%g" fill="%s"/>'%(hz,W,Ht-hz,t['water'])
    for i in range(9):
        w=R*(1.75-.13*i)*r.uniform(.7,1.05); b+='<rect class="w" style="animation-delay:-%.1fs" x="%.1f" y="%.1f" width="%.1f" height="2.4" rx="1.2" fill="%s" opacity="%.2f"/>'%(i*.7,cx-w/2,hz+6+i*6,w,t['sun'][0] if mode=='dark' else '#fff3df',.85-.07*i)
    for i in range(16): b+='<rect x="%.1f" y="%.1f" width="%.1f" height="1.4" rx=".7" fill="%s" opacity=".35"/>'%(r.uniform(0,W),hz+r.uniform(7,56),r.uniform(18,64),t['water2'] if mode=='light' else '#5b7fa6')
    X=24 if phone else 40
    if phone:
        b+=text('Roger',X,62,52,t['ink'],800,ls=-1)+text('Maragh',X,112,52,t['ink'],800,ls=-1)
        for i,l in enumerate(wrap(TAG,16.5,400,292)): b+=text(l,X,142+i*22,16.5,t['soft'] if mode=='light' else t['ink'])
    else:
        b+=text('Roger Maragh',X,86,62,t['ink'],800,ls=-1.4)
        for i,l in enumerate(wrap(TAG,19.5,400,345)): b+=text(l,X+2,118+i*26,19.5,t['soft'])
    b+='</g>'
    save('hero-%s%s.svg'%(mode,'-phone' if phone else ''),svg(W,Ht,'Roger Maragh. '+TAG+' A sun rises behind a skyline drawn as market candlesticks.',b,css,d))

def cards(apps):
    for m in T:
        t=T[m]
        for n,(cfg,res) in enumerate(apps):
            card=cfg['card']; name,line=card['name'],card['line']; a=res.get('app'); W,Ht=412,112
            raw=(ART/'icons'/('%d.png'%cfg['app_store_id'])).read_bytes(); img=base64.b64encode(raw).decode()
            b='<rect x=".75" y=".75" width="%g" height="%g" rx="16" fill="%s" stroke="%s" stroke-width="1.5"/>'%(W-1.5,Ht-1.5,t['card'],t['line'])
            b+='<g class="i"><image x="18" y="20" width="72" height="72" clip-path="url(#k)" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/%s;base64,%s"/></g>'%('png' if raw[:4]==b'\x89PNG' else 'jpeg',img)
            s=20
            while width(name,s,600)>W-120: s-=.5
            b+='<rect x="18.5" y="20.5" width="71" height="71" rx="15.5" fill="none" stroke="%s" stroke-opacity=".28"/>'%t['soft']+text(name,106,40,s,t['ink'],600)
            s=14.2
            while width(line,s)>W-120: s-=.2
            b+=text(line,106,62,s,t['soft'])
            x=106
            if not a: b+=text('Not on the App Store right now',x,88,14,t['bad'],600); a={'count':0}
            else:
                if a['price']: b+=text(a['price'],x,88,14,t['ink'],600); x+=width(a['price'],14,600)+14
                v='Version '+a['version']; b+=text(v,x,88,14,t['soft']); x+=width(v,14)+14
            if a['count']:
                rr='★ %.1f (%d)'%(a['rating'],a['count']); b+=text(rr,x,88,14,t['star'],600)
            css='@keyframes in{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}.i{animation:in .7s %.2fs ease-out both}'%(n*.08)
            save('app-%s-%s.svg'%(card['slug'],m),svg(W,Ht,name+': '+line,b,css,'<clipPath id="k"><rect x="18" y="20" width="72" height="72" rx="16"/></clipPath>'))
def headline(rows):
    n={k:sum(1 for r in rows if r[1]==k) for k in ('ok','fwd','lock','bad')}
    return ', '.join(['%d site%s answering'%(n['ok'],'' if n['ok']==1 else 's')]+['%d %s'%(n[k],w) for k,w in (('fwd','forwarding'),('lock','restricted'),('bad','down')) if n[k]])
def site_row(cfg,res):
    name=cfg['name'].split(' (')[0]; st=res['state']
    if st=='up': return name,'ok',res['detail'].replace('Answers in ','').split(' (')[0]
    return (name,)+{'forwards':('fwd','forwards'),'protected':('lock','restricted')}.get(st,('bad','down'))
def sites(rows,when):
    for m in T:
        for phone in (0,1):
            t=T[m]; C,W=(1,420) if phone else (3,880); C=2 if phone else 3; cw=(W-(26 if phone else 14))/C; n=math.ceil(len(rows)/C); rh=34; Ht=92+n*rh+(10 if phone else 0)
            b='<rect x=".75" y=".75" width="%g" height="%g" rx="16" fill="%s" stroke="%s" stroke-width="1.5"/>'%(W-1.5,Ht-1.5,t['panel'],t['line'])
            b+=text(headline(rows),22,38,21 if phone else 23,t['ink'],600)
            b+=text(when,22,60,14,t['soft']) 
            for i,(name,st,val) in enumerate(rows):
                c,r=(i//n,i%n); x=22+c*cw; y=94+r*rh; col=t[{'ok':'ok','bad':'bad'}.get(st,'fwd')]
                b+='<circle class="p" style="animation-delay:%.2fs" cx="%.1f" cy="%.1f" r="4.5" fill="%s"/><circle cx="%.1f" cy="%.1f" r="4.5" fill="%s"/>'%(i*.22,x+5,y-5,col,x+5,y-5,col)
                s=13 if phone else 15.5; val='→' if phone and st=='fwd' else val; vw=width(val,s); mx=cw-(40 if phone else 56)-vw
                while width(name,s,600)>mx: s-=.3
                b+=text(name,x+18,y,s,t['ink'],600)+text(val,x+cw-(16 if phone else 30),y,13 if phone else 15,t['soft'] if st=='ok' else col,anchor='end')
            css='@keyframes p{0%{transform:scale(1);opacity:.7}22%,100%{transform:scale(2.9);opacity:0}}.p{transform-box:fill-box;transform-origin:center;animation:p 5s ease-out infinite}'
            save('sites-%s%s.svg'%(m,'-phone' if phone else ''),svg(W,Ht,'Site checks. '+'; '.join('%s: %s'%(r[0],r[2]) for r in rows),b,css))
def loop(n):
    STEPS=[('Ask','the App Store and','%d sites, every hour'%n),('Test','the checker before','it may write'),('Draw','these pictures again','from the answers'),('Commit','only when something','changed, or daily')]
    for m in T:
        for phone in (0,1):
            t=T[m]; W=420 if phone else 880; Ht=316 if phone else 150; b='<rect x=".75" y=".75" width="%g" height="%g" rx="16" fill="%s" stroke="%s" stroke-width="1.5"/>'%(W-1.5,Ht-1.5,t['panel'],t['line'])
            if phone:
                path='M40 44V272'; pts=[(40,44+i*76) for i in range(4)]
            else:
                path='M40 46H670'; pts=[(40+i*210,46) for i in range(4)]
            b+='<path id="q" d="%s" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round"/>'%(path,t['line'])
            for i in range(3): b+='<circle class="m" style="animation-delay:-%ds" cx="40" cy="%d" r="5" fill="%s"/>'%(i*2,44 if phone else 46,t['dot'])
            for (x,y),(h,l1,l2) in zip(pts,STEPS):
                b+='<circle cx="%d" cy="%d" r="11" fill="%s" stroke="%s" stroke-width="3"/>'%(x,y,t['panel'],t['up'])
                tx,ty=(68,y+1) if phone else (x-11,y+42)
                b+=text(h,tx,ty,20,t['ink'],600)+(text(l1+' '+l2,tx,ty+21,14.5,t['soft']) if phone else text(l1,tx,ty+22,14.8,t['soft'])+text(l2,tx,ty+41,14.8,t['soft']))
            save('loop-%s%s.svg'%(m,'-phone' if phone else ''),svg(W,Ht,'How this page updates: '+'; '.join(' '.join(s) for s in STEPS),b,'@keyframes m{to{transform:translate%s(%dpx)}}.m{animation:m 6s linear infinite}'%(('Y',228) if phone else ('X',630))))
def draw(rows,results,now,out=None):
    """Draw every picture from one round of checks (live-status.json rows and their results)."""
    global ART_OUT
    ART_OUT=Path(out) if out else ART; ART_OUT.mkdir(parents=True,exist_ok=True)
    pairs=list(zip(rows,results)); board=[site_row(c,r) for c,r in pairs if 'domain' in c]
    for m in T:
        for phone in (0,1): hero(m,phone)
    cards([p for p in pairs if 'card' in p[0]])
    sites(board,'Last checked %s %d, %s UTC'%(now.strftime('%b'),now.day,now.strftime('%H:%M')))
    loop(len(board))
