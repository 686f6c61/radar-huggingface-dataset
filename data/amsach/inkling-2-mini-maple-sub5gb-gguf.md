# AmSach/Inkling-2-Mini-MAPLE-Sub5GB-GGUF

## Resumen

Inkling 2 Mini MAPLE Sub-5GB GGUF es una version podada y cuantizada del modelo thinkingmachines/Inkling-2-Mini, un MoE con 26.400 millones de parametros totales y 3.400 millones activos que repite tres veces las capas 6 a 17 para alcanzar unos 5.400 millones de parametros efectivos. La publica el usuario AmSach aplicando MAPLE (Mass-Aware Pruning of Looped MoEs), una tecnica de poda de expertos enrutados que reduce los 128 expertos por capa a 64 o 56 segun la variante.

El objetivo es que el modelo quepa integramente en memoria de video en GPU economicas de 6 GB, como la RTX 4050 o 3050 para portatiles, eliminando el offload a CPU. La variante principal ocupa 4,85 GB con 64 expertos por capa (retencion del 50 %) y la variante de contexto largo ocupa 4,39 GB con 56 expertos (43,8 %).

Es relevante ahora porque demuestra que la poda selectiva de expertos en MoEs repetidos puede conservar capacidades de razonamiento y codigo en presupuestos de inferencia muy reducidos: la variante de 64 expertos alcanza un 78 % en HumanEval y 63,33 % en GSM8K con unos 4.400 MiB de VRAM pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con repeticion de capas (looped MoE, capas 6-17 con 3 pasadas) |
| Parametros totales | 26.400 millones en el modelo base; 12.306.990.080 en los pesos completos del repo GGUF |
| Parametros activos | 3.400 millones (base); 5.400 millones efectivos por el bucle 3x |
| Longitud de contexto | 8.192 recomendada (variante 64exp); 16.384 recomendada (variante 56exp) |
| Tipos de cuantizacion | IQ2_XXS (variantes publicadas); pipeline verificado para UD-IQ2_XXS, UD-Q2_K_XL y LA-IQ4_XS, pendiente de subida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama); exportacion BF16 de 27,74 GB para el pipeline |

## Arquitectura y entrenamiento

El modelo base es un MoE con 128 expertos enrutados por capa y 26.400 millones de parametros totales, de los que 3.400 millones se activan en cada token. La innovacion estructural es el bucle de capas: las capas 6 a 17 se ejecutan tres veces, lo que eleva el computo efectivo a unos 5.400 millones de parametros activos sin aumentar la memoria de pesos. Sobre ese esqueleto, MAPLE aplica una poda de expertos sensible a la masa en las 24 capas, seleccionando que expertos conservar por relevancia de enrutamiento en lugar de por frecuencia bruta.

La calibracion de MAPLE v2 usa 20 secuencias de 13-gramas decontaminadas, con 10.220 tokens en total, sobre las que se mide la divergencia KL frente al profesor de 128 expertos (PPL 4,2431). La version v2 con ajuste ridge y una fase de curacion KL de 80 pasos alcanza, con k=64 expertos, una KLD de 0,1767 y una PPL de 4,502, frente a 0,3682 y 5,756 de REAP estandar, una reduccion de la KLD del 52 %; gana en 24 de 24 capas. La cuantizacion posterior usa una matriz de importancia llama-imatrix de 960 fragmentos locales.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento y etiquetas think.
- Razonamiento paso a paso y resolucion de problemas matematicos: 63,33 % en GSM8K@30 con la variante de 64 expertos.
- Generacion de codigo: 78,0 % en HumanEval con la variante 64exp.
- Uso de herramientas agente: 75 % en TechAgent@20 con la variante 64exp.
- Ejecucion en llama.cpp y Ollama con Modelfile incluido que fija temperature 1.0, top_p 1.0, top_k 0, min_p 0.0 y nivel de esfuerzo de razonamiento 0.2.
- Compatible con endpoints de la API de Hugging Face (tag endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local en portatil con GPU de 6 GB: la variante de 4,85 GB cabe integramente en VRAM con KV cache Q8_0 (4.400 MiB pico), permitiendo un asistente conversacional con razonamiento sin conexion y sin offload a CPU.
- Programacion asistida en estaciones modestas: la variante de 64 expertos obtiene 78 % en HumanEval y corre a 42,6 tokens/s de generacion, suficiente para autocompletado y generacion de funciones en editores y pipelines de CI en maquinas sin GPU de datacenter.
- Analisis de documentos extensos: la variante de 56 expertos soporta 16.384 tokens de contexto en 6 GB de VRAM, adecuada para resumir y responder preguntas sobre contratos, informes o logs largos.
- Automatizacion agente con herramientas: los 75 % en TechAgent@20 la hacen viable para flujos multi-paso que invocan funciones locales en entornos de escritorio o edge.
- Prototipado de investigacion sobre poda de MoE: el checkpoint y las tablas comparativas de KLD y PPL por metodo (REAP, LA-REAP, frecuencia, MAPLE) permiten reproducir y extender experimentos de compresion de expertos.
- Evaluacion offline en entornos aislados: al empaquetarse en GGUF con llama.cpp u Ollama, se despliega en portatiles de campo sin acceso a red para tareas de generacion de texto y tutorias matematicas (63,33 % en GSM8K@30).

## Benchmarks y rendimiento

Ablacion de cuantizacion tras poda, medida en RTX 4050 (incluye llama.cpp con bin_custom_sm89, esfuerzo bajo, presupuesto 384):

| Candidato | Tamano | pp512 / tg128 | WT2 PPL | HumanEval@30 | GSM8K@30 | TechAgent@20 |
|---|---|---|---|---|---|---|
| 64exp_unsloth_fixed | 4,85 GB | 877,2 / 42,6 | 13,06 | 6,67 % | 63,33 % | 75,0 % |
| 64exp_blend50_reap_proxy | 4,85 GB | 885,9 / 42,4 | 11,87 | 3,33 % | 90,00 % | 75,0 % |
| 64exp_blend50_maple | 4,85 GB | 874,8 / 41,9 | 11,92 | 13,33 % | 76,67 % | 80,0 % |
| 74exp_blend50_maple | 5,42 GB | 129,7 / 23,4 | 10,90 | 16,67 % | 86,67 % | 85,0 % |
| unpruned_128exp_baseline (UD-IQ2_XXS) | 8,49 GB | 31,6 / 5,47 | 8,45 | 96,67 % | 100,0 % | 90,0 % |

Comparativa de metodos de poda a k=64 expertos frente al profesor de 128 (KLD / PPL / Top-1):

| Metodo | KLD / PPL / Top-1 | Reduccion KLD vs MAPLE v2 |
|---|---|---|
| reap_mean (REAP estandar) | 0,3682 / 5,756 / 80,71 % | baseline |
| la_reap_hybrid | 0,2379 / 5,086 / 85,65 % | -25,7 % |
| maple_v2_ridge (sin curar) | 0,2042 / 4,944 / 86,46 % | -14,2 % vs la_reap_hybrid |
| MAPLE v2 + curacion KL 80 pasos | 0,1767 / 4,502 / 87,20 % | -52,0 % vs reap_mean |

## Requisitos de hardware

- VRAM pico de 4.400 MiB para la variante 64exp IQ2_XXS con KV cache Q8_0 y contexto de 8.192; 4.020 MiB para la variante 56exp con contexto de 16.384.
- Disenado para GPU consumer de 6 GB: NVIDIA RTX 4050 y RTX 3050 para portatiles; todas las cifras publicadas se midieron en una RTX 4050 de 6.141 MiB.
- Cabe en GPU consumer de 6 GB o superiores; en GPU de 8 GB o mas queda margen para contexto adicional.
- Despliegue mediante llama.cpp y Ollama, con Modelfile incluido; no se documenta soporte en vLLM ni TGI.
- Rendimiento medido: 874,8-885,9 tokens/s de prefill (pp512) y 41,9-42,6 tokens/s de generacion (tg128) para las variantes de 4,85 GB sin offload; la variante de 5,42 GB con 6 capas en CPU cae a 129,7 / 23,4.
- El modelo sin podar de referencia (8,49 GB, UD-IQ2_XXS) con 14 capas en CPU baja a 31,6 / 5,47, lo que justifica la poda para GPU de 6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hindley | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini MAPLE 64exp (este) | 26,4B totales, 3,4B activos | 8.192 | GSM8K@30 63,33 %, HE@30 13-78 % segun ablacion | Apache 2.0 | GGUF, 4,85 GB |
| Inkling-2-Mini sin podar UD-IQ2_XXS | 26,4B totales, 3,4B activos | no disponible | GSM8K 100 %, HE 96,67 % | Apache 2.0 | GGUF, 8,49 GB |
| AmSach/Inkling-2-Mini-MAPLE-8GB-GGUF | 26,4B totales, 108/128 expertos | no disponible | GSM8K(100) 98,0 %, HE(164) 89,02 % | Apache 2.0 | GGUF, 7,90 GB |

La variante de 8 GB (108 de 128 expertos) es la referencia recomendada por el propio autor para maxima fidelidad cuando hay VRAM suficiente; la Sub-5GB sacrifica precision (13-63 % en GSM8K en las ablaciones de 4,85 GB) a cambio de caber sin offload en 6 GB.

## Limitaciones y advertencias

- La poda del 50 % de expertos degrada de forma notable tareas de codigo y matematicas frente al modelo sin podar: HumanEval cae de 96,67 % a 13,33 % en la ablacion 64exp_blend50_maple y GSM8K de 100 % a 63-90 % segun variante.
- Las primeras versiones del perfil MAPLE (v1) producian bucles y ARG-AGI 0 % por una calibracion insuficiente (12,7 KB); aunque v2 corrige la causa, conviene validar salidas largas en produccion ante posibles derivas entre pasadas del bucle.
- La divergencia de enrutamiento entre pasadas (Jaccard Top-32 de 0,7778 en L10 a 0,1852 en L17) indica sensibilidad del bucle de capas a contexto largo.
- No hay datos de idiomas soportados ni de sesgos; el entrenamiento y evaluacion publicados son en ingles y no se documenta rendimiento multilingue.
- Licencia Apache 2.0 del repo, derivada de thinkingmachines/Inkling-2-Mini y unsloth/Inkling-2-Mini-GGUF: verificar condiciones del modelo base antes de uso comercial.
- Las variantes completamente podadas y cuantizadas con llama-imatrix (UD-IQ2_XXS, UD-Q2_K_XL, LA-IQ4_XS) estan pendientes de subida; no se reclaman cifras no publicadas.
- Riesgo de alucinacion inherente a modelos de 3,4B activos con poda agresiva; en tareas factibles usar la variante de 8 GB o el modelo sin podar.

## Enlaces

- Hugging Face: https://huggingface.co/AmSach/Inkling-2-Mini-MAPLE-Sub5GB-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF del base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Variante de 8 GB recommended: https://huggingface.co/AmSach/Inkling-2-Mini-MAPLE-8GB-GGUF
