# atakans/Qwen4-35B-A3B-NVFP4A16

## Resumen

Qwen4-35B-A3B-NVFP4A16 es una cuantizacion weight-only en NVFP4 (W4A16) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario atakans. El modelo base es un transformer hibrido con mezcla de expertos (MoE) y encoder de vision: 35.000 millones de parametros totales con 3.000 millones activos por token, mas una tabla de embeddings n-gram de 20.000 millones de parametros y una capa MTP (multi-token prediction) de 2.000 millones. La longitud de contexto nativa es de 1.048.576 tokens.

Esta build reduce el peso en disco de 114 GB (BF16) a 36 GB cuantizando unicamente los pesos de los 256 expertos enrutados y la tabla n-gram a FP4 E2M1 con escalas FP8 E4M3 por cada 16 valores; las activaciones permanecen en BF16 y el resto de pesos (Gated DeltaNet, Qwen Sparse Attention, routers, expertos compartidos, embeddings, lm_head, encoder de vision y capa MTP) se mantiene en BF16 sin cambios. El interes practico es que permite ejecutar un modelo de 35B con contexto de un millon de tokens en hardware de gama profesional o en un unico nodo DGX Spark (GB10), sin necesidad de tensor cores FP4.

La cuantizacion se genero con NVIDIA ModelOpt 0.48.0 desde los pesos BF16 originales, sin pase de calibracion, y se publica bajo licencia Apache-2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con encoder de vision; 40 capas en layout 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)) |
| Parametros totales | 39.858.509.680 (35B del modelo + 20B de tabla n-gram + 2B de capa MTP, segun model card) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido, de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | NVFP4 W4A16 (FP4 E2M1 con escala FP8 E4M3 por cada 16 valores); resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); repo de 37,9 GB |

## Arquitectura y entrenamiento

El modelo base combina dos mecanismos de atencion en un layout de 40 capas: por cada bloque de cuatro capas hay tres con Gated DeltaNet (atencion lineal con estado recurrente) y una con Qwen Sparse Attention, todas seguidas de una capa MoE. La MoE tiene 256 expertos, de los cuales 8 se enrutan mas 1 compartido, lo que da los 3B de parametros activos. Ademas incorpora residuales con compuerta de 4 ramas, una tabla de embeddings n-gram (PLE) de 20B en la capa 2 y una capa MTP que actua como borrador especulativo en decodificacion.

El entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se detalla en la informacion disponible. Esta publicacion concreta no reentrena nada: es una cuantizacion post-entrenamiento. Los expertos enrutados (gate, up, down) de las 40 capas y la tabla n-gram se cuantizaron con el cuantizador NVFP4 weight-only de ModelOpt, sin calibracion, en menos de dos minutos sobre 2× NVIDIA RTX PRO 6000 Blackwell (96 GB cada una). Cada experto comparte una escala global entre gate y up, como esperan los kernels MoE fusionados. La tabla n-gram se exporto en el mismo layout que la build FP4 oficial de NVIDIA (`ngram_embedding.shard_N.weight` en U8, `shard_N.weight_scale` en FP8 E4M3 y un `weight_scale_2` global), con `text_config.ple_embedding_dtype` fijado a `nvfp4`. La capa MTP se dejo en BF16 para que siga funcionando como borrador especulativo.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (niveles `xhigh`, `high`, `low` y `off`; activado por defecto con `reasoning_effort="high"`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): el encoder de vision se conserva integro en BF16.
- Razonamiento multi-paso y modo agente gracias al contexto de 1.048.576 tokens.
- Decodificacion especulativa mediante la capa MTP en BF16.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado explicitamente en la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Analisis de documentos extensos: con un millon de tokens de contexto, el modelo puede ingerir libros tecnicos, expedientes completos o bases de codigo enteras en una sola pasada sin trocear, algo inviable en modelos de contexto corto.
- Procesamiento de imagenes y texto combinados: informes con graficos, capturas de pantalla o diagramas pueden enviarse junto a la pregunta y el encoder de vision en BF16 conserva la calidad original.
- Despliegue en un unico DGX Spark (GB10): los 36 GB en disco y las activaciones BF16 permiten servir un modelo de 35B en un nodo compacto, util para prototipado y demos internas.
- Asistentes de codigo en pipelines: el contexto largo permite pasar repositorios completos y el modo thinking ayuda en tareas de refactorizacion o depuracion multi-archivo.
- Razonamiento agentico de varios pasos: la ventana de un millon de tokens mantiene el historial de herramientas y observaciones sin truncar, adecuado para agentes que consultan APIs o navegan.
- Atencion al cliente con historial largo: conversaciones multi-turno con documentos adjuntos y contexto acumulado, con el modo thinking desactivable para reducir latencia en respuestas simples.
- Investigacion y evaluacion de cuantizaciones: al mantener todo salvo los expertos en BF16, sirve como referencia para medir la degradacion que introduce FP4 en los pesos frente a la build FP8 oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de velocidad de decodificacion, velocidad en contexto largo, GPQA Diamond e IFEval sobre un DGX Spark frente a la build FP8 oficial se anadiran mas adelante.

## Requisitos de hardware

- Peso en disco: 36 GB (frente a 114 GB en BF16 y 60 GB en FP8).
- VRAM estimada para inferencia: no disponible con precision; al mantener activaciones y pesos no cuantizados en BF16, el consumo supera el tamano del checkpoint. Las GPUs usadas para generar la cuantizacion fueron 2× RTX PRO 6000 Blackwell de 96 GB.
- GPU recomendadas: NVIDIA DGX Spark (GB10) segun la model card, y GPUs Blackwell profesionales; funciona tambien en GPUs sin tensor cores FP4 mediante kernels FP4 weight-only.
- Cabe en consumer GPU: no disponible; el checkpoint de 36 GB excede la VRAM de las RTX 4090 (24 GB) sin offloading.
- Despliegue: imagen `vllm/vllm-openai:qwen4` de vLLM; el autor indica que anadira un comando probado para DGX Spark. Soporte en llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles; pendientes de publicacion por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atakans/Qwen4-35B-A3B-NVFP4A16 | 39.858.509.680 totales / 3B activos | 1.048.576 | NVFP4 W4A16 (36 GB) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (BF16) | 35B + 20B n-gram + 2B MTP | 1.048.576 | BF16 (114 GB) | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B + 20B n-gram + 2B MTP | 1.048.576 | FP8 (60 GB) | Apache-2.0 | Hugging Face |
| atakans/Qwen4-35B-A3B-NVFP4 | 35B + 20B n-gram + 2B MTP | 1.048.576 | NVFP4 W4A4 con calibracion | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Cuantizacion recien publicada (4 de diciembre de 2026) sin descargas ni likes; no hay evaluacion independiente de la perdida de calidad frente a BF16 o FP8.
- Solo se cuantizan los expertos enrutados y la tabla n-gram; el resto de pesos en BF16 eleva el consumo de VRAM por encima de lo que sugiere el tamano del checkpoint.
- La cuantizacion de pesos sin calibracion puede degradar tareas sensibles a precision numerica; conviene validar con GPQA o IFEval antes de produccion.
- La tabla n-gram de 20B ocupa una parte importante del checkpoint y su cuantizacion a FP4 no tiene mediciones publicadas de impacto.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: no cuantificado para esta build.
- Idiomas soportados: no disponibles.
- Requiere `trust_remote_code=True` para el tokenizer de referencia de Qwen y la imagen `vllm/vllm-openai:qwen4` para servir.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/atakans/Qwen4-35B-A3B-NVFP4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Build NVFP4 W4A4 del mismo autor: https://huggingface.co/atakans/Qwen4-35B-A3B-NVFP4
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
