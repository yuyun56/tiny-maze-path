import os,sys
def s(d):
 t=d.split();i=1;o=[]
 for _ in[0]*int(t[0]):
  r,c=map(int,t[i:i+2]);w=c+2;g='#'*w+''.join('#'+x+'#'for x in t[i+2:i+2+r])+'#'*w;i+=r+2
  q=[g.find('S')];v={q[0]:0};a=-1
  for p in q:
   if g[p]=='E':a=v[p];break
   for n in p+1,p-1,p+w,p-w:
    if g[n]!='#'and n not in v:v[n]=v[p]+1;q+=n,
  o+=str(a),
 return'\n'.join(o)
p='/input/'
f=os.path.isdir(p)and os.listdir(p)or[]
if f:
 os.makedirs('/output',exist_ok=1)
 for n in f:open('/output/'+n[:-2]+'out','w').write(s(open(p+n).read()))
else:print(s(sys.stdin.read()))
