# geudrik/Qwen3-Embedding-4B-FP8-Dynamic

## Resumen

Qwen3-Embedding-4B-FP8-Dynamic es una cuantizacion W8A8 en FP8 dinamico del modelo de embeddings Qwen/Qwen3-Embedding-4B, desarrollado por el usuario geudrik. El modelo base es un transformer denso de aproximadamente 4.020 millones de parametros (4.021.774.336 segun safetensors) orientado a la generacion de representaciones vectoriales de texto (feature-extraction). Esta version cuantizada se ha construido sin datos de calibracion ("data-free") a partir del checkpoint oficial en BF16, pensada para servir en GPUs NVIDIA Blackwell (SM120) y Hopper con vLLM.

La relevancia de esta ficha reside en su enfoque practico: el autor documenta por que eligio FP8_DYNAMIC frente a NVFP4 W4A4. Segun su model card, la cuantizacion NVFP4 en produccion sobre Blackwell SM120 con vLLM v0.34.0 producia embeddings no deterministas entre lotes concurrentes y reinicios de contenedor, con una similitud coseno minima de 0.9458 bajo carga concurrente C=12 frente a ejecuciones aisladas. La version FP8 mantiene una similitud coseno media de 0.9965 (0.9939 minima) respecto al modelo base BF16, con repetibilidad exacta entre lotes y reinicios.

El checkpoint ocupa 4.11 GiB (4.41 GB) en disco y conserva la configuracion de pooling de ultimo token, la metadata de SentenceTransformers y el soporte Matryoshka, lo que permite generar embeddings con dimensiones reducidas (desde 128 hasta 2560) sin reentrenar. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo de embeddings, pooling de ultimo token) |
| Parametros totales | 4.021.774.336 (aprox. 4,02 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (segun `--max-model-len 32768` en la configuracion de servicio) |
| Tipos de cuantizacion | FP8 dinamico W8A8 (compressed-tensors), generado con llm-compressor; el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible (la model card menciona texto en frances y japones en su suite interna, pero no declara una lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen3-Embedding-4B es un transformer denso de la familia Qwen3, configurado para extraccion de caracteristicas con pooling de ultimo token. Esta version cuantizada mantiene la arquitectura intacta: no se ha reentrenado ni ajustado, solo se han cuantizado los pesos y las activaciones a FP8 en modo dinamico (W8A8). La cuantizacion se realizo sin datos de calibracion ("data-free") directamente desde el checkpoint BF16 oficial, usando la libreria llm-compressor y el formato compressed-tensors.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esa informacion corresponde a la documentacion oficial de Qwen y no se reproduce aqui. La innovacion tecnica destacable de esta version es la eleccion de FP8_DYNAMIC sobre NVFP4 por motivos de determinismo y fidelidad numerica: segun el autor, el autotuner de FlashInfer para GEMM en FP4 seleccionaba tacticas CUTLASS distintas por tamano de lote y por arranque, lo que introducia deriva en los embeddings. Con FP8 y el modo batch-invariant de vLLM se elimina esa variabilidad, logrando una similitud coseno de 1.00000000 entre lotes y reinicios bajo modo batch-invariant. El modelo conserva la configuracion Matryoshka (`is_matryoshka: true`), con paradas estandar en 128, 256, 512, 768, 1024, 1536, 2048 y 2560 dimensiones.

## Capacidades

- Generacion de embeddings de texto para recuperacion, similitud semantica y clustering.
- Pooling de ultimo token con configuracion preservada en `1_Pooling/`, compatible con el endpoint `/v1/embeddings` de la API OpenAI en vLLM.
- Dimensiones Matryoshka: permite solicitar vectores de 128 a 2560 dimensiones por peticion, con paradas estandar en 128, 256, 512, 768, 1024, 1536, 2048 y 2560.
- Soporte multilingue parcial segun la suite interna del autor (incluye textos en frances y japones), aunque no se declara una lista oficial de idiomas.
- Compatibilidad con text-embeddings-inference y endpoints compatibles con OpenAI.
- Determinismo entre lotes concurrentes y reinicios de contenedor cuando se activa `VLLM_BATCH_INVARIANT=1` con `--attention-backend FLASH_ATTN`.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso; su funcion es exclusivamente la extraccion de caracteristicas.

## Casos de uso

- Busqueda semantica en produccion: el modelo genera embeddings de hasta 2560 dimensiones con contexto de 32.768 tokens, adecuado para indexar documentos largos y consultas en un motor vectorial. La repetibilidad exacta entre reinicios evita que los indices queden inconsistentes tras despliegues.
- Sistemas RAG (retrieval-augmented generation): como codificador de recuperacion, permite vectorizar fragmentos de documentacion tecnica, codigo y JSON, tal como valida la suite interna del autor con textos de hasta 2,2k tokens.
- Deduplicacion y deteccion de near-duplicates: la similitud coseno estable entre lotes concurrentes permite comparar embeddings generados en momentos distintos sin deriva, util para pipelines de limpieza de datos.
- Clustering y clasificacion de tickets de soporte: con dimensiones Matryoshka reducidas (por ejemplo 512 o 1024) se abarata el almacenamiento y el calculo de distancias en grandes volumenes de tickets.
- Recomendacion basada en contenido: vectorizar descripciones de productos o articulos y calcular similitud para sugerencias, aprovechando el contexto largo para descripciones extensas.
- Moderacion y analisis de logs: la suite del autor incluye fragmentos de logs y JSON, por lo que el modelo puede agrupar o detectar patrones en trazas y registros estructurados.
- Recuperacion multilingue: aunque la lista oficial de idiomas no esta disponible, la validacion interna con frances y japones sugiere uso en busquedas que mezclan idiomas, siempre que se valide empiricamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MTEB, BEIR) en la informacion disponible. La model card aporta resultados de una suite interna de cualificacion (24 textos diversos de hasta ~2,2k tokens) medida como similitud coseno frente al modelo base BF16, ejecutada en una NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GiB) con vLLM v0.34.0:

| Variante | Dimensiones | Coseno minimo vs BF16 | Coseno medio vs BF16 | Memoria GPU total |
|---|---|---|---|---|
| FP8_DYNAMIC (esta version) | 2560 | 0.9939 | 0.9965 | 10,6 GiB (incluye 5 GiB de KV cache) |
| FP8_DYNAMIC (esta version) | 1024 (Matryoshka) | 0.9942 | 0.9966 | 10,6 GiB |
| NVFP4 batch-invariant | 2560 | 0.9406 | 0.9548 | 9,6 GiB |
| NVFP4 batch-invariant | 1024 (Matryoshka) | 0.9395 | 0.9561 | 9,6 GiB |
| NVFP4 por defecto, C=12 concurrente | 2560 | 0.9458 | no disponible | no disponible |
| NVFP4 por defecto, tras reinicio | 2560 | 0.9683 | no disponible | no disponible |

La model card tambien indica que FP8_DYNAMIC con modo batch-invariant alcanza una similitud coseno de 1.00000000 entre lotes y entre reinicios, y que sin ese modo se observaba una deriva L2 entre reinicios de 1,2e-4 que el modo batch-invariant reduce a 0.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,6 GiB en total con una KV cache de 5 GiB (5.368.709.120 bytes), segun la medicion del autor en RTX PRO 6000.
- GPU recomendadas: NVIDIA Blackwell (SM120) como RTX 5090 o RTX PRO 6000, y GPUs Hopper; el autor cita explicitamente RTX 5090 (32 GiB) y RTX PRO 6000 (96 GiB).
- Cabe en GPU de consumo: si, en RTX 5090 con `--gpu-memory-utilization` en torno a 0,34; en RTX PRO 6000 el autor uso aproximadamente 0,14.
- Opciones de despliegue: vLLM v0.34.0 (configuracion documentada con `--runner pooling --convert embed`), text-embeddings-inference y transformers; tambien es compatible con endpoints de la API OpenAI.
- Flags recomendados: `VLLM_BATCH_INVARIANT=1`, `--attention-backend FLASH_ATTN` y `--disable-flashinfer-autotune` para determinismo y para evitar un warmup de autotune de 10 a 20 segundos que no se utiliza.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| geudrik/Qwen3-Embedding-4B-FP8-Dynamic | 4,02 B | 32.768 | FP8 W8A8 dinamico | Apache 2.0 | Fidelidad coseno 0.9965 media vs BF16; determinista con batch-invariant |
| ironbcc/Qwen3-Embedding-4B-NVFP4 | 4,02 B (base) | no disponible | NVFP4 W4A4 | no disponible | Coseno 0.9548 media vs BF16 en modo batch-invariant; deriva entre lotes y reinicios sin el modo |
| Qwen/Qwen3-Embedding-4B (BF16) | 4,02 B | 32.768 | BF16 | Apache 2.0 | Referencia de fidelidad; mayor huella de memoria que la version FP8 |

## Limitaciones y advertencias

- La cuantizacion FP8 introduce una pequena perdida de fidelidad frente al BF16: coseno minimo de 0.9939 en 2560 dimensiones. Para aplicaciones donde la equivalencia exacta con el modelo base sea critica, conviene validar empiricamente.
- El determinismo entre lotes y reinicios solo se garantiza con `VLLM_BATCH_INVARIANT=1` y `--attention-backend FLASH_ATTN`; sin estos flags se observa una deriva L2 de 1,2e-4 entre reinicios.
- La suite de cualificacion del autor es interna (24 textos) y no sustituye a MTEB o BEIR; no hay evidencia publica de rendimiento en benchmarks estandar.
- No se declara una lista oficial de idiomas soportados; el soporte multilingue debe validarse por caso de uso.
- Riesgo de sesgo y alucinacion: no hay informacion especifica en la model card; al ser un modelo de embeddings, el riesgo se traslada a la recuperacion (sesgos en los vectores pueden afectar a la relevancia de los resultados).
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3-Embedding-4B por si hubiera condiciones adicionales.
- El modelo no es generativo: no debe emplearse para tareas de generacion de texto, razonamiento o tool calling.
- El checkpoint depende de vLLM v0.34.0 y de kernels CUTLASS para FP8; versiones distintas de vLLM pueden requerir ajustes de flags o no soportar el formato compressed-tensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geudrik/Qwen3-Embedding-4B-FP8-Dynamic
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Reranker emparejado del mismo autor: https://huggingface.co/geudrik/Qwen3-Reranker-4B-FP8-Dynamic
- Baseline NVFP4 de embeddings citado: https://huggingface.co/ironbcc/Qwen3-Embedding-4B-NVFP4
- Baseline NVFP4 de reranker citado: https://huggingface.co/throwerdopey0/Qwen3-Reranker-4B-seq-cls-NVFP4
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Libreria llm-compressor: https://github.com/vllm-project/llm-compressor
- Formato compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Text embeddings inference: https://github.com/huggingface/text-embeddings-inference
