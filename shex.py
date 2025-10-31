kopyuralar = [100000,50000,20000,10000,5000,1000]

sum = int(input("yechmoqchi bo'lgan summangizni kiriting: "))
if sum % 1000 !=0:
    print("iltimos summani 1000 ga karralisini kiriting: ")
else:
    print("/nkopyuralar taqsimoti: ")

for kopyura in kopyuralar:

    soni = sum // kopyura
    
    if soni >0:
        print(f"{soni} ta {kopyura} so'mlik")
    sum = sum % kopyura
if sum == 0:
    print("/npul muffaqiyatli taqsimlandi!")