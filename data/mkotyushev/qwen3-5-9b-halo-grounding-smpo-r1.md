# mkotyushev/qwen3.5-9b-halo-grounding-smpo-r1

## Resumen

Qwen3.5-9b-halo-grounding-smpo-r1 es un adaptador LoRA de tipo PEFT publicado por el usuario mkotyushev sobre el modelo base Qwen/Qwen3.5-9B, un VLM de 9.000 millones de parametros con backbone hibrido GatedDeltaNet mas atencion completa. El adaptador se ha entrenado para la White Circle Halo Competition con el framework Halo 1.3.0, aplicando directamente una etapa de optimizacion de preferencias verificable de tipo espacial (VLM-SMPO) sin pasar por un SFT previo de etapa 1.

El problema que aborda es la localizacion espacial de objetos (spatial grounding) en imagenes: el modelo base ya rinde bien en tareas de percepcion zero-shot, pero sufre colapso de bucle (3,15%), cajas duplicadas en escenas densas (10,25%) y falsos positivos de clases ausentes en COCO-Det (92,0%). El adaptador corrige estos defectos mediante mineria de preferencias sobre 2.200 prompts de entrenamiento con tres rollouts cada uno.

Es relevante como prueba de concepto cross-architecture: demuestra que el SMPO verificable puede aplicarse directamente a la atencion lineal GatedDeltaNet de Qwen3.5 sin una fase de SFT, y que un unico ciclo de optimizacion (R1) elimina por completo el colapso de bucle y reduce un 98,7% las cajas duplicadas, a costa de una ligera sobrepoda de predicciones de objetos muy pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer hibrido GatedDeltaNet + atencion completa con encoder de vision |
| Parametros totales | No disponible (adaptador de 160,5 MB con 400 tensores; el modelo base Qwen3.5-9B tiene 9.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r=32, lora_alpha=64 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, cuyo backbone combina capas de atencion lineal GatedDeltaNet con capas de atencion completa. El LoRA cubre 400 tensores: las proyecciones q, k, v y o de la atencion completa, las proyecciones in_proj_qkv, in_proj_z y out_proj de la atencion lineal, y las proyecciones gate, up y down del MLP, manteniendo congelado el encoder de vision.

El entrenamiento parte de 2.200 prompts de entrenamiento y 140 de test, con tres rollouts por prompt (temperatura 0,75, top_p 0,95, max_pixels 2.560.000). De ahi se minaron 1.964 pares de entrenamiento (628 on-policy y 1.336 de rescate con ground truth) y 117 de test, descartando 534 rollouts con bucles o duplicados. La optimizacion usa el SMPO smooth_lower_bound de Halo con beta=1,0, schedule de margen de 0,05 a 0,35, chosen_sft_ratio=1,0, learning rate 2,5e-5, schedule coseno y 2 epocas (246 pasos) sobre 2x H100 NVL, con train_loss final de 0,7079 y eval_loss de 0,7021.

## Capacidades

- Localizacion espacial de objetos (spatial grounding) y deteccion de objetos en imagenes.
- Generacion de cajas delimitadoras con supresion de duplicados y sin colapso de bucle.
- Razonamiento visual de multiples pasos en modo NoThink.
- Respuesta a preguntas sobre imagenes (VQA) y tareas de conteo.
- OCR y comprension de documentos (evaluado en OCRBench).
- Razonamiento multimodal complejo (evaluado en MMMU).
- Seguimiento de instrucciones (IFEval) y conocimiento general (MMLU-Pro).
- Capacidades de retencion general heredadas del modelo base Qwen3.5-9B.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Deteccion de objetos en produccion: el adaptador reduce los falsos positivos de clases ausentes en COCO-Det del 92,0% al 4,0% (F1@50 de 58,65% a 74,26%), lo que lo hace adecuado para pipelines de anotacion automatica donde la precision importa mas que el recall bruto.
- Anotacion de datasets de vision: con colapso de bucle eliminado (0,00%) y duplicados reducidos al 0,13%, el modelo puede generar cajas para etiquetado semiautomatico con mucha menos limpieza manual posterior.
- Grounding referencial en interfaces: la tarea RefCOCO-m mantiene un 94,00% de acc50, util para localizar el objeto al que se refiere una instruccion en lenguaje natural dentro de una aplicacion.
- Analisis de documentos y OCR: con 90,00% en OCRBench, sirve para extraer y localizar informacion en documentos escaneados o capturas.
- Control de calidad visual en entornos densos: la reduccion de duplicados y de tokens de salida (48,4% menos) abarata la inferencia en escenas con muchos objetos.
- Investigacion en alineamiento de VLMs: como prueba reproducible de SMPO directo sobre atencion lineal, sirve de referencia para experimentos de optimizacion de preferencias verificables.

## Benchmarks y rendimiento

Resultados de Eval v3 en modo NoThink, seed 42, max_pixels 2.560.000, sobre 1x H200:

| Benchmark | Metrica | Base Qwen3.5-9B | Halo SMPO-R1 | Delta |
|---|---|---:|---:|---:|
| All-12 Macro Avg | macro | 69,53% | 69,48% | -0,05 pp |
| Tier-1 Perception (5) | macro | 83,89% | 84,14% | +0,25 pp |
| Tier-2 Fresh Spatial (3) | macro | 46,11% | 44,60% | -1,51 pp |
| General Retention (4) | macro | 69,13% | 69,81% | +0,68 pp |
| COCO-Det | f1_50 (absent_fp) | 58,65% (92,0%) | 74,26% (4,0%) | +15,61 pp (-88,0 pp) |
| BEHAVIOR-Ground | acc50 | 36,00% | 39,33% | +3,33 pp |
| RF-ODv2 Local | map50 (loop/dup) | 44,34% (3,15%/10,25%) | 43,79% (0,00%/0,13%) | -0,54 pp (-3,15/-10,12 pp) |
| RF-ODv2 Local | macro_f1_50 / precision_50 | 48,43% / 43,73% | 49,74% / 67,74% | +1,31 pp / +24,00 pp |
| RefCOCO-m | acc50 | 95,20% | 94,00% | -1,20 pp |
| CountBench | exact_match | 87,20% | 74,80% | -12,40 pp |
| OCRBench | accuracy | 90,40% | 90,00% | -0,40 pp |
| CV-Bench | accuracy | 88,00% | 87,67% | -0,33 pp |
| BEHAVIOR-VQA | accuracy | 58,00% | 50,67% | -7,33 pp |
| MMMU | accuracy | 60,42% | 62,50% | +2,08 pp |
| IFEval | prompt_strict | 79,00% | 82,00% | +3,00 pp |
| RealWorldQA | accuracy | 79,60% | 77,60% | -2,00 pp |
| MMLU-Pro | accuracy | 57,50% | 57,14% | -0,36 pp |

Sonda de verificacion sobre held-out test (140 prompts):

| Metrica | Base | Halo SMPO-R1 | Delta |
|---|---:|---:|---:|
| Greedy Mean R_strict | 0,5137 | 0,6402 | +0,1265 (+24,6% rel) |
| Greedy Loop / Truncation Rate | 16,43% | 3,57% | -12,86 pp (-78,3% rel) |
| Loop / Dup-Rejected Pairs | 32 / 117 | 0 / 63 | -100% |

## Requisitos de hardware

- El adaptador pesa 160,5 MB y se carga sobre el modelo base Qwen3.5-9B en bfloat16, por lo que la VRAM efectiva la determina el modelo base (no disponible el dato exacto de VRAM en la informacion proporcionada).
- El autor reporta entrenamiento sobre 2x H100 NVL y evaluacion sobre 1x H200.
- No se especifica si cabe en GPU de consumo; con cuantizacion del modelo base podria intentarse en GPUs de 24 GB, pero no hay datos publicados que lo confirmen.
- Despliegue: el codigo de ejemplo usa transformers (AutoModelForImageTextToText) con attn_implementation="sdpa" y PEFT (PeftModel). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor solo menciona una reduccion del 48,4% en tokens de salida generados.

## Comparativa con modelos similares

La model card menciona Ministral-3 y Nemotron-3.5-Bolt-E4B NoThink como modelos con los que se compara conceptualmente, pero no aporta sus cifras, por lo que no es posible construir una tabla comparativa con datos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9b-halo-grounding-smpo-r1 | 9.000 M (base) + LoRA | No disponible | Ver benchmarks | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9.000 M | No disponible | Ver benchmarks | Apache-2.0 | Hugging Face |
| Ministral-3 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Nemotron-3.5-Bolt-E4B NoThink | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta cobertura multilingue.
- El adaptador sobrepoda predicciones de objetos muy pequenos (menos del 1% del area): el recall de RF-ODv2 cae 3,96 pp y CountBench pierde 12,40 pp de exact_match, por lo que no es adecuado para conteo fino ni deteccion de objetos diminutos sin el ciclo R2.
- BEHAVIOR-VQA baja 7,33 pp y RealWorldQA 2,00 pp, lo que sugiere un cierto coste en razonamiento visual general.
- Riesgo de alucinacion residual: aunque los falsos positivos de clases ausentes bajan al 4,0%, siguen existiendo.
- Es un adaptador de investigacion para una competicion; no hay evidencia de validacion en produccion ni de robustez fuera de los benchmarks reportados.
- El enlace al writeup y al explorador de benchmarks interactivo aparece como "to be added", por lo que la reproducibilidad completa no esta garantizada.
- La licencia Apache-2.0 del adaptador no exime de verificar la licencia y condiciones del modelo base Qwen3.5-9B para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkotyushev/qwen3.5-9b-halo-grounding-smpo-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de mineria de preferencias: https://huggingface.co/datasets/mkotyushev/halo-bolt-grounding-100k-v2-dual
- Dataset de evaluacion OD denso: https://huggingface.co/datasets/mkotyushev/rf-odv2-local
- Framework Halo: https://github.com/whitecircle/halo
- Writeup y explorador de benchmarks: pendiente de publicacion segun la model card
