# kkalyfo/geopres-qwen3-embedding-0.6b-512

## Resumen

GeoPres projection para Qwen3-Embedding-0.6B es una matriz de proyección lineal de 512 x 1024 entrenada con el metodo GeoPres para reducir la dimensionalidad de los embeddings generados por Qwen/Qwen3-Embedding-0.6B de 1024 a 512 dimensiones. No es un modelo de lenguaje autonomo, sino un artefacto de post-procesado que se aplica sobre embeddings ya calculados con el backbone congelado.

El objetivo es preservar las distancias euclideas por pares entre los embeddings originales tras la reduccion, de modo que las tareas de recuperacion, similitud y clustering que dependian de la geometria del espacio original mantengan su calidad con la mitad del coste de almacenamiento e indexacion vectorial.

Es relevante en el contexto actual de bases vectoriales a gran escala, donde reducir la dimension del embedding de 1024 a 512 supone un ahorro directo del 50% en memoria y en coste de busqueda aproximada, sin necesidad de reentrenar el modelo de embedding. El trabajo asociado se publica en arXiv (2612.29450) con fecha de aceptacion indicada en EACL 2027, y el codigo y el paquete `geopres` estan disponibles en GitHub y PyPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal (matriz W de 512 x 1024) sobre embeddings de Qwen/Qwen3-Embedding-0.6B |
| Parametros totales | 524.288 (512 x 1024) en la matriz de proyeccion; backbone congelado no incluido |
| Parametros activos | No disponible (no es una arquitectura MoE) |
| Longitud de contexto | Heredada del backbone Qwen3-Embedding-0.6B; no especificada en la informacion disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (dependen del backbone Qwen/Qwen3-Embedding-0.6B) |
| Licencia | No disponible |
| Formato de pesos | No disponible (libreria `geopres`, tamano de repo 0.0 GB) |

## Arquitectura y entrenamiento

El artefacto consiste en un unico mapa lineal W de dimensiones 512 x 1024, entrenado con el metodo GeoPres para minimizar la distorsion de las distancias euclideas por pares entre embeddings del modelo Qwen/Qwen3-Embedding-0.6B. El backbone se mantiene congelado y no se incluye en el repositorio: la inferencia consiste en una unica multiplicacion de matrices sobre embeddings ya generados.

No se han publicado en la informacion disponible detalles sobre el numero de tokens, composicion del dataset, ni si el entrenamiento empleo tecnicas de RLHF o DPO. La model card indica que los embeddings de entrada deben calcularse con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento, lo que sugiere un protocolo de evaluacion y entrenamiento estrictamente alineado con la salida del backbone.

## Capacidades

- Reduccion de dimensionalidad de embeddings: transforma vectores de 1024 a 512 dimensiones mediante una multiplicacion de matrices.
- Preservacion de distancias: el objetivo de entrenamiento es mantener las distancias euclideas por pares del espacio original.
- Uso sobre embeddings precalculados: la clase `Projection` permite proyectar matrices de embeddings existentes sin descargar ni ejecutar el backbone.
- Codificacion integrada: la clase `GeoPres` combina la codificacion con el backbone (descargado aparte) y la proyeccion en una sola llamada.
- No es un modelo generativo: no realiza generacion de texto, razonamiento, codigo ni tool calling.
- No dispone de modo thinking, vision ni audio.
- El soporte multilingue depende exclusivamente del backbone Qwen/Qwen3-Embedding-0.6B.

## Casos de uso

- Almacenamiento vectorial a gran escala: reducir de 1024 a 512 dimensiones supone un ahorro del 50% en memoria RAM y en disco de una base vectorial, manteniendo las distancias por pares gracias al entrenamiento de GeoPres.
- Busqueda semantica con presupuesto de memoria limitado: para indices de millones de documentos, la proyeccion permite mantener el mismo numero de vectores en un hardware mas reducido sin cambiar el modelo de embedding subyacente.
- Optimizacion de coste en bases vectoriales gestionadas: muchos motores facturan por dimension, por lo que la mitad de dimensiones implica coste reducido de almacenamiento y de computo de la busqueda aproximada.
- Reutilizacion de embeddings existentes: la clase `Projection` permite proyectar un corpus ya indexado con el backbone original sin volver a codificar texto ni descargar el modelo.
- Pipelines de recomendacion o deduplicacion por similitud: al conservar la geometria de distancias, los umbrales de similitud calibrados sobre el espacio de 1024 dimensiones se trasladan al de 512 con menor reajuste.
- Evaluacion experimental de reduccion de dimensionalidad: util como baseline reproducible para investigacion sobre compresion de embeddings junto con la matriz entrenada en el articulo asociado.
- Inferencia de baja latencia: la proyeccion es una unica multiplicacion de matrices de coste marginal, adecuada para aplicar dentro de un job por lotes o en un servicio de embedding.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La matriz de proyeccion ocupa aproximadamente 512 x 1024 x 4 bytes = 2 MB en precision float32, por lo que el coste de memoria es despreciable.
- No requiere GPU para la proyeccion en si: la multiplicacion de matrices cabe en CPU y en RAM de cualquier equipo.
- Para generar los embeddings de entrada es necesario ejecutar el backbone Qwen/Qwen3-Embedding-0.6B (no incluido), cuyos requisitos de VRAM dependen de su cuantizacion; no se dispone de cifras concretas en la informacion proporcionada.
- Opciones de despliegue: paquete `geopres` instalado via `pip install geopres`; tambien como matriz independiente aplicada a embeddings producidos por TEI, un job por lotes o una base vectorial.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Backbone | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoPres Qwen3-Embedding-0.6B (este) | Proyeccion lineal post-hoc | 512 (desde 1024) | Qwen/Qwen3-Embedding-0.6B congelado | No disponible | Hugging Face (repo de 0.0 GB) y paquete PyPI |
| Qwen/Qwen3-Embedding-0.6B | Modelo de embedding | 1024 | No aplica | No disponible en la informacion | Hugging Face |
| Alternativas de reduccion post-hoc (PCA, truncado) | Proyeccion no supervisada | Configurable | El mismo backbone | Depende de la implementacion | No disponible en la informacion |

En lo relativo a alternativas especificas del mismo metodo, no se dispone de datos en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del backbone: la matriz solo es valida para embeddings de Qwen/Qwen3-Embedding-0.6B calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; otros embeddings producen proyecciones sin garantia geometrica.
- No es un modelo generativo: no permite inferencia de lenguaje, razonamiento ni generacion de codigo.
- El repositorio no incluye el backbone, por lo que la codificacion de texto nuevo requiere descargar y ejecutar Qwen/Qwen3-Embedding-0.6B por separado.
- Licencia no disponible: la redistribucion o el uso comercial de la matriz y su compatibilidad con la licencia del backbone no pueden verificarse con la informacion publicada.
- Al ser una reduccion con perdida a la mitad de dimensiones, cabe esperar cierta degradacion mas alla de la distorsion de distancias; no se publican metricas que cuantifiquen ese efecto.
- Los sesgos heredados del backbone no se documentan en la informacion disponible.
- El repositorio se reporta con tamano 0.0 GB y 44 descargas, por lo que la validacion de pesos y de configuracion en produccion deberia hacerse explicitamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kkalyfo/geopres-qwen3-embedding-0.6b-512
- Backbone Qwen/Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Articulo: https://arxiv.org/abs/2612.29450
- Codigo en GitHub: https://github.com/konstantinoskalyfommatos/geopres
- Paquete en PyPI: https://pypi.org/project/geopres/
