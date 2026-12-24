# Construit index.html (compatible vieux iOS) à partir de index.src.html : python3 build.py <source> <sortie>
import re,subprocess,sys
src,out=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf8').read()
m=re.search(r'<script>(.*)</script>',s,re.S)
r=subprocess.run(['npx','--yes','esbuild@0.21.5','--loader=js','--target=safari12','--charset=utf8'],input=m.group(1),capture_output=True,text=True)
if r.returncode: sys.exit(r.stderr)
open(out,'w',encoding='utf8').write(s[:m.start(1)]+r.stdout+s[m.end(1):])
print('ok',len(r.stdout))
