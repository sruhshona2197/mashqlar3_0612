# 1-mashq
matn = input()

for i in range(len(matn)):
    print(f"{i+1} - {matn[i]}")


# 2-mashq
ism = input()

if len(ism) <= 2:
    print(ism)
else:
    print(ism[0] + "X"*(len(ism)-2) + ism[-1])


# 3-mashq
my_tuple = ("a", "b", "c", "d")

natija = tuple((i, my_tuple[i]) for i in range(len(my_tuple)))

print(natija)
