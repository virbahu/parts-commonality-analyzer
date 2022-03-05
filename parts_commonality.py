import numpy as np
def commonality_index(products):
    all_parts=set()
    for p in products:
        all_parts.update(p["parts"])
    n_products=len(products); part_usage={}
    for part in all_parts:
        count=sum(1 for p in products if part in p["parts"])
        part_usage[part]=count
    total_parts=sum(len(p["parts"]) for p in products)
    unique_parts=len(all_parts)
    tci=1-(unique_parts-1)/(total_parts-1) if total_parts>1 else 0
    common=[p for p,c in part_usage.items() if c>1]
    unique=[p for p,c in part_usage.items() if c==1]
    platform_candidates=[p for p,c in part_usage.items() if c>=n_products*0.5]
    savings_potential=len(common)/max(len(all_parts),1)*100
    return {"tci":round(tci,3),"total_unique_parts":unique_parts,"common_parts":len(common),
            "unique_only_parts":len(unique),"platform_candidates":platform_candidates,
            "savings_potential_pct":round(savings_potential,1)}
if __name__=="__main__":
    products=[{"name":"Model-A","parts":["chassis","motor-S","wheel","battery-L","controller","sensor-A","housing-A"]},
              {"name":"Model-B","parts":["chassis","motor-L","wheel","battery-L","controller","sensor-B","housing-B"]},
              {"name":"Model-C","parts":["chassis","motor-S","wheel","battery-S","controller","sensor-A","housing-C"]}]
    r=commonality_index(products)
    print(f"TCI: {r['tci']}, Common: {r['common_parts']}/{r['total_unique_parts']}")
    print(f"Platform candidates: {r['platform_candidates']}")
