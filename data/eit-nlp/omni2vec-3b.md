# EIT-NLP/Omni2Vec-3B

## Resumen

Omni2Vec-3B es un modelo de embeddings multimodales desarrollado por EIT-NLP que proyecta texto, imagenes, paginas de documentos, audio y video en un unico espacio vectorial compartido de 2.048 dimensiones, lo que permite realizar busquedas de recuperacion por similitud coseno entre modalidades. Se construye sobre el backbone Qwen2.5-Omni-3B (concretamente el modulo Thinker) y se distribuye con los adaptadores ya fusionados en los pesos, de forma que se carga directamente con Transformers sin pasos adicionales de merge.

El modelo resuelve el problema de la recuperacion multimodal unificada: en lugar de mantener indices separados para texto, imagen o audio, un solo codificador genera vectores comparables entre si. Esto simplifica arquitecturas RAG y motores de busqueda que necesitan cruzar modalidades (por ejemplo, consultar con una pregunta de texto sobre un corpus de paginas escaneadas o de clips de audio).

Es relevante por su licencia Apache 2.0, su tamano contenido (4.700 millones de parametros en safetensors, repositorio de 9,4 GB) y su ventana de inferencia de 4.096 posiciones que incluye texto y contenido multimedia. El pooling es mean pooling sobre posiciones no de padding seguido de normalizacion L2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen2.5-Omni-3B, modulo Thinker) |
| Parametros totales | 4.703.464.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 posiciones de inferencia (texto y media combinados) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16/float32 en inferencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores fusionados, carga directa con Transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Omni-3B, un transformer multimodal con modulo Thinker que procesa texto, imagen, audio y video. Omni2Vec-3B reutiliza ese backbone como codificador y anade una cabeza de embedding con pooling de media sobre las posiciones no enmascaradas y normalizacion L2, produciendo vectores de 2.048 dimensiones. Los adaptadores de entrenamiento estan fusionados en los pesos finales, por lo que la carga se hace con `Qwen2_5OmniThinkerForConditionalGeneration` y `output_hidden_states=True`, tomando el ultimo estado oculto.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El codigo de entrenamiento y evaluacion esta publicado en el repositorio de GitHub del proyecto. La innovacion principal es la unificacion de modalidades en un espacio de 2.048 dimensiones con instrucciones de tarea en la consulta, lo que permite ajustar el comportamiento del retrieval mediante prefijos textuales.

## Capacidades

- Generacion de embeddings multimodales para texto, imagenes, paginas de documentos, audio y video en un espacio compartido de 2.048 dimensiones.
- Recuperacion por similitud coseno entre modalidades (texto a imagen, texto a audio, texto a video, imagen a texto, etc.).
- Soporte de instrucciones de tarea en la consulta para orientar el retrieval.
- Procesamiento de audio mono a 16 kHz con hasta 2.048.000 muestras.
- Procesamiento de video mediante muestreo de ocho frames por clip con un presupuesto total de 1.003.520 pixeles.
- Procesamiento de imagenes y paginas de documentos con rango de pixeles configurable (minimo 3.136, maximo 1.003.520).
- No es un modelo generativo: la salida es exclusivamente el vector de embedding normalizado.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Busqueda multimodal unificada: indexar un corpus heterogeneo (texto, imagenes, audio, video) una sola vez y consultar con cualquier modalidad, comparando vectores por producto escalar al estar normalizados.
- RAG sobre documentos escaneados: codificar paginas de PDF como imagenes y recuperar las relevantes ante una pregunta de texto, util en archivos historicos o facturas sin capa de texto.
- Recuperacion de audio por descripcion: indexar grabaciones y localizar clips por consulta textual (por ejemplo, "ladrido de perro") sin transcripcion previa.
- Busqueda en videotecas: muestrear ocho frames por clip y recuperar fragmentos relevantes ante consultas textuales, adecuado para archivos audiovisuales sin metadatos.
- Deduplicacion y clustering de contenido multimedia: calcular embeddings de grandes lotes y agrupar por similitud coseno para detectar duplicados o near-duplicates entre modalidades.
- Filtrado de seguridad de contenido: comparar embeddings de entradas de usuario contra un banco de ejemplos etiquetados para clasificar por proximidad semantica.
- Sistemas de recomendacion cross-modal: representar items de distinta naturaleza (imagen de producto, resena textual, audio promocional) en el mismo espacio para calcular afinidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,4 GB solo para pesos, mas overhead de activaciones; se recomienda un minimo de 12 GB para lotes pequenos.
- En float32 el requisito se duplica (unos 19 GB), por lo que conviene bfloat16 en GPU.
- GPU recomendadas: A100, H100 o L40S para produccion con lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) son viables para inferencia en bfloat16 con lotes moderados.
- Cabe en GPU de consumo de 24 GB; en tarjetas de 16 GB puede requerir cuantizacion, aunque el autor no documenta formatos cuantizados.
- Opciones de despliegue: Transformers con `attn_implementation="sdpa"` segun la model card; no se documenta soporte oficial de vLLM, llama.cpp, Ollama ni TGI para este checkpoint de embeddings.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni2Vec-3B | 4.703.464.448 | 4.096 posiciones | Texto, imagen, audio, video | Apache 2.0 | Hugging Face (EIT-NLP) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El limite de 4.096 posiciones incluye texto y contenido multimedia; entradas mas largas lanzan un error explicito y deben acortarse.
- El modelo no genera texto: cualquier uso que requiera generacion debe combinarse con otro modelo.
- No se documentan los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos en retrieval por proximidad semantica en el espacio vectorial.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones heredadas del backbone Qwen2.5-Omni-3B para uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa documentada.
- El procesamiento de video solo usa frames visuales, sin audio del video (`use_audio_in_video=False`).
- La fecha de creacion del repositorio (2026-12-06) es posterior a la de la mayoria de checkpoints de referencia; verificar la vigencia de dependencias fijadas (torch 2.9.1, transformers 4.52.3).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIT-NLP/Omni2Vec-3B
- Codigo de entrenamiento y evaluacion: https://github.com/EIT-NLP/Omni2Vec
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
