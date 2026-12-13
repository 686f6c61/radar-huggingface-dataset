# mkotyushev/ministral-3-3b-halo-grounding-smpo-blend

## Resumen

Ministral-3-3B-Halo-Grounding-SMPO-Blend es un adaptador LoRA de tipo PEFT publicado por el usuario mkotyushev sobre el modelo base mistralai/Ministral-3-3B-Instruct-2512-BF16, un modelo de lenguaje y vision de 3.4B parametros que combina un LM de 3.4B con la torre de vision Pixtral de 403M parametros. El adaptador esta entrenado para la competicion White Circle Halo (categoria ft-mistral) y su objetivo es dotar al modelo base de capacidades de localizacion espacial estructurada (spatial grounding) y deteccion de objetos, tareas en las que el modelo base parte de un rendimiento practicamente nulo.

El problema que resuelve es concreto: el Ministral-3-3B base obtiene un 3.20% en RefCOCO-m y un 1.94% en COCO-Det, es decir, no sabe localizar objetos con coordenadas. Tras aplicar el adaptador, el modelo alcanza un 86.80% en RefCOCO-m y un 50.87% en COCO-Det, manteniendo la retencion general (MMLU-Pro, IFEval, MMMU, RealWorldQA) con una mejora agregada de +0.70 pp. Es relevante porque demuestra que la receta de entrenamiento (SFT + SMPO) escala a un modelo de 3B en el borde (edge), con un unico adaptador de 395.4 MB.

La arquitectura subyacente es un transformer multimodal con torre de vision Pixtral, y el adaptador es un LoRA de rango 64 en Stage-1 y composicion Pareto de rango 128 en Stage-2. El modelo esta publicado bajo licencia Apache-2.0 y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LM + torre de vision Pixtral de 403M); adaptador LoRA sobre Ministral-3-3B-Instruct-2512-BF16 |
| Parametros totales | 3.4B (modelo base); adaptador LoRA de 395.4 MB, 364 tensores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 en la evaluacion; el adaptador se distribuye en safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo base Ministral-3-3B-Instruct-2512-BF16 es un transformer multimodal que empareja un modelo de lenguaje de 3.4B parametros con la misma torre de vision Pixtral de 403M que usa el modelo de 8B de la familia. El adaptador LoRA se entrena en dos etapas: una Stage-1 de SFT con r=64 sobre datos abiertos exclusivamente de lenguaje (LM-only), y una Stage-2 de VLM-SMPO (preferencia verificable espacial) de 2 rondas. La composicion final usa una mezcla Pareto analitica de rango 128 con pesos (1.00, 0.75, 0.35), lora_alpha=256, 364 tensores y 395.4 MB.

Los datos de entrenamiento son grounding_100k_v2, un conjunto de 106.672 filas de tipo espacial/OCR/conteo/retencion, auditado contra fugas (leak-audited) y reproducible mediante scripts. La evaluacion se realiza en resolucion nativa Pixtral sin recorte (max_image_side=0), decodificacion greedy con temperature=0.0 y BF16 SDPA. La innovacion destacable es la transferencia de la receta de grounding a escala 3B con retencion general positiva (+0.70 pp) y colapso de bucles/duplicados del 0.00% en RF-ODv2.

## Capacidades

- Generacion de texto y razonamiento general (MMLU-Pro, IFEval, MMMU, RealWorldQA).
- Localizacion espacial estructurada (spatial grounding) con coordenadas: RefCOCO-m al 86.80% acc@50.
- Deteccion de objetos densa: COCO-Det al 50.87% f1@50 y RF-ODv2 al 8.45% mAP@50.
- Reconocimiento de texto en imagenes (OCR): OCRBench al 69.20%.
- Conteo de objetos: CountBench con 34.80% exact_match (degradado respecto al base).
- VQA sobre escenas y comportamiento: BEHAVIOR-VQA al 30.67%, CV-Bench al 64.00%.
- Soporte multimodal image-text-to-text (pipeline declarado).
- Capacidad de thinking mode configurable (parametro thinking_mode=auto en la evaluacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Anotacion automatica de datasets de deteccion de objetos: el adaptador puede generar cajas delimitadoras sobre imagenes nuevas (RF-ODv2 mAP@50 de 8.45%) para pre-etiquetar y reducir el coste de anotacion humana en pipelines de vision.
- Grounding en asistentes de accesibilidad: dado un comando en lenguaje natural ("describe el objeto a la izquierda de la mesa"), el modelo localiza la region con acc@50 del 86.80% en RefCOCO-m, util para describir escenas a usuarios con discapacidad visual.
- Inspeccion visual en el borde (edge): al ser un modelo de 3.4B con adaptador de 395 MB, cabe en dispositivos con recursos limitados para tareas de localizacion en tiempo real en robots o drones.
- Extraccion de informacion de documentos: combinando OCRBench (69.20%) y grounding espacial, el modelo puede localizar y transcribir campos en facturas o formularios escaneados.
- Moderacion de contenido visual: deteccion de objetos y regiones de interes en imagenes subidas por usuarios, con supresion de duplicados (0.00% en RF-ODv2) para evitar cajas redundantes.
- Investigacion en entrenamiento multimodal eficiente: la receta SFT + SMPO con composicion Pareto de LoRA sirve como referencia reproducible para experimentar con grounding en modelos pequenos sin reentrenar el modelo base.
- Preprocesamiento en pipelines de robotica: localizacion de objetos manipulables en la escena para alimentar planificadores de agarre, usando el adaptador sobre el modelo base ya desplegado.

## Benchmarks y rendimiento

Evaluacion Eval v3 con seed=42, resolucion nativa Pixtral (max_image_side=0), greedy temperature=0.0, BF16 SDPA:

| Benchmark | Metrica | Base (Ministral-3-3B) | Halo SMPO Blend | Delta |
|---|---|---:|---:|---:|
| All-12 Macro Avg | macro % | 35.90% | 44.61% | +8.71 pp |
| Tier-1 Perception | media 5 tareas | 44.97% | 61.13% | +16.16 pp |
| Tier-2 Fresh Spatial | media 3 tareas | 10.53% | 17.48% | +6.95 pp |
| General Retention | media 4 tareas | 43.59% | 44.29% | +0.70 pp |
| RefCOCO-m | acc@50 | 3.20% | 86.80% | +83.60 pp |
| CountBench | exact_match | 76.40% | 34.80% | -41.60 pp |
| COCO-Det | f1@50 | 1.94% | 50.87% | +48.93 pp |
| OCRBench | accuracy | 74.00% | 69.20% | -4.80 pp |
| CV-Bench | accuracy | 69.33% | 64.00% | -5.33 pp |
| BEHAVIOR-Ground | acc@50 | 0.00% | 13.33% | +13.33 pp |
| BEHAVIOR-VQA | accuracy | 31.33% | 30.67% | -0.66 pp |
| RF-ODv2 (Fresh Dense OD) | mAP@50 | 0.24% | 8.45% | +8.21 pp |
| MMMU | accuracy | 50.00% | 50.00% | 0.00 pp |
| RealWorldQA | accuracy | 40.00% | 41.60% | +1.60 pp |
| MMLU-Pro | accuracy | 37.86% | 38.57% | +0.71 pp |
| IFEval | prompt_strict | 46.50% | 47.00% | +0.50 pp |

En RF-ODv2, el Macro-F1@50 sube de 0.71% a 12.68%, el colapso por bucles baja de 1.57% a 0.00% y la tasa de cajas duplicadas baja de 2.45% a 0.00%.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3.4B en BF16 requiere aproximadamente 7-8 GB solo para pesos, mas la torre de vision y el adaptador (395 MB); en cuantizacion de 8 bits o 4 bits se reduce considerablemente, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: A100, H100 o L40S para evaluacion en BF16 con batch_size=4 (configuracion usada en la evaluacion); RTX 4090 (24 GB) es suficiente para inferencia en BF16 de una sola imagen por vez.
- Cabe en GPU de consumo: si, en RTX 4090 y potencialmente en RTX 3090/4080 con cuantizacion; no se confirma en GPUs de 8-12 GB.
- Opciones de despliegue: transformers + peft (ruta oficial documentada); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding (RefCOCO-m) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Ministral-3-3B-Halo-Grounding-SMPO-Blend | 3.4B + LoRA | no disponible | 86.80% acc@50 | Apache-2.0 | Hugging Face (adaptador) |
| Ministral-3-3B-Instruct-2512 (base) | 3.4B | no disponible | 3.20% acc@50 | Apache-2.0 | Hugging Face |
| Alternativas de grounding de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada; la comparativa se limita al modelo base frente al adaptador.

## Limitaciones y advertencias

- Degradacion severa en conteo: CountBench cae de 76.40% a 34.80% exact_match (-41.60 pp), por lo que no es fiable para tareas de conteo.
- Perdida moderada en OCR (-4.80 pp) y CV-Bench (-5.33 pp); el adaptador prioriza grounding sobre percepcion general.
- El modelo solo declara soporte de ingles; no se garantiza comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion en coordenadas: aunque el colapso por bucles y las cajas duplicadas se eliminan en RF-ODv2, el mAP@50 de 8.45% en deteccion densa fresca indica que la localizacion en dominios no vistos sigue siendo limitada.
- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base mistralai/Ministral-3-3B-Instruct-2512-BF16 y la libreria peft.
- Sin datos de sesgos publicados; al entrenarse sobre un dataset especifico de grounding (106.672 filas), puede heredar sesgos de composicion de ese dataset.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica falta de validacion externa.
- El enlace al writeup y al explorador de benchmarks interactivo figura como pendiente ("to be added before cutoff") en la model card.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mkotyushev/ministral-3-3b-halo-grounding-smpo-blend
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/mkotyushev/halo-bolt-grounding-100k-v2-dual
- Dataset de evaluacion OD: https://huggingface.co/datasets/mkotyushev/rf-odv2-local
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup y explorador de benchmarks: pendiente de publicacion segun la model card
