# mihotel9/rfd4-single-pass

## Resumen

RFD4-Single-Pass es un conjunto de checkpoints destilados del modelo RFD4 / Proteina para el diseno de novo de interfaces proteina-proteina (`ppi_bb_only`). Lo publica el usuario mihotel9 en Hugging Face, sobre la rama `rfd4-online` del repositorio `fungloeng/rfd3-dcfold-consistency`, y se apoya en la arquitectura nativa RFD4/Proteina de 178M parametros en version densa (sin MoE ni LoopRes).

El problema que aborda es el coste computacional de la generacion: el modelo oficial de alta calidad requiere 300 trunks y 5 recycles, lo que se traduce en 15,51 s por diseno en H200. La propuesta destila en politica un estudiante de un solo paso (60 trunks, 4,22x de aceleracion) y una variante hibrida con 10 anclas dispersas del profesor (106 trunks, 2,62x). El resultado es una tasa de exito comparable al modelo oficial (14,75 % frente a 16,75 % en PPI20 con 4.000 disenos) con un coste por exito mucho menor (40,11 s frente a 75,18 s de generacion).

Es relevante ahora porque demuestra que la destilacion on-policy con Pair-REPA ponderado por interfaz permite reducir drasticamente el presupuesto de inferencia en modelos de flow matching para proteinas, manteniendo metricas de calidad como pTM, min-iPAE y RMSD del binder. El repositorio ocupa 2,1 GB e incluye pesos, registros de entrenamiento y resultados agregados de los benchmarks PPI20 y PPI24.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RFD4 / Proteina densa de 178M parametros (flow matching para generacion de backbone proteico), sin MoE ni LoopRes |
| Parametros totales | 178M (arquitectura base RFD4/Proteina) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre complejos proteina-proteina) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de diseno de proteinas, no de texto) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoints PyTorch: `student_ema.pt`), mas ficheros JSON de resultados y logs |

## Arquitectura y entrenamiento

La arquitectura es la RFD4/Proteina nativa de 178M parametros en configuracion densa, sin bloques MoE ni LoopRes, aplicada a la tarea `ppi_bb_only` de diseno de binders de novo. El modelo base utiliza flow matching para generar el backbone proteico, y la inferencia se organiza en trunks (pasadas del modelo) y recycles (iteraciones de refinamiento). El checkpoint oficial "High" usa 300 trunks y 5 recycles.

Se publican dos metodos en la frontera de Pareto:

- **BPA-FMD 60x1** (`bpa_fmd_60x1_4k/student_ema.pt`): estudiante de un solo paso con 60 trunks y 4,22x de aceleracion, sin profesor en inferencia. Se destila on-policy desde el profesor High oficial (5 recycles, 300 trunks) haciendo coincidir la velocidad de flow matching y la distribucion discreta de secuencias (JSD). Incorpora **Interface-weighted Pair-REPA** con peso 4x en la interfaz entre cadenas para alinear las representaciones de pares del estudiante de un paso con las del profesor de 5 recycles.
- **SAV-BPA Front10** (106 trunks, 2,62x de aceleracion): combina 50 pasos de borrador con el estudiante destilado (`bpa_fmd_60x1_1500` o `bpa_fmd_60x1_4k`) y 10 pasos de ancla con el profesor High en posiciones dispersas (`{2,5,8,11,14,17}` con 6 recycles y `{20,24,28,34}` con 5 recycles).

El entrenamiento se realizo sobre 56 complejos `ppi_bb_only` estrictamente deduplicados del benchmark PPI20. Se dispone de dos variantes del estudiante: 1.500 actualizaciones (borrador usado en SAV-BPA) y 4.000 actualizaciones (usado como estudiante puro de un paso y como borrador en `sav_bpa4k_front10`).

## Capacidades

- Generacion de diseno de novo de binders proteina-proteina en la tarea `ppi_bb_only` (backbone unicamente, sin secuencia completa).
- Generacion en un solo paso con 60 trunks (BPA-FMD 60x1) o en modo hibrido con 10 anclas dispersas del profesor (SAV-BPA Front10).
- Reduccion del coste de inferencia entre 2,6x y 4,2x respecto al modelo oficial High, manteniendo tasas de exito comparables.
- Salida evaluada con metricas de calidad estandar del dominio: pTM, min-iPAE y RMSD del binder frente a la estructura predicha por AF3.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es un modelo especifico de dominio biologico.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- **Cribado a gran escala de candidatos a binder**: con 4,22x de aceleracion en el estudiante puro, permite generar miles de disenos por objetivo en un presupuesto de GPU reducido y filtrar despues con AF3 o AlphaFold. Adecuado porque el checkpoint `bpa_fmd_60x1_4k` mantiene 12,50 % de tasa de exito en PPI20 a 3,67 s por diseno.
- **Pipeline de produccion con presupuesto ajustado**: SAV-BPA Front10 reduce el coste Gen+AF3 por exito a 67,85 s en el panel controlado de 160 disenos, frente a 113,10 s del modelo oficial High. Util para entornos con cuota de GPU limitada.
- **Generacion de conjuntos de disenos para validacion experimental**: el modo SAV-BPA Front10 alcanza 22/24 objetivos cubiertos en PPI24 (4.800 disenos) con 791 exitos (16,48 %), lo que permite preparar paneles amplios de candidatos para ensayo de laboratorio.
- **Reproduccion de benchmarks PPI20 y PPI24**: el repositorio incluye `merged_4000_sav_bpa_front10.json`, `merged_4800_sav_bpa_front10.json` y `ppi20_frontier_1202.json`, utiles para comparar metodos sobre la misma semilla AF3 bloqueada (`2026113007`).
- **Investigacion en destilacion on-policy para flow matching**: los checkpoints de 1.500 y 4.000 actualizaciones y los logs de entrenamiento permiten estudiar el efecto de la destilacion con Pair-REPA ponderado por interfaz.
- **Integracion en flujos de diseno de proteinas con `rfproteina`**: el modelo se carga con `Proteina.from_pretrained(...)` y se sustituye el estado del estudiante con `load_state_dict`, por lo que encaja en pipelines existentes de RFD4 sin cambiar la API.
- **Seleccion de compromiso velocidad/calidad**: el usuario puede elegir entre el estudiante puro (60 trunks, maxima velocidad) y SAV-BPA Front10 (106 trunks, mayor tasa de exito y mejor min-iPAE) segun el presupuesto.

## Benchmarks y rendimiento

Resultados del panel controlado en la misma GPU (PPI20, 20x8 = 160 disenos, `ppi_bb_only`, H200 con `batch=1`, sin compilar, semilla AF3 bloqueada `2026113007`):

| Metodo | Trunks | Pass rate | Gen s/diseno | Gen s/exito | Gen+AF3 s/exito | Med pTM | Med min-iPAE | Med RMSD (A) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Official High | 300 | 20,62 % | 15,51 | 75,18 | 113,10 | 85,0 | 8,33 | 7,18 |
| Official Medium | 180 | 11,25 % | 9,64 | 85,65 | 155,19 | 84,0 | 12,49 | 20,35 |
| Official Low | 120 | 11,25 % | 6,68 | 59,38 | 128,35 | 83,0 | 11,73 | 20,87 |
| Native `native_60x1` | 60 | 3,12 % | 3,74 | 119,76 | 368,05 | 79,5 | 13,69 | 23,90 |
| `bpa_fmd_60x1_4k` (1 paso puro) | 60 | 12,50 % | 3,67 (4,22x) | 29,37 | 87,70 | 85,0 | 9,54 | 6,78 |
| `sav_bpa_front10` (borrador 1.5k + 10 anclas) | 106 | 18,75 % | 5,91 (2,63x) | 31,50 | 69,54 | 85,0 | 4,57 | 3,98 |
| `sav_bpa4k_front10` (borrador 4k + 10 anclas) | 106 | 19,38 % | 5,89 (2,63x) | 30,38 | 67,85 | 87,0 | 6,98 | 5,14 |

Evaluacion oficial PPI20 con 4.000 disenos (20x200, `ppi_bb_only`):

| Metodo | Trunks | Exitos PPI20 | Tasa PPI20 | Tasa PPI17 (17x200) | Objetivos cubiertos | Gen s/diseno | Gen s/exito | Gen+AF3 s/exito |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Official `rfd4_proteina_high` | 300 | 670/4000 | 16,75 % | 19,15 % (651/3400) | no disponible | 15,51 | 75,18 | 113,10 |
| Official `rfd4_proteina_medium` | 180 | 557/4000 | 13,93 % | 16,15 % (549/3400) | no disponible | 9,64 | 85,65 | 155,19 |
| Official `rfd4_proteina_low` | 120 | 490/4000 | 12,25 % | 14,18 % (482/3400) | no disponible | 6,68 | 59,38 | 128,35 |
| `sav_bpa_front10` | 106 | 590/4000 | 14,75 % | 17,21 % (585/3400) | 19/20 | 5,92 (2,62x) | 40,11 (-47 %) | 88,55 (-22 %) |

Medianas globales de los 4.000 disenos: `median_ptm = 86,0`, `median_min_ipae = 7,74`, `median_binder_rmsd = 7,20 A` (`af3_completed = 4000`, `prefilter_rejected = 0`).

Benchmark completo PPI24 (24x200 = 4.800 disenos, `ppi_bb_only`), con `sav_bpa_front10` y 106 trunks:

| Panel | Disenos | Exitos | Tasa | Objetivos cubiertos | Gen s/diseno | Gen s/exito | Gen+AF3 s/exito | Med pTM | Med min-iPAE | Med RMSD (A) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PPI20 (20x200) | 4.000 | 590 | 14,75 % | 19/20 | 5,92 | 40,11 | 88,55 | 86,0 | 7,74 | 7,20 |
| PPI17 (17x200) | 3.400 | 585 | 17,21 % | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| PPI24 (24x200, completo) | 4.800 | 791 | 16,48 % | 22/24 | 6,06 | 36,77 | 80,70 | 85,0 | 7,57 | 7,20 |
| Historico `native Mid170` (PPI24) | 4.800 | 718 | 14,96 % | no disponible | ~8,38 | no disponible | no disponible | no disponible | no disponible | no disponible |

Los cuatro objetivos adicionales de PPI24 aportan 201/800 exitos (25,13 %): `28_HER2_AAV` 0/200, `29_BHRF1` 140/200, `30_SC2RBD` 14/200 y `35_H1` 47/200.

## Requisitos de hardware

- **VRAM estimada**: no se indica en la model card. Con 178M parametros en precision completa el peso ronda 0,7 GB; el repositorio completo ocupa 2,1 GB por incluir varios checkpoints y resultados. En inferencia con batching y estados intermedios de flow matching, la VRAM real dependera del tamano del complejo y del numero de trunks; no hay cifra publicada.
- **GPU recomendadas**: los benchmarks se ejecutaron en H200 con `batch=1` sin compilar. No se publican mediciones en otras GPU.
- **Consumer GPU**: no disponible; no se han publicado mediciones en RTX 4090, RTX 3090 u otras GPU de consumo.
- **Opciones de despliegue**: el modelo se carga via `rfproteina.proteina.Proteina.from_pretrained(...)` y `torch.load` del checkpoint `.pt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- **Latencia y throughput**: 3,67 s por diseno para `bpa_fmd_60x1_4k`, 5,89-5,92 s por diseno para `sav_bpa_front10` / `sav_bpa4k_front10` y 15,51 s para el modelo oficial High, todos medidos en H200 con `batch=1` sin compilar.

## Comparativa con modelos similares

| Modelo | Trunks | Tasa PPI20 (4.000) | Gen s/exito | Gen+AF3 s/exito | Licencia |
|---|---:|---:|---:|---:|---|
| Official `rfd4_proteina_high` | 300 | 16,75 % | 75,18 | 113,10 | no disponible en la informacion |
| Official `rfd4_proteina_medium` | 180 | 13,93 % | 85,65 | 155,19 | no disponible en la informacion |
| Official `rfd4_proteina_low` | 120 | 12,25 % | 59,38 | 128,35 | no disponible en la informacion |
| `sav_bpa_front10` (este release) | 106 | 14,75 % | 40,11 | 88,55 | MIT |
| `bpa_fmd_60x1_4k` (este release, 1 paso) | 60 | no disponible (evaluado en panel de 160) | 29,37 (panel 160) | 87,70 (panel 160) | MIT |

Frente a los checkpoints oficiales de RFD4/Proteina, SAV-BPA Front10 se situa entre Medium y High en tasa de exito (14,75 % frente a 13,93 % y 16,75 %) con aproximadamente un tercio de los trunks de High y un 47 % menos de tiempo de generacion por exito. No se han proporcionado comparaciones con otros modelos de diseno de binders (por ejemplo, ProteinMPNN, RFdiffusion u otros) en la informacion disponible.

## Limitaciones y advertencias

- **Dominio restringido**: solo cubre la tarea `ppi_bb_only` de diseno de backbone de binder; no genera secuencias completas ni otros tipos de diseno proteico.
- **Entrenamiento sobre 56 complejos**: la destilacion se realizo sobre 56 complejos deduplicados de PPI20, por lo que la generalizacion a objetivos fuera de esa distribucion no esta garantizada.
- **Objetivos fallidos**: en PPI24, `28_HER2_AAV` obtiene 0/200 exitos y `30_SC2RBD` solo 14/200, lo que indica objetivos dificiles donde el metodo no rinde.
- **Riesgo de alucinacion estructural**: como todo modelo generativo de proteinas, puede producir disenos plausibles pero no funcionales; la evaluacion depende de AF3 y de validacion experimental posterior.
- **Licencia MIT**: permite uso comercial, pero el modelo base RFD4/Proteina tiene su propia licencia, no detallada en la informacion disponible, que debe revisarse antes de uso comercial.
- **Sin datos de cuantizacion ni de VRAM**: no se publican requisitos de memoria ni formatos cuantizados, lo que dificulta planificar despliegues fuera de H200.
- **Reproducibilidad dependiente de la rama**: el codigo de inferencia vive en la rama `rfd4-online` de `fungloeng/rfd3-dcfold-consistency`, no en un paquete estable; la API de `rfproteina` puede cambiar.
- **Metricas de benchmark condicionadas**: los resultados usan una semilla AF3 bloqueada (`2026113007`) y H200 con `batch=1` sin compilar; otras configuraciones pueden variar.
- **Sin soporte multilingue ni de texto**: no es un modelo de lenguaje, por lo que no aplican capacidades de chat, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/mihotel9/rfd4-single-pass
- Repositorio de codigo (rama `rfd4-online`): https://github.com/fungloeng/rfd3-dcfold-consistency/tree/rfd4-online
- Ficheros incluidos en el repo: `bpa_fmd_60x1_4k/student_ema.pt`, `bpa_fmd_60x1_1500/student_ema.pt`, `results/merged_4000_sav_bpa_front10.json`, `results/merged_4800_sav_bpa_front10.json`, `results/ppi20_frontier_1202.json`
