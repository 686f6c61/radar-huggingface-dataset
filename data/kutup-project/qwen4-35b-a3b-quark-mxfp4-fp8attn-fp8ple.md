# kutup-project/Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-FP8PLE

## Resumen

Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-FP8PLE es una cuantización híbrida del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario kutup-project. El modelo combina expertos MoE en MXFP4 (formato de 4 bits del estándar OCP MicroScaling) con proyecciones de atención en FP8 E4M3 por canal, escalas de KV cache calibradas para Qwen Sparse Attention (QSA) y embeddings n-gram por capa (PLE) en FP8, todo ello orientado a servir contexto largo en GPUs AMD RDNA4 (gfx1201, Radeon AI PRO R9700).

El resultado es un paquete de ~44,4 GB (frente a los 64,9 GB de la variante BF16-PLE) que cabe en 1 o 2 Radeon AI PRO R9700 y mantiene una calidad muy alta: similitud coseno media de 0,99966 en los embeddings PLE y relL2 medio de 0,0261 en las activaciones FP8 de atención. El modelo base Qwen4-35B-A3B tiene 40.654.219.923 parámetros totales según safetensors (el nombre comercial "35B-A3B" indica ~35B en el modelo y ~3B activos por token, aunque el recuento real de pesos es superior).

Es relevante porque demuestra que es viable ejecutar un MoE multimodal de más de 40B parámetros con contexto de hasta 208K tokens en hardware de consumo profesional AMD, con decodificación especulativa (Dflash2, K=7) y throughput de 142-221 tok/s. Es una referencia práctica para quien quiera desplegar Qwen4 en ROCm sin GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con GatedDeltaNet (SSM/atención lineal) y Qwen Sparse Attention (QSA), más torre de visión |
| Parametros totales | 40.654.219.923 (según safetensors) |
| Parametros activos | ~3B (indicado por el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | Hasta 262K tokens (208K verificados con needle retrieval); pool KV por defecto de 1,44M tokens en TP=2 |
| Tipos de cuantizacion | MXFP4 (expertos MoE, group_size=32, escala e8m0), FP8 E4M3 per-channel (atención), FP8 E4M3 (PLE), BF16 exacto en gates, indexer, router, visión, MTP y lm_head |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido que alterna 30 capas con GatedDeltaNet (atención lineal con estado recurrente) y 10 capas con Qwen Sparse Attention (QSA). La componente MoE consta de 40 capas con 256 expertos enrutados más 1 experto compartido por capa. Incluye además una torre de visión (model.visual), un módulo MTP (multi-token prediction) y un mecanismo de HyperConnection mixers. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

La contribución de esta ficha es la receta de cuantización: los expertos MoE se cuantizan a MXFP4 con escalas estáticas por grupo de 32 y activaciones dinámicas; las 130 proyecciones lineales de atención (30 GatedDeltaNet × 3 + 10 QSA × 4) pasan a FP8 E4M3 con escala estática por canal y activación dinámica por token; las 10 capas QSA incorporan escalas de KV cache FP8 calibradas (output_scale FP32 embebido, kv_cache_post_rope=true) que recuperan hasta 64× de rango dinámico en capas tempranas; y los 128 shards de PLE offloaded a CPU se convierten a float8_e4m3fn con una escala global FP32 de 0,00512695 (amax global 2,297, underflow 0,0012%). Se mantienen en BF16 exacto los gates de decay/beta de GDN, el indexer QSA, los mixers HyperConnection, el router MoE y los gates del experto compartido, la torre de visión, MTP y lm_head. La decodificación especulativa se realiza con un draft model Dflash2-FP8 (K=7, KV cache BF16).

## Capacidades

- Generación de texto y razonamiento multi-step, incluyendo modo thinking (desactivable).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión.
- Tool calling y function calling (validado en functest.py).
- Salida estructurada con JSON schema (validado en functest.py).
- Razonamiento matemático y generación de código (capacidades heredadas del modelo base Qwen4, no detalladas en la model card).
- Contexto largo: recuperación exacta de needles a 50K, 118K y 208K tokens.
- Capacidades multilingües: no disponible en la información proporcionada.
- Decodificación especulativa integrada con draft model Dflash2 para acelerar la generación.

## Casos de uso

- Asistente de código en IDE con contexto de repositorio completo: con 208K tokens verificados, el modelo puede ingerir varios ficheros y mantener coherencia entre ellos; el tool calling permite invocar linters, tests y ejecutar comandos en el pipeline.
- Análisis de documentos largos con imágenes: al ser image-text-to-text, puede procesar informes con gráficos, tablas y capturas y responder preguntas sobre el conjunto; útil para auditoría documental o extracción de datos.
- Atención al cliente multi-turno: el pool KV de 1,44M tokens en TP=2 permite gestionar muchas conversaciones concurrentes con historial largo sin recompresión agresiva.
- Agente autónomo con razonamiento multi-step: el modo thinking y el soporte de JSON schema permiten construir agentes que planifican, invocan herramientas y devuelven resultados estructurados.
- Servicio de inferencia en clúster AMD: con 2× R9700 se obtienen 221,5 tok/s en decodificación y 13,1K tok/s en prefill de 50K, suficiente para servir a varios usuarios en producción sobre ROCm.
- Búsqueda semántica y RAG con contexto masivo: la recuperación exacta a 208K tokens permite inyectar grandes volúmenes de documentación sin chunking agresivo, reduciendo pérdida de información.
- Prototipado en una sola GPU de consumo profesional: con 1× R9700 y ~19 GiB de RAM pinned se puede desplegar el modelo completo con 215K tokens de KV pool, adecuado para investigación y demos.

## Benchmarks y rendimiento

Rendimiento de servicio medido por el autor en AMD Radeon AI PRO R9700 (gfx1201) con kutup-inference y Dflash2-FP8 (K=7):

| Configuración | Decode T=0 / T=1 | Prefill frío 50K | TTFT cacheado 50K / 208K | Pool KV | RAM host |
|---|---:|---:|---:|---:|---:|
| 2× R9700 (TP=2) | 221,5 / 192,1 tok/s | 13,1K tok/s (3,80 s) | 0,11 s / 0,14 s | 1,44M por defecto / 2,34M con KV_MEM | ~40 GiB total |
| 1× R9700 (TP=1) | 142,3 / 128,7 tok/s | no disponible | no disponible | 215.578 tokens (3,1 GiB) | ~19 GiB pinned |

Validación funcional: functest.py ALL PASS (tools, vision, JSON schema, reasoning, thinking off); cachecorrect.py 3/3 PASS a 11,8K tokens; needle retrieval 3/3 exacto a 50K, 118K y 208K tokens. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~44,4 GB de pesos; en TP=2 se reparten entre dos GPUs de 32 GB (R9700), en TP=1 el modelo no cabe entero en VRAM y parte del PLE se offloadea a RAM del host.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, RDNA4) en configuración 1× o 2×; requiere ROCm y los kernels radiance_qsa.so y radiance_fp8_gemm.so incluidos en kutup-inference.
- No está pensado para GPUs de consumo tipo RTX 4090 (24 GB) ni para NVIDIA en general: los kernels calibrados FP8 QSA y W8A16 son específicos de gfx1201.
- RAM del host: ~19 GiB pinned por worker en TP=1, ~40 GiB total en TP=2; se recomienda PYTORCH_ALLOC_CONF=pinned_max_round_threshold_mb:1024.
- Opciones de despliegue: kutup-inference (serve.sh para TP=2, serve-tp1.sh para TP=1); vLLM soporta la carga nativa del PLE FP8 vía Qwen4ExpPLEFp8EmbeddingMethod, pero la receta completa está verificada con kutup-inference.
- Latencia y throughput: ver tabla de benchmarks (142-221 tok/s decode, 13,1K tok/s prefill, TTFT cacheado de 0,11-0,14 s a 50K/208K).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este modelo (Quark MXFP4 + FP8) | 40,65B totales, ~3B activos | 208K verificados, hasta 262K | MXFP4 + FP8 E4M3 | Apache 2.0 | AMD RDNA4 (gfx1201) |
| Qwen4-35B-A3B (BF16 original) | 40,65B totales, ~3B activos | hasta 262K | BF16 | Apache 2.0 | NVIDIA/AMD con suficiente VRAM |
| kutup-project Qwen4-35B-A3B-Quark-MXFP4 (BF16-PLE) | 40,65B totales, ~3B activos | hasta 262K | MXFP4 + FP8 atención, PLE en BF16 | Apache 2.0 | AMD RDNA4; 64,9 GB en disco, ~40 GiB RAM pinned |

La comparativa se limita a las variantes del mismo modelo base documentadas en la información disponible; no se dispone de datos de benchmarks frente a otras familias (Llama, Mistral, DeepSeek) para esta ficha.

## Limitaciones y advertencias

- Cuantización agresiva: los expertos MoE en MXFP4 (4 bits) pueden degradar tareas de razonamiento matemático fino o generación de código de alta precisión frente al BF16 original; no se han publicado benchmarks académicos que cuantifiquen la pérdida.
- Dependencia de hardware muy específica: los kernels calibrados FP8 QSA y W8A16 solo están verificados en gfx1201 (RDNA4); en otras GPUs el rendimiento o la corrección pueden no estar garantizados.
- El modelo requiere offload de PLE a CPU: sin suficiente RAM pinned (~19 GiB por worker) el despliegue falla o degrada.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de fidelidad factual en la model card.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingüe más allá de lo que herede del modelo base Qwen4.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad de la cuantización en dominios sensibles (médico, legal, financiero).
- Solo 78 descargas y 2 likes en el momento de la ficha: ecosistema pequeño, poca validación comunitaria independiente.
- El nombre comercial "35B-A3B" no coincide con el recuento real de safetensors (40,65B); conviene dimensionar el hardware según el dato real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización predecesora (BF16-PLE): https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4
- Draft model para decodificación especulativa: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Dflash2-FP8
- Repositorio de inferencia: https://github.com/kutup-project/kutup-inference
