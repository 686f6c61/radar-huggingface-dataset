# mkotyushev/ministral-3-8b-halo-grounding-smpo-blend

## Resumen

Ministral-3-8B-Halo-Grounding-SMPO-Blend es un adaptador LoRA de tipo PEFT sobre el modelo multimodal `mistralai/Ministral-3-8B-Instruct-2512-BF16`, desarrollado por el usuario `mkotyushev` para la White Circle Halo Competition. Su objetivo es corregir una debilidad concreta del modelo base: la localización espacial estructurada (grounding) sobre imágenes, donde Ministral-3-8B rinde muy por debajo de lo esperado (12,00% en RefCOCO-m, 7,13% en COCO-Det y 0,28% en RF-ODv2). El adaptador convierte esa capacidad débil en un componente utilizable para detección de objetos y grounding referencial dentro de un pipeline vision-language.

El modelo no es un entrenamiento desde cero ni un fine-tuning completo: es una composición analítica de rango 128 que combina tres etapas de entrenamiento (SFT de solo LM, dos rondas de SMPO con pares de preferencia espacial verificables) en un único adaptador de 713,1 MB sobre 476 tensores. El ViT de Pixtral y el proyector PatchMerger permanecen congelados; solo se adaptan las 40 capas del modelo de lenguaje.

Es relevante ahora porque demuestra que una receta agnóstica al modelo (ya aplicada a Nemotron-3.5-Bolt-E4B y Ministral-3-3B) puede transferirse a una arquitectura distinta y producir mejoras de decenas de puntos porcentuales en tareas de grounding sin sacrificar demasiado rendimiento general. La licencia Apache-2.0 y el formato PEFT lo hacen directamente desplegable sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Ministral-3-8B (ViT Pixtral + proyector PatchMerger + 40 capas LM) |
| Parametros totales | 8B en el modelo base; adaptador LoRA de 713,1 MB (476 tensores, rango 128, alpha 256) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), libreria peft |

## Arquitectura y entrenamiento

El adaptador se construye sobre la arquitectura multimodal de Ministral-3-8B, que combina un codificador visual Pixtral con un proyector PatchMerger y 40 capas de lenguaje. El entrenamiento congela explícitamente el ViT y el proyector, y adapta únicamente las proyecciones `q/k/v/o_proj` y `gate/up/down_proj` de las 40 capas del LM. La receta se divide en tres fases: (1) SFT LoRA de solo LM con `r=64`, `alpha=128` y 1 época sobre el dataset `grounding_100k_v2` (106.672 filas de grounding espacial, OCR, conteo y retención, auditadas contra fugas); (2) dos rondas de SMPO (Verifiable Spatial VLM-SMPO) con `r=32` cada una, entrenando sobre pares de preferencia espacial on-policy verificables y rescate por ground truth, con `chosen_sft_ratio=1.0` y `smooth_lower_bound`; y (3) composición analítica de Pareto de rango 128 con pesos `1.00, 0.40, 0.20` que fusiona las tres etapas en un único adaptador.

La innovación principal es el uso de SMPO (preferencias verificables espaciales) para eliminar el colapso por bucles de repetición en JSON que aparece tras el SFT aislado en escenas densas multiclase. Según la model card, el adaptador final alcanza un 0,00% de bucles en RF-ODv2 y una tasa de cajas duplicadas del 0,16%. La evaluación se realiza con resolución nativa de Pixtral sin recorte (`max_image_side=0`), decodificación greedy (`temperature=0.0`) y BF16 SDPA.

## Capacidades

- Grounding espacial referencial: localiza regiones descritas en lenguaje natural y devuelve cajas delimitadoras en coordenadas normalizadas [0, 1000].
- Detección de objetos densa: genera múltiples cajas por imagen en escenas multiclase sin entrar en bucles de repetición JSON.
- OCR y comprensión de texto en imagen: mantiene capacidad OCR cercana al modelo base (73,47% en OCRBench).
- Conteo de objetos: capacidad presente pero degradada respecto al base (45,07% en CountBench frente a 65,60%).
- Razonamiento multimodal general: retiene MMMU (50,14%) y MMLU-Pro (44,29%), incluso con ligeras mejoras.
- Generación de texto e instrucciones: conserva capacidades conversacionales e IFEval (53,17%).
- Soporte de tool calling / function calling: no documentado explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Capacidad especial: salida estructurada de cajas en formato JSON/lista con supresión de bucles.

## Casos de uso

- Anotación automática de datasets de detección de objetos: el adaptador puede preetiquetar imágenes con cajas delimitadoras en coordenadas normalizadas, reduciendo el coste de anotación manual en pipelines de datos de visión. Es adecuado porque su tasa de bucles es del 0,00% en escenas densas.
- Grounding referencial en asistentes visuales: dado un prompt como "localiza la mochila roja", el modelo devuelve la caja correspondiente con un 87,33% de acc@50 en RefCOCO-m, lo que lo hace fiable para interfaces de búsqueda visual.
- Robótica y manipulación guiada por lenguaje: la localización espacial de objetos descritos verbalmente es un paso previo habitual en planificación de agarre; el modelo proporciona coordenadas normalizadas directamente consumibles por un controlador.
- Moderación y análisis de contenido visual: detección de objetos concretos (armas, señales, productos) en imágenes de moderación, aprovechando la mejora de 41,39 pp en COCO-Det f1@50.
- Accesibilidad: descripción y localización de elementos para usuarios con discapacidad visual, combinando OCR (73,47%) y grounding espacial para indicar posiciones de objetos en la escena.
- Automatización de inventario y retail: conteo y localización de productos en estanterías o imágenes de almacén, con la cautela de que el conteo exacto está degradado respecto al base.
- Extracción de información de documentos con layout: combinación de OCR y cajas delimitadoras para localizar campos en formularios o recibos, aunque el rendimiento OCR no mejora respecto al base.

## Benchmarks y rendimiento

Evaluación Eval v3 con 3 semillas (42, 43, 44), resolución nativa de Pixtral, greedy, BF16 SDPA:

| Benchmark | Metrica | Base (Ministral-3-8B) | Halo SMPO Blend | Delta |
|---|---|---:|---:|---:|
| All-12 Macro Avg | macro % | 39,23% ± 0,15% | 48,18% ± 0,52% | +8,95 pp |
| Tier-1 Perception | media 5 tareas | 45,70% ± 0,89% | 63,97% ± 0,37% | +18,27 pp |
| Tier-2 Fresh Spatial | media 3 tareas | 13,72% ± 0,38% | 20,83% ± 1,37% | +7,11 pp |
| General Retention | media 4 tareas | 50,28% ± 0,52% | 48,96% ± 1,69% | -1,32 pp |
| RefCOCO-m | acc@50 | 12,00% ± 1,18% | 87,33% ± 1,86% | +75,33 pp |
| CountBench | exact_match | 65,60% ± 1,50% | 45,07% ± 0,68% | -20,53 pp |
| COCO-Det | f1@50 | 7,13% ± 0,55% | 48,52% ± 4,33% | +41,39 pp |
| OCRBench | accuracy | 75,33% ± 1,00% | 73,47% ± 1,05% | -1,86 pp |
| CV-Bench | accuracy | 68,44% ± 2,08% | 65,44% ± 0,87% | -3,00 pp |
| BEHAVIOR-Ground | acc@50 | 0,22% ± 0,31% | 18,89% ± 3,10% | +18,67 pp |
| BEHAVIOR-VQA | accuracy | 40,67% ± 1,09% | 37,11% ± 1,13% | -3,56 pp |
| RF-ODv2 (Fresh Dense OD) | mAP@50 | 0,28% ± 0,00% | 6,50% ± 0,00% | +6,22 pp |
| MMMU | accuracy | 48,33% ± 3,55% | 50,14% ± 2,85% | +1,81 pp |
| RealWorldQA | accuracy | 53,20% ± 2,26% | 48,27% ± 1,68% | -4,93 pp |
| MMLU-Pro | accuracy | 41,90% ± 2,21% | 44,29% ± 2,78% | +2,39 pp |
| IFEval | prompt_strict | 57,67% ± 3,92% | 53,17% ± 0,62% | -4,50 pp |

En RF-ODv2, Macro-F1@50 sube de 0,90% a 10,07%, con 0,00% de colapso por bucles y 0,16% de cajas duplicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base BF16 de 8B requiere aproximadamente 16 GB solo para pesos, más overhead de activaciones y del codificador visual Pixtral; el adaptador añade 713,1 MB. En la práctica se recomienda al menos 24 GB de VRAM para BF16 con imágenes de resolución nativa.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para BF16. Para cuantización a 8 bits o 4 bits, una RTX 3090 o RTX 4080 podría ser suficiente, aunque no se documentan cuantizaciones específicas del adaptador.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con BF16 ajustado o en GPUs de 16 GB con cuantización del modelo base, siempre que el adaptador PEFT se aplique sobre la versión cuantizada compatible.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `peft.PeftModel` (documentado en la model card). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; al ser un adaptador PEFT sobre un modelo multimodal, el soporte en motores de inferencia dependerá de la integración de PEFT en cada uno.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding (RefCOCO-m acc@50) | Deteccion (COCO-Det f1@50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ministral-3-8B-Halo-Grounding-SMPO-Blend | 8B (LoRA) | no disponible | 87,33% | 48,52% | Apache-2.0 | Hugging Face |
| Ministral-3-8B-Instruct-2512 (base) | 8B | no disponible | 12,00% | 7,13% | Apache-2.0 | Hugging Face |
| Ministral-3-3B (variante con receta Halo) | 3B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Nemotron-3.5-Bolt-E4B (variante con receta Halo) | 4B (E4B) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a variantes de la misma familia y receta, ya que no se dispone de datos de benchmarks de modelos externos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse sobre un dataset específico de grounding, puede heredar sesgos de composición y anotación de ese corpus.
- Riesgo de alucinación: el adaptador corrige el colapso por bucles JSON en escenas densas (0,00% en RF-ODv2), pero puede seguir generando cajas incorrectas o duplicadas (0,16% de duplicados) en escenas muy densas o con objetos ambiguos.
- Degradación en conteo: CountBench cae 20,53 pp respecto al base (45,07% frente a 65,60%), por lo que no es adecuado para tareas que requieran conteo exacto de objetos.
- Regresión en percepción general: CV-Bench (-3,00 pp), BEHAVIOR-VQA (-3,56 pp), RealWorldQA (-4,93 pp) e IFEval (-4,50 pp) empeoran respecto al base.
- Limitación de idioma: solo inglés; no se garantiza rendimiento en castellano u otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador depende del modelo base Ministral-3-8B, cuya licencia también debe respetarse (Apache-2.0 según la model card).
- Advertencia para producción: el adaptador requiere cargar el modelo base completo más el PEFT; no es un modelo autónomo. El soporte en motores de inferencia de alto rendimiento no está documentado.
- Datos de evaluación limitados a 3 semillas y a un conjunto de benchmarks propio (Eval v3); la reproducibilidad depende de scripts y datasets del autor.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mkotyushev/ministral-3-8b-halo-grounding-smpo-blend
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/mkotyushev/halo-bolt-grounding-100k-v2-dual
- Dataset de evaluación densa OD: https://huggingface.co/datasets/mkotyushev/rf-odv2-local
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup y explorador de benchmarks: pendiente de publicar según la model card ("writeup link to be added before cutoff")
