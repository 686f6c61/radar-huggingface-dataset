# Mbelli1/DeepSeek-V4.1-Flash-1017-A4NX-3.0bpw-3x80GB

## Resumen

DeepSeek-V4.1-Flash-1017-A4NX-3.0bpw-3x80GB es una cuantizacion especializada del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek, publicada por el usuario Mbelli1. No se trata de un modelo nuevo, sino de un paquete de pesos cuantizados de las capas de expertos enrutados (routed experts) disenado especificamente para servir el modelo en tres tarjetas NVIDIA CMP 170HX de 80 GB con memoria desbloqueada, en configuracion de paralelismo tensorial TP3. El repositorio contiene unicamente los 33 shards A4NX de expertos enrutados (142,92 GiB), no los pesos completos.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con capacidades multimodales (image-text-to-text), torre de vision en BF16, atencion MLA, capas densas en FP8 nativo y un drafter especulativo MXFP4 (DSpark/MTP). La cuantizacion A4NX emplea un codebook trellis de Alex Brandes sobre kernels INT8 Tensor Core, con una media efectiva de aproximadamente 2,99 bpw en las 40 capas de expertos enrutados.

La relevancia de esta publicacion es practica: demuestra que un modelo de gran escala puede servirse en hardware de mineria reacondicionado (CMP 170HX) con calidad cercana a la API oficial (KL de 0,0378 y 96,3% de acuerdo top-1) y velocidades de decodificacion de 188-375 tok/s por usuario. La licencia es MIT, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA, torre de vision y drafter especulativo MTP/DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (segun receta de serving) |
| Tipos de cuantizacion | A4NX 3.0 bpw (uniforme), A4NX 2.5d3.0 (w1/w3 a 2.5 bpw, w2 a 3.0 bpw), MXFP4 nativo, FP8 denso, BF16 vision |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (shards A4NX), con pesos densos FP8, MXFP4 y BF16 del modelo base |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer MoE con atencion MLA (Multi-head Latent Attention), un indexer de atencion, capas densas en FP8 nativo (escala UE8M0 32x32), 7 capas de expertos enrutados en MXFP4 nativo y un drafter especulativo MTP/DSpark tambien en MXFP4. Incluye una torre de vision y aligner en BF16, ademas de tablas Engram transmitidas desde NVMe (189 GiB). Esta cuantizacion no modifica la arquitectura: redistribuye la precision de las 40 capas de expertos enrutados en tres formatos (7 capas MXFP4 intactas, 6 capas A4NX 3.0 uniforme y 27 capas A4NX 2.5d3.0 con proyecciones divididas).

El proceso de cuantizacion parte de los pesos MXFP4 originales desquantizados (nunca de un pack `mul1`), codificados con el codebook trellis A4NX de Alex Brandes (identificador `0x83DCD12D`, `L = 32 - KV`, beam de 128 y 16 para escalas) y un escaneo ballot determinista (`Q4N_DETERMINISTIC=1`) para repetibilidad bit-exacta. La calibracion uso 250 x 2.048 filas (512.000 tokens) del corpus diverso de exllamav3 (c4, code, multilingual, technical, wiki, tiny, random), con Hessianos completos para gate/up y `a^T a` por experto para down. Los 12.672 expertos codificados se verificaron sobre 12.288 activaciones retenidas sin expertos defectuosos ni valores no finitos.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (las etiquetas think del modelo base se preservan).
- Generacion de codigo: HumanEval de 96,34% (158/164) con decodificacion greedy y thinking desactivado.
- Capacidades multimodales image-text-to-text gracias a la torre de vision BF16.
- Soporte de contexto largo: hasta 524.288 tokens con un pool KV de 1.344.302 tokens.
- Decodificacion especulativa mediante drafter MTP/DSpark en MXFP4.
- Capacidades multilingues: el corpus de calibracion incluye datos multilingues, pero no se detallan los idiomas soportados.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia en hardware de mineria reacondicionado: el paquete esta disenado para tres CMP 170HX de 80 GB en TP3, lo que permite desplegar un modelo de gran escala con una inversion de hardware muy inferior a la de GPUs de datacenter.
- Generacion de codigo en produccion: con un HumanEval de 96,34% y 352,9 tok/s en modo code (Labbench 400 tok), es adecuado para autocompletado y generacion en pipelines de CI/CD.
- Analisis de documentos largos: la ventana de 524.288 tokens permite procesar repositorios completos, expedientes o libros en una sola pasada sin truncamiento.
- Procesamiento multimodal de imagenes y texto: la torre de vision BF16 habilita tareas de descripcion, extraccion de informacion y respuesta sobre imagenes.
- Asistentes conversacionales multi-turno: el pool KV de 1,34 millones de tokens y la velocidad de 188-375 tok/s por usuario sostienen conversaciones largas con baja latencia.
- Evaluacion e investigacion de cuantizacion: la repetibilidad bit-exacta (KL run-to-run de +0,000000) permite reproducir experimentos de compresion y comparar tecnicas de cuantizacion de forma controlada.
- Despliegue con prefill largo: 2.000 tok/s en prefill de 50K en frio y 658 tok/s en lectura durante mezcla con decodificacion, util para ingesta masiva de contexto.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KL vs API oficial (40 textos, 13.753 posiciones, top-100 logprobs) | 0,0378 (code 0,0075; prose 0,0936; tech 0,0187) |
| Acuerdo top-1 vs API oficial | 96,3% (code 98,9%; prose 92,9%; tech 96,5%) |
| Repetibilidad KL entre ejecuciones | +0,000000 (bit-exacta) |
| HumanEval (164 problemas, greedy, thinking off) | 96,34% (158/164) |
| Decodificacion 1 usuario (MIA: structured/code/prose) | 375,3 / 283,6 / 188,6 tok/s |
| Decodificacion 1 usuario (Labbench 400 tok: structured/code/prose) | 376,3 / 352,9 / 190,7 tok/s |
| Decodificacion 4 usuarios (MIA agregado: structured/code/prose) | 644,6 / 387,4 / 380,1 tok/s (183,5 / 138,8 / 103,9 por usuario) |
| Prefill 50K en frio (mediana de 3) | 2.000 tok/s |
| Mezcla 1 decodificacion + 50K prefill | 110,7 tok/s decodificacion + 658 tok/s lectura (pausa maxima 0,28 s) |

Las mediciones se realizaron en tres CMP 170HX de 80 GB flasheadas (126/122/110 SMs, limite de 300 W, 1.605 MHz nucleo / 1.512 MHz memoria, 2x PCIe Gen3 x16 + 1x Gen3 x4, P2P activo). No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 71,53 GiB de pesos por tarjeta en la configuracion TP3, mas el pool KV de 1.344.302 tokens.
- GPU recomendadas: tres NVIDIA CMP 170HX de 80 GB con memoria desbloqueada/flasheada; las tarjetas de stock (74 SMs, 170-180 W) escalan proporcionalmente.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) por el tamano del checkpoint completo y el pool KV requerido.
- Opciones de despliegue: receta propia `mattbelli/ds41-flash-3x80gb` sobre vLLM, con kernels A4NX INT8 Tensor Core (sm_80) y exllamav3 como framework de codificacion.
- Almacenamiento: los shards A4NX ocupan 142,92 GiB y las tablas Engram se transmiten desde NVMe (189 GiB).
- Latencia y throughput: ver tabla de benchmarks (188-376 tok/s por usuario en decodificacion, 2.000 tok/s en prefill de 50K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | 524.288 (segun receta) | FP8/MXFP4/BF16 | MIT | Hugging Face |
| Este paquete (A4NX 3.0 bpw) | no disponible | 524.288 | A4NX + FP8/MXFP4/BF16 | MIT | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | MIT | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo los 33 shards de expertos enrutados; es imprescindible descargar los pesos densos FP8, las 7 capas MXFP4, el drafter, la torre de vision y las tablas Engram del modelo base mediante la receta de serving.
- Requiere hardware especifico (CMP 170HX flasheadas) y kernels A4NX para sm_80; no es un checkpoint portable a otras configuraciones sin adaptacion.
- La calidad medida frente a la API oficial muestra mayor degradacion en prosa (KL 0,0936, acuerdo top-1 92,9%) que en codigo o texto tecnico.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de sesgo en esta cuantizacion.
- Idiomas soportados no documentados; el rendimiento multilingue puede variar respecto al modelo original.
- La licencia MIT permite uso comercial, pero las dependencias (kernels A4NX Apache-2.0, exllamav3 MIT) deben respetarse por separado.
- El pool KV de gran tamano y las tablas Engram transmitidas desde NVMe imponen requisitos de memoria y almacenamiento que condicionan el despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mbelli1/DeepSeek-V4.1-Flash-1017-A4NX-3.0bpw-3x80GB
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Receta de serving: https://github.com/mattbelli/ds41-flash-3x80gb
- Codebook y encoder A4NX: https://github.com/AlexBrandes/exllamav3/tree/a4nx
- Framework EXL3 (exllamav3): https://github.com/turboderp/exllamav3
