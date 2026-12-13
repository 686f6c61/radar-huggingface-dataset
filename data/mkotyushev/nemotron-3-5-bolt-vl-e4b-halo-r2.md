# mkotyushev/nemotron-3.5-bolt-vl-e4b-halo-r2

## Resumen

Nemotron-3.5-Bolt-VL-E4B-Halo-R2 es un adaptador LoRA de tipo PEFT entrenado por el desarrollador independiente mkotyushev sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, un modelo vision-language de NVIDIA de la familia Nemotron 3.5 Bolt con arquitectura Gemma4ForConditionalGeneration. El adaptador se ha desarrollado en el marco de la White Circle Halo Competition (categoría ft-nemotron) y su objetivo concreto es desbloquear la localización espacial densa (spatial grounding) y la detección de objetos en el modelo base, capacidades que este tiene latentes pero infrautilizadas de fábrica.

El problema que resuelve es acotado pero relevante: el modelo base, pese a conservar los 1.411 tensores de visión y audio, limita las imágenes a 280 soft tokens y obtiene resultados muy pobres en tareas de grounding denso (3,36 % mAP@50 en RF-ODv2) y en el modo rápido NoThink (29,20 % en RefCOCO-m). Este adaptador introduce escalado discreto de resolución (buckets de 280, 560 y 1120 soft tokens) y entrena con una combinación de SFT y optimización SMPO verificable, consiguiendo mejoras de hasta +26 puntos en detección densa sin degradar las capacidades generales de retención.

El checkpoint publicado (E066-R2 Ep1) es únicamente el adaptador LoRA (558,2 MB, 516 tensores, rango 128), no los pesos completos, y requiere cargar el modelo base de NVIDIA. La licencia heredada es OpenMDW-1.1 y el idioma declarado es inglés. Es una pieza de investigación orientada a competición, con documentación de evaluación detallada pero sin despliegue de producción listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Gemma4ForConditionalGeneration (vision + audio + lenguaje) |
| Parametros totales | No disponible para el adaptador; el modelo base es E4B (no se detalla el desglose exacto) |
| Parametros activos | No aplica (no es MoE según la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors BF16; el base se distribuye en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 (heredada del modelo base NVIDIA) |
| Formato de pesos | Safetensors (PEFT LoRA, 558,2 MB, 516 tensores, rango 128, lora_alpha 256) |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente sobre el modelo de lenguaje del base; las torres de visión y audio y las 54 proyecciones de KV compartidas permanecen congeladas. El entrenamiento se estructura en dos etapas. La primera es un SFT LoRA de solo LM con r=64 y alpha=128 durante 1 época sobre 109.172 filas: 106.672 filas de grounding espacial, OCR, conteo y retención procedentes del dataset auditado grounding_100k_v2, más 2.500 anclas auto-generadas del propio Bolt-E4B que preservan el disparo de las etiquetas think sin profesor propietario. La segunda etapa es un SMPO (optimización de preferencias verificable) espacial en dos rondas con r=32 cada una: la ronda 1 (2 épocas, pares on-policy más pares de rescate con ground truth) y la ronda 2 (1 época, 100 % pares on-policy puros), usando el objetivo smooth_lower_bound de Halo con chosen_sft_ratio=1.0. Ambas rondas se componen analíticamente en un único adaptador de rango 128.

La innovación técnica principal es el escalado discreto de resolución: cada imagen se ajusta al menor bucket canónico de soft tokens de Gemma-4 (280, 560 o 1120) que cubre su número nativo de parches, con padding por lote ajustado en el ViT y un jitter de multi-escala del 25 % durante el entrenamiento. Esto permite invocar resoluciones altas sin reentrenar el proyector visual. El SMPO de la etapa 2 elimina el colapso en bucles y la duplicación de cajas que aparecían tras el SFT puro (tasa de duplicados del 38,27 % al 0,00 %).

## Capacidades

- Generación de texto e imagen-a-texto conversacional (pipeline image-text-to-text).
- Grounding espacial denso: localización de objetos y regiones con cajas, en modos Think=medium y NoThink.
- Detección de objetos multi-clase densa, incluida la operación con tiling SAHI 3x3@560.
- OCR y comprensión de documentos (hereda OCRBench del base, 77,60 %).
- Conteo de objetos (CountBench).
- Razonamiento visual y VQA (MMMU, RealWorldQA, CV-Bench, BEHAVIOR-VQA).
- Modo rápido NoThink con decodificación sin cadena de pensamiento explícita.
- Escalado de resolución por buckets de soft tokens (280/560/1120) para equilibrar coste y precisión.
- Retención de capacidades generales de texto (MMLU-Pro, IFEval) tras el ajuste.
- Soporte multilingüe: limitado al inglés según la model card.

## Casos de uso

- Anotación automática de datasets de detección: el adaptador eleva el mAP@50 en RF-ODv2 del 3,36 % al 29,57 % (37,87 % con SAHI), lo que permite pre-etiquetar imágenes y reducir el trabajo manual de revisión en pipelines de datos.
- Grounding en asistentes visuales: dada una frase como "el coche rojo aparcado junto al árbol", el modelo devuelve cajas delimitadoras; útil en interfaces de búsqueda visual o edición de imágenes por lenguaje natural.
- Inspección visual industrial o de inventario: el modo NoThink con tiling SAHI 3x3@560 alcanza 60,08 % f1@50 en COCO-Det, adecuado para conteo y localización rápida de piezas en lotes de imágenes.
- Digitalización de documentos con OCR: mantiene el 77,60 % de OCRBench del base, por lo que sirve para extraer texto de facturas, formularios o capturas manteniendo además la localización de regiones.
- Análisis de escenas para robótica o conducción asistida: la combinación de detección densa y VQA (BEHAVIOR-VQA 46,89 %) permite responder preguntas sobre la escena y localizar objetos relevantes en el mismo paso.
- Evaluación comparativa de adaptadores: al ser un checkpoint de competición con suite Eval v3 reproducible, sirve como referencia para medir el efecto de SFT y SMPO sobre un VLM base en tareas de grounding.
- Moderación y análisis de contenido visual: la retención de MMMU y RealWorldQA permite clasificar y describir imágenes con contexto, complementando la detección de regiones sospechosas.

## Benchmarks y rendimiento

Resultados de la suite Eval v3 de Halo con resolución nativa sin recorte [280, 1120], decodificación greedy (temperatura 0,0) y BF16 SDPA. Media de 3 semillas (42, 43, 44), modo Think=medium:

| Benchmark | Metrica | Base (Bolt-E4B) | Halo-R2 | Delta |
|---|---|---:|---:|---|
| Media macro 12 tareas | macro % | 55,86 % ± 0,19 % | 64,40 % ± 0,31 % | +8,54 pp |
| Tier-1 percepción | media 5 tareas | 69,00 % ± 0,73 % | 77,85 % ± 0,31 % | +8,85 pp |
| Tier-2 espacial fresco | media 3 tareas | 20,75 % ± 0,46 % | 37,41 % ± 2,20 % | +16,66 pp |
| Retención general | media 4 tareas | 65,77 % ± 0,20 % | 67,83 % ± 1,13 % | +2,06 pp |
| RefCOCO-m | acc@50 | 75,07 % ± 0,68 % | 93,07 % ± 0,68 % | +18,00 pp |
| CountBench | exact_match | 73,47 % ± 0,19 % | 75,47 % ± 1,05 % | +2,00 pp |
| COCO-Det | f1@50 | 37,09 % ± 2,16 % | 61,21 % ± 3,67 % | +24,12 pp |
| OCRBench | accuracy | 77,60 % ± 0,00 % | 77,60 % ± 0,33 % | 0,00 pp |
| CV-Bench | accuracy | 81,78 % ± 1,77 % | 81,89 % ± 2,27 % | +0,11 pp |
| BEHAVIOR-Ground | acc@50 | 15,78 % ± 1,57 % | 35,78 % ± 4,88 % | +20,00 pp |
| BEHAVIOR-VQA | accuracy | 43,11 % ± 0,63 % | 46,89 % ± 1,75 % | +3,78 pp |
| RF-ODv2 (detección densa fresca) | mAP@50 | 3,36 % ± 0,00 % | 29,57 % ± 0,00 % | +26,21 pp |
| MMMU | accuracy | 51,39 % ± 0,52 % | 53,75 % ± 1,48 % | +2,36 pp |
| RealWorldQA | accuracy | 60,00 % ± 2,29 % | 62,93 % ± 3,22 % | +2,93 pp |
| MMLU-Pro | accuracy | 60,36 % ± 1,34 % | 61,79 % ± 4,30 % | +1,43 pp |
| IFEval | prompt_strict | 91,33 % ± 1,65 % | 92,83 % ± 1,55 % | +1,50 pp |

Modo rápido NoThink y tiling SAHI 3x3@560 (semilla 42):

| Configuracion / benchmark | Metrica | Base | Halo-R2 | Delta |
|---|---|---:|---:|---|
| NoThink media 12 tareas | macro % | 45,96 % | 58,85 % | +12,89 pp |
| NoThink Tier-1 | media 5 tareas | 51,23 % | 74,04 % | +22,81 pp |
| NoThink RefCOCO-m | acc@50 | 29,20 % | 94,40 % | +65,20 pp |
| NoThink COCO-Det | f1@50 | 23,93 % | 68,20 % | +44,27 pp |
| NoThink RF-ODv2 (paso único) | mAP@50 | 0,92 % | 30,58 % | +29,66 pp |
| SAHI 3x3@560 Think RF-ODv2 | mAP@50 / Macro-F1 | 5,84 % / 8,96 % | 37,87 % / 43,53 % | +32,03 pp |
| SAHI 3x3@560 NoThink RF-ODv2 | mAP@50 / Macro-F1 | 0,92 % / 2,15 % | 38,45 % / 44,21 % | +37,53 pp |
| SAHI 3x3@560 Think COCO-Det | f1@50 | 35,72 % | 53,38 % | +17,66 pp |
| SAHI 3x3@560 NoThink COCO-Det | f1@50 | 24,49 % | 60,08 % | +35,59 pp |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un adaptador LoRA sobre un modelo base E4B en BF16, el consumo lo determina el base (del orden de decenas de GB en BF16) más el adaptador (0,56 GB). No se publican cifras de memoria.
- GPU recomendadas: no especificadas por el autor; por el tamaño del base encajan GPUs de datacenter (A100, H100) y, con cuantización del base, GPUs de consumo de gama alta.
- Cabe en GPU de consumo: no confirmado en la información disponible; dependerá de la cuantización aplicada al modelo base.
- Despliegue: el adaptador se carga con la librería peft sobre transformers (AutoModelForImageTextToText, AutoProcessor). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modo NoThink y el escalado a 280 soft tokens reducen el coste frente a Think=medium con 1120 tokens, pero no se publican métricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding / deteccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-VL-E4B-Halo-R2 (este) | Adaptador LoRA r=128 sobre base E4B | No disponible | RF-ODv2 29,57 % mAP@50; COCO-Det 61,21 % f1@50 | OpenMDW-1.1 | Hugging Face (mkotyushev) |
| NVIDIA Nemotron-3.5-Bolt-E4B-BF16 (base) | E4B | No disponible | RF-ODv2 3,36 % mAP@50; COCO-Det 37,09 % f1@50 | OpenMDW-1.1 | Hugging Face (nvidia) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros adaptadores de grounding o VLMs comparables en la información proporcionada; la comparación directa más fiable es contra el modelo base.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere descargar y cargar el modelo base NVIDIA Nemotron-3.5-Bolt-E4B-BF16, con el coste de almacenamiento y cómputo asociado.
- Idioma limitado al inglés; no se declara soporte de castellano ni de otras lenguas.
- Los benchmarks provienen de la suite propia del autor (Eval v3) y de un dataset de evaluación fresco (RF-ODv2); no hay validación independiente de terceros.
- Riesgo de alucinación inherente al modelo base: las cajas y descripciones pueden ser incorrectas, especialmente en escenas densas o con objetos pequeños fuera de los buckets de resolución.
- El modo NoThink, aunque mucho mejor que el base, sigue por debajo del modo Think en varias tareas (media macro 58,85 % frente a 64,40 %).
- El checkpoint está marcado como participación en competición (E066-R2 Ep1) y la model card indica que el enlace al writeup y al explorador de benchmarks está pendiente; puede no ser la versión final.
- Licencia OpenMDW-1.1 heredada del base: conviene revisar sus términos antes de uso comercial, ya que no es una licencia permisiva estándar tipo Apache 2.0.
- Las torres de visión y audio están congeladas, por lo que las mejoras se limitan al alineamiento del LM con las representaciones visuales existentes.
- Sin métricas publicadas de latencia, throughput ni consumo de VRAM, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkotyushev/nemotron-3.5-bolt-vl-e4b-halo-r2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/mkotyushev/halo-bolt-grounding-100k-v2-dual
- Dataset de evaluación de detección densa: https://huggingface.co/datasets/mkotyushev/rf-odv2-local
- Repositorio de Halo (framework de entrenamiento): https://github.com/whitecircle/halo
