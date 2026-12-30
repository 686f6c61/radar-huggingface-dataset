# Josephhermis/lariat-13m-v2

## Resumen

Lariat-13M v2 es un modelo de predicción de efectos de variantes en splicing de ARN humano desarrollado por Josephhermis. Se trata de una familia de checkpoints de 13,29 millones de parámetros cada uno, entrenados sobre ventanas de 10 kb de ADN humano para anotar sitios de splicing y puntuar la patogenicidad de variantes (intrónicas profundas, cercanas a splice y no-sinónimas). El modelo se publica con pesos abiertos bajo licencia MIT, sin necesidad de registro para su descarga.

La versión v2 introduce respecto a Lariat-12M v1 una rama dilatada de 1 pb con alcance de ±350 pb, muestreo ascendente aprendido mediante `ConvTranspose1d` (frente a la interpolación lineal de v1), EMA de pesos (0,999) y dos checkpoints con propósitos distintos: una ensamble de tres modelos «pure-DNA» para puntuar variantes de pacientes y un modelo «Stage-2 DNA + PhyloP-100way» para anotación génica. El hallazgo técnico principal es la denominada «paradoja de anclaje evolutivo»: la conservación estática de PhyloP mejora la anotación del genoma de referencia, pero degrada el puntuado de variantes WT→ALT.

El modelo está dirigido a investigación bioinformática y prototipado educativo, no a uso clínico. Su relevancia radica en un rendimiento comparable al ensamble de 5 modelos OpenSpliceAI-10k en variantes intrónicas profundas usando menos modelos y con licencia permisiva MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer + UNet, con rama dilatada de 1 pb (±350 pb) y upsampling mediante ConvTranspose1d |
| Parametros totales | 13,29 M por modelo (13.294.851); repositorio ~0,2 GB |
| Parametros activos | no disponible |
| Longitud de contexto | ventana de entrada de 10 kb de secuencia de ADN |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt` en precisión nativa) |
| Idiomas soportados | no aplica (modelo biológico sobre secuencias genómicas); no disponible como dato lingüístico |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`lariat_v2_dna_seed202.pt`, `seed303.pt`, `seed102.pt`, `lariat_v2_evo_stage2.pt`); incluye `model_v2.py`, `predict_lariat_v2.py` y `config.json` |

## Arquitectura y entrenamiento

Lariat-13M v2 combina un backbone Transformer con un módulo UNet para trabajo sobre secuencias genómicas largas. Frente a la v1, amplía la rama de convolución dilatada a ±350 pb con dilatación de 1 pb, sustituye la interpolación lineal por `ConvTranspose1d` aprendido y aplica un EMA de pesos de 0,999. El repositorio distribuye archivos independientes por checkpoint (en torno a 51 MB cada uno), con un script de inferencia CLI (`predict_lariat_v2.py`) y el código del modelo (`model_v2.py`).

El entrenamiento emplea ventanas de 10 kb de ADN humano y una partición estándar de genoma (`chr 1, 3, 5, 7, 9` como conjunto de evaluación, 5.273 genes nunca vistos, 392,5 M de bases). La anotación de genoma usa además conservación evolutiva `PhyloP-100way` en el checkpoint Stage-2. No se detallan en la información disponible el número de tokens totales de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, algo que en un modelo biológico no aplica del mismo modo.

## Capacidades

- Predicción de efectos de variantes en splicing de ARN a partir de secuencia de ADN (WT frente a ALT).
- Puntuado de variantes intrónicas profundas y cercanas al sitio de splice (cercanas 3–10 pb, y distales >10 pb).
- Anotación de sitios de splice sobre el genoma humano de referencia (checkpoint Stage-2 DNA + PhyloP-100way).
- Ensamble de múltiples semillas (tres modelos `v2` o combinación `mit4` con el modelo v1) para mayor robustez.
- Scoring de variantes no-sinónimas de ClinVar.
- Puntuación de variantes con salida Top-k y métricas PR-AUC / AUROC en los benchmarks publicados.
- Inferencia local con código PyTorch autocontenido y CLI de un comando.
- No dispone de capacidades de texto, visión, audio ni tool calling; el modelo opera sobre entradas de secuencia genómica.

## Casos de uso

- Priorización de variantes intrónicas profundas en cribado de enfermedades raras: el modelo puntúa variantes WT→ALT en regiones que ni AlphaMissense ni ESM-2 cubren por ser ciegos a variantes no-missense, gracias a su rama dilatada de ±350 pb.
- Anotación de sitios de splice sobre genomas de referencia: el checkpoint `lariat_v2_evo_stage2.pt` obtiene 94,64 % Top-k y 97,45 % PR-AUC en genes nunca vistos, lo que resulta útil para pipelines de anotación gene-wide con cobertura de 5.273 genes.
- Reanálisis de variantes ClinVar no-sinónimas: con el ensamble de tres modelos `v2` o `mit4` se obtiene AUROC/AUPRC cercano a 0,93–0,95 en el conjunto de 300 variantes retenidas, permitiendo integrarlo en herramientas internas de clasificación.
- Comparación frente a baselines en bioinformática: los CSV de benchmark públicos permiten reproducir y auditar comparativas frente a OpenSpliceAI-10k sin depender de licencias GPL-3.0, algo relevante para equipos que evitan copyleft.
- Investigación académica sobre variantes de splicing: el código y los checkpoints son pequeños (51 MB por modelo) y cabe en entornos de laboratorio modestos, lo que facilita experimentos reproducibles en universidades.
- Filtrado de falsos positivos en estudios de asociación: con DS >= 0,50 el ensamble `v2` alcanzó 150/150 benignas sin falsos positivos, lo que permite usarlo como filtro previo antes de confirmación por RT-PCR.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto retenido ClinVar, n=300: 150 patogénicas / 150 benignas sobre 95 genes no vistos; y anotación génica sobre 5.273 genes nunca vistos):

| Modelo / slice | Metricas |
|---|---|
| Lariat-13M v2 (3 modelos pure-DNA MIT), ClínVar n=300 | 0,9342 AUROC / 0,9497 AUPRC |
| Lariat-MIT-4 (4 modelos v1 + 3× v2), ClinVar n=300 | 0,9362 AUROC / 0,9506 AUPRC |
| OpenSpliceAI-10k (5 modelos, GPL-3.0), ClinVar n=300 | 0,9377 AUROC / 0,9508 AUPRC |
| Lariat-13M v2 (3 modelos), slice intrónica profunda >10 pb (n=209) | 0,8753 AUPRC / 0,8911 AUROC |
| OpenSpliceAI-10k (5 modelos), mismo slice (>10 pb) | 0,8724 AUPRC |
| Lariat-MIT-4 (4 modelos), mismo slice (>10 pb) | 0,8779 AUPRC / 0,8960 AUROC |
| Lariat-13M v2 (3 modelos), slice cercana 3–10 pb (n=20) | 0,8214 AUROC |
| OpenSpliceAI-10k (5 modelos), slice 3–10 pb | 0,8095 AUROC |
| Lariat-13M v2 Stage-2 (DNA + PhyloP-100way), anotación génica 5.273 genes | 94,64 % Top-k / 97,45 % PR-AUC |
| Lariat-13M v2 DNA-Only, misma anotación (mejora sobre v1 +2,77 %) | 91,51 % Top-k (desde 88,74 %) |
| Lariat-13M v2 pure-DNA (seed202) validación Top-k / PR-AUC | 91,81 % / 96,03 % |
| Lariat-13M v2 pure-DNA (seed303) validación Top-k / PR-AUC | 91,22 % / 95,48 % |
| Lariat-13M v2 pure-DNA (seed102) validación Top-k / PR-AUC | 90,55 % / 95,23 % |
| Falsos positivos (DS >= 0,50) en benignas | 150/150 (100 %) |
| Falsos positivos (DS >= 0,20) en benignas | 149/150 (99,3 %) |

No hay resultados de benchmarks MMLU, HumanEval, GSM8K ni similares porque no aplican a este modelo biológico.

## Requisitos de hardware

- Inferencia en consumo: los checkpoints son de ~51 MB cada uno; el modelo de 13,29 M de parámetros puede ejecutarse en CPU y cabe sobradamente en cualquier GPU (p. ej. RTX 3060, 4090) con menos de 1 GB de VRAM para un solo modelo.
- Ensamble de 4 modelos: carga secuencial o simultánea de cuatro checkpoints; VRAM estimada por debajo de 2 GB en total en inferencia en `float32`, sin problema en GPUs de 8 GB o superiores.
- Recomendación para evaluar el genoma completo (`chr 1, 3, 5, 7, 9`, 392,5 M de bases): GPU dedicada con cómputo sostenido y paralelización, dado que se genera una ventana de 10 kb por predicción.
- Opciones de despliegue: los archivos son PyTorch `.pt` autocontenidos con scripts `model_v2.py` y `predict_lariat_v2.py`; no se anuncia soporte oficial de vLLM, llama.cpp, Ollama ni TGI al tratarse de un modelo biológico, no de una LLM generativa.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Licencia | Disponibilidad | Rendimiento comparado |
|---|---|---|---|---|---|
| Lariat-13M v2 | 13,29 M por modelo | 10 kb | MIT | HF, descarga directa sin registro | 0,9342 AUROC / 0,9497 AUPRC (ClinVar n=300) |
| Lariat-MIT-4 (v1 + 3× v2) | 4 modelos GPL-3.0 | 10 kb | MIT | HF, descarga directa | 0,9362 AUROC / 0,9506 AUPRC (ClinVar n=300) |
| OpenSpliceAI-10k (5 modelos) | no disponible | 10 kb | GPL-3.0 | HF | 0,9377 AUROC / 0,9508 AUPRC (ClinVar n=300) |
| AlphaMissense | no disponible | no disponible | no disponible | externo | CIEGO a variantes no-missense (referencia citada en la model card) |
| ESM-2 | no disponible | no disponible | MIT | HF | CIEGO a variantes no-missense en el slice intrónico |

## Limitaciones y advertencias

- El modelo es un prototipo de investigación y educativo; la model card indica explícitamente que no es un dispositivo médico y no debe usarse para diagnóstico clínico, consejo genético ni decisiones de tratamiento.
- Toda interpretación clínica requiere confirmación de laboratorio (RT-PCR / RNA-seq) y genetistas clínicos licenciados.
- La «paradoja de anclaje evolutivo» descrita por el autor implica que usar el checkpoint Stage-2 (DNA + PhyloP-100way) para puntuar variantes WT→ALT degrada el rendimiento (-4,27 % AUPRC); sólo debe usarse para anotación del genoma de referencia.
- El repositorio incluye un solo autor y no se documentan datos sobre sesgos de población o desbalance en la composición del conjunto de entrenamiento.
- No se documentan cuantizaciones ni formatos alternativos a `.pt`; el despliegue presupone entorno PyTorch.
- Las métricas publicadas son del propio autor e incluyen el «causal proof» de la paradoja; no se aportan resultados de terceros independientes fuera de las particiones descritas.
- La licencia MIT permite uso comercial, pero la limitación de responsabilidad y la naturaleza experimental deben respetarse en cualquier integración en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Josephhermis/lariat-13m-v2
- Peso `lariat_v2_dna_seed202.pt`: https://huggingface.co/Josephhermis/lariat-13m-v2/resolve/main/lariat_v2_dna_seed202.pt
- Peso `lariat_v2_dna_seed303.pt`: https://huggingface.co/Josephhermis/lariat-13m-v2/resolve/main/lariat_v2_dna_seed303.pt
- Peso `lariat_v2_dna_seed102.pt`: https://huggingface.co/Josephhermis/lariat-13m-v2/resolve/main/lariat_v2_dna_seed102.pt
- Peso `lariat_v2_evo_stage2.pt`: https://huggingface.co/Josephhermis/lariat-13m-v2/resolve/main/lariat_v2_evo_stage2.pt
- Código `model_v2.py`: https://huggingface.co/Josephhermis/lariat-13m-v2/resolve/main/model_v2.py
- CLI `predict_lariat_v2.py`: https://huggingface.co/Josephhermis/lariat-13m-v2/resolve/main/predict_lariat_v2.py
- Configuración `config.json`: https://huggingface.co/Josephhermis/lariat-13m-v2/resolve/main/config.json
- Benchmark CSV (3 semillas `v2` + 4 modelos `Lariat-MIT-4` vs. 5 modelos `OpenSpliceAI-10k`): https://huggingface.co/Josephhermis/lariat-13m-v2/resolve/main/lariat_v2_3seed_vs_openspliceai_clinvar_300.csv
- Benchmark CSV (`causal proof` de la paradoja de anclaje evolutivo): https://huggingface.co/Josephhermis/lariat-13m-v2/resolve/main/lariat_v2_vs_openspliceai_clinvar_300.csv
- Versión v1: https://huggingface.co/Josephhermis/lariat-12m
- Missense humano v6: https://huggingface.co/Josephhermis/esm-alphafold-mtr3d-v6-human
- Fitness proteico v5: https://huggingface.co/Josephhermis/esm2-650m-alphafold-v4
- Portafolio y pista de auditoría del autor: https://hermisjoseph.github.io/model.html
