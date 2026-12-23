import glob,re
f,=glob.glob('../i*/*')
open('../output'+f[8:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(f).read())))))