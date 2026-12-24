# kkalyfo/geopres-1m-embeddinggemma-2-64

## Resumen
`geopres-1m-embeddinggemma-2-64` es un artefacto de reduccion de dimensionalidad desarrollado por el usuario `kkalyfo` (en el marco del proyecto GeoPres, de Konstantinos Kalyfommatos). No es un modelo generativo ni un encoder completo: es un mapa lineal `W` de 64 x 768 entrenado para proyectar los embeddings de `google/embeddinggemma-2` (768 dimensiones) a 64 dimensiones preservando las distancias euclideas por pares.

El problema que resuelve es el coste de almacenamiento y de busqueda vectorial cuando se usan embeddings de alta dimension: al comprimir cada vector por un factor de 12 (de 768 a 64 dimensiones) se reduce el espacio en memorias vectoriales y el coste de calculo de vecino mas cercano, con el objetivo de minimizar la perdida de calidad en recuperacion. La relevancia actual reside en que las distancias entre embeddings quedan aproximadamente preservadas por construccion, segun el metodo GeoPres publicado en el paper asociado.

El backbone `google/embeddinggemma-2` queda congelado y no se incluye en el repositorio, que ocupa 0.0 GB en Hugging Face. La inferencia consiste en una unica multiplicacion de matriz, por lo que el peso del artefacto es minimo (64 x 768 valores en coma flotante).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapa lineal (proyeccion) de 64 x 768 sobre embeddings congelados de `google/embeddinggemma-2` |
| Parametros totales | No disponible en la ficha (la matriz de proyeccion tiene 64 x 768 = 49 152 valores) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; depende del backbone `google/embeddinggemma-2`, no disponible en esta informacion |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heredados del backbone, no documentados aqui) |
| Licencia | No disponible |
| Formato de pesos | No disponible en la ficha; se carga con la libreria `geopres` (`GeoPres` o `Projection`) |

## Arquitectura y entrenamiento
El artefacto es una matriz de proyeccion lineal `W` de dimensiones 64 x 768 entrenada mediante GeoPres, un metodo de reduccion dimensional post-hoc para embeddings de texto. El entrenamiento optimiza la preservacion de distancias euclideas por pares entre los embeddings de `google/embeddinggemma-2` originales y los proyectados. Segun la model card, esta version concreta se entreno con 1 millon de puntos de datos, frente a los 10 millones utilizados en el experimento del paper `On Post-Hoc Dimensionality Reduction of Text Embeddings` (EACL 2027, arXiv:2612.29450).

El backbone se mantiene congelado y no se distribuye: solo se aporta la matriz de proyeccion. Hay dos modos de uso documentados: `GeoPres.from_pretrained(...)`, que requiere descargar el backbone para codificar texto y proyectar (`model.embed(["..."])` devuelve un vector de 64 dimensiones), y `Projection.from_pretrained(...)`, que aplica unicamente la matriz a embeddings previamente calculados (`projection.project(embeddings)`, de (n, 768) a (n, 64)). El autor advierte que la entrada debe ser embeddings de `google/embeddinggemma-2` calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento. No se detalla si hubo normalizacion posterior, regularizacion ni esquema de optimizacion.

## Capacidades
- Proyeccion determinista de embeddings de 768 a 64 dimensiones mediante una unica multiplicacion de matriz.
- Preservacion de distancias euclideas por pares, orientada a mantener la calidad de busqueda por similitud.
- Uso desacoplado del backbone: puede aplicarse a embeddings ya materializados en un vector store o generados en un pipeline batch.
- Integracion con la libreria `geopres` (`pip install geopres`) y carga desde Hugging Face.
- No realiza generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni comportamiento de agentes.
- No se documentan capacidades especiales como thinking mode, vision o audio.

## Casos de uso
- Compresion de un indice vectorial existente: si ya se tienen embeddings de `google/embeddinggemma-2` en un vector store, `Projection.from_pretrained(...).project(embeddings)` los reduce de 768 a 64 dimensiones sin volver a codificar el corpus, reduciendo el espacio ocupado por un factor aproximado de 12.
- Busqueda semantica a gran escala: al reducir el coste por vector en memoria y el coste de calculo de similitud, permite desplegar indices de millones de documentos en hardware mas modesto o en memoria de GPU mas limitada.
- Pipelines de recuperacion (RAG): se puede situar la proyeccion como etapa intermedia entre un servicio de embeddings (por ejemplo, TEI) y la base vectorial, manteniendo la compatibilidad con la consulta si esta tambien se proyecta.
- Evaluacion comparativa de metodos de reduccion dimensional: al ser un artefacto que aisla la proyeccion del backbone, resulta adecuado para reproducir el metodo GeoPres con 1M de puntos y compararlo con otras tecnicas (PCA, truncado de dimensiones) sobre el mismo conjunto de embeddings.
- Prototipado academico e investigacion: el repo y la libreria permiten cargar la matriz y medir la degradacion de metricas de recuperacion (recall, nDCG) sin reentrenar el encoder.
- Deduplicacion y agrupamiento aproximado: agrupar documentos o consultas mediante clustering sobre vectores de 64 dimensiones, aprovechando que las distancias euclideas se preservan aproximadamente.
- Filtrado rapido en dos fases: usar la proyeccion para una primera recuperacion barata de candidatos y reordenar los resultados con los embeddings originales de 768 dimensiones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- La proyeccion en si es una matriz de 64 x 768 (49 152 valores), de modo que su huella de memoria es despreciable (unos 196 KB en float32) y la latencia dominante es la multiplicacion de matriz.
- Para el modo `GeoPres.from_pretrained(...)` se necesita ademas alojar el backbone `google/embeddinggemma-2`, cuyos requisitos (VRAM, GPU recomendadas) no estan disponibles en la informacion proporcionada.
- Para el modo `Projection.from_pretrained(...)` no se descarga el backbone: solo se requiere la matriz y los embeddings de entrada ya calculados, por lo que puede ejecutarse en CPU.
- GPU recomendadas: no disponibles especificamente; en modo proyeccion pura cualquier GPU o CPU es suficiente.
- Encaje en GPU de consumo: el artefacto de proyeccion cabe en cualquier entorno; el backbone no esta documentado en esta informacion.
- Opciones de despliegue: libreria `geopres` en Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `geopres-1m-embeddinggemma-2-64` | Proyeccion lineal post-hoc sobre embeddings de `embeddinggemma-2` | 64 (desde 768) | 1M de puntos | No disponible | Hugging Face (0.0 GB) |
| Proyeccion GeoPres del paper | Proyeccion lineal post-hoc del mismo metodo | 64 (desde 768) | 10M de puntos | No disponible | No disponible como artefacto en esta informacion |
| PCA truncado sobre embeddings | Reduccion lineal clasica | Configurable (por ejemplo, 64) | No supervisado | No aplica | Implementaciones generales (scikit-learn, numpy) |
| Backbone `google/embeddinggemma-2` sin reducir | Modelo de embeddings | 768 | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de recuperacion entre las opciones anteriores.

## Limitaciones y advertencias
- La proyeccion solo es valida para embeddings generados por `google/embeddinggemma-2` con el mismo pooling, normalizacion y prefijos usados en el entrenamiento; otra configuracion produce resultados incorrectos sin aviso.
- Esta version se entreno con 1M de puntos, no con los 10M del paper, por lo que puede degradar mas que la version completa en dominios fuera de su distribucion de entrenamiento.
- La reduccion de 768 a 64 dimensiones implica necesariamente una perdida de informacion; es previsible una caida de calidad en recuperacion, aunque no se cuantifica en la informacion disponible.
- La licencia no esta declarada: no se puede asumir uso comercial sin verificar los terminos tanto del artefacto como del backbone `google/embeddinggemma-2`.
- Se desconoce la composicion, el idioma y la procedencia de los 1M de puntos de entrenamiento, lo que impide evaluar sesgos por dominio o idioma.
- No se publican benchmarks ni evaluaciones de robustez, por lo que no hay evidencia cuantitativa de rendimiento en produccion.
- El repositorio tiene 0 descargas y 0 likes: no hay validacion de la comunidad ni uso reportado en el momento de la consulta.
- El uso de la matriz sobre embeddings que no esten en el formato esperado (escala, normalizacion) puede alterar las distancias por pares de forma no controlada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-embeddinggemma-2-64
- Backbone: https://huggingface.co/google/embeddinggemma-2
- Paper: https://arxiv.org/abs/2612.29450
- Repositorio de codigo: https://github.com/konstantinoskalyfommatos/geopres
- Libreria en PyPI: https://pypi.org/project/geopres/
