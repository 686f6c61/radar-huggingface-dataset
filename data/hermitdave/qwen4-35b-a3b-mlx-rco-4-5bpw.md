# hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw

## Resumen
Qwen4-35B-A3B-MLX-RCO-4.5bpw es una cuantización mixta en formato MLX del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario hermitdave en Hugging Face. No se trata de un modelo nuevo, sino de una versión comprimida con el método RCO (mixed-precision affine quantization) a una anchura de bits media nominal de 4,5 bpw, pensada para ejecutarse en hardware Apple Silicon mediante el runtime oMLX (0.8.5 o superior) y, en su variante de solo texto, mediante mlx-lm.

El repositorio distribuye los pesos en el layout del runtime oMLX para modelos vision-language (VLM), de modo que el modelo carga como modelo multimodal con soporte de imágenes a través de la API compatible con OpenAI (`/v1/chat/completions` con partes `image_url`), además de funcionar como modelo de texto en mlx-lm. Incluye soporte de MTP (multi-token prediction, predicción multi-token) con profundidad fija 1, lo que acelera la decodificación.

Su relevancia es doble: por un lado, hace ejecutable un MoE de 35B parámetros (~3B activos) en Mac con memoria unificada con una huella de 69 GB; por otro, aporta datos de validación medidos (perplejidad, divergencia KL frente al profesor BF16 y benchmarks zero-shot) que permiten evaluar la fidelidad de la cuantización de forma rigurosa, algo poco habitual en repositorios de cuantización comunitarios.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer `qwen4_exp` VLM (`qwen4_moe` para generación condicional), con capa MTP adicional |
| Parámetros totales | 35B (base); 57.331.821.203 parámetros en los safetensors del repo cuantizado |
| Parámetros activos | ~3B (256 expertos enrutados, top-8) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | RCO mixed-precision affine, group_size 64 (shards PLE con group 32), ~4,5 bpw nominales, escalas/biases en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout runtime oMLX VLM) |

Otros datos técnicos: 40 capas (+1 capa MTP), hidden size 2048, tamaño del repositorio 69,0 GB, pipeline `image-text-to-text`, librería mlx-lm.

## Arquitectura y entrenamiento
El modelo base, Qwen4-35B-A3B, es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados de los que se activan 8 por token, lo que supone unos 3B de parámetros activos frente a 35B totales. Añade una capa MTP (multi-token prediction) de profundidad 1 que permite predecir varios tokens por ciclo durante la decodificación, y un mecanismo de hyper-connections (las proyecciones de down/inject se han fusionado en el layout para habilitar kernels `hc_fused` en oMLX). La versión cuantizada conserva los pesos de la cuantización RCO original en layout de texto, convertidos a layout VLM de oMLX (renombrado de tensores, división de hyper-connection downs y redondeo de escalas a BF16).

La cuantización RCO es un método de compresión afín de precisión mixta con group_size 64 (32 en los shards PLE, los embeddings n-gram del módulo PLE/MTP), calibrada con una matriz de importancia (imatrix) publicada en un repo de datasets aparte. No es un fine-tuning: es compresión con pérdida sobre el checkpoint base. Los datos de entrenamiento del modelo base, número de tokens, uso de RLHF/DPO y demás detalles del preentrenamiento no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto con arquitectura MoE de activación ligera (~3B parámetros activos por token).
- Comprensión multimodal imagen-texto: carga como VLM en oMLX 0.8.5+ y acepta imágenes vía `image_url` en el formato de la API de OpenAI, mediante el processor `Qwen4VLProcessor` incluido en el repo.
- Decodificación acelerada mediante MTP (predicción multi-token) con profundidad fija 1, activable con `mtp_enabled: true`.
- Ejecución nativa en Apple Silicon vía MLX, con kernels fusionados para hyper-connections.
- Carga alternativa como modelo de solo texto en mlx-lm (requiere build con soporte qwen4_exp, lineage del PR #2140).
- Soporte de tool calling, agentes y capacidades thinking del modelo base: no disponibles en la información proporcionada.

## Casos de uso
- Chat multimodal local en Mac: se puede levantar el servidor oMLX y consultar el modelo con texto e imágenes desde cualquier cliente compatible con la API de OpenAI, sin depender de la nube.
- Prototipado de aplicaciones VLM en Apple Silicon: la integración directa con oMLX 0.8.5+ permite probar pipelines de visión-language (descripciones de imágenes, preguntas sobre capturas) en un MacBook con memoria unificada suficiente.
- Asistente de código y redacción con coste de inferencia bajo: al activar solo ~3B de parámetros por token, el modelo ofrece latencias altas (más de 100 tok/s medidos) adecuadas para asistentes interactivos de escritorio.
- Servicios de generación de texto autohospedados: la licencia Apache-2.0 permite integrarlo en productos comerciales sin restricciones, sirviéndolo vía el servidor oMLX o mlx-lm.
- Investigación en cuantización: los ficheros de validación machine-readable (`validation/`) y los datos de KL/PPL lo hacen útil como referencia para comparar métodos de cuantización sobre el mismo modelo base.
- Evaluación de MTP en producción: permite medir el impacto real de la predicción multi-token en throughput con configuración reproducible (`mtp_enabled` con profundidad fija 1).

## Benchmarks y rendimiento
Datos medidos por el autor sobre esta cuantización (protocolos: WikiText-2 full-corpus PPL a contexto 2048; KL frente al profesor BF16 en filas de 8×510 tokens; zero-shot con límite 400):

| Métrica | Esta cuant (RCO 4,5bpw) | oQ4e-mtp (mlx-community) |
|---|---|---|
| PPL (WikiText-2 completo) | 7,6652 | **7,3605** |
| KL vs BF16 | 0,2001 | **0,0827** |
| Top-1 agreement | 82,13 % | **88,53 %** |
| ARC-Challenge | 0,5625 | 0,5800 |
| ARC-Easy | 0,8350 | 0,8275 |
| HellaSwag | 0,5225 | 0,5150 |
| WinoGrande | 0,5375 | 0,5625 |
| MMLU | 0,5525 | 0,5825 |

Un test de McNemar pareado no encuentra diferencias significativas en las cinco tareas zero-shot con corrección Bonferroni (alpha = 0,01; menor p = 0,073 en MMLU), mientras que la ventaja de oQ4e en PPL/KL es sistemática a nivel de token. Nota: el autor indica que no se midieron baselines BF16 zero-shot, por lo que no hay afirmación de recuperación respecto al modelo sin cuantizar.

Rendimiento medido con servidor oMLX 0.8.5 (prompt fijo de 213 tokens con caché de prefijo, greedy, 256 tokens de decodificación, 3 ejecuciones, motor VLM):

| MTP | Mediana tok/s | Detalle |
|---|---|---|
| Activado (profundidad 1) | 107,0 (primera ejecución; las ejecuciones 2-3, de 242-248 tok/s, están infladas por tokens copiados vía MTP) | 106,96 / 242,68 / 248,57 |
| Desactivado | **97,36** | 99,3 / 98,5 / 98,6 |

La decodificación sin MTP es 3,6 veces más rápida que la versión previa a la corrección de layout (27,03 tok/s), gracias a los kernels `hc_fused` habilitados por el layout VLM y las escalas BF16.

## Requisitos de hardware
- Memoria: el repositorio pesa 69,0 GB, por lo que se necesita un Mac Apple Silicon con memoria unificada de al menos 96 GB (idealmente 128 GB) para dejar margen al KV cache y al contexto.
- Hardware recomendado: Mac Studio o MacBook Pro con chips M2/M3/M4 Ultra o Max de gama alta; no es ejecutable en GPUs NVIDIA convencionales al estar en formato MLX.
- No cabe en GPUs de consumo (RTX 4090 y similares, con 24 GB de VRAM) ni en Macs con 32-64 GB de memoria unificada.
- Despliegue: runtime oMLX 0.8.5+ como VLM (con `model_type_override: vlm`, `trust_remote_code: true` y `mtp_enabled: true`), o mlx-lm como modelo de texto (requiere build con soporte qwen4_exp del lineage del PR #2140 y carga de shards por índice). No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama.
- Throughput medido: ~97 tok/s sin MTP y ~107 tok/s con MTP (profundidad 1) en decodificación; no se publica latencia de primer token.

## Comparativa con modelos similares
Comparativa con la cuantización alternativa del mismo autor/ecosistema citada en la model card:

| Métrica | Qwen4-35B-A3B-MLX-RCO-4.5bpw | oQ4e-mtp (mlx-community) |
|---|---|---|
| Método de cuantización | RCO mixed-precision, ~4,5 bpw | oQ4e |
| PPL WikiText-2 | 7,6652 | 7,3605 |
| KL vs BF16 | 0,2001 | 0,0827 |
| MMLU (zero-shot, n=400) | 0,5525 | 0,5825 |
| Layout | oMLX VLM (multimodal) | texto con MTP |
| Licencia | Apache-2.0 | no disponible |

Comparativas con otros modelos MoE de tamaño similar (Qwen3-30B-A3B, Llama 4 Scout, etc.): no disponible en la información proporcionada.

## Limitaciones y advertencias
- Es compresión con pérdida, no un fine-tuning: la calidad textual es ligeramente inferior al profesor BF16 (KL 0,2001, PPL 7,6652 frente a 9,3727 del profesor en la fila de evaluación).
- La carga en mlx-lm exige un build con soporte qwen4_exp (PR #2140) y `trust_remote_code=True` tanto para el modelo como para el tokenizador, porque el repo incluye código de processor/tokenizador personalizado (`processing_qwen4.py`, `qwen4_detector.py`, `encoding_qwen4.py`, `tokenization_qwen4.py`). Ejecutar código remoto conlleva el riesgo habitual de suministro; revísalo antes de usarlo en entornos sensibles.
- No se midieron baselines BF16 zero-shot, por lo que no está cuantificado cuánta calidad zero-shot se pierde respecto al modelo sin cuantizar.
- El repositorio tiene 0 descargas y 0 likes registrados: es una cuantización comunitaria sin respaldo oficial de Qwen; valida en tu propio workload antes de producción.
- Sesgos, riesgo de alucinación, idiomas soportados y longitud de contexto del modelo base: no disponibles en la información proporcionada.
- El throughput con MTP activado puede verse inflado artificialmente por tokens copiados del contexto (emisiones de copia MTP); usa la primera ejecución (106,96 tok/s) como referencia limpia.
- La licencia Apache-2.0 no impone restricciones de uso comercial, pero el modelo base hereda las políticas de uso de Qwen, no detalladas aquí.

## Enlaces
- Repositorio del modelo: https://huggingface.co/hermitdave/Qwen4-35B-A3B-MLX-RCO-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imatrix de calibración (dataset): https://huggingface.co/datasets/hermitdave/Qwen4-35B-A3B-imatrix
- PR de referencia de mlx-lm: ml-explore/mlx-lm PR #2140 (no se proporciona URL directa)
