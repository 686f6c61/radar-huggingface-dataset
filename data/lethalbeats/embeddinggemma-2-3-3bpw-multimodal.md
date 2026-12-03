# lethalbeats/embeddinggemma-2-3.3bpw-multimodal

## Resumen

EmbeddingGemma-2 Multimodal 3.3 BPW es una cuantizacion post-entrenamiento del modelo de embeddings `google/embeddinggemma-2`, publicada por el usuario lethalbeats en Hugging Face. El modelo original es un encoder multimodal de Google que proyecta texto, imagen/video y audio en un espacio de embeddings compartido de 768 dimensiones, con similitud coseno. Esta version comprime el checkpoint completo hasta 294,27 MiB (3,32 bits por peso), lo que supone una reduccion del 79,27% frente al checkpoint en BF16 (1.419,78 MiB).

La innovacion principal de esta ficha no es el modelo base, sino la estrategia de cuantizacion y empaquetado: los pesos se dividen en tres shards safetensors verificados con SHA-256 (`core_text`, `tower_vision`, `tower_audio`), donde el backbone de texto permanece residente y las torres de vision y audio se descargan y cargan bajo demanda, pudiendo liberarse para recuperar memoria. Todas las combinaciones comparten el mismo backbone y proyeccion, de modo que los vectores codificados en modo solo texto coinciden con los de consultas multimodales sin necesidad de reindexar.

El modelo resuelve el problema de desplegar recuperacion multimodal en entornos con recursos limitados: CPU, GPUs de consumo o dispositivos edge. Con 744.371.488 parametros totales en el modelo completo, esta pensado para tareas de feature extraction (busqueda semantica, clustering, clasificacion zero-shot, routing de dominios) y no para generacion de texto. La licencia es Apache 2.0 y el repo ocupa 0,3 GB. Es relevante ahora porque demuestra que es posible mantener calidad de embeddings multimodal con una compresion de casi 5x respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder multimodal con backbone de texto compartido y torres de vision y audio (familia Gemma 2, segun el modelo base); detalles internos de capas no disponibles |
| Parametros totales | 744.371.488 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las evaluaciones usan limites de 256 y 512 tokens) |
| Tipos de cuantizacion | 3,32 BPW agregados; 3-bit QuaRot H64 + AWQ en capas lineales; embeddings de token 2-bit asimetricos g128; proyeccion DARE FP16; vision 3-bit + tabla posicional 4-bit g64; audio Conformer mixto 3,5-bit (4-bit g64 en atencion/convolucion, 3-bit en FFN) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards: `core_text.safetensors`, `tower_vision.safetensors`, `tower_audio.safetensors`) |
| Dimension de salida | 768 (vectores FP32, 3.072 bytes por vector) |
| Similitud | Coseno |
| Tamano del checkpoint | 294,27 MiB (3,3163 BPW); 4,82x menor que BF16 |
| Modelo base | google/embeddinggemma-2 |

## Arquitectura y entrenamiento

El modelo base es un encoder de embeddings de la familia Gemma 2 con tres modalidades: un backbone de texto (`core_text`), una torre de vision (`tower_vision`) y una torre de audio (`tower_audio`) basada en arquitectura Conformer. Las tres proyectan a un espacio comun de 768 dimensiones con similitud coseno, lo que permite comparar directamente texto, imagenes y audio entre si. Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento pura.

La cuantizacion combina tres tecnicas: escalado consciente de activaciones inspirado en AWQ (arXiv:2306.00978), rotacion de Walsh-Hadamard por bloques de 64 inspirada en QuaRot (arXiv:2404.00456) con centroides Gaussianos Lloyd-Max de 3 bits, y cirugia de proyeccion Top-K inspirada en DARE (arXiv:2311.03099). El shard de texto usa 3-bit QuaRot H64 + AWQ en capas lineales, embeddings de token 2-bit asimetricos g128 con recoleccion por filas y una proyeccion de embeddings DARE en FP16. La torre de vision usa 3-bit QuaRot H64 + AWQ, tabla de embeddings posicionales 4-bit asimetrica g64 y un vector opcional `mean_shift` de 1,5 KiB calibrado sobre 40 pares de Flickr8k. La torre de audio usa un Conformer mixto de 3,5 bits con proyecciones de atencion y convolucion 4-bit g64 y capas FFN 3-bit QuaRot H64 + AWQ, mas un `mean_shift` de 1,5 KiB calibrado sobre 50 clips de ESC-50.

## Capacidades

- Generacion de embeddings de texto en 768 dimensiones con similitud coseno.
- Embeddings de imagen y video (torre de vision), incluyendo recuperacion texto-imagen e imagen-texto.
- Embeddings de audio (torre de audio Conformer) para clasificacion y recuperacion por similitud.
- Espacio de embeddings compartido entre modalidades: los vectores de solo texto coinciden con los de consultas multimodales sin reindexar.
- Carga perezosa de torres: descarga y liberacion bajo demanda de vision y audio.
- Inferencia en CPU y CUDA.
- Feature extraction para busqueda semantica, clustering, clasificacion zero-shot y routing de dominios.
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica en CPU: el shard de texto ocupa solo 90,12 MiB, por lo que se puede indexar y consultar un corpus de documentos en un servidor sin GPU, manteniendo vectores de 768 dimensiones comparables con consultas multimodales posteriores.
- Recuperacion texto-imagen en catalogos: cargando `core_text` + `tower_vision` (158,43 MiB), se pueden indexar imagenes de producto y buscar por descripcion textual, con la torre de vision descargada solo cuando se necesita y liberada despues.
- Clasificacion zero-shot de disciplinas STEM: el benchmark de routing con prototipos de disciplina alcanza 77,50% global en 120 preguntas de MMLU-Pro, adecuado para enrutar consultas a un experto o base de conocimiento concreta sin entrenar un clasificador.
- Deduplicacion y clustering de audio: la torre de audio (135,85 MiB) permite agrupar clips por similitud coseno en un espacio comun con texto, util para organizar archivos de voz o detectar duplicados en un archivo multimedia.
- Filtrado de contenido multimedia en edge: el checkpoint completo cabe en 294,27 MiB, de modo que un dispositivo con poca memoria puede comparar texto, imagen y audio contra patrones de referencia precalculados.
- Prototipado de sistemas RAG multimodales: al compartir backbone y proyeccion, se puede empezar indexando solo texto y anadir vision o audio mas tarde sin recalcular los embeddings existentes.
- Routing de consultas en un pipeline de atencion al cliente: embeddings de texto para decidir si una consulta va a un agente humano, a una base documental o a un motor de imagenes, con latencia baja al ejecutarse en CPU.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados desde el checkpoint empaquetado de 3 shards (294,27 MiB) sobre splits de test congelados, frente a la referencia Base FP32 (`google/embeddinggemma-2`, 2.839,56 MiB en FP32):

| Benchmark | Base FP32 | 3.3 BPW multimodal | Retencion vs FP32 |
|---|---|---|---|
| FiQA Test R@10 / R@50 | 68,10% / 89,04% | 65,15% / 84,71% | 95,7% / 95,1% |
| FiQA Test nDCG@10 | 0,6343 | 0,5886 | 92,8% |
| MMLU-Pro STEM (120) | 67,50% | 77,50% | 114,8% |
| Flickr8k T→I / I→T R@1 | 91,0% / 92,0% | 91,0% / 89,0% | 100,0% / 96,7% |
| CIFAR-10 Top-1 / Top-5 | 89,0% / 99,0% | 83,0% / 97,0% | 93,3% / 98,0% |
| ESC-50 Top-1 / Top-5 | 18,7% / 52,0% | 19,3% / 49,3% | 103,2% / 94,8% |
| Linear CKA (T / V / A) | 1,00 / 1,00 / 1,00 | 0,934 / 0,970 / 0,951 | >= 0,93 |

Routing STEM zero-shot con `core_text` (120 preguntas no vistas de MMLU-Pro, 6 prototipos de disciplina):

| Modelo | Global (120) | CS (20) | Eng (20) | Bio (20) | Chem (20) | Phys (20) | Math (20) |
|---|---|---|---|---|---|---|---|
| Base FP32 | 67,50% | 50,0% | 60,0% | 50,0% | 85,0% | 70,0% | 90,0% |
| 3.3 BPW (`core_text`) | 77,50% | 90,0% | 70,0% | 65,0% | 85,0% | 75,0% | 80,0% |
| Delta vs FP32 | +10,0 pp | +40,0 pp | +10,0 pp | +15,0 pp | 0,0 pp | +5,0 pp | -10,0 pp |

Alcance de la evaluacion: FiQA Test con 131 consultas y 2.048 documentos candidatos (limite de 256 tokens), MMLU-Pro STEM con 120 preguntas (limite de 512 tokens), Flickr8k Test con 100 pares imagen-caption, CIFAR-10 Test con 100 imagenes balanceadas y ESC-50 con 150 clips mono de 16 kHz en 50 clases. Son evaluaciones de corpus reducido: el modelo no esta validado en los benchmarks completos MTEB/BEIR ni en corpus de produccion a escala de millones.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo en disco ocupa 294,27 MiB; la memoria de runtime activa incluye ademas las activaciones de inferencia. Solo texto: 90,12 MiB en disco. Texto + vision: 158,43 MiB. Texto + audio: 225,97 MiB.
- Cabe en cualquier GPU de consumo con suficiente memoria libre para el shard cargado, incluidas RTX 3060, RTX 4060 y superiores; tambien funciona en CPU.
- GPUs de datacenter (A100, H100) no son necesarias para este tamano; aportan margen para procesar lotes grandes en paralelo.
- Opciones de despliegue: transformers con la clase `EmbeddingGemma2LazyMultimodal` proporcionada por el autor; el pipeline declarado es feature-extraction. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Carga perezosa: las torres de vision y audio se descargan y cargan bajo demanda y pueden descargarse de memoria para recuperar recursos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma-2 3.3 BPW (este) | 744.371.488 | No disponible | Texto, imagen/video, audio | Apache 2.0 | Hugging Face, 45 descargas |
| google/embeddinggemma-2 (base FP32) | 744.371.488 | No disponible | Texto, imagen/video, audio | No disponible en esta ficha | Hugging Face |
| Otros modelos de embeddings multimodales de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de otros modelos de embeddings multimodales comparables. La diferencia medible principal es el tamano: 294,27 MiB frente a 1.419,78 MiB en BF16 y 2.839,56 MiB en FP32, con una retencion de calidad del 92,8% al 100% en los benchmarks de recuperacion y una mejora inesperada en routing STEM (+10 pp).

## Limitaciones y advertencias

- Evaluaciones de corpus reducido: 131 consultas en FiQA, 120 preguntas en MMLU-Pro, 100 pares en Flickr8k, 100 imagenes en CIFAR-10 y 150 clips en ESC-50. No validado en MTEB/BEIR completos ni en corpus de produccion a escala de millones.
- La mejora en MMLU-Pro STEM (+10 pp frente a FP32) procede de una muestra de 120 preguntas y no debe interpretarse como una ganancia general del modelo cuantizado.
- ESC-50 Top-1 es bajo en terminos absolutos (19,3% en 50 clases), lo que limita el uso de la torre de audio para clasificacion fina.
- CIFAR-10 pierde 6 puntos porcentuales en Top-1 frente a FP32 (83,0% vs 89,0%).
- Los vectores `mean_shift` de vision y audio estan calibrados sobre subconjuntos pequenos (40 pares y 50 clips) y su uso es opcional via `apply_mean_shift`; sin ellos el rendimiento puede variar.
- No es un modelo generativo: no sirve para chat, tool calling, agentes ni razonamiento multi-paso.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- Longitud de contexto no documentada; las evaluaciones usan 256 y 512 tokens, por lo que el comportamiento con secuencias mas largas no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `google/embeddinggemma-2` debe verificarse por separado.
- Modelo publicado por un autor individual (lethalbeats) con 45 descargas y 0 likes: no hay validacion independiente de los resultados reportados.
- La cuantizacion a 3,32 BPW con centroides Lloyd-Max de 3 bits puede degradar casos limite no cubiertos por los benchmarks del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lethalbeats/embeddinggemma-2-3.3bpw-multimodal
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Paper AWQ: https://arxiv.org/abs/2306.00978
- Paper QuaRot: https://arxiv.org/abs/2404.00456
- Paper DARE: https://arxiv.org/abs/2311.03099
