# intel-ai/Qwen4-35B-A3B-MXFP8-AutoRound

## Resumen

Qwen4-35B-A3B-MXFP8-AutoRound es una version cuantizada en MXFP8 del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el equipo de Intel AI (intel-ai) mediante la herramienta auto-round. El modelo original es un transformer de tipo mixture-of-experts (MoE) con capacidades de vision y lenguaje (pipeline image-text-to-text), y esta ficha corresponde a un checkpoint de pesos comprimidos en formato MXFP8 (pesos E4M3 de 8 bits, escalas E8M0, tamano de grupo 32) exportado a compressed-tensors. El objetivo es reducir el espacio en disco de 113,65 GB en BF16 a 61,82 GB manteniendo practicamente intacta la precision.

La cuantizacion se ha aplicado en modo model-free RTN (round-to-nearest) sobre los expertos enrutados de las 40 capas del decodificador y de la capa MTP, ademas de la tabla de embeddings n-gram PLE. El resto de componentes (atencion dispersa de Qwen, atencion lineal Gated DeltaNet, experto compartido, router MoE, torre de vision, embeddings de token, LM head y proyecciones no-experto del MTP) se mantienen en BF16. El resultado es un checkpoint de 56.823.261.843 parametros totales distribuidos en 33 shards de safetensors.

La relevancia de esta publicacion radica en que demuestra que una cuantizacion W8A8 con granularidad de grupo 32 en un modelo MoE multimodal de gran tamano puede conservar el rendimiento: en la evaluacion publicada, la media de cuatro benchmarks baja solo 0,19 puntos porcentuales respecto al BF16 original, con una recuperacion media del 99,76%. Esta pensada para despliegue en produccion con vLLM sobre hardware Hopper o Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion dispersa Qwen, atencion lineal Gated DeltaNet, capa MTP y embeddings PLE n-gram |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | No disponible (el nombre del modelo base sugiere 3B activos, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | No disponible en la model card; la evaluacion se realizo con max_model_len=4096 |
| Tipos de cuantizacion | MXFP8 (W8A8, pesos E4M3, escalas E8M0, grupo 32); resto en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, formato compressed-tensors mxfp8-quantized) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal que combina atencion dispersa (Qwen sparse attention con indexer), capas de atencion lineal basadas en Gated DeltaNet, un experto compartido junto a expertos enrutados por capa, conexiones hiper (hyper-connection), una torre de vision para entrada de imagenes, una cabeza MTP (multi-token prediction) y una tabla de embeddings PLE n-gram de 128 shards de [1250028, 128], que suma 20.480 millones de parametros. Esta ficha no incluye detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO; esa informacion no esta disponible en la model card proporcionada.

La innovacion de esta version es exclusivamente de compresion: Intel auto-round aplica cuantizacion MXFP8 en modo model-free RTN a los expertos enrutados de las 40 capas del decodificador y de la capa MTP, asi como a la tabla PLE. El recuento de tensores incluye 30.720 tensores F8 y 30.720 U8 para los expertos del decodificador, 768 + 768 para los expertos MTP, 128 + 128 para PLE, 29 tensores BF16 no-experto del MTP y 1.224 tensores BF16 mas 3 I64 para el resto. No se realizo calibracion con datos (model-free), lo que simplifica la reproducibilidad del proceso. La receta de generacion se documenta con el comando auto-round y la lista de capas ignoradas.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), gracias a la torre de vision conservada en BF16.
- Razonamiento matematico y resolucion de problemas (evaluado en GSM8K).
- Conocimiento general y respuesta a preguntas (evaluado en MMLU, PIQA y HellaSwag).
- Capacidad de prediccion multi-token mediante la capa MTP, aunque la decodificacion especulativa no fue validada con este checkpoint.
- Soporte de conversaciones multi-turno dentro de la ventana configurada (4096 tokens en la evaluacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un asistente multimodal en produccion con vLLM: el checkpoint ocupa 61,82 GB, lo que permite servirlo en una unica GPU de 80 GB (A100, H100, B200) con max_model_len de 4096 y max_num_seqs de 24, tal como se valido en la evaluacion publicada.
- Analisis de documentos con imagenes: la torre de vision en BF16 y el pipeline image-text-to-text permiten procesar capturas, diagramas o formularios junto a texto, manteniendo la calidad de la parte visual intacta tras la cuantizacion.
- Razonamiento matematico asistido: con un 92,19% en GSM8K (5-shot estricto) frente al 92,42% del BF16, es adecuado para tutoria o verificacion de calculos donde la precision es critica.
- Respuesta a preguntas sobre conocimiento general: el 82,06% en MMLU (incluso por encima del BF16) lo hace util para bases de conocimiento internas y sistemas de FAQ.
- Clasificacion y analisis de texto a gran escala: PIQA y HellaSwag por encima del 79% y 65% respectivamente permiten tareas de sentido comun y comprension textual en pipelines por lotes.
- Inferencia en nodos Blackwell con FlashInfer precompilado: la receta B300 con backend FLASHINFER_TRTLLM Mxfp8 esta documentada, lo que facilita el despliegue en infraestructura de ultima generacion.
- Entornos con restricciones de memoria: la reduccion de 113,65 GB a 61,82 GB permite alojar el modelo en GPUs de 80 GB sin necesidad de paralelismo tensorial, simplificando la operacion.

## Benchmarks y rendimiento

Evaluacion con lm-evaluation-harness 0.4.13 sobre vLLM 0.34, nodo B200, TP=1, backend MoE HUMMING Mxfp8, thinking off, datasets completos, seed 42, max_model_len=4096, max_num_seqs=24. Baseline BF16 medido en el mismo nodo con las mismas condiciones.

| Benchmark | BF16 | MXFP8 (este modelo) | Delta | Recuperacion |
|---|---:|---:|---:|---:|
| PIQA (acc) | 79,98 | 79,43 | -0,55 pp | 99,31% |
| HellaSwag (acc) | 65,31 | 65,03 | -0,28 pp | 99,57% |
| MMLU (acc) | 81,74 | 82,06 | +0,32 pp | 100,39% |
| GSM8K (strict, 5-shot) | 92,42 | 92,19 | -0,23 pp | 99,75% |
| Media | 79,86 | 79,68 | -0,19 pp | 99,76% |

La puerta de calidad (max_accuracy_drop=0,01 por tarea) resulta en GO: la mayor caida individual es de 0,55 pp en PIQA. Esta receta MXFP8 es la mejor de las medidas en el nuevo modelo base en ese nodo, por delante de MXFP4 RTN (79,35) y MXFP4 tuned (79,13).

## Requisitos de hardware

- VRAM estimada: aproximadamente 62 GB para los pesos en MXFP8, mas overhead de activaciones y cache KV; en la practica requiere una GPU con al menos 80 GB para servir con max_model_len=4096 y max_num_seqs=24.
- GPU recomendadas: B200 (validado), B300 (receta FLASHINFER_TRTLLM Mxfp8), H100/Hopper (con backend HUMMING Mxfp8). No se valido en GPUs de consumo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) sin paralelismo o descarga parcial; no se documenta soporte para ello.
- Opciones de despliegue: vLLM 0.34.0 con los parches `patches/evaluate/vllm_qwen4_moe_mxfp8_ple.patch` (alias Qwen4Moe -> Qwen4Exp, shim de padding para hyper-connection y loader MXFP8 PLE). Requiere `--language-model-only --max-model-len 4096 --dtype bfloat16 --enforce-eager --no-enable-prefix-caching` y dejar `--moe-backend auto`.
- Backends MoE: FLASHINFER_TRTLLM Mxfp8 cuando los kernels estan precompilados (B300); HUMMING Mxfp8 en Hopper y en nodos Blackwell con toolkit CUDA desalineado. TRITON_MXFP8 no soporta SM100.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 56,8B | No disponible | safetensors BF16 (113,65 GB) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-MXFP8-AutoRound (este) | 56,8B | No disponible | safetensors MXFP8 (61,82 GB) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (referencia de scope) | No disponible | No disponible | FP8 | Apache 2.0 | Hugging Face |
| Receta MXFP4 RTN (misma base) | 56,8B | No disponible | MXFP4 | Apache 2.0 | No disponible como checkpoint publico |

En rendimiento, la media de cuatro benchmarks es 79,68 para MXFP8 frente a 79,35 de MXFP4 RTN y 79,13 de MXFP4 tuned, todas medidas en el mismo nodo.

## Limitaciones y advertencias

- La precision depende del kernel: HUMMING Mxfp8 en Hopper y FLASHINFER_TRTLLM Mxfp8 en Blackwell no puntuan igual; es necesario revalidar en el backend de despliegue.
- La decodificacion especulativa con la capa MTP no fue validada con este checkpoint, aunque los expertos MTP estan cuantizados.
- Solo se valido PLE residente en dispositivo (pinned=False); la tabla PLE en F8 con escalas E8M0 se descuantiza en cada lookup.
- vLLM 0.34 no incluye una implementacion upstream de Qwen4Moe; es obligatorio aplicar el parche de alias.
- Riesgo de alucinacion: la model card advierte que el modelo puede producir salidas factualmente incorrectas y no debe usarse como fuente de informacion fiable.
- Sesgos y contenido ofensivo: el modelo puede generar salidas sesgadas, obscenas u ofensivas por las limitaciones del preentrenamiento y los datasets de ajuste; se recomienda realizar pruebas de seguridad antes de desplegar.
- Idiomas soportados: no disponibles en la informacion proporcionada, lo que impide garantizar cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse la licencia del modelo original Qwen/Qwen4-35B-A3B.
- Contexto efectivo validado: 4096 tokens en la evaluacion; no se documenta soporte verificado para ventanas mayores con este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intel-ai/Qwen4-35B-A3B-MXFP8-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de scope FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio auto-round: https://github.com/intel/auto-round
- Paper de referencia (arXiv:2309.05516): https://arxiv.org/abs/2309.05516
- Intel Neural Compressor: https://github.com/intel/neural-compressor
