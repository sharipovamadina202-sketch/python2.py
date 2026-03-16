N = int (input("N="))
K = int (input("K="))
if K % 2 == 1: 
    K = K + 1 
sigim = K/2 
xona = N / sigim 
if xona % 1 > 0:
    xona = (xona // 1) +1
    print(xona)