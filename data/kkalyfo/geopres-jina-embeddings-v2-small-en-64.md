# kkalyfo/geopres-jina-embeddings-v2-small-en-64

## Resumen

GeoPres projection: jina-embeddings-v2-small-en -> 64 dimensiones es una matriz de proyección lineal de 64 x 512 publicada por el usuario kkalyfo bajo la librería `geopres`. No es un modelo de lenguaje ni un encoder de texto: transforma embeddings de 512 dimensiones producidos por el backbone congelado `jinaai/jina-embeddings-v2-small-en` a un espacio de 64 dimensiones preservando las distancias euclídeas por pares.

El componente resuelve el coste de almacenar y consultar embeddings densos de 512 dimensiones en bases de datos vectoriales: reducir a 64 dimensiones con una transformación lineal entrenada específicamente para preservar la geometría del espacio original mantiene la estructura de similitud sin necesidad de reentrenar el encoder ni de reprocesar el corpus con un modelo más pequeño.

Es relevante porque la reducción es post-hoc y determinista: la inferencia consiste en una única multiplicación de matriz, el backbone no se descarga si ya se dispone de los embeddings y la carga de trabajo de reindexado se limita a aplicar la matriz. El trabajo se acompaña de un artículo (EACL 2027) y de un paquete de Python (`geopres`). El repositorio no contiene pesos del backbone ni información de licencia, idiomas o benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal (matriz W de 64 x 512) sobre embeddings de un transformer congelado |
| Parametros totales | 32.768 valores en la matriz de proyeccion (64 x 512); el backbone no esta incluido |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone `jinaai/jina-embeddings-v2-small-en`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles en la ficha del modelo; el backbone de origen esta orientado al ingles (sufijo `en`) |
| Licencia | No disponible |
| Formato de pesos | No disponible (tamano del repo: 0.0 GB; se carga mediante `geopres.from_pretrained`) |

## Arquitectura y entrenamiento

El artefacto es una matriz de proyección lineal `W` de dimensiones 64 x 512 entrenada con el método GeoPres para preservar las distancias euclídeas por pares entre embeddings de 512 dimensiones de `jinaai/jina-embeddings-v2-small-en`. La dimensión de salida es 64, una reducción de 8x respecto a la entrada. El backbone permanece congelado y no forma parte del repositorio: el único cálculo en inferencia es una multiplicación de matriz.

El entrenamiento de la proyección depende de que las entradas se calculen con el mismo pooling, normalización y prefijos que los datos de entrenamiento. El paquete `geopres` ofrece dos rutas: `GeoPres.from_pretrained(...).embed(...)`, que codifica el texto con el backbone y aplica la proyección, y `Projection.from_pretrained(...).project(...)`, que solo aplica la matriz sobre embeddings previamente calculados. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de técnicas de ajuste por preferencias.

## Capacidades

- Proyección de embeddings de 512 dimensiones a 64 dimensiones mediante una matriz lineal entrenada para preservar distancias euclídeas por pares.
- Codificación de texto de extremo a extremo a través del paquete `geopres`, que invoca el backbone congelado y aplica la proyección.
- Proyección independiente de embeddings ya calculados (`(n, 512) -> (n, 64)`), sin descargar ni ejecutar el backbone.
- Reutilización de embeddings existentes procedentes de TEI, bases de datos vectoriales o trabajos por lotes.
- No realiza generación de texto, razonamiento, código, matemáticas, visión ni tool calling: es un componente de reducción de dimensionalidad.
- Capacidades multilingües: no disponibles en la ficha; el backbone de origen lleva el sufijo `en`.
- Capacidades especiales: ninguna documentada aparte de la preservación de distancias euclídeas.

## Casos de uso

- Reducción del coste de almacenamiento en bases de datos vectoriales: aplicar `Projection.project` sobre un índice de 512 dimensiones reduce el espacio por vector un 87,5 % (de 512 a 64 componentes), con una única multiplicación de matriz por vector y sin reencodificar el corpus.
- Aceleración de la búsqueda por similitud a gran escala: al operar sobre vectores de 64 dimensiones en lugar de 512, se reducen el coste de memoria y el número de operaciones por comparación en índices HNSW o IVF.
- Reindexado de corpus ya embebidos: si el pipeline ya generó embeddings con `jina-embeddings-v2-small-en` en TEI o en un job por lotes, basta con cargar la matriz y proyectar, evitando volver a pasar el texto por el encoder.
- Despliegue en entornos con memoria limitada: el artefacto pesa 0.0 GB en el repositorio y la inferencia es una multiplicación de matriz, por lo que puede ejecutarse en CPU junto a la base vectorial sin GPU dedicada.
- Búsqueda semántica en dispositivos periféricos o edge: la proyección puede aplicarse en el cliente sobre embeddings precalculados, manteniendo la geometría del espacio original con un consumo de memoria 8 veces menor.
- Evaluación de la pérdida de calidad por compresión: comparando los resultados de recuperación con 512 y 64 dimensiones sobre el mismo conjunto de consultas se cuantifica el impacto de la reducción antes de adoptarla en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación (Recall@k, nDCG, MRR), de correlación de distancias ni comparaciones con otras técnicas de reducción como PCA o UMAP.

## Requisitos de hardware

- VRAM para la proyeccion: practicamente nula; la matriz ocupa 64 x 512 valores (32.768 parametros), del orden de decenas de kilobytes en float32.
- VRAM para la codificacion completa: depende del backbone `jinaai/jina-embeddings-v2-small-en`, que no se incluye en este repositorio y cuyos requisitos no se detallan en la informacion disponible.
- GPU recomendadas: no disponibles; no hay datos especificos para este artefacto.
- GPU de consumo: la proyeccion por si sola cabe en cualquier CPU o GPU; la codificacion de texto depende del backbone.
- Opciones de despliegue: paquete `geopres` (`pip install geopres`) con las clases `GeoPres` y `Projection`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que la inferencia es una multiplicacion de matriz.

## Comparativa con modelos similares

No se dispone de información sobre alternativas comparables (otras proyecciones GeoPres, PCA, reducciones aleatorias o modelos de embeddings nativos de 64 dimensiones) en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kkalyfo/geopres-jina-embeddings-v2-small-en-64 | 32.768 (matriz 64x512) | No disponible | No disponible | No disponible | Hugging Face, via paquete geopres |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La proyeccion solo es valida para embeddings de `jinaai/jina-embeddings-v2-small-en` calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; entradas de otro modelo o con otro preprocesado producen resultados no garantizados.
- La reduccion de 512 a 64 dimensiones es irreversible: no existe una proyeccion inversa documentada y se pierde informacion mas alla de la preservada por la matriz.
- No se especifica la licencia en la ficha del modelo; no puede asumirse su uso comercial sin consultar al autor.
- No se declaran idiomas soportados; el backbone de origen esta orientado al ingles, lo que limita el uso sobre texto en castellano.
- Al ser una transformacion lineal entrenada sobre un corpus concreto, puede introducir sesgos derivados de la distribucion de los datos de entrenamiento de la proyeccion.
- No es un modelo generativo ni un encoder autonomo: no debe usarse para tareas de generacion, razonamiento o clasificacion sin un cabezal adicional entrenado.
- El repositorio no incluye el backbone, por lo que la ruta `GeoPres.embed` requiere descargar y ejecutar el modelo original.
- No se han publicado benchmarks que cuantifiquen la perdida de calidad de recuperacion tras la reduccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkalyfo/geopres-jina-embeddings-v2-small-en-64
- Backbone de origen: https://huggingface.co/jinaai/jina-embeddings-v2-small-en
- Paper: https://arxiv.org/abs/2612.29450
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
