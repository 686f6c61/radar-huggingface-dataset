# ExclusiveMoviesOfficial/all-MiniLM-L6-v2

## Resumen

`ExclusiveMoviesOfficial/all-MiniLM-L6-v2` es una republicación del modelo de embeddings de frases `sentence-transformers/all-MiniLM-L6-v2`, publicada por EXCLUSIVE MOVIES LTD. No se trata de un modelo nuevo: según la propia model card, todos los ficheros de pesos y configuraciones son idénticos byte a byte a los del repositorio original (revisión `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`), verificado por sha256 el 9 de diciembre de 2026. La organización publicadora no ha entrenado, ajustado ni evaluado el modelo.

El modelo original es un encoder basado en BERT (MiniLM-L6-H384-uncased) que transforma frases y párrafos en vectores densos de 384 dimensiones, pensado para similitud semántica, búsqueda semántica y clustering. Con 22,7 millones de parámetros y una ventana de 256 word pieces (truncado por defecto), es una de las opciones más ligeras y extendidas para pipelines de recuperación de información en inglés.

Su relevancia práctica radica en que es un estándar de facto para embeddings rápidos en CPU y GPU de gama baja, con licencia Apache 2.0 y soporte en múltiples formatos (PyTorch, TensorFlow, ONNX, Rust, OpenVINO, safetensors). Esta réplica concreta tiene muy poca tracción (51 descargas, 0 likes) y no aporta nada técnico respecto al original, por lo que en producción conviene referenciar el repositorio de `sentence-transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM-L6-H384-uncased), 6 capas, dimensión oculta 384 |
| Parametros totales | 22.713.728 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 word pieces (truncado por defecto) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el repo declara variantes quantized del modelo base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow, ONNX, Rust, OpenVINO |
| Dimension de embedding | 384 |
| Pooling | Mean pooling sobre token embeddings con máscara de atención |
| Tamano del repo | 0,9 GB |
| Modelo base | nreimers/MiniLM-L6-H384-uncased |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo es un encoder BERT destilado (MiniLM) de 6 capas y 384 dimensiones ocultas, derivado de `nreimers/MiniLM-L6-H384-uncased`. Sobre esa base se aplicó un ajuste fino con objetivo contrastivo de aprendizaje autosupervisado sobre un conjunto de aproximadamente 1.000 millones de pares de frases: dada una frase, el modelo debe predecir cuál de un conjunto de frases muestreadas aleatoriamente era su pareja real en el dataset. Formalmente se calcula la similitud coseno entre todos los pares posibles del batch y se aplica entropía cruzada frente a los pares verdaderos.

El entrenamiento se realizó en 7 TPUs v3-8 en el marco de la "Community week using JAX/Flax for NLP & CV" de Hugging Face, dentro del proyecto "Train the Best Sentence Embedding Model Ever with 1B Training Pairs". Los datasets declarados incluyen s2orc, stackexchange_xml, ms_marco, gooaq, yahoo_answers_topics, code_search_net, search_qa, eli5, snli, multi_nli, wikihow, natural_questions, trivia_qa, sentence-compression, flickr30k-captions, altlex, simple-wiki, QQP, SPECTER, PAQ_pairs y WikiAnswers. No se documenta en la información disponible el uso de RLHF ni DPO.

## Capacidades

- Generación de embeddings de frases y párrafos cortos en un espacio vectorial denso de 384 dimensiones.
- Similitud semántica entre pares de textos mediante similitud coseno.
- Búsqueda semántica y recuperación de información (information retrieval).
- Clustering y agrupamiento de documentos por proximidad semántica.
- Feature extraction a nivel de token y de frase (pipeline `feature-extraction`).
- Soporte de múltiples runtimes: sentence-transformers, Hugging Face Transformers, ONNX, TensorFlow, Rust y OpenVINO.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es exclusivamente un encoder de texto.
- Capacidad multilingüe limitada: solo inglés.

## Casos de uso

- Búsqueda semántica en bases documentales: indexar documentos en inglés como vectores de 384 dimensiones y recuperar los más relevantes por similitud coseno frente a la consulta del usuario; su bajo coste computacional permite reindexar corpus grandes en CPU.
- Deduplicación y clustering de contenidos: agrupar noticias, tickets o reseñas semánticamente equivalentes calculando distancias entre embeddings, útil para detectar duplicados o temas recurrentes en atención al cliente.
- Sistemas de recomendación basados en texto: generar embeddings de descripciones de productos o artículos y recomendar elementos con vecinos más cercanos en el espacio vectorial.
- Filtrado previo en pipelines RAG: usar el modelo como recuperador rápido de primera etapa (retrieval) antes de un reranker más pesado, reduciendo el coste de búsqueda en corpus de hasta cientos de miles de fragmentos.
- Moderación y clasificación zero-shot por similitud: comparar el embedding de un mensaje con embeddings de prototipos de categorías (spam, queja, consulta) para enrutar tickets sin entrenar un clasificador específico.
- Búsqueda de código y documentación técnica: el entrenamiento incluye code_search_net y stackexchange_xml, por lo que puede emplearse para localizar fragmentos de documentación o preguntas relacionadas con una descripción en inglés.
- Clasificación de intenciones en asistentes conversacionales: mapear la consulta del usuario al embedding de intención más cercano en un conjunto predefinido, con latencia muy baja en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta réplica no incluye métricas propias y remite a las afirmaciones del repositorio original `sentence-transformers/all-MiniLM-L6-v2`, que no se reproducen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (22,7 M de parámetros, unos 91 MB de pesos) y del orden de 100-200 MB en fp16/bf16; el pico real depende del tamaño de batch y de la longitud de secuencia (máximo 256 tokens).
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo está pensado para ejecutarse incluso en CPU. En GPU, una RTX 3060 o superior ya ofrece throughput muy alto por su reducido tamaño.
- Cabe holgadamente en cualquier GPU consumer (GTX 1650, RTX 2060, RTX 4090, etc.) y en entornos sin GPU.
- Opciones de despliegue: sentence-transformers, Hugging Face Transformers, text-embeddings-inference (TEI), ONNX Runtime, OpenVINO, Rust (candle/rust-bert) y TensorFlow. No se documenta soporte específico de vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera del orden de milisegundos por frase en CPU y miles de frases por segundo en GPU con batches grandes, pero no hay cifras publicadas que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Idiomas | Licencia |
|---|---|---|---|---|---|
| ExclusiveMoviesOfficial/all-MiniLM-L6-v2 (esta réplica) | 22,7 M | 256 tokens | 384 | Ingles | Apache 2.0 |
| sentence-transformers/all-MiniLM-L6-v2 (original) | 22,7 M | 256 tokens | 384 | Ingles | Apache 2.0 |
| sentence-transformers/all-MiniLM-L12-v2 | 33,4 M | 256 tokens | 384 | Ingles | Apache 2.0 |
| sentence-transformers/paraphrase-MiniLM-L6-v2 | 22,7 M | 256 tokens | 384 | Ingles | Apache 2.0 |

La réplica es técnicamente idéntica al original en pesos y configuración, con la única diferencia de que el repositorio original tiene mucha más tracción, mantenimiento y documentación. `all-MiniLM-L12-v2` duplica el número de capas (12 frente a 6) a cambio de mayor coste de inferencia y, según la documentación pública del proyecto, mejor calidad en algunas tareas; `paraphrase-MiniLM-L6-v2` está orientado específicamente a detección de paráfrasis. No se dispone de datos de benchmarks en la información proporcionada para cuantificar diferencias de rendimiento entre ellos.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está garantizado.
- El texto de entrada se trunca a 256 word pieces por defecto, por lo que documentos largos pierden información si no se fragmentan previamente.
- Riesgo de alucinación no aplica en sentido generativo (es un encoder), pero sí existe riesgo de recuperaciones semánticamente plausibles y factualmente incorrectas en tareas de búsqueda.
- Sesgos conocidos: al entrenarse sobre datasets web en inglés (foros, Wikipedia, Stack Exchange, etc.), puede heredar sesgos de esos corpus; la información disponible no detalla evaluaciones de sesgo.
- Es una réplica no oficial publicada por un tercero (EXCLUSIVE MOVIES LTD.) sin mantenimiento ni evaluación propia; para producción se recomienda usar el repositorio original de `sentence-transformers`.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento del modelo original si el caso de uso es sensible.
- No es un modelo generativo: no puede responder preguntas ni mantener conversaciones; solo produce embeddings.
- El repositorio tiene muy poca actividad (51 descargas, 0 likes) y podría desaparecer o quedar sin actualizar.

## Enlaces

- Hugging Face (esta réplica): https://huggingface.co/ExclusiveMoviesOfficial/all-MiniLM-L6-v2
- Repositorio original: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo base: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Documentación de Sentence-Transformers: https://www.sbert.net
- Paper MiniLM (arXiv:2002.10957, referenciado en tags como arxiv:1904.06472 y relacionados): https://arxiv.org/abs/1904.06472
- Hilo del proyecto de entrenamiento: https://discuss.huggingface.co/t/train-the-best-sentence-embedding-model-ever-with-1b-training-pairs/7354
- Hilo de la community week JAX/Flax: https://discuss.huggingface.co/t/open-to-the-community-community-week-using-jax-flax-for-nlp-cv/7104
