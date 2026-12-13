# cfkydev/Qwen4-35B-A3B-NVFP4-DGX-Spark

## Resumen

Qwen4-35B-A3B-NVFP4-DGX-Spark es un checkpoint cuantizado de precisión mixta del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario cfkydev. Combina expertos MoE enrutados en NVFP4 con lineales densos en FP8 y se distribuye empaquetado con kernels CUDA/Triton para la arquitectura SM121 (GB10, la GPU de NVIDIA DGX Spark), junto con un conjunto de parches de runtime para SGLang orientados a decodificación especulativa sin pérdida y AllReduce sobre RoCE v2.

El modelo resuelve un problema muy concreto: ejecutar un MoE de gran tamaño con contexto de hasta 1.048.576 tokens en hardware de borde (1× o 2× DGX Spark), manteniendo caché KV en BF16 exacta y estado GDN en FP32. Según la model card, alcanza 219,5 tok/s en decodificación de 768 tokens en una sola Spark y 280,6 tok/s en configuración TP=2, con prefill de hasta 5.968 tok/s a 64K en dos nodos.

Es relevante ahora porque demuestra que un MoE de ~56.800 millones de parámetros totales puede servirse con contexto de un millón de tokens en un dispositivo de consumo profesional, algo que hasta hace poco requería múltiples GPU de centro de datos. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal (GDN), atención completa (QSA) y expertos enrutados; base qwen4_moe |
| Parámetros totales | 56.823.261.843 (según safetensors); el nombre comercial indica 35B |
| Parámetros activos | A3B (aproximadamente 3.000 millones activos, según nomenclatura del modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M), verificado en 1× y 2× Spark |
| Tipos de cuantización | NVFP4 (expertos MoE enrutados W4A4), FP8 con escalas de bloque [128,128] en 131 lineales densos, FP8 PLE; caché KV en BF16 y estado GDN en FP32 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, ~43 GB); pensado para SGLang |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que combina capas de atención lineal del tipo GDN (Gated Delta Network) con capas de atención completa QSA (Query-Sparse Attention) y componentes de hyper-connections. Este checkpoint no reentrena el modelo: parte de RadixArk/Qwen4-35B-A3B-NVFP4 y aplica una cuantización adicional de 131 lineales densos grandes (proyecciones de atención lineal, atención completa y lm_head) de BF16 (3,58 GB) a FP8 con escalas de bloque (1,79 GB), dejando intactos routers, embeddings, normas, expertos compartidos, caché KV BF16 y estado GDN FP32.

El paquete incluye parches de runtime para SGLang que no modifican los pesos: verificación de lm_head con cribado exacto en 4 bits (100% idéntico en argmax y max_logit), AllReduce de un solo disparo sobre RoCE v2 para TP=2, ReplaySSM con caché lineal, planificación de prefill SWA sin sincronización, kernels FlashInfer CUTLASS NVFP4 W4A4 para prefill MoE y Marlin W4A16 para decodificación, además de decodificación especulativa DFlash2 con block_size=8. La model card reporta fidelidad teacher-forced frente al checkpoint sin parches: KLD mediana de 0,00278 en decodificación y 0,00890 en prefill, con perplejidad prácticamente idéntica (ratio 0,99975× en prefill).

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento de múltiples pasos y contexto extremadamente largo (hasta 1M tokens verificados con pruebas de recuperación tipo needle).
- Generación de código, con trazas SWE verificadas a 1M de contexto (5/5 PASS) y decodificación sostenida por encima de 100 tok/s tras el TTFT.
- Matemáticas y generación estructurada (JSON), evaluadas en los benchmarks de decodificación de la model card.
- Decodificación especulativa sin pérdida (DFlash2) con cuantización W4A16 del draft en runtime.
- Servido en SGLang con soporte de concurrencia (hasta 1.111,5 tok/s a C=16 en 2× Spark).
- Despliegue en 1× o 2× NVIDIA DGX Spark con launchers incluidos (serve.sh, serve_1x_spark.sh).
- No se documenta soporte de tool calling, visión ni audio en la información disponible.

## Casos de uso

- Análisis de repositorios completos: con 1M de contexto verificado, el modelo puede ingerir bases de código enteras y responder preguntas sobre ellas sin recuperación externa, usando el prefill de 5.968 tok/s a 64K en 2× Spark.
- Agentes de ingeniería de software: las trazas SWE verificadas a 1M de tokens y la decodificación superior a 100 tok/s tras el TTFT permiten bucles de edición-verificación sobre proyectos grandes en un solo dispositivo.
- Asistencia en documentación técnica larga: resumen y extracción sobre manuales o expedientes de cientos de miles de tokens, gracias a la caché KV BF16 exacta y al estado GDN FP32 que evitan degradación numérica.
- Despliegue en el borde: inferencia en una sola DGX Spark con 33,5 GiB de RAM libre a 1M de contexto, adecuada para entornos sin centro de datos.
- Servicio concurrente de baja latencia: con 503,3 tok/s a C=8 en 1× Spark y 847,9 tok/s a C=8 en 2× Spark, sirve para APIs internas de generación de texto.
- Generación de código y JSON en pipelines: los benchmarks de decodificación incluyen JSON y código, lo que respalda su uso en extracción estructurada y generación de parches.
- Investigación en cuantización: el checkpoint y sus parches sirven como referencia reproducible de NVFP4+FP8 con fidelidad medida frente al modelo sin cuantizar.

## Benchmarks y rendimiento

Datos de la model card (tok/s):

| Configuración | Decode 768 tok (Código / Mate / JSON / Prosa) | Muestreo T=0.7 (Código / Prosa) | Concurrencia (C=4 / C=8 / C=16) | Contexto SWE verificado |
|---|---|---|---|---|
| 2× Spark FP8 stock (sin spec) | ~46 | ~46 | 137 / 203 / 200 | 64K |
| 1× Spark (TP=1, este repo) | 219,5 / 169,0 / 144,0 / 93,1 | 197,9 / 100,3 | 317,1 / 503,3 / no disponible | 1M |
| 2× Spark (TP=2, RoCEnante) | 280,6 / 254,4 / 201,0 / 142,8 | 244,8 / 127,3 | 469,5 / 847,9 / 1.111,5 | 1M |

Prefill en frío de traza SWE (2× Spark): 5.968 tok/s a 64K (11,8 s), 6.028 tok/s a 128K (22,9 s), 5.686 tok/s a 256K (49,3 s), 4.775 tok/s a 512K (114,8 s) y 3.636 tok/s a ~1M (999.636 tokens en 275,0 s). En 1× Spark: 3.827 tok/s a 64K, 3.979 tok/s a 128K, 3.770 tok/s a 256K, 3.259 tok/s a 512K y 2.586 tok/s a ~1M.

Fidelidad teacher-forced frente a RadixArk/Qwen4-35B-A3B-NVFP4: KLD mediana 0,00278 en decodificación (94,53% top-1, 99,22% top-5) y 0,00890 en prefill (97,90% top-5).

## Requisitos de hardware

- GPU objetivo: NVIDIA DGX Spark con GB10 (SM121, Blackwell); los kernels están compilados específicamente para esta arquitectura.
- VRAM/memoria: el repo pesa 45,1 GB; a 1M de contexto, 1× Spark deja 33,5 GiB de RAM libre; en 2× Spark, 48,6 / 50,2 GiB por nodo.
- Configuraciones soportadas: 1× Spark (TP=1) y 2× Spark (TP=2) con interconexión dual-rail ConnectX-7 RoCE v2.
- No se documenta funcionamiento en RTX 4090, A100 o H100; los kernels SM121 no son portables a esas arquitecturas.
- Despliegue: SGLang con los launchers serve.sh y serve_1x_spark.sh incluidos; los parches se montan automáticamente.
- Throughput y latencia: ver tabla de benchmarks; decodificación sostenida superior a 100 tok/s a 1M de contexto en ambas configuraciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-DGX-Spark (este) | 56,8B totales, A3B activos | 1M | Apache 2.0 | Hugging Face, SGLang, SM121 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,8B totales, A3B activos | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales, A3B activos | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; el rendimiento en castellano no está documentado.
- Es un checkpoint cuantizado: aunque la fidelidad medida es alta, existe una desviación numérica frente al modelo base (KLD mediana de 0,00278 en decodificación).
- Los kernels están compilados para SM121 (GB10); no funcionarán en A100, H100 ni GPU de consumo convencionales sin recompilación.
- El modo TP=2 depende de RoCE v2 sobre ConnectX-7; sin esa interconexión se degrada a NCCL y se pierden las ventajas de RoCEnante.
- No se documentan evaluaciones de sesgo, alucinación ni seguridad; deben asumirse los riesgos habituales de un modelo de lenguaje.
- La verificación de lm_head con cribado en 4 bits solo aplica a decodificación greedy (T=0); en muestreo se usa el fallback FP8 exacto.
- El ajuste adaptativo de longitud de verificación (tau=0,11) está restringido a TP=1.
- El modelo base es de diciembre de 2026; la información sobre su entrenamiento (tokens, RLHF/DPO) no está disponible en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/cfkydev/Qwen4-35B-A3B-NVFP4-DGX-Spark
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
