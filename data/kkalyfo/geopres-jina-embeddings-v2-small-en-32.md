# kkalyfo/geopres-jina-embeddings-v2-small-en-32

## Resumen

GeoPres projection es un mapa lineal de dimensiones 32 x 512 entrenado con la librería GeoPres para reducir embeddings de 512 dimensiones generados por el modelo `jinaai/jina-embeddings-v2-small-en` a vectores de 32 dimensiones, preservando las distancias euclídeas por pares. Lo publica el usuario kkalyfo (Konstantinos Kalyfommatos) y no es un modelo de lenguaje: es un artefacto de reducción de dimensionalidad post-hoc que se aplica sobre las salidas de un backbone congelado que no se incluye en el repositorio.

Su relevancia radica en que permite reducir el coste de almacenamiento y búsqueda en bases de datos vectoriales por un factor de 16 en la dimensión del vector, manteniendo la geometría del espacio original, sin necesidad de reentrenar ni volver a codificar el corpus si los embeddings originales ya existen. La inferencia se limita a una multiplicación de matrices y el propósito del método está documentado en el artículo arXiv:2612.29450 (EACL 2027).

La información disponible es escasa y proviene únicamente de la model card: el repositorio pesa 0,0 GB, no declara licencia, idiomas ni pipeline, y la librería empleada es `geopres`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mapa lineal (proyeccion W de 32 x 512) sobre embeddings de backbone congelado |
| Parametros totales | 16 384 (matriz W de 32 x 512) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (dependen del backbone `jinaai/jina-embeddings-v2-small-en`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio ocupa 0,0 GB; se carga mediante `geopres`) |

## Arquitectura y entrenamiento

El artefacto es una matriz lineal `W` de 32 filas por 512 columnas entrenada con la librería GeoPres (GitHub `konstantinoskalyfommatos/geopres`, PyPI `geopres`) para preservar las distancias euclídeas por pares entre los embeddings de 512 dimensiones del backbone `jinaai/jina-embeddings-v2-small-en`. El backbone está congelado y no se distribuye en el repositorio: solo se publica la proyección.

La entrada debe ser embeddings de `jinaai/jina-embeddings-v2-small-en` calculados con el mismo pooling, normalización y prefijos que los datos de entrenamiento. La inferencia es una sola multiplicación de matrices. No se dispone de detalles sobre el tamaño o la composición del dataset de entrenamiento, ni sobre el régimen de optimización, más allá de lo indicado en la model card y el artículo asociado.

## Capacidades

- Proyección de embeddings de 512 a 32 dimensiones preservando distancias euclídeas por pares.
- Funciona en dos modos: codificar texto y proyectar a la vez (`GeoPres.embed`) o proyectar embeddings ya calculados en cualquier origen (`Projection.project`).
- En el segundo modo no descarga el backbone, lo que permite reducir vectores almacenados en bases de datos vectoriales o generados por TEI o trabajos por lotes.
- No realiza generación de texto, razonamiento, código, matemáticas, visión, tool calling ni razonamiento de múltiples pasos.
- Multilingüe solo en la medida en que lo sea el backbone `jinaai/jina-embeddings-v2-small-en`; la model card no declara idiomas.

## Casos de uso

- Compresión de bases de datos vectoriales ya pobladas: aplicar `Projection.project` sobre los embeddings de 512 dimensiones existentes reduce el almacenamiento y el ancho de índice en un factor de 16 sin re-encodear el corpus.
- Búsqueda semántica de baja latencia en producción: con vectores de 32 dimensiones, el coste de comparación y de transferencia de memoria por consulta se reduce notablemente en índices HNSW o IVF.
- Búsqueda semántica en el dispositivo: el vector de 32 dimensiones ocupa 128 bytes en float32, lo que facilita mantener índices completos en memoria en entornos con recursos limitados.
- Deduplicación y agrupamiento de documentos a gran escala: la preservación de distancias euclídeas permite mantener la calidad de agrupaciones y detección de duplicados mientras se reduce el coste de cálculo.
- Sistemas de recomendación basados en similitud de texto: los vectores reducidos sirven para calcular similitudes de ítems o usuarios con un coste de memoria mucho menor en servicios con catálogos grandes o millones de usuarios.
- Pipelines de evaluación y monitorización de embeddings: proyectar las salidas de distintos lotes permite comparar distribuciones y detectar derivas geométricas con un coste de almacenamiento mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: despreciable para la proyección (matriz de 16 384 parámetros); el coste real depende del backbone `jinaai/jina-embeddings-v2-small-en` si se usa el modo de codificación completa.
- GPU recomendadas: cualquier GPU moderna o incluso CPU; el modo `Projection.project` es una multiplicación de matrices de coste mínimo.
- Cabe en cualquier GPU consumer y en CPU sin problemas en el modo de proyección; el backbone requiere los recursos propios de `jina-embeddings-v2-small-en`.
- Opciones de despliegue: paquete Python `geopres` (`pip install geopres`), integrable en servicios TEI o en trabajos por lotes mediante la ruta `Projection.project`.
- Latencia y throughput: no disponibles; al ser una única multiplicación de matrices se espera que sea muy baja respecto al coste de codificación del backbone, pero no se han publicado cifras.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de reducción de dimensionalidad post-hoc en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GeoPres jina-embeddings-v2-small-en -> 32 | 16 384 (proyección) | no disponible | no disponible | Hugging Face (`kkalyfo/geopres-jina-embeddings-v2-small-en-32`) |
| Alternativas equivalentes | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Solo es válido con embeddings de `jinaai/jina-embeddings-v2-small-en` producidos con el mismo pooling, normalización y prefijos que los datos de entrenamiento; otras fuentes de embeddings invalidarán la proyección.
- La reducción a 32 dimensiones implica una pérdida de información inherente que puede degradar tareas que dependan de matices finos; no se han publicado métricas de retención de rendimiento.
- Al ser una proyección lineal fija, no adapta su comportamiento al dominio ni puede corregir sesgos del backbone.
- El backbone no está incluido en el repositorio: el modo `GeoPres.embed` requiere descargarlo por separado.
- El repositorio tiene 107 descargas y 0 likes, sin evidencia de adopción amplia ni de mantenimiento continuado.
- No apto para tareas generativas, de razonamiento o multimodales, que quedan fuera de su alcance por diseño.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-jina-embeddings-v2-small-en-32
- Backbone: https://huggingface.co/jinaai/jina-embeddings-v2-small-en
- Articulo: https://arxiv.org/abs/2612.29450
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete: https://pypi.org/project/geopres/
