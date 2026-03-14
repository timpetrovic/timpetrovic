import random
import time
t = [2,3,4,5,6,7,8,9,10,"J","Q", "K","A"]
karta1 = random.choice(t)
karta2 = random.choice(t)
karta3 = random.choice(t)

hisa = [karta1]
igralec = [karta2, karta3]


def vrednost(x):
    if isinstance(x, int):
        return x
    else:
        return 10


print("Dobrodošli v igri BLACKJACK!")
time.sleep(2)
print("Srečno!")
time.sleep(1)
print("""
Ukazi:
- h (hit)
- s (stand)
 """)
time.sleep(1)
print("""
delim karte...

""")
time.sleep(3)
print("Hiša:    ", *hisa )
time.sleep(1)
print("Igralec: ", *igralec)


while True:
    ukaz = input("ukaz:")

    if ukaz.lower() != "h" or "s":
        print("Napačen ukaz!")

    if ukaz.lower() == "h":
        igralec.append(random.choice(t))
        print("Hiša: ", *hisa)
        print("Ti:   ", *igralec)
        if sum(vrednost(k) for k in igralec)>21:
            print("Izgubil si. :(")
            exit()
        if sum(vrednost(k) for k in igralec) == 21:
            print("ZMAGAL SI!!! :)")
            exit()

    elif ukaz.lower() == "s":
        hisa.append(random.choice(t))
        print("Hiša: ", *hisa)
        print("Ti:   ", *igralec)
       

        while sum(vrednost(k) for k in hisa) <= 16:
            hisa.append(random.choice(t))
            print("Hiša: ", *hisa)
            print("Ti:   ", *igralec)
        
        if sum(vrednost(k) for k in hisa)<21:
            if sum(vrednost(k) for k in igralec) == sum(vrednost(k) for k in hisa):
                print("Izenačeno.")
                exit()
            if sum(vrednost(k) for k in igralec) > sum(vrednost(k) for k in hisa):
                print("ZMAGAL SI!!! :)")
                exit()
            else:
                print("Izgubil si. :(")
                exit()
        if sum(vrednost(k) for k in hisa) > 21:
            print("ZMAGAL SI!!! :)")
            exit()
        if sum(vrednost(k) for k in igralec) == sum(vrednost(k) for k in hisa):
            print("Izenačeno.")
            exit()
        if sum(vrednost(k) for k in hisa) == 21:
            print("Izgubil si. :(")
            exit()

 
        



