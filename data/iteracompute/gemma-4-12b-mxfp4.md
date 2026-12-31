# IteraCompute/gemma-4-12B-MXFP4

## Resumen

IteraCompute/gemma-4-12B-MXFP4 es una version cuantizada del modelo multimodal google/gemma-4-12B, publicada por el equipo de IteraCompute. Se trata de la primera cuantizacion con formato estandar OCP MXFP4 (E2M1 con escalas compartidas E8M0 y grupo de 32) aplicada a este modelo base, lo que reduce el peso de 22,28 GiB en BF16 a 7,37 GiB, un 66,9 % menos. El objetivo es facilitar el despliegue en una sola GPU de 12 a 16 GB, tanto en NVIDIA como en AMD ROCm o aceleradores de codigo abierto.

El modelo mantiene la arquitectura Gemini4UnifiedForConditionalGeneration del original, de caracter multimodal any-to-any, con soporte de texto, imagen y audio. Las capas de embedding visual, de audio, de tokens y todas las normalizaciones permanecen en BF16 nativo (1,97 GiB), mientras que 328 matrices lineales del decodificador se cuantizan con W4A16. El repositorio pesa 7,9 GB en dos shards.

Es relevante ahora porque demuestra que la cuantizacion FP4 de bajo nivel puede aplicarse a modelos multimodales de 12B sin degradar demasiado la reconstruccion de pesos (SQNR medio de 18,884 dB), habilitando inferencia local en hardware consumer moderno con vLLM y compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma4UnifiedForConditionalGeneration) con cuantizacion MXFP4 en el decodificador |
| Parametros totales | 12B (según nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de vLLM usa --max-model-len 32768) |
| Tipos de cuantizacion | OCP MXFP4 (E2M1 + E8M0, group 32, W4A16) |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (2 shards, 7,9 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma4UnifiedForConditionalGeneration, un modelo multimodal unificado que procesa texto, imagen y audio en un mismo backbone de transformer tipo Gemma 4. El modelo original google/gemma-4-12B tiene aproximadamente 12B de parametros y la cuantizacion ha sido aplicada sobre la revision fijada 1a2c7729392586f5ecddae8807ee2ef741eabb9a. No se ha realizado entrenamiento adicional: es una conversión post-entrenamiento de pesos.

La innovacion tecnica principal es el uso de OCP MXFP4 (formato microscaling MX v1.0): bloques de 32 elementos con mantisa E2M1 (4 bits) y escalas compartidas E8M0 (potencias de dos). Se cuantizan 328 matrices lineales del decodificador (5,39 GiB empaquetados), mientras que vision_embedder, embed_vision, embed_audio, embed_tokens y todas las capas de normalizacion se mantienen en BF16 nativo (1,97 GiB) para preservar la calidad de las proyecciones multimodales. La reconstruccion de pesos medida arroja un SQNR medio de 18,884 dB (minimo 17,53 dB, RMSE equivalente de 11,37 %) sobre 1.005 tensores de salida. No se dispone de informacion sobre datos de entrenamiento, composicion del dataset, RLHF o DPO del modelo base en la documentacion proporcionada.

## Capacidades

- Generacion de texto multimodal any-to-any: entrada y salida de texto, imagen y audio.
- Procesamiento de imagenes mediante vision_embedder y embed_vision en BF16 nativo.
- Procesamiento de audio mediante embed_audio en BF16 nativo.
- Generacion de texto en ingles, chino y otros idiomas (etiqueta multilingual).
- Compatible con endpoints inferidos de Hugging Face y con vLLM >= 0.8.5.
- Integracion con compressed-tensors para carga eficiente de pesos cuantizados.
- Capacidad de ejecucion en una sola GPU de 12 a 16 GB gracias a la compresion a 7,37 GiB.
- No se documentan tool calling, function calling ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Asistentes multimodales en local: el modelo puede procesar prompt de texto junto con imagenes o audio desde una estacion de trabajo con GPU de 12 a 16 GB, habilitando una alternativa on-premise a APIs en la nube.
- Analisis de imagenes en produccion con presupuesto limitado: al mantener los embeddings visuales en BF16, la calidad de comprension de imagen no se degrada por la cuantizacion y cabe en una RTX 4070 Ti o una GPU de 16 GB.
- Transcripcion y comprension de audio integrada: el embebido de audio en BF16 permite flujos de audio-to-text en un mismo modelo sin necesidad de un pipeline separado.
- Despliegue en clústeres AMD ROCm o aceleradores Open Compute: al usar un formato estandar OCP MXFP4, el modelo no depende exclusivamente de NVIDIA Blackwell, facilitating portabilidad entre proveedores.
- Servicio de inferencia con vLLM: sirve como backend para un endpoint OpenAI-compatible con --max-model-len 32768, adecuado para aplicaciones multi-turno con contexto moderado.
- Experimentacion academica con modelos multimodales cuantizados: proporciona una referencia reproducible con SHA256SUMS y notebook de Colab para estudiar el impacto de MXFP4 en modelos any-to-any.
- Integracion en escritorios de IA local: el ecosistema IteraCompute incluye IteraBot Desktop, que puede cargar modelos locales compatibles con llama.cpp o vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo model-index del modelo contiene una lista de resultados vacia. Como unico dato cuantitativo de calidad, la documentacion reporta un SQNR medio de reconstruccion de pesos de 18,884 dB (minimo 17,53 dB, RMSE equivalente 11,37 %) medido sobre 1.005 tensores de salida contra la revision fijada del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12 y 16 GB recomendados por el autor (peso comprimido de 7,37 GiB, mas 1,97 GiB de capas protegidas en BF16 y espacio para KV cache).
- GPU recomendadas: una sola GPU de 12 a 16 GB en NVIDIA (Blackwell para MXFP4 nativo), AMD ROCm o aceleradores Open Compute.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o 16 GB como RTX 4070, RTX 4070 Ti, RTX 4080, RTX 4090 o RX 7900 XT, siempre que el stack de inferencia soporte MXFP4.
- Opciones de despliegue: vLLM >= 0.8.5 con compressed-tensors y transformers >= 4.51.0, tal como recomienda el autor.
- Latencia y throughput: no se proporcionan medidas de latencia ni tokens por segundo en la informacion disponible.
- El ejemplo oficial de vLLM usa --dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.90.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/gemma-4-12B-MXFP4 | 12B (recuento no verificado) | No disponible | MXFP4 (W4A16) | Apache 2.0 | Hugging Face |
| google/gemma-4-12B | 12B | No disponible | BF16 | Apache 2.0 | Hugging Face |
| IteraCompute/gemma-4-12B-NVFP4 | 12B | No disponible | NVFP4 | Apache 2.0 | Hugging Face |

La version MXFP4 se diferencia de la BF16 por el formato de cuantizacion (FP4 frente a BF16) y por el peso del artefacto (7,37 GiB frente a 22,28 GiB), con una ligera degradacion de calidad reflejada en el SQNR de 18,884 dB. Frente a la edicion NVFP4, la MXFP4 prioriza portabilidad entre proveedores (formato OCP estandar) en lugar de la optimizacion nativa para NVIDIA Blackwell. No se dispone de datos de benchmarks comparativos con estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce un error de reconstruccion de pesos cuantificado en SQNR medio de 18,884 dB (minimo 17,53 dB); puede degradar tareas finas de razonamiento o percepcion.
- El recuento de parametros indicado (12B) no esta verificado segun el aviso de Hugging Face; no debe inferirse el tamano de pesos ni el VRAM a partir de ese dato.
- No se han publicado benchmarks oficiales en la model card, por lo que no hay evidencia cuantitativa de rendimiento en tareas downstream comparado con el modelo base.
- La lista de idiomas se limita a ingles, chino y multilingue generico; el soporte efectivo en castellano u otros idiomas no esta documentado.
- Los embeddings multimodales y las normalizaciones deben permanecer en BF16; mezclar la cuantizacion con otros pesos sin respetar esta separacion puede degradar la calidad.
- La licencia Apache 2.0 se hereda del modelo base; aunque permite uso comercial, se recomienda revisar las condiciones de uso del modelo original google/gemma-4-12B.
- Requiere vLLM >= 0.8.5 y transformers >= 4.51.0; stacks mas antiguos pueden no cargar correctamente el formato compressed-tensors MXFP4.
- El soporte de MXFP4 en hardware AMD ROCm y aceleradores Open Compute depende de la madurez del stack de inferencia en cada plataforma.
- No se documentan capacidades de tool calling, function calling ni modo de razonamiento, por lo que no deben asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/gemma-4-12B-MXFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Edicion NVFP4: https://huggingface.co/IteraCompute/gemma-4-12B-NVFP4
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/61_colab_gemma_4_12b_nvfp4_mxfp4.ipynb
- Plataforma API de IteraCompute: https://iteracompute.com/models/
- Documentacion de la API: https://iteracompute.com/docs.html
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Coleccion de cuantizaciones FP4/FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Perfil de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Especificacion OCP MX v1.0: https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf
- Lista de subprocesadores: https://platform.iteracompute.com/subprocessors/
