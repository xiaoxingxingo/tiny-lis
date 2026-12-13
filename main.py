import bisect,glob
a=map(int,open(f:=glob.glob('/input/*')[0]).read().split()[1:])
for n in a:
 d=[]
 while n:n-=1;x=next(a);j=bisect.bisect(d,x-1);d[j:j+1]=x,
 print(len(d),file=open('/output/'+f[7:-2]+'out','a'))
