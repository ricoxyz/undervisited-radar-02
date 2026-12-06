import os;from json import*;from math import*
def ols(a):n=len(a);y=[log(x or 1)for x in a];d=n*(n*n-1)/12;m=(n-1)/2;s=d and sum((i-m)*u for i,u in enumerate(y))/d;return exp(sum(y)/n+s*m),s,d
i,o=os.getenv("MAKEFUN_INPUT_DIR","/input"),os.getenv("MAKEFUN_OUTPUT_DIR","/output");os.makedirs(o,511,1)
for f in os.listdir(i):
 if".in"in f:
  gs=load(open(f"{i}/{f}"))["games"];es=sorted(ols(g["daily_visits"])[1]for g in gs if g["visits"]>=25e3);dr=es[len(es)//2]if es else 0;sc=[]
  if dr>=-.017:
   for g in gs:
    v=g["visits"]
    if v<25e3:
     b=[];t=0
     for x in g["daily_visits"]:
      if b or x:
       m=b and b[-1]or x;t*=x>m*1.2 and.5;e=x-t
       if e>m*1.6 if t else b and x>m*3:t,e=x-m,m
       b+=max(1,e),
     a=b or[1];m=len(a);bl,rs,d=ols(a);eb=(d*rs-.4)/(d+20);st=log(min(.1,(g["favorites"]+1)/(v+9)))+1.5*min(2.8,log(max(1,g["avg_session_min"])));gr=min(.16,-.02+.55*eb+.015*st-.04*(1<m<5))or 1e-6;z=log((.7*bl+.3*a[-1])*(exp(30*gr)-1)/(1-exp(-gr))/max(1,1e5-v));lf=max(0,log(a[0])-7);y=m<5;sc+=(.17+z+20*dr*(1+y)+.25*st+.8*y-lf,g["id"]),
  sc.sort(reverse=1);l=2+(dr>=-.002)*2;dump([x[1]for x in sc[:10 if dr>.014 else max(l,sum(x>0 for x,_ in sc[:l*2]))]],open(f"{o}/{f[:-2]}out","w"))
