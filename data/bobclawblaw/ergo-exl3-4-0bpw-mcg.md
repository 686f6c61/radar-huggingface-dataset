# BobClawblaw/Ergo-EXL3-4.0bpw-mcg

## Resumen
Ergo-EXL3-4.0bpw-mcg es una cuantización de precisión mixta de tipo EXL3 (codebook `mcg`, 4,0 bits por peso) del modelo base `Amazon-FMR/Ergo-bf16`, un transformer MoE de 1,1 billones de parámetros totales y 55.000 millones activos, con 64 capas, 256 expertos enrutados más un experto compartido por capa y una ventana de contexto de 1.048.576 tokens. La cuantización la publica el usuario BobClawblaw y se ha calibrado con Hessianos ponderados por afinidad sobre 524.288 tokens de cinco dominios, incluyendo turnos de razonamiento y llamadas a herramientas del propio modelo.

El resultado ocupa 553 GiB repartidos en 65 shards, frente a los 583,1 GiB de la versión oficial MXFP4 de Amazon, y mantiene las capas densas, la atención, los routers, los expertos compartidos y las normas en BF16/FP32 sin tocar (47,5 GiB). El interés práctico es que permite servir un modelo de 1,1T parámetros en hardware de consumo o estaciones Apple Silicon de gran memoria, con una divergencia KL de 0,00811 frente al BF16 de referencia, 3,33 veces menor que la del MXFP4 oficial.

La ficha se centra en la versión cuantizada; los datos de arquitectura y entrenamiento provienen de la model card del autor de la cuantización y de los enlaces a su receta de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (64 capas, 256 expertos enrutados + 1 experto compartido por capa) |
| Parametros totales | 1,1 billones (1.100.000 millones); 294.198.476.544 según metadatos del Hub para los pesos del checkpoint |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 `mcg` 4,0 bpw en expertos MoE enrutados; BF16/FP32 en capas densas, atención, routers, expertos compartidos y normas; opción de cuantización al cargar `q8_64` (por defecto) o `q4_64` para capas densas no MoE |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (licencia `other` en el Hub) |
| Formato de pesos | safetensors (65 shards, 553 GiB) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con 64 capas, 256 expertos enrutados por capa y un experto compartido adicional, con 1,1 billones de parámetros totales y 55.000 millones activos por token. La cuantización aplica EXL3 con codebook `mcg` a 4,0 bpw sobre 1.082,3 mil millones de parámetros repartidos en 32.256 matrices: los expertos enrutados de las capas L01 a L63, con `up_proj` de forma [8192, 4096] y `down_proj` de forma [4096, 8192], almacenados por experto como `trellis` (int16 [K/16, N/16, 64]), `suh`/`svh` (float16) y un marcador `mcg` (int32).

El proceso de calibración usa Hessianos MoE en dos etapas con ponderación por afinidad: 256 x 2.048 = 524.288 tokens de cinco dominios más turnos de razonamiento y llamadas a herramientas con etiquetas ctrl de Ergo, con `affinity_eps = 0.01`, Hessianos de `down_proj` posteriores a la cuantización y `scale_refit = true`. La conversión se realizó en una única GeForce RTX 5090 de 32 GiB. Se conservan intactos en BF16/FP32 (47,5 GiB) los embeddings, la cabeza de salida, las normas, los 64 bloques de atención, el MLP denso de la capa L00, los 63 expertos compartidos, los 63 routers, las escalas RMSNorm por experto y las normas posteriores a rama. La model card no detalla el dataset de preentrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto autoregresiva con ventana de contexto de hasta 1.048.576 tokens.
- Razonamiento multi-paso y modo de pensamiento: la calibración incluye turnos de razonamiento con etiquetas ctrl de Ergo.
- Llamadas a herramientas y function calling: la calibración incluye turnos de tool-call, y el modelo base está orientado a uso agéntico.
- Decodificación especulativa mediante el drafter recomendado `Amazon-FMR/Ergo-dspark` (6,48 GB en BF16).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso
- Atención al cliente automatizada: conversaciones multi-turno con historial muy largo gracias a la ventana de 1M tokens, manteniendo el contexto completo de la interacción sin truncar.
- Agentes autónomos de larga duración: tareas que requieren decenas o cientos de pasos con llamadas a herramientas, donde el contexto acumulado de resultados intermedios cabe en una sola ventana.
- Análisis de repositorios completos: ingestión de codebases enteras en una única pasada para responder preguntas de arquitectura, generar parches o revisar cambios; el dominio Code muestra un acuerdo Top-1 del 98,39% frente al BF16.
- Asistencia técnica sobre documentación extensa: el dominio Technical mantiene un acuerdo Top-1 del 96,14% y un delta de perplejidad del +0,362%, adecuado para resúmenes y extracción sobre manuales largos.
- Despliegue en estaciones Apple Silicon: la receta verificada de 2x M5 Ultra con Thunderbolt 5 RDMA sirve el modelo a 1M de contexto con 338,6 GiB cableados por máquina usando `TF_ERGO_DENSE_QUANT=q4_64`.
- Evaluación de cuantizaciones y pipelines de compresión: el modelo sirve como referencia reproducible para comparar EXL3 frente a MXFP4 con métricas KL en FP64 sobre 65.472 predicciones retenidas.
- Generación aumentada por recuperación (RAG) a gran escala: la ventana de 1M permite insertar muchos documentos recuperados sin selección agresiva, reduciendo la pérdida de contexto relevante.

## Benchmarks y rendimiento

Evaluación en FP64 sobre el vocabulario completo de 262.144 tokens y 65.472 predicciones retenidas (64 x 1.024 secuencias de Code, Technical, Wiki y C4):

| Metrica | MXFP4 oficial (Amazon-FMR/Ergo) | Ergo-EXL3-4.0bpw-mcg | Ergo-EXL3-5.0bpw (mul1) |
|---|---:|---:|---:|
| Huella en disco | 583,1 GiB | 553 GiB (65 shards) | 678,26 GiB |
| KL directa global | 0,0270 | 0,00811 | 0,00530 |
| KL inversa global | no disponible | 0,00816 | 0,00528 |
| Acuerdo Top-1 | 95,87% | 96,45% | 97,25% |
| Acuerdo Top-5 | no disponible | 99,979% | 99,992% |
| Perplejidad BF16 -> cuantizado | no disponible | 5,5434 -> 5,5549 (+0,206%) | 5,5434 -> 5,5445 |

Desglose por dominio (16.368 tokens cada uno):

| Dominio | KL directa | KL inversa | Top-1 | Top-5 | PPL BF16 -> cuantizado |
|---|---:|---:|---:|---:|---|
| Code | 0,00491 | 0,00500 | 98,39% | 100,000% | 1,8053 -> 1,8067 (+0,075%) |
| Technical | 0,00706 | 0,00705 | 96,14% | 100,000% | 9,5637 -> 9,5983 (+0,362%) |
| Wiki | 0,00991 | 0,00997 | 96,19% | 99,963% | 4,7508 -> 4,7652 (+0,302%) |
| C4 | 0,01055 | 0,01061 | 95,09% | 99,951% | 11,5126 -> 11,5224 (+0,085%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/memoria: 553 GiB de pesos en disco; 47,5 GiB de capas densas en BF16/FP32 más los expertos cuantizados. Con `TF_ERGO_DENSE_QUANT=q4_64` y contexto completo de 1.048.576 tokens, la receta de 2x M5 Ultra cablea unos 338,6 GiB por máquina.
- GPU recomendadas: no cabe en una GPU de consumo para inferencia completa; la conversión se hizo en una RTX 5090 de 32 GiB, pero el modelo resultante exige memoria agregada de varios cientos de GiB. Opciones prácticas: 2x Apple M5 Ultra de 512 GB con Thunderbolt 5 RDMA (receta verificada) o nodos multi-GPU de centro de datos.
- Consumer GPU: no cabe en RTX 4090, RTX 5090 ni similares por tamaño; solo es viable en configuraciones con memoria unificada de 512 GB o superior.
- Opciones de despliegue: TensorFold Metal 4 (motor verificado en la receta de 2x M5 Ultra); vLLM, llama.cpp, Ollama y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles; la model card enlaza dashboards de `recipe-harness` con mediciones de velocidad, pero no se incluyen cifras en el texto proporcionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-EXL3-4.0bpw-mcg (este) | 1,1T totales / 55B activos | 1M | KL 0,00811; Top-1 96,45% | amazon-ergo-open-weight-license | Hugging Face, 553 GiB |
| Amazon-FMR/Ergo (MXFP4 oficial) | 1,1T totales / 55B activos | 1M | KL 0,0270; Top-1 95,87% | amazon-ergo-open-weight-license | Hugging Face, 583,1 GiB |
| Ergo-EXL3-5.0bpw (mul1) | 1,1T totales / 55B activos | 1M | KL 0,00530; Top-1 97,25% | amazon-ergo-open-weight-license | Hugging Face, 678,26 GiB |
| Ergo-EXL3-2.5bpw-dense5bpw-mul1 | 1,1T totales / 55B activos | 1M | no disponible | amazon-ergo-open-weight-license | Hugging Face, pensado para 1x M5 Ultra de 512 GB |

## Limitaciones y advertencias
- Licencia `amazon-ergo-open-weight-license`: hay que revisar `LICENSE.md` antes de cualquier uso comercial; no es una licencia permisiva estándar.
- La cuantización introduce una degradación pequeña pero medible: +0,206% de perplejidad global y acuerdo Top-1 del 96,45%, con mayor pérdida en C4 (95,09%) que en código (98,39%).
- El checkpoint ocupa 553 GiB en 65 shards: la descarga y el almacenamiento son costosos, y el repo completo pesa 593 GB según el Hub.
- El motor de referencia es TensorFold Metal 4 sobre Apple Silicon; no hay documentación de soporte en vLLM, llama.cpp u otros runners, lo que limita el despliegue fuera de ese ecosistema.
- Los datos de idiomas no están disponibles; no se puede asumir un rendimiento multilingüe homogéneo.
- Riesgo de alucinación inherente a modelos generativos de este tamaño; no hay evaluación de seguridad ni de sesgos en la información disponible.
- La calibración Hessiana se hizo con 524.288 tokens de cinco dominios; dominios muy alejados de esa distribución pueden degradarse más que las cifras reportadas.
- El modelo base es de Amazon (Amazon-FMR); esta ficha describe solo la cuantización de terceros, no el entrenamiento original.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ergo-EXL3-4.0bpw-mcg
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Drafter especulativo recomendado: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Hermano para una sola Mac: https://huggingface.co/BobClawblaw/Ergo-EXL3-2.5bpw-dense5bpw-mul1
- Referencia archivada 5.0 bpw: https://huggingface.co/BobClawblaw/Ergo-EXL3-5.0bpw
- Receta de despliegue 2x M5 Ultra: https://github.com/BobClawblaw/ergo-exl3-2x-m5-ultra
- Mirror de la receta: https://recipes.c21r.com/recipe/ergo-exl3-2x-m5-ultra/
- Metodología de cuantización: https://github.com/BobClawblaw/ergo-exl3-2x-m5-ultra/blob/main/QUANTIZATION.md
- Mirror de la metodología: https://recipes.c21r.com/raw/ergo-exl3-2x-m5-ultra/QUANTIZATION.md
- Dashboard de lógica: https://bobclawblaw.github.io/recipe-harness/target/ergo-exl3-2x-m5-ultra/20261207-205221-logic/
- Dashboard de velocidad: https://bobclawblaw.github.io/recipe-harness/target/ergo-exl3-2x-m5-ultra/20261207-210000-speed/
- Logic gate de 10 preguntas: https://bobclawblaw.github.io/recipe-harness/logic/ergo-exl3-2x-m5-ultra/
- Informe de evaluación: https://huggingface.co/BobClawblaw/Ergo-EXL3-4.0bpw-mcg/blob/main/eval_report.json
- Checksums: https://huggingface.co/BobClawblaw/Ergo-EXL3-4.0bpw-mcg/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/BobClawblaw/Ergo-EXL3-4.0bpw-mcg/blob/main/LICENSE.md
