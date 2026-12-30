
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label

equipes = {
    "real madrid": 90, "real": 90, "barcelone": 88, "barca": 88,
    "psg": 87, "paris": 87, "manchester city": 89, "city": 89,
    "manchester united": 84, "arsenal": 86, "liverpool": 87,
    "chelsea": 85, "tottenham": 83, "newcastle": 84,
    "bayern": 88, "bayern munich": 88, "dortmund": 85,
    "leverkusen": 86, "leipzig": 83, "inter": 87, "inter milan": 87,
    "milan": 85, "ac milan": 85, "juventus": 85, "napoli": 86,
    "roma": 83, "atalanta": 84, "atletico": 86, "atletico madrid": 86,
    "seville": 82, "marseille": 82, "monaco": 83, "lille": 82,
    "lyon": 81, "porto": 84, "benfica": 84, "sporting": 83,
    "ajax": 82, "psv": 83, "celtic": 80, "galatasaray": 82,
    "horoya": 70, "hafia": 68, "al ahly": 78, "boca juniors": 82,
    "river plate": 83, "flamengo": 84, "inter miami": 80,
    "al hilal": 82, "al nassr": 81,
}
for nom in "algerie,angola,benin,botswana,burkina faso,burundi,cameroun,cap vert,centrafrique,comores,congo,rd congo,cote d'ivoire,djibouti,egypte,erythree,eswatini,ethiopie,gabon,gambie,ghana,guinee,guinee bissau,guinee equatoriale,kenya,lesotho,liberia,libye,madagascar,malawi,mali,maroc,mauritanie,maurice,mozambique,namibie,niger,nigeria,ouganda,rwanda,sao tome,senegal,seychelles,sierra leone,somalie,soudan,soudan du sud,tanzanie,tchad,togo,tunisie,zambie,zimbabwe,afrique du sud".split(","):
    equipes[nom] = 70
for nom in "albanie,allemagne,andorre,angleterre,armenie,autriche,azerbaidjan,belgique,bielorussie,bosnie,bulgarie,chypre,croatie,danemark,ecosse,espagne,estonie,finlande,france,georgie,gibraltar,grece,hongrie,iles feroe,irlande,irlande du nord,islande,italie,kazakhstan,kosovo,lettonie,liechtenstein,lituanie,luxembourg,macedoine du nord,malte,moldavie,monaco,montenegro,norvege,pays bas,pays de galles,pologne,portugal,roumanie,russie,saint marin,serbie,slovaquie,slovenie,suede,suisse,tchequie,turquie,ukraine".split(","):
    equipes[nom] = 78
for nom in "afghanistan,arabie saoudite,bahrein,bangladesh,bhoutan,brunei,cambodge,chine,coree du nord,coree du sud,emirats,inde,indonesie,irak,iran,israel,japon,jordanie,kirghizistan,koweit,laos,liban,malaisie,maldives,mongolie,myanmar,nepal,oman,ouzbekistan,pakistan,palestine,philippines,qatar,singapour,sri lanka,syrie,tadjikistan,taiwan,thailande,timor,turkmenistan,vietnam,yemen,hong kong".split(","):
    equipes[nom] = 72
for nom in "antigua,argentine,bahamas,barbade,belize,bolivie,bresil,canada,chili,colombie,costa rica,cuba,dominique,equateur,etats unis,usa,grenade,guatemala,guyana,haiti,honduras,jamaique,mexique,nicaragua,panama,paraguay,perou,republique dominicaine,saint christophe,sainte lucie,saint vincent,salvador,suriname,trinite,uruguay,venezuela".split(","):
    equipes[nom] = 74
for nom in "australie,fidji,iles salomon,kiribati,marshall,micronesie,nauru,nouvelle zelande,palaos,papouasie,samoa,tonga,tuvalu,vanuatu,tahiti,nouvelle caledonie".split(","):
    equipes[nom] = 68
equipes.update({
    "guinee": 75, "senegal": 78, "maroc": 80, "cameroun": 77,
    "nigeria": 78, "ghana": 76, "cote d'ivoire": 78, "mali": 76,
    "algerie": 78, "egypte": 77, "tunisie": 75, "afrique du sud": 74,
    "france": 89, "espagne": 88, "angleterre": 87, "allemagne": 86,
    "portugal": 87, "italie": 85, "pays bas": 86, "belgique": 85,
    "croatie": 85, "danemark": 83, "suisse": 83, "autriche": 82,
    "argentine": 90, "bresil": 88, "uruguay": 85, "colombie": 84,
    "mexique": 82, "usa": 82, "etats unis": 82, "canada": 81,
    "japon": 84, "coree du sud": 83, "iran": 82, "australie": 81,
    "arabie saoudite": 79, "qatar": 78, "nouvelle zelande": 76,
})

class MonApp(App):
    def build(self):
        boite = BoxLayout(orientation="vertical")
        self.equipe1 = TextInput(hint_text="Equipe 1")
        self.equipe2 = TextInput(hint_text="Equipe 2")
        self.resultat = Label(text="IA pronostic urbain")
        bouton = Button(text="pronostiquer")
        bouton.bind(on_press=self.pronostiquer)
        boite.add_widget(self.resultat)
        boite.add_widget(self.equipe1)
        boite.add_widget(self.equipe2)
        boite.add_widget(bouton)
        return boite
    def pronostiquer(self, bouton):
        nom1 = self.equipe1.text.lower().strip()
        nom2 = self.equipe2.text.lower().strip()
        force1 = equipes.get(nom1, 50)
        force2 = equipes.get(nom2, 50)
        diff = force1 - force2
        p_nul = 28 - abs(diff)
        if p_nul < 10:
            p_nul = 10
        reste = 100 - p_nul
        p1 = round(reste * force1 / (force1 + force2))
        p2 = reste - p1
        if diff >= 10:
            score = "3 - 0"
        elif diff >= 5:
            score = "2 - 0"
        elif diff >= 2:
            score = "2 - 1"
        elif diff >= 0:
            score = "1 - 1"
        elif diff >= -4:
            score = "1 - 2"
        elif diff >= -9:
            score = "0 - 2"
        else:
            score = "0 - 3"
        self.resultat.text = nom1 + " " + str(p1) + "%  Nul " + str(p_nul) + "%  " + str(p2) + "% " + nom2 + "\nScore probable : " + score

MonApp().run()
