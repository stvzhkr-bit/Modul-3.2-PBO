import math

# -------------------------
# Polymorphism Hewan
# -------------------------

class Hewan: 
    def bersuara(self): 
        return "Hewan bersuara"
 
class Kucing(Hewan): 
    def bersuara(self): 
        return "Meow!"
 
class Anjing(Hewan): 
    def bersuara(self): 
        return "Woof!" 
 
# Polymorphism dalam aksi 
hewan_list = [Hewan(), Kucing(), Anjing()] 
 
for h in hewan_list: 
    print(h.bersuara())


# -------------------------
# Polymorphism Persegi & Lingkaran
# -------------------------

class Persegi:
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi * self.sisi

class Lingkaran:
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return math.pi * self.jari_jari * self.jari_jari


# Demonstrasi pemanggilan
p = Persegi(5)
l = Lingkaran(7)

print("Luas Persegi:", p.luas())
print("Luas Lingkaran:", l.luas())
