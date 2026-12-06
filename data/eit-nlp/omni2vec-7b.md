# EIT-NLP/Omni2Vec-7B

## Resumen

Omni2Vec-7B es un modelo de embeddings multimodales desarrollado por EIT-NLP que proyecta texto, imagenes, paginas de documentos, audio y video a un espacio vectorial compartido de 3.584 dimensiones, permitiendo busqueda entre modalidades mediante similitud coseno. Se construye sobre el backbone Qwen2.5-Omni-7B (variante Thinker), del que hereda la torre de comprension multimodal, y se distribuye con el adaptador ya fusionado en los pesos, de modo que puede cargarse directamente con Transformers sin pasos adicionales de merge.

El modelo resuelve el problema de la recuperacion cross-modal con un unico encoder: en lugar de mantener indices separados para texto, imagenes o audio, permite indexar todos los contenidos en el mismo espacio y consultarlos con una sola representacion de query. Frente a los embeddings multimodales clasicos, que suelen limitarse a pares imagen-texto, Omni2Vec-7B anade audio y video (muestreado a ocho frames por clip), lo que lo hace util para pipelines de RAG que mezclan documentos escaneados, grabaciones y material audiovisual.

La relevancia actual del modelo radica en su enfoque unificado y su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales. Con 8.931.813.888 parametros totales (aproximadamente 8,9 mil millones), un limite de 4.096 posiciones por entrada y una dimension de embedding de 3.584, se posiciona como una alternativa de codigo abierto a los embeddings multimodales propietarios, a costa de un coste de inferencia notablemente superior al de los encoders de texto puros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen2.5-Omni-7B, variante Thinker) con adaptador de embeddings fusionado |
| Parametros totales | 8.931.813.888 (aproximadamente 8,9 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4.096 posiciones de entrada, incluyendo texto y contenido multimedia |
| Tipos de cuantizacion | no disponible (la model card solo documenta bfloat16 y float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Dimension de embedding | 3.584 |
| Pooling | Mean pooling sobre posiciones no de padding + normalizacion L2 |
| Tamano del repositorio | 17,9 GB |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

Omni2Vec-7B parte del backbone Qwen2.5-Omni-7B en su variante Thinker, la torre encargada de la comprension multimodal dentro de la familia Omni. Sobre esa base se anade un adaptador de proyeccion que se fusiona en los pesos finales, de forma que el checkpoint distribuido contiene ya el modelo completo listo para inferencia. La representacion final se obtiene aplicando mean pooling sobre los hidden states de la ultima capa, enmascarando las posiciones de padding, y normalizando el vector resultante con L2, de modo que el producto escalar entre dos embeddings equivale a la similitud coseno.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. Si se documenta el flujo de inferencia: las entradas se construyen con la plantilla de chat del procesador, las imagenes se limitan a un presupuesto de entre 3.136 y 1.003.520 pixeles, los videos se muestrean a ocho frames con `use_audio_in_video=False` y el audio se carga como waveform mono a 16 kHz con una longitud maxima de 2.048.000 muestras. El codigo de entrenamiento y evaluacion esta publicado en el repositorio de GitHub del autor.

## Capacidades

- Generacion de embeddings de texto de 3.584 dimensiones, normalizados y listos para busqueda por similitud coseno.
- Embeddings de imagenes y paginas de documentos escaneados, utiles para recuperacion visual de documentos.
- Embeddings de audio a partir de waveform mono a 16 kHz, con soporte para busqueda de contenido sonoro.
- Embeddings de video mediante muestreo de ocho frames por clip, procesando solo la parte visual.
- Espacio vectorial compartido entre todas las modalidades, lo que permite consultas cross-modales (por ejemplo, query de texto contra corpus de audio).
- Soporte de instrucciones de tarea en la query, que el modelo incorpora al embedding para orientar la recuperacion.
- Capacidad de procesar lotes con padding a la derecha y truncamiento a 2.048 tokens cuando la entrada es solo texto.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags del repositorio).

## Casos de uso

- Recuperacion aumentada por generacion (RAG) sobre corpus mixtos: se indexan una sola vez documentos de texto, paginas escaneadas y grabaciones, y las consultas se resuelven con un unico embedding contra el mismo indice, simplificando la arquitectura del pipeline.
- Busqueda documental en archivos corporativos: las paginas de PDF se convierten a imagen y se codifican como embeddings; una pregunta en lenguaje natural recupera las paginas relevantes sin necesidad de OCR previo.
- Busqueda en archivos audiovisuales: bibliotecas de video se indexan muestreando ocho frames por clip, permitiendo localizar escenas por descripcion textual.
- Recuperacion de contenido sonoro: grabaciones de llamadas, podcasts o notas de voz se indexan como waveforms y se consultan con texto, util para auditoria o compliance.
- Sistemas de recomendacion cross-modal: el embedding compartido permite medir similitud entre un producto descrito en texto y su material grafico o audiovisual asociado.
- Deduplicacion y agrupacion de activos multimedia: al proyectar imagenes, audio y video al mismo espacio, se pueden detectar duplicados o contenidos relacionados entre modalidades.
- Investigacion en recuperacion multimodal: el codigo de entrenamiento y evaluacion publicado facilita reproducir experimentos y comparar contra otros encoders multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 18 GB solo para los pesos (17,9 GB de repositorio), mas el estado de activaciones y el procesador multimodal, por lo que se recomienda un minimo de 24 GB.
- GPU recomendadas: A100 40 GB o H100 para lotes grandes y baja latencia; L40S o RTX 6000 Ada como alternativas de 48 GB; RTX 4090 (24 GB) puede servir para inferencia con lote pequeno en bfloat16.
- En GPUs consumer de 16 GB o menos no cabe en bfloat16 sin cuantizacion; la model card no documenta recetas de cuantizacion, por lo que habria que validar GGUF o AWQ de forma externa.
- Opciones de despliegue: Transformers con `Qwen2_5OmniThinkerForConditionalGeneration` y `attn_implementation="sdpa"`; el modelo es compatible con endpoints de Hugging Face. No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste por embedding es alto por el tamano del backbone y el procesamiento de frames y audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Modalidades | Licencia |
|---|---|---|---|---|---|
| Omni2Vec-7B | 8,9 mil millones | 4.096 posiciones | 3.584 | Texto, imagen, documento, audio, video | Apache 2.0 |
| Qwen2.5-Omni-7B (base) | 7 mil millones (aprox.) | no disponible | no aplica (modelo generativo) | Texto, imagen, audio, video | Apache 2.0 |
| Encoders de texto tipo BGE-M3 | no disponible | no disponible | no disponible | Texto | MIT (segun version) |

La comparativa con encoders multimodales especificos no esta disponible en la informacion proporcionada; los datos de las filas alternativas deben verificarse en sus respectivas model cards antes de usarse en produccion.

## Limitaciones y advertencias

- El limite de 4.096 posiciones incluye texto y contenido multimedia; entradas mas largas lanzan un error explicito en el codigo de ejemplo, por lo que hay que trocear documentos y clips.
- El video se procesa solo como frames visuales (`use_audio_in_video=False`); la pista de audio del video no se incorpora al embedding.
- No se documentan los idiomas soportados, por lo que el rendimiento multilingue es incierto y debe validarse empiricamente.
- Al ser un modelo de embeddings y no generativo, no produce respuestas: cualquier sistema RAG necesita un LLM generador adicional.
- Riesgo de alucinacion no aplica directamente al no generar texto, pero si existe riesgo de recuperaciones irrelevantes cuando la query no incluye instruccion de tarea; la model card recomienda anadirla.
- No se publican resultados de benchmarks, lo que dificulta estimar la calidad de recuperacion frente a alternativas antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-Omni-7B por si hubiera terminos adicionales.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.
- El coste de inferencia es elevado para un encoder de embeddings; conviene cachear los embeddings del corpus y reservar el calculo en linea solo para las queries.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIT-NLP/Omni2Vec-7B
- Codigo de entrenamiento y evaluacion: https://github.com/EIT-NLP/Omni2Vec
- Modelo base Qwen2.5-Omni-7B: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
