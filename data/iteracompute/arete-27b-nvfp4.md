# IteraCompute/Arete-27B-NVFP4

## Resumen

Arete-27B-NVFP4 es la cuantizacion en NVFP4 del modelo multimodal NousResearch/Arete-27B, un modelo de 27B de la familia Qwen3.5 publicado por NousResearch bajo licencia Apache 2.0. La cuantizacion la firma IteraCompute y emplea el formato `compressed-tensors` con esquema W4A16, escalas de bloque en FP8 E4M3 sobre grupos de 16 elementos y una escala global en FP32. El objetivo es reducir la huella de pesos para que un modelo de 27B con codificador de vision pueda servirse en una sola GPU de consumo.

El resultado es una reduccion del 63,9 % del peso: de 50,96 GiB en BF16 a 18,39 GiB repartidos en cinco shards. Para lograrlo se cuantizan 400 matrices lineales del LLM (12,74 GiB empaquetados) y se mantienen en BF16 5,64 GiB correspondientes al codificador de vision (`visual.*`), las puertas recurrentes de DeltaNet, los embeddings, `lm_head` y las normas. El SQNR medio de reconstruccion de pesos medido contra el upstream es de 20,461 dB.

Es relevante porque habilita en una unica RTX 4090 de 24 GB o una RTX 5090 de 32 GB un modelo base que en precision nativa requeria al menos 2x32 GB o una GPU de 80 GB, manteniendo el pipeline multimodal `image-text-to-text` y el soporte de vLLM via `compressed-tensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion hibrida y capas recurrentes DeltaNet (base Qwen3.5) |
| Parametros totales | 27B (segundo el nombre comercial del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (`compressed-tensors`): grupo de 16, escala de bloque FP8 E4M3, escala global FP32 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors (5 shards, 18,39 GiB), compatible con `transformers` y `vLLM` |

## Arquitectura y entrenamiento

El modelo base NousResearch/Arete-27B es un modelo multimodal de 27B de la familia Qwen3.5, con un codificador de vision (`visual.*`) y un LLM con atencion hibrida que combina capas de atencion clasica con capas recurrentes DeltaNet, cuyas puertas de estado se mantienen en BF16 en esta cuantizacion. Los detalles de datos de entrenamiento, numero de tokens, composicion del dataset y alineamiento (RLHF/DPO) no estan disponibles en la informacion proporcionada; solo se identifica como modelo de razonamiento y conversacional con pipeline `image-text-to-text`.

La innovacion tecnica de esta variante es exclusivamente de cuantizacion, no de entrenamiento: IteraCompute aplica un esquema NVFP4 de dos niveles (doble escala) sobre 400 matrices lineales del LLM, con cuantizacion de pesos de 4 bits en formato E2M1, activaciones en 16 bits (W4A16) y segmentacion en grupos de 16 elementos. Se protegen en BF16 los modulos sensibles a la precision: codificador de vision, puertas de estado DeltaNet, embeddings, `lm_head` y normas. La integridad se verifico con comprobacion de divisibilidad de grupos de 16, formas de las dobles escalas, ausencia de valores NaN/Inf y `SHA256SUMS` bit-exacto contra la revision fijada `108f0afb` del upstream.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Capacidad de razonamiento en modo razonamiento (etiquetas think), segun la naturaleza del modelo base.
- Comprension de imagenes y texto (`image-text-to-text`) gracias al codificador de vision protegido en BF16.
- Procesamiento de entradas multimodales con el LLM condicionado a tokens visuales.
- Compatibilidad con el ecosistema `transformers` y despliegue en vLLM mediante `compressed-tensors`.
- Harness de cuantizacion de IteraCompute para reproducir el pipeline NVFP4/MXFP4/FP8, segun la documentacion del autor.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, audio ni decodificacion especulativa.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de productos junto con texto y responder en conversaciones multi-turno en ingles y chino, manteniendo el codificador de vision en BF16 para no degradar la percepcion visual.
- Analisis de documentos con imagenes: extraccion y resumen de informacion de diagramas, graficos o facturas escaneadas en flujos de back office, desplegando el modelo en una unica GPU de 24 GB por instancia.
- Asistente local de escritorio: integracion como backend en un asistente local-first (por ejemplo, el cliente IteraBot del propio autor) que requiere ejecucion sin salida a la nube y con ventana de memoria reducida.
- Razonamiento asistido en entornos con presupuesto de VRAM: uso como modelo de razonamiento en una RTX 4090 de 24 GB para tareas de analisis y planificacion, donde un 27B en BF16 no cabria.
- Servicio de inferencia en vLLM: despliegue mediante el motor de vLLM con soporte `compressed-tensors` para atender peticiones concurrentes sobre una flota de GPUs de consumo o de datacenter con mayor densidad por tarjeta.
- Prototipado e investigacion multimodal: evaluacion de tecnicas de cuantizacion NVFP4 con un modelo 27B real y medicion de impacto en calidad frente a BF16 usando la revision fijada como referencia.
- Clasificacion y moderacion de contenido visual: procesamiento por lotes de imagenes con etiquetas textuales en un pipeline offline, aprovechando el menor consumo de memoria por replica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` de la model card declara una entrada para Arete-27B-NVFP4 con una lista de resultados vacia. El unico dato cuantitativo publicado es la fidelidad de reconstruccion de pesos: SQNR medio de 20,461 dB (minimo 20,44 dB, RMSE equivalente del 9,48 %) medido sobre 1.984 tensores de salida frente a `NousResearch/Arete-27B@108f0afb`.

| Metrica | Upstream BF16 | IteraCompute NVFP4 |
|---|---|---|
| Huella del artefacto (medida) | 50,96 GiB | 18,39 GiB (-63,9 %, 5 shards) |
| Formato y escalado | bfloat16 nativo | NVFP4 de dos niveles (E2M1, grupo 16, escala FP8 E4M3 + escala global FP32, W4A16) |
| Matrices lineales cuantizadas | Ninguna | 400 matrices del LLM (12,74 GiB empaquetados) |
| Modulos protegidos en BF16 | Modelo completo | 5,64 GiB (vision, puertas DeltaNet, `embed_tokens`, `lm_head`, normas) |
| SQNR de reconstruccion de pesos | Referencia | 20,461 dB de media (min 20,44 dB, RMSE eq. 9,48 %) |
| GPU minima objetivo | 2x32 GB / 80 GB | 1x24 GB RTX 4090 / 32 GB RTX 5090 (W4A16 / Marlin en Blackwell) |

## Requisitos de hardware

- VRAM estimada para pesos: 18,39 GiB en el artefacto NVFP4; con overhead de runtime (KV cache, buffers, escalas) el objetivo practico es una GPU de 24 GB o superior.
- GPU recomendadas: RTX 4090 de 24 GB y RTX 5090 de 32 GB como destino principal segun el autor; tambien H100, A100 de 40/80 GB o L40S para mayor holgura y concurrencia.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB); en tarjetas de 16 GB no cabria por la huella de pesos.
- Opciones de despliegue: vLLM con soporte `compressed-tensors` (via indicada, con kernels Marlin para W4A16 en Blackwell), y `transformers` para carga directa. No se menciona compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor recomienda validar el rendimiento de extremo a extremo en el runtime objetivo (vLLM / transformers) porque la unica metrica publicada es la reconstruccion de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-NVFP4 (esta ficha) | 27B | No disponible | NVFP4 W4A16 (`compressed-tensors`), safetensors, 18,39 GiB | Apache 2.0 | Hugging Face, vLLM, transformers |
| NousResearch/Arete-27B (upstream) | 27B | No disponible | BF16 nativo, 50,96 GiB | Apache 2.0 | Hugging Face, transformers |
| IteraCompute/Arete-27B-MXFP4 | 27B | No disponible | OCP MXFP4 (`compressed-tensors`) | Apache 2.0 | Hugging Face, vLLM |
| Otros modelos Qwen3.5 de ~27B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La metrica SQNR de 20,461 dB mide solo la reconstruccion de pesos frente al BF16 fijado en la revision `108f0afb`; no informa de la calidad final en razonamiento multimodal, que el propio autor recomienda validar en el runtime de servicio.
- Riesgo de degradacion por cuantizacion a 4 bits (W4A16) en tareas sensibles a la precision numerica; el codificador de vision y las puertas DeltaNet se protegen en BF16, pero las 400 matrices del LLM si estan cuantizadas en E2M1.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de fidelidad, benchmarks de verdad factual ni pruebas de regresion frente al upstream.
- Cobertura linguistica limitada oficialmente a ingles y chino; el comportamiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin consultar la model card del upstream.
- Requiere kernels y runtime compatibles con `compressed-tensors` NVFP4; no se documenta soporte en llama.cpp, Ollama o TGI, y el rendimiento optimo depende de Soporte Blackwell/Marlin.
- Licencia Apache 2.0 heredada del upstream: permisiva para uso comercial, pero conviene reverificar los terminos del modelo base `NousResearch/Arete-27B`.
- Los enlaces de la model card apuntan a servicios comerciales de IteraCompute (API de pago con una tasa de servicio del 8 % en recargas, segun la propia model card); no son necesarios para usar los pesos.
- Recuento de parametros no verificado y repo con 0 descargas y 1 like en el momento de la consulta: no hay validacion comunitaria independiente del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Arete-27B-NVFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Revision upstream fijada: https://huggingface.co/NousResearch/Arete-27B/tree/108f0afbdcfaa1ceeda4a635004304dfff6d4da2
- Edicion MXFP4 del mismo autor: https://huggingface.co/IteraCompute/Arete-27B-MXFP4
- Perfil de IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Repositorio de `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- Plataforma de IteraCompute: https://iteracompute.com/
- Catalogo de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
- Prueba gratuita de la API de IteraCompute: https://iteracompute.com/free/
- Documentacion de la API: https://iteracompute.com/docs.html
- Subencargados de tratamiento de IteraCompute: https://platform.iteracompute.com/subprocessors/
