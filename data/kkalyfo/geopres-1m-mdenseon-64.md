# kkalyfo/geopres-1m-mdenseon-64

## Resumen

GeoPres-1M-mDenseOn-64 es una proyección lineal de posentrenamiento (post-hoc) que reduce las representaciones de salida del modelo de embeddings de texto `lightonai/mDenseOn` de 768 a 64 dimensiones. Lo publica el usuario kkalyfo dentro del ecosistema de la librería `geopres`, que implementa el método descrito en el artículo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027).

El artefacto no es un modelo de lenguaje sino una matriz `W` de dimensiones 64 x 768, entrenada con el algoritmo GeoPres para conservar las distancias euclídeas por pares entre los embeddings originales de mDenseOn. El backbone (`lightonai/mDenseOn`) queda congelado y no se incluye en el repositorio; en inferencia solo se aplica una multiplicación de matrices.

Es relevante para quien despliega búsqueda vectorial o sistemas de recuperación basados en mDenseOn y quiere reducir el coste de almacenamiento y cómputo de los índices vectoriales sin reentrenar el encoder. La model card advierte de que esta versión concreta se ha entrenado con 1 millón de puntos en lugar de los 10 millones empleados en el artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal post-hoc (matriz W de 64 x 768) sobre el backbone congelado `lightonai/mDenseOn` |
| Parametros totales | No disponible (la proyeccion es una matriz de 64 x 768; el backbone no se incluye) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada de `lightonai/mDenseOn`; no indicada en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (gestionado por la libreria `geopres`) |

## Arquitectura y entrenamiento

La pieza entrenada es un mapa lineal `W` de 64 x 768 que lleva los embeddings de `lightonai/mDenseOn` (768 dimensiones) a un espacio de 64 dimensiones. El entrenamiento con GeoPres optimiza `W` para preservar las distancias euclídeas por pares entre los embeddings de entrada; el encoder original no se modifica ni se ajusta fino.

Esta variante se ha entrenado con 1 millón de puntos de datos, frente a los 10 millones usados en el artículo de referencia, por lo que la fidelidad de la preservación de distancias puede diferir de los resultados publicados. Para que la proyección sea válida, los embeddings de entrada deben calcularse con el mismo pooling, normalización y prefijos que los datos de entrenamiento.

## Capacidades

- Reduccion de dimensionalidad de embeddings de texto: transforma vectores de `lightonai/mDenseOn` de 768 a 64 dimensiones.
- Proyeccion directa de embeddings precalculados mediante la clase `Projection`, sin necesidad de descargar ni ejecutar el backbone.
- Codificacion y reduccion en un solo paso mediante la clase `GeoPres`, con la llamada `model.embed(...)`.
- Preservacion de distancias euclideas por pares como objetivo de entrenamiento.
- No realiza generacion de texto, razonamiento, codigo ni soporte de tool calling: no es un modelo de lenguaje.
- No se documentan capacidades multimodales ni multilingues especificas.

## Casos de uso

- Indexacion vectorial de bajo coste: sustituir los vectores de 768 dimensiones de mDenseOn por vectores de 64 en una base de datos vectorial reduce aproximadamente 12 veces el espacio de almacenamiento y acelera la busqueda segun la implementacion del indice.
- Busqueda semantica en produccion: si ya existe un pipeline que genera embeddings con mDenseOn, se pueden proyectar los vectores con `Projection.from_pretrained` y mantener el ranking con distancias euclideas cercanas a las originales.
- Sistemas RAG con limites de memoria: encaja en entornos con presupuesto de RAM o VRAM ajustado para el indice, al proyectar los documentos tras el calculo de embeddings.
- Procesamiento por lotes de corpus grandes: la proyeccion es una operacion de una sola multiplicacion de matrices, adecuada para trabajos batch que convierten indices de 768 a 64 dimensiones.
- Prototipado y evaluacion rapida: experimentar con recuperacion sobre corpus amplios usando indices mas pequenos antes de fijar la arquitectura definitiva.
- Integracion en pipelines existentes con TEI o jobs externos: la clase `Projection` permite reducir embeddings generados por otro servicio sin volver a descargar el backbone.
- Telemetria y analisis de similitud: calculo de distancias o clustering sobre embeddings comprimidos cuando el almacenamiento es la restriccion dominante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La inferencia consiste en una multiplicacion de matrices sobre vectores de 768 dimensiones: los requisitos de la proyeccion son minimos y puede ejecutarse en CPU.
- Para generar los embeddings de entrada hay que ejecutar `lightonai/mDenseOn`, cuyos requisitos de VRAM no se detallan en la informacion proporcionada.
- No se indican GPU recomendadas, latencias ni throughput para ninguno de los dos componentes.
- Opciones de despliegue: la libreria `geopres` (`pip install geopres`), usada junto a cualquier servicio que sirva mDenseOn (por ejemplo, un servidor de embeddings o un job por lotes). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Al no estar soportado por esos servidores de inferencia, la proyeccion debe aplicarse como paso posterior al servicio de embeddings.

## Comparativa con modelos similares

| Aspecto | GeoPres-1M-mDenseOn-64 | PCA sobre mDenseOn | Matryoshka (truncado) |
|---|---|---|---|
| Tipo de reduccion | Proyeccion lineal entrenada para preservar distancias | Proyeccion lineal sin entrenamiento supervisado de distancias | Truncado de dimensiones del propio modelo |
| Dimension de salida | 64 (desde 768) | Configurable | Solo si el backbone se entreno con Matryoshka |
| Necesita backbone en inferencia | No, solo para calcular los embeddings de entrada | No, solo para calcular los embeddings de entrada | Si, el backbone debe soportar truncado |
| Licencia | No disponible | Depende del codigo | No disponible |

No se dispone de datos adicionales sobre alternativas concretas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La proyeccion solo es valida sobre embeddings de `lightonai/mDenseOn` calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; usarla con otros encoders produce resultados sin garantia.
- Entrenada con 1 millon de puntos en lugar de los 10 millones del articulo, lo que puede reducir la calidad de la preservacion de distancias.
- La licencia no se indica, por lo que no se puede confirmar si el uso comercial esta permitido.
- No se documentan sesgos, idiomas cubiertos ni riesgos de alucinacion propios, ya que el artefacto solo transforma vectores.
- El repositorio no incluye el backbone; cualquier despliegue completo requiere descargar `lightonai/mDenseOn` por separado, con sus propios requisitos y condiciones.
- La reduccion de 768 a 64 dimensiones implica perdida de informacion inevitable, mayor cuanto mas finas sean las distancias de recuperacion exigidas.
- El repositorio figura con un tamano de 0.0 GB y 0 descargas en el momento de la consulta, lo que no permite verificar el contenido real de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-mdenseon-64
- Backbone mDenseOn: https://huggingface.co/lightonai/mDenseOn
- Paper: https://arxiv.org/abs/2612.29450
- Repositorio del codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
