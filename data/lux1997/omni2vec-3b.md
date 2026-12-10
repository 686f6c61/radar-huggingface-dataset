# Lux1997/Omni2Vec-3B

## Resumen

Omni2Vec-3B es un modelo de embeddings multimodales desarrollado por Lux1997 que proyecta texto, imagenes, paginas de documentos, audio y video a un espacio vectorial compartido de 2.048 dimensiones, permitiendo busqueda y recuperacion entre modalidades mediante similitud coseno. El modelo se construye sobre el backbone Qwen2.5-Omni-3B (concretamente el componente Thinker) y se distribuye con la licencia Apache 2.0, lo que facilita su adopcion en entornos comerciales.

La propuesta principal es unificar la recuperacion multimodal en un unico encoder: en lugar de mantener pipelines separados para busqueda de texto, imagenes o audio, Omni2Vec-3B genera embeddings comparables entre si. Esto simplifica arquitecturas de RAG y sistemas de busqueda empresarial que deben indexar documentos heterogeneos.

El modelo tiene 4.703.464.448 parametros segun los pesos en safetensors (el repositorio ocupa 9,4 GB), un limite de inferencia de 4.096 posiciones incluyendo texto y medios, y pooling de media sobre posiciones no rellenas con normalizacion L2. Es relevante por su enfoque de recuperacion multimodal unificada en un tamano contenido, aunque cuenta con adopcion temprana limitada (27 descargas y 2 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen2.5-Omni-3B, componente Thinker) con adaptador de embeddings fusionado |
| Parametros totales | 4.703.464.448 |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 posiciones (texto y medios combinados) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Dimension de embedding | 2.048 |
| Pooling | Media sobre posiciones no rellenas + normalizacion L2 |
| Pipeline | feature-extraction |
| Tamano del repositorio | 9,4 GB |

## Arquitectura y entrenamiento

Omni2Vec-3B reutiliza el Thinker de Qwen2.5-Omni-3B como encoder y anade un adaptador que se fusiona en los pesos finales, de modo que el modelo se carga directamente con Transformers mediante la clase `Qwen2_5OmniThinkerForConditionalGeneration`. La salida se obtiene tomando el ultimo estado oculto, aplicando pooling de media ponderado por la mascara de atencion y normalizando L2, lo que produce embeddings de forma `(batch_size, 2048)` listos para similitud coseno. La inferencia usa atencion SDPA y se ejecuta en bfloat16 cuando hay soporte en GPU.

El procesamiento multimodal emplea el procesador de Qwen2.5-Omni: imagenes con un rango de pixeles entre 3.136 y 1.003.520, video muestreado a ocho fotogramas con el mismo presupuesto de pixeles (dividido entre ocho para video) y audio mono a 16 kHz con longitud maxima de 2.048.000 muestras. El modelo rechaza entradas que superen las 4.096 posiciones. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de embeddings multimodales para texto, imagenes, paginas de documentos, audio y video en un espacio compartido de 2.048 dimensiones.
- Recuperacion cross-modal: consultas textuales pueden recuperar imagenes, audio o video, y viceversa, mediante similitud coseno.
- Busqueda de documentos por imagen de pagina, util para indexar PDFs escaneados sin OCR previo.
- Recuperacion de audio por descripcion textual (por ejemplo, localizar una grabacion de un perro ladrando).
- Recuperacion de video mediante muestreo de ocho fotogramas por clip.
- Soporte de instrucciones de tarea en la consulta (por ejemplo, "Retrieve a passage that answers the question: ..."), lo que permite adaptar el embedding al tipo de busqueda.
- Capacidad de feature extraction para pipelines de RAG y sistemas de recomendacion.
- No se documenta soporte de tool calling, agentes ni modo thinking en la informacion disponible; el modelo esta orientado exclusivamente a generar embeddings, no a generar texto.

## Casos de uso

- Busqueda empresarial multimodal: indexar documentos escaneados, imagenes y audio en un unico indice vectorial de 2.048 dimensiones, de modo que una consulta textual recupere resultados de cualquier modalidad sin mantener pipelines separados por tipo de contenido.
- RAG sobre documentacion tecnica: convertir paginas de manuales en embeddings y recuperar las mas relevantes para una pregunta del usuario, aprovechando el limite de 4.096 posiciones para paginas densas.
- Moderacion y clasificacion de contenido audiovisual: generar embeddings de clips de audio o video y agrupar o filtrar por similitud con ejemplos etiquetados previamente.
- Deduplicacion de activos multimedia: comparar embeddings de imagenes o audio para detectar copias, versiones o contenido casi identico en un repositorio de medios.
- Busqueda en archivos de audio: localizar grabaciones por descripcion semantica (llamadas de atencion al cliente, notas de voz, podcasts) sin transcripcion previa.
- Sistemas de recomendacion cross-modal: recomendar imagenes o videos a partir del historial textual de un usuario, usando el espacio vectorial comun para calcular afinidad.
- Indexacion de videotecas: muestrear ocho fotogramas por clip, generar un embedding por video y permitir busqueda semantica sobre el catalogo con consultas en lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,4 GB solo para pesos, mas memoria para activaciones y el procesador multimodal; se recomienda un minimo de 16 GB de VRAM para entradas de texto y algo mas para imagenes o video de alta resolucion.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia comoda en bfloat16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB); en GPUs de 16 GB puede requerir cuantizacion, aunque la model card no documenta formatos cuantizados.
- Opciones de despliegue: Transformers con `Qwen2_5OmniThinkerForConditionalGeneration` y atencion SDPA es la via documentada; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Dependencias: Python 3.11, torch 2.9.1, torchvision 0.24.1, transformers 4.52.3, Pillow, librosa, soundfile y decord 0.6.0 para video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni2Vec-3B | 4.703.464.448 | 4.096 posiciones | Texto, imagen, documento, audio, video | Apache 2.0 | Hugging Face (27 descargas) |
| Qwen2.5-Omni-3B (base) | no disponible en la informacion | no disponible | Texto, imagen, audio, video (generacion) | Apache 2.0 | Hugging Face |
| Alternativas de embeddings multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento ni de modelos comparables de la misma categoria, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Limite estricto de 4.096 posiciones por entrada, incluyendo texto y medios; el codigo de ejemplo lanza un error si se supera, lo que obliga a truncar o dividir documentos largos.
- El video se procesa solo con ocho fotogramas y sin audio (`use_audio_in_video: False`), lo que puede perder informacion temporal o sonora relevante.
- No se documentan los idiomas soportados; el comportamiento multilingue es incierto y depende del backbone Qwen2.5-Omni.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que la calidad de recuperacion no esta validada de forma independiente.
- Adopcion muy temprana (27 descargas, 2 likes), lo que implica poca validacion comunitaria y riesgo de bugs no detectados.
- Al ser un modelo de embeddings, no genera texto ni soporta tool calling; no debe usarse como sustituto de un LLM generativo.
- Riesgo de sesgos heredados del backbone Qwen2.5-Omni-3B y de los datos de entrenamiento del adaptador, no documentados.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-Omni-3B por si imponen requisitos adicionales.
- La cuantizacion no esta documentada, lo que limita el despliegue en hardware con poca VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Lux1997/Omni2Vec-3B
- Codigo de entrenamiento y evaluacion: https://github.com/EIT-NLP/Omni2Vec
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- Paper referenciado en tags: arxiv:2612.09747 (no verificado en la informacion disponible)
