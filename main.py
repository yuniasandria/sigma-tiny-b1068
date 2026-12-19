import os
from math import gcd,prod
S=[2,3,5,7,11,13,17,19,23,29,31,37]
def P(n):
 d=n-1;s=0
 while not d&1:d//=2;s+=1
 for a in S:
  x=pow(a%n,d,n)
  if x<2 or x==n-1:continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def R(n):
 c=1
 while 1:
  y=x=2;r=q=g=1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   for k in range(0,r,128):
    z=y
    for _ in range(128):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n)
    if g>1:break
   r+=r
  if g==n:
   g=1
   while g==1:
    z=(z*z+c)%n;g=gcd(x-z,n)
  if g<n:return g
  c+=1
def F(n):
 f={}
 for p in S:
  e=0
  while n%p==0:n//=p;e+=1
  if e:f[p]=e
 t=[n]
 while t:
  m=t.pop()
  if m==1:continue
  if P(m):f[m]=f.get(m,0)+1;continue
  d=R(m);t+=[d,m//d]
 return prod((p**(e+1)-1)//(p-1) for p,e in f.items())
i=os.listdir('/input')[0]
a=open('/input/'+i).read().split()
open('/output/'+i[:-3]+'.out','w').write('\n'.join(str(F(int(v))) for v in a[1:])+'\n')
