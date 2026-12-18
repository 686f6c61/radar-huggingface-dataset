# cstaffa/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización de precisión mixta (NVFP4/FP8/BF16) del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba y cuantizado por el usuario cstaffa mediante NVIDIA TensorRT Model Optimizer (modelopt 0.49.0). Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, diseñado para inferencia con vLLM.

El objetivo principal de esta versión cuantizada es reducir el espacio en disco a unos 62 GB y permitir la ejecución del modelo completo —incluida su tabla de embeddings n-gram PLE de aproximadamente 40 GB en BF16— en una única NVIDIA Jetson AGX Thor con 128 GB de memoria unificada (Blackwell sm_110). El modelo base tiene una ventana de contexto nativa de 1 millón de tokens, aunque las pruebas publicadas se han realizado a 256.000 tokens.

Es relevante porque demuestra una receta reproducible de cuantización mixta para arquitecturas MoE complejas con proyecciones de hiper-conexión y un indexador QSA que requieren precisión BF16, y porque documenta técnicas de offload a disco (disk_offload) para tablas de embeddings de gran tamaño en sistemas de memoria unificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atención lineal y auto-atención, hiper-conexiones, indexador QSA y tabla PLE n-gram |
| Parámetros totales | 35B (según nombre del modelo; no verificado) |
| Parámetros activos | ~3B (según nombre A3B; no verificado) |
| Longitud de contexto | 1M nativa; probada a 256k |
| Tipos de cuantización | NVFP4 (expertos FFN enrutados), FP8 (proyecciones de atención, KV cache), BF16 (PLE, embeddings, MTP head, lm_head, router gate, shared expert, hiper-conexiones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 66,1 GB; footprint en disco ~62 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención lineal combinada con auto-atención, hiper-conexiones y un indexador QSA (Qwen Sparse Attention). Incluye una tabla de embeddings n-gram Per-Layer-Embedding (PLE) de aproximadamente 40 GB en BF16, así como una cabeza MTP (Multi-Token Prediction). La cuantización aplicada por cstaffa es de precisión mixta: los FFN de expertos enrutados (gate/up/down_proj) se cuantizan a NVFP4; las proyecciones de auto-atención y atención lineal, a FP8; la KV cache se castea a FP8; y el indexador QSA, las convoluciones e in-proj de atención lineal, las hiper-conexiones, la tabla PLE, los embeddings de tokens, la cabeza MTP, lm_head, el router gate y el shared expert permanecen en BF16.

La receta se generó con NVIDIA modelopt 0.49.0 desde los pesos BF16 oficiales de Qwen, no desde otra cuantización comunitaria. El config.json declara quant_method=modelopt y quant_algo=MIXED_PRECISION, que vLLM autodetecta. La cuantización NVFP4 simple (--qformat nvfp4) no carga en vLLM para esta arquitectura porque sobrecuantiza las proyecciones de hiper-conexión y del indexador QSA que el loader espera en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Soporte de tool calling y function calling (parsers qwen4 en vLLM con --enable-auto-tool-choice).
- Modo de razonamiento (reasoning parser qwen4).
- Capacidades de agente y razonamiento multi-paso.
- Atención con contexto largo (hasta 1M tokens nativos, probado a 256k).
- Decodificación especulativa mediante cabeza MTP (Multi-Token Prediction).
- Tokenizador personalizado Qwen4Tokenizer con plantilla de chat nativa (requiere trust_remote_code).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256k tokens, lo que permite mantener historiales largos y documentos de referencia en la misma ventana sin truncamiento.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar y corregir código, con modo de razonamiento para tareas de depuración complejas.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales para extracción de información estructurada.
- Despliegue en edge con Jetson AGX Thor: el formato NVFP4/FP8 permite ejecutar el modelo completo en 128 GB de memoria unificada con ~45 tok/s de decodificación, adecuado para robótica o sistemas embarcados con requisitos de privacidad.
- Asistentes de razonamiento multi-paso: el modo de razonamiento y la cabeza MTP permiten cadenas de pensamiento con decodificación especulativa, útil en tareas de planificación y resolución de problemas matemáticos.
- Procesamiento de contexto largo en investigación: la ventana de 1M tokens nativa permite analizar libros completos, repositorios de código o transcripciones extensas en una sola pasada.
- Agentes autónomos con herramientas: el soporte de function calling y razonamiento multi-paso facilita la construcción de agentes que invocan APIs externas y encadenan acciones.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (vllm bench serve, prompts de 2048 tokens, generaciones de 512 tokens, Jetson AGX Thor, disk_offload activado, contexto de 256k):

| Métrica | Valor |
|---|---|
| Tiempo medio por token de salida | 20,43 ms |
| P99 tiempo por token de salida | 20,70 ms (1,3 % sobre la media) |
| Throughput de decodificación | ~45 tok/s |
| TTFT medio / P99 | 858 / 947 ms |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~62 GB en disco para los pesos; en memoria residente ~63 GiB con disk_offload activado (PLE en NVMe) o ~103 GiB sin offload (PLE en memoria unificada).
- GPU recomendadas: NVIDIA Jetson AGX Thor (128 GB memoria unificada, Blackwell sm_110); cualquier GPU Blackwell con memoria suficiente (el modelo se sirve con vLLM y requiere kernels FlashInfer para NVFP4, VLLM_USE_FLASHINFER_MOE_FP4=1).
- No cabe en GPU consumer (RTX 4090 de 24 GB) por el tamaño del modelo y la tabla PLE.
- Opciones de despliegue: vLLM (con --trust-remote-code, --kv-cache-dtype fp8, --max-model-len 262144, --kv-cache-memory-bytes 17179869184, --max-num-seqs 64). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~45 tok/s de decodificación en Jetson AGX Thor a 256k de contexto; TTFT medio de 858 ms.
- La KV cache FP8 para una secuencia completa de 256k requiere ~16 GiB.
- Para disk_offload es necesario re-shardear la tabla PLE con reshard-ple.py (128 shards, 1.250.028 filas por shard) porque los pesos se suben sin shardear.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 35B totales / ~3B activos | 1M nativa (probado 256k) | Apache-2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B (base BF16) | 35B totales / ~3B activos | 1M nativa | Apache-2.0 | Hugging Face |
| Otras cuantizaciones comunitarias de Qwen4-35B-A3B | 35B / ~3B | 1M | Apache-2.0 | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se aportan datos específicos.
- Limitaciones de idioma: solo inglés (en); no se garantiza rendimiento en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe retenerse la licencia y el aviso de atribución a Qwen team, Alibaba Group.
- trust_remote_code obligatorio: sin él, el tokenizador cae a un compat tokenizer y el chat, tool calling y razonamiento se rompen. Los archivos .py del tokenizador se ejecutan en el proceso de inferencia y deben auditarse.
- No usar --quantization en vLLM: la configuración mixta se autodetecta; forzar cuantización puede fallar.
- Los pesos se suben sin shardear la tabla PLE: disk_offload falla sin re-shardear previamente con reshard-ple.py.
- La tabla PLE de ~40 GB en BF16 impide el despliegue en GPUs con menos de ~103 GiB de memoria unificada sin offload a disco.
- El modelo requiere kernels FlashInfer para NVFP4 (VLLM_USE_FLASHINFER_MOE_FP4=1).
- El tamaño de KV cache debe dimensionarse para una secuencia completa de 256k (~16 GiB FP8); si es insuficiente, vLLM falla al arrancar.
- La cuantización NVFP4 simple no carga en vLLM para esta arquitectura; solo la receta mixta documentada es funcional.

## Enlaces

- Hugging Face: https://huggingface.co/cstaffa/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de herramientas: https://github.com/haai/qwen4-jetson-thor
- Artículo técnico: https://www.staffa.cloud/posts/qwen4-on-jetson-thor
