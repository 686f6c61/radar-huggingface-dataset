# axiomorph-research/Axiomorph-Arctic-Embed-99M-v1

## Resumen

Axiomorph-Arctic-Embed-99M-v1 es un modelo de embeddings densos de texto en ingles desarrollado por axiomorph-research, derivado mediante adaptacion del modelo Snowflake/snowflake-arctic-embed-m-v1.5. Con aproximadamente 98,56 millones de parametros, se posiciona como una alternativa compacta (por debajo de los 100M) para tareas de recuperacion de informacion, similitud semantica y clasificacion de texto.

El modelo mantiene representaciones de salida de 768 dimensiones y compatibilidad completa con BertModel y sentence-transformers sin necesidad de codigo personalizado (trust_remote_code=False). Su relevancia radica en ofrecer un equilibrio entre rendimiento y eficiencia: en la evaluacion oficial MTEB(eng, v2) con 41 tareas obtiene una media de tarea de 60,99, muy cercana al modelo base de 108,89M de parametros (61,29), con una reduccion de aproximadamente un 9,5% en parametros.

La verificacion de procedencia indica una separacion causal estricta: los datos de calibracion y adaptacion provienen exclusivamente de corpus publicos genericos en ingles (WikiText-2 train y MultiNLI train premises), sin solapamiento con tareas o splits de evaluacion de MTEB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) |
| Parametros totales | 99.153.600 (metadatos Hub); 98.563.008 (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura BERT de tipo encoder, heredada de Snowflake/snowflake-arctic-embed-m-v1.5, con salida de embeddings densos de 768 dimensiones. No utiliza kernels personalizados ni envoltorios dispersos, lo que garantiza compatibilidad directa con transformers.AutoModel y sentence_transformers.SentenceTransformer (trust_remote_code=False), con paridad exacta de salida en safetensors.

La model card indica que la adaptacion se realizo con datos de calibracion y adaptacion extraidos estrictamente de corpus publicos genericos en ingles (WikiText-2 train y MultiNLI train premises), con separacion causal estricta respecto a cualquier tarea o split de evaluacion de MTEB. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO. Para recuperacion asimetrica, se recomienda usar el prompt de consulta estandar del modelo base: "Represent this sentence for searching relevant passages: ".

## Capacidades

- Generacion de embeddings densos de texto en ingles con 768 dimensiones.
- Similitud semantica entre frases y recuperacion de pasajes (retrieval).
- Clasificacion de texto y pair classification.
- Clustering y reranking de documentos.
- Evaluacion de similitud textual (STS) y resumen (summarization) segun las categorias de MTEB.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- Capacidades multilingues limitadas al ingles (language: en).
- Capacidad especial: modelo compacto sub-100M con salida densa estandar y sin dependencias de codigo personalizado.

## Casos de uso

- Busqueda semantica en documentacion tecnica: el modelo genera embeddings de 768 dimensiones que permiten indexar y recuperar pasajes relevantes en bases vectoriales, con la ventaja de un tamano reducido que abarata el almacenamiento y la latencia de inferencia.
- Reranking en pipelines RAG: dado un conjunto de candidatos recuperados por un retriever inicial, el modelo puntua la relevancia de cada pasaje frente a la consulta (categoria Reranking de MTEB con 46,77) para refinar el orden antes de pasarlo al LLM.
- Clasificacion de tickets o correos: los embeddings pueden alimentar un clasificador ligero (regresion logistica o SVM) para categorizar incidencias de soporte, aprovechando la categoria Classification (70,18 en MTEB).
- Deduplicacion y agrupacion de contenidos: el clustering de documentos (44,51 en MTEB) permite agrupar noticias, articulos o registros similares en pipelines de ingesta de datos.
- Motores de recomendacion basados en similitud textual: el modelo compara descripciones de productos o perfiles con consultas de usuario para generar recomendaciones por similitud coseno.
- Evaluacion de calidad de respuestas: en sistemas de QA, el modelo mide la similitud semantica entre respuesta generada y referencia, util como metrica automatica en pipelines de evaluacion.
- Filtrado de pares de frases en anotacion de datos: la categoria PairClassification (77,88) permite detectar pares duplicados o contradictorios en conjuntos de datos de entrenamiento.

## Benchmarks y rendimiento

Evaluacion oficial con el harness mteb en MTEB(eng, v2) (41 tareas):

| Metrica / Categoria | Axiomorph-Arctic-Embed-99M-v1 (98,56M) | Snowflake/snowflake-arctic-embed-m-v1.5 (108,89M) |
|---|---|---|
| Mean (Task) | 60,99 | 61,29 |
| Mean (Type) | 56,86 | 57,29 |
| Classification | 70,18 | 70,49 |
| Clustering | 44,51 | 44,70 |
| PairClassification | 77,88 | 78,27 |
| Reranking | 46,77 | 47,24 |
| Retrieval | 56,97 | 58,01 |
| STS | 73,05 | 72,46 |
| Summarization | 28,67 | 29,87 |

El modelo iguala o supera ligeramente al modelo base en STS (73,05 frente a 72,46) y queda entre 0,2 y 1,3 puntos por debajo en el resto de categorias, con una perdida media de 0,30 puntos en Mean (Task).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (tamano del repo), alrededor de 0,2 GB en fp16/bf16 y menos de 0,1 GB en cuantizacion de 8 bits. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 4090, RTX 3090, RTX 3060, T4, A100, H100 y tambien en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer moderna y tambien en CPU con latencia aceptable para lotes pequenos.
- Opciones de despliegue: sentence-transformers, transformers (AutoModel), text-embeddings-inference (tag text-embeddings-inference), endpoints compatibles del Hub. No se menciona soporte explicito de llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB(eng, v2) Mean (Task) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-Arctic-Embed-99M-v1 | 98,56M | no disponible | 60,99 | Apache-2.0 | Hugging Face |
| Snowflake/snowflake-arctic-embed-m-v1.5 | 108,89M | no disponible | 61,29 | Apache-2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion disponible es frente al modelo base Snowflake/snowflake-arctic-embed-m-v1.5, del que deriva. No se proporcionan datos de otros modelos de la misma categoria (por ejemplo, otros embeddings compactos sub-100M) en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles (language: en); su uso en otros idiomas no esta garantizado ni evaluado.
- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La longitud de contexto no esta especificada en la informacion disponible; conviene consultar la configuracion del modelo base antes de usarlo con textos largos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes espurias en dominios muy alejados de los datos de entrenamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo BERT entrenado en corpus web en ingles, es previsible que herede sesgos de dichos datos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; se mantiene la licencia del modelo base.
- Caveat para produccion: la model card reporta 98.563.008 parametros mientras que los metadatos del Hub indican 99.153.600; conviene verificar el conteo real antes de dimensionar despliegues.
- El modelo tiene muy pocas descargas (50) y 0 likes en el momento de la consulta, lo que sugiere una adopcion limitada y poca validacion comunitaria.
- La evaluacion se limita a MTEB(eng, v2); no hay datos de rendimiento en dominios especializados (legal, medico, codigo).

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Arctic-Embed-99M-v1
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v1.5
- Repositorio de benchmarks: https://github.com/axiomorph-research/benchmarks
- MTEB benchmark: https://github.com/embeddings-benchmark/mteb
- Contacto de evaluacion: evals@axiomorph-research.org
