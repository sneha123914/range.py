def checkpalin(num):
    return str(num)==str(num)[::-1]
lowerlimit=int(input("enter lowerlimit:"))
upperlimit=int(input("enter upperlimit"))
for i in range(lowerlimit,upperlimit+1):
    if checkpalin(i):
        print(i,"")
