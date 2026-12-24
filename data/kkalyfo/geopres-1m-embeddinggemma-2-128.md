# kkalyfo/geopres-1m-embeddinggemma-2-128

## Resumen

`kkalyfo/geopres-1m-embeddinggemma-2-128` es una matriz de proyección lineal entrenada con el método GeoPres para reducir la dimensionalidad de los embeddings generados por `google/embeddinggemma-2` de 768 a 128 dimensiones. No es un modelo de lenguaje ni un modelo de embeddings completo: es un artefacto de reducción de dimensionalidad que se aplica a posteriori sobre embeddings ya calculados. Lo publica el usuario `kkalyfo` (Konstantinos Kalyfommatos) dentro del ecosistema de la librería `geopres`.

El problema que resuelve es el coste de almacenamiento y búsqueda de vectores de alta dimensión en bases de datos vectoriales. Al reducir de 768 a 128 dimensiones (una compresión de 6x en el espacio vectorial), se reduce proporcionalmente el coste de memoria y el tiempo de búsqueda por similitud, manteniendo la estructura de distancias euclidianas entre pares de embeddings.

El artefacto acompaña al artículo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027). Es relevante ahora porque propone una alternativa entrenada explícitamente para preservar distancias frente a métodos clásicos como PCA o reducción aleatoria. Esta versión concreta se entrenó con 1M de puntos en lugar de los 10M usados en el artículo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal (matriz W de 128 x 768); no es una red neuronal profunda |
| Parametros totales | 98.304 (128 x 768) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del backbone `google/embeddinggemma-2`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (heredados del backbone, no declarados en la model card) |
| Licencia | no disponible |
| Formato de pesos | no disponible (la model card no especifica safetensors ni GGUF; librería `geopres`) |

## Arquitectura y entrenamiento

La pieza central es una matriz lineal `W` de dimensiones 128 x 768 entrenada con GeoPres para preservar distancias euclidianas por pares entre los embeddings de `google/embeddinggemma-2`. El backbone está congelado y no se incluye en el repositorio: el usuario debe obtener primero los embeddings de 768 dimensiones con `google/embeddinggemma-2` y aplicar después la proyección. La inferencia consiste en una única multiplicación de matrices.

El entrenamiento se realizó sobre 1M de puntos de datos, frente a los 10M empleados en el artículo de referencia (EACL 2027). No se documentan en la model card detalles sobre composición del dataset, función de pérdida exacta, optimizador, épocas ni si hubo etapas de ajuste adicionales. El método GeoPres se implementa en la librería `geopres` (disponible en PyPI y GitHub). La model card advierte que los embeddings de entrada deben calcularse con el mismo pooling, normalización y prefijos que los datos de entrenamiento.

## Capacidades

- Proyección de embeddings de 768 a 128 dimensiones mediante una matriz lineal entrenada.
- Preservación de distancias euclidianas por pares, apta para tareas de búsqueda por similitud y clustering.
- Dos modos de uso: `GeoPres` (encoder completo con backbone) y `Projection` (solo la matriz, sin descargar el backbone).
- Compatible con embeddings producidos externamente (TEI, bases de datos vectoriales, trabajos por lotes).
- No genera texto, no razona, no soporta tool calling ni agentes.
- No tiene modo de pensamiento, visión ni audio.
- El soporte multilingüe depende íntegramente de `google/embeddinggemma-2` y no se documenta en esta ficha.

## Casos de uso

- Búsqueda semántica en bases de datos vectoriales: proyectar los embeddings de 768 a 128 dimensiones reduce el almacenamiento un 83% y acelera las búsquedas por similitud; es adecuado cuando el presupuesto de memoria es limitado y se tolera una pequeña pérdida de precisión.
- Recuperación de documentos a gran escala: permite indexar millones de fragmentos con vectores de 128 dimensiones en RAM o en índices HNSW, manteniendo la estructura de distancias gracias a que la matriz se entrenó para preservarla.
- Deduplicación y clustering de textos: para agrupar documentos o detectar duplicados, la proyección reduce el coste de cálculo de distancias por pares sin necesidad de reentrenar el backbone.
- Sistemas RAG con presupuesto reducido: se puede desplegar el backbone una sola vez en un servicio de embeddings y aplicar la proyección en un componente ligero posterior antes de almacenar en el índice vectorial.
- Evaluación de pipelines de embeddings existentes: si ya se dispone de un lote de embeddings de `google/embeddinggemma-2`, aplicar la proyección con `Projection.from_pretrained` no requiere descargar el backbone ni volver a encodear.
- Prototipado rápido en entornos sin GPU: la inferencia es una multiplicación de matrices que cabe fácilmente en CPU, útil para experimentar con reducción de dimensionalidad en un portátil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación, MMLU, precisión de clustering ni comparativas numéricas frente a PCA, Matryoshka o reducción aleatoria.

## Requisitos de hardware

- VRAM estimada para inferencia del artefacto: despreciable (98.304 parámetros, una matriz de 128 x 768 en precisión de 32 bits ocupa aproximadamente 393 KB).
- VRAM adicional necesaria para el backbone `google/embeddinggemma-2` si se usa el modo `GeoPres` con encoding: depende del tamaño del backbone, no especificado en la información disponible; no disponible.
- El modo `Projection` no descarga el backbone y puede ejecutarse en CPU sin problema.
- GPU recomendadas: no se requieren GPU para aplicar la proyección; para el backbone, no disponible.
- Cabe en cualquier GPU consumer y en CPU, en el modo de proyección pura.
- Opciones de despliegue: la librería `geopres` (instalable con `pip install geopres`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a una matriz de proyección.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | geopres-1m-embeddinggemma-2-128 | PCA a 128 dimensiones | Reducción aleatoria (Johnson-Lindenstrauss) |
|---|---|---|---|
| Tipo | Proyección lineal entrenada para preservar distancias | Proyección lineal ajustada a varianza | Proyección lineal aleatoria |
| Parametros | 98.304 (128 x 768) | 98.304 (128 x 768) | 98.304 (128 x 768) |
| Contexto | no disponible (depende del backbone) | no disponible | no disponible |
| Licencia | no disponible | depende de la implementación | depende de la implementación |
| Disponibilidad | Hugging Face, librería geopres | scikit-learn, NumPy | implementaciones múltiples |

No se conocen otros artefactos GeoPres comparables publicados con este backbone en la información disponible. El propio artículo (EACL 2027) es la referencia para la comparativa metodológica, pero sus números no se reproducen aquí.

## Limitaciones y advertencias

- Este artefacto no es un modelo de lenguaje: no genera texto ni razona. Es una matriz de proyección que requiere embeddings previos de `google/embeddinggemma-2`.
- Los embeddings de entrada deben calcularse exactamente con el mismo pooling, normalización y prefijos que los datos de entrenamiento de la proyección; de lo contrario, la preservación de distancias no está garantizada.
- La proyección se entrenó con 1M de puntos en lugar de los 10M del artículo, por lo que su calidad puede ser inferior a la reportada en el paper.
- No se documenta la licencia: no está claro si su uso comercial está permitido. Además, el uso comercial está condicionado por la licencia de `google/embeddinggemma-2`, que tampoco figura en la información disponible.
- No se documentan idiomas soportados; la cobertura lingüística depende del backbone y no está verificada para esta proyección.
- Riesgo de pérdida de información inherente a la reducción de dimensionalidad: 128 dimensiones no capturan necesariamente toda la estructura semántica del espacio original de 768.
- No se han publicado benchmarks que validen la retención de precisión en tareas concretas de recuperación o clustering.
- El repositorio tiene 0 descargas y 0 likes y se creó el 2026-12-24, por lo que no hay evidencia comunitaria de uso o validación independiente.
- Sesgos: no disponibles; dependen íntegramente del backbone y del corpus de entrenamiento de la proyección, que no se documenta.

## Enlaces

- [Hugging Face: kkalyfo/geopres-1m-embeddinggemma-2-128](https://huggingface.co/kkalyfo/geopres-1m-embeddinggemma-2-128)
- [Backbone google/embeddinggemma-2](https://huggingface.co/google/embeddinggemma-2)
- [Paper: On Post-Hoc Dimensionality Reduction of Text Embeddings (arXiv 2612.29450)](https://arxiv.org/abs/2612.29450)
- [Repositorio GitHub de geopres](https://github.com/konstantinoskalyfommatos/geopres)
- [Paquete geopres en PyPI](https://pypi.org/project/geopres/)
