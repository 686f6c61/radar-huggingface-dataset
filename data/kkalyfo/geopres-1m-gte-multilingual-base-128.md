# kkalyfo/geopres-1m-gte-multilingual-base-128

## Resumen

GeoPres 1M GTE Multilingual Base 128 es una proyección lineal post-hoc que reduce de 768 a 128 dimensiones los embeddings generados por el modelo Alibaba-NLP/gte-multilingual-base. Lo desarrolla el investigador Konstantinos Kalyfommatos (usuario kkalyfo) dentro del proyecto GeoPres, una librería centrada en reducción de dimensionalidad de embeddings de texto que preserva distancias euclídeas por pares.

El artefacto no incluye el backbone: es una matriz W de 128 x 768 entrenada sobre 1 millón de puntos de datos para aproximar la geometría del espacio de embeddings original con una cuarta parte de las dimensiones. El problema que resuelve es el coste de almacenamiento y búsqueda en bases vectoriales: reducir la dimensión reduce memoria, ancho de banda y tiempo de consulta en índices ANN, manteniendo relaciones de distancia útiles para recuperación semántica.

Es relevante porque acompaña al paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027) y se distribuye como paquete `geopres` instalable desde PyPI, con dos modos de uso: codificar texto y proyectar, o proyectar embeddings ya calculados sin descargar el backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal (matriz W de 128 x 768) sobre embeddings congelados de Alibaba-NLP/gte-multilingual-base |
| Parametros totales | no disponible (matriz de proyección de 98.304 valores; el backbone no se incluye en el repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone Alibaba-NLP/gte-multilingual-base, no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (determinados por el modelo base multilingüe, no listados en la model card) |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos se cargan mediante la librería geopres; el tamaño del repositorio es 0.0 GB) |

## Arquitectura y entrenamiento

La pieza entrenada es una aplicación lineal W de 128 x 768 que mapea embeddings de 768 dimensiones de Alibaba-NLP/gte-multilingual-base a un espacio de 128 dimensiones. El objetivo del entrenamiento es preservar las distancias euclídeas por pares entre los embeddings originales, de modo que la estructura métrica del espacio se mantenga tras la compresión. El backbone está congelado y no forma parte del repositorio: la inferencia consiste en una única multiplicación de matrices.

El entrenamiento se realizó con la librería GeoPres sobre 1 millón de puntos de datos, cantidad inferior a los 10 millones empleados en el paper de referencia (EACL 2027), tal como advierte la propia model card. No se detalla en la información disponible la composición del conjunto de entrenamiento, si hubo fases de ajuste adicionales ni hiperparámetros del optimizador.

## Capacidades

- Reducción de embeddings de 768 a 128 dimensiones mediante una proyección lineal entrenada.
- Preservación de distancias euclídeas por pares entre embeddings del modelo base.
- Uso dual: `GeoPres.from_pretrained(...).embed([...])` codifica texto y proyecta en un solo paso; `Projection.from_pretrained(...).project(embeddings)` proyecta matrices de embeddings ya calculadas sin descargar el backbone.
- Integración directa con embeddings obtenidos desde un vector database, un servidor TEI o un proceso batch, siempre que se hayan calculado con el mismo pooling, normalización y prefijos que el modelo base.
- No es un modelo generativo: no hay generación de texto, razonamiento, código, tool calling ni agentes.
- Capacidades multilingües heredadas del backbone (no detalladas en la información disponible).

## Casos de uso

- Reducción de almacenamiento en bases vectoriales: proyectar embeddings de gte-multilingual-base a 128 dimensiones reduce el tamaño del índice en un factor de 6 respecto a 768 dimensiones, lo que abarata el almacenamiento de millones de vectores en servicios de búsqueda semántica.
- Reindexado post-hoc de colecciones existentes: si ya dispone de un índice de embeddings de 768 dimensiones, `Projection.project()` reduce la matriz sin volver a ejecutar el modelo de embeddings ni descargar el backbone desde Hugging Face.
- Búsqueda semántica con menor latencia: en índices ANN (HNSW, IVF) la distancia se calcula sobre vectores de 128 dimensiones, con menos operaciones por comparación y menor ancho de banda de memoria; el coste añadido es una multiplicación de matrices 128 x 768.
- Sistemas de recuperación con presupuesto de memoria en el borde o en contenedores pequeños: el repositorio no incluye el backbone y la proyección es una matriz pequeña, por lo que se integra en servicios donde no cabe un modelo adicional completo.
- Deduplicación y clustering de documentos a gran escala: preservar las distancias por pares permite calcular similitudes y agrupar documentos en un espacio de 128 dimensiones, con menores requisitos de memoria en el paso de clustering.
- Experimentación en investigación sobre embeddings: comparar qué se pierde al proyectar a 128 dimensiones frente al espacio original de 768 resulta útil para analizar el trade-off entre coste y calidad de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La proyección es una matriz de 128 x 768 (98.304 valores), por lo que su huella de memoria es irrelevante para cualquier GPU consumer; cabe en CPU.
- El modo `Projection.project()` no requiere descargar ni ejecutar el backbone: el requisito de cómputo es una multiplicación de matrices, válida para CPU o cualquier GPU.
- El modo `GeoPres.embed()` sí requiere el backbone Alibaba-NLP/gte-multilingual-base, cuyos requisitos de VRAM y GPU no están disponibles en la información proporcionada.
- El tamaño del repositorio publicado es de 0.0 GB, coherente con un artefacto que no empaqueta el modelo base.
- Opciones de despliegue: paquete Python `geopres` (`pip install geopres`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Backbone | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kkalyfo/geopres-1m-gte-multilingual-base-128 | Proyección lineal post-hoc | 128 | Alibaba-NLP/gte-multilingual-base (768 dim, congelado) | no disponible | Hugging Face + PyPI (geopres) |
| Alibaba-NLP/gte-multilingual-base | Modelo de embeddings | 768 (original) | — | no disponible en esta ficha | Hugging Face |
| PCA / reducción lineal clásica sobre embeddings | Reducción estadística | configurable | no depende de un backbone concreto | no aplica | Implementación libre |

La comparación cuantitativa de calidad de recuperación frente al modelo base de 768 dimensiones o frente a métodos como PCA no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con embeddings de Alibaba-NLP/gte-multilingual-base calculados con el mismo pooling, la misma normalización y los mismos prefijos usados en el entrenamiento; cualquier otro modelo de embeddings o cualquier cambio en el preprocesado invalida la proyección.
- El artefacto se entrenó con 1 millón de puntos de datos en lugar de los 10 millones del paper, por lo que su comportamiento puede diferir del documentado en la publicación.
- La reducción de 768 a 128 dimensiones implica pérdida de información; no hay resultados publicados en la información disponible que cuantifiquen esa pérdida en tareas de recuperación o clasificación.
- No se especifican licencia, idiomas soportados ni formato de pesos, lo que impide confirmar si el uso comercial es admisible sin consultar al autor y al repositorio de código.
- El repositorio no incluye el backbone: cualquier despliegue que use `embed()` y no solo `project()` requiere descargar y servir aparte Alibaba-NLP/gte-multilingual-base.
- El modelo no genera texto ni ejecuta tareas de razonamiento, tool calling o agentes; cualquier expectativa en ese sentido no se cumple.
- Alojado en una cuenta individual con 0 descargas y 0 "likes" en la fecha de creación (24 de diciembre de 2026): no hay evidencia pública de uso en producción.
- El paper de referencia está citado como EACL 2027; conviene verificar la revisión, los resultados y la vigencia del método antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-gte-multilingual-base-128
- GitHug del proyecto GeoPres: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
- Paper (arXiv): https://arxiv.org/abs/2612.29450
- Modelo base Alibaba-NLP/gte-multilingual-base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
