def pal (tmpl):
    e=len(tmpl)-1
    s=0
    while s<e:
        if tmpl[s]!=tmpl[e]:
            return False
        s=s+1
        e=e-1
    return True
tmpl=(1110,1,1100,1,1110)
if pal(tmpl):
    print("tmpl is a flip flop")
else:
    print("tmpl is not a flip flop")