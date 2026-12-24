# kkalyfo/geopres-1m-embeddinggemma-2-256

## Resumen

`kkalyfo/geopres-1m-embeddinggemma-2-256` es una proyección lineal de reducción de dimensionalidad publicada por el usuario kkalyfo bajo el paraguas del proyecto GeoPres. No es un modelo de lenguaje completo, sino una matriz `W` de 256 x 768 que transforma embeddings de 768 dimensiones producidos por el backbone `google/embeddinggemma-2` en vectores de 256 dimensiones, preservando las distancias euclídeas por pares entre ellos. El objetivo es reducir el coste de almacenamiento y de búsqueda vectorial sin reentrenar el modelo de embeddings original.

La matriz se ha entrenado con el método GeoPres sobre 1 millón de puntos, frente a los 10 millones empleados en el artículo de referencia (*On Post-Hoc Dimensionality Reduction of Text Embeddings*, EACL 2027). El backbone permanece congelado y no se distribuye en este repositorio; la inferencia consiste en una única multiplicación de matrices aplicada a embeddings ya calculados.

Su relevancia práctica es acotada pero clara: permite reducir a un tercio la huella de un índice vectorial construido con `google/embeddinggemma-2` (de 768 a 256 dimensiones por vector) mediante una transformación de coste despreciable, reutilizable tanto en pipelines nuevos como en colecciones de embeddings ya generadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal post-hoc (matriz W de 256 x 768); backbone subyacente `google/embeddinggemma-2` congelado y no incluido |
| Parametros totales | No disponible (matriz de 196.608 elementos; el backbone no se distribuye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone `google/embeddinggemma-2`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heredados del backbone, no declarados en la ficha) |
| Licencia | No disponible |
| Formato de pesos | No disponible (cargado mediante la librería `geopres`; el tamaño del repo figura como 0.0 GB) |

## Arquitectura y entrenamiento

El artefacto es una transformación lineal `W` de 256 x 768 entrenada con GeoPres para preservar las distancias euclídeas por pares entre los embeddings de entrada de `google/embeddinggemma-2`. No hay capas no lineales, atención ni componente generativo: la operación es `reduced = embeddings @ W^T`, tras la cual se obtienen vectores de 256 dimensiones a partir de vectores de 768.

El entrenamiento se realizó sobre 1 millón de puntos, una décima parte del volumen usado en el artículo asociado (10 millones). Los embeddings de entrada deben calcularse con el mismo pooling, normalización y prefijos que los datos de entrenamiento; cualquier desviación en ese preprocesado degrada la preservación de distancias. El backbone se mantiene congelado y no se descarga cuando se usa la clase `Projection`, que aplica únicamente la matriz.

## Capacidades

- Reducción de dimensionalidad de embeddings de texto de 768 a 256 dimensiones mediante una proyección lineal entrenada.
- Preservación de la geometría (distancias euclídeas por pares) de los embeddings originales, lo que mantiene la utilidad de la similitud coseno/euclídea para recuperación.
- Aplicación sobre embeddings preexistentes sin necesidad de descargar el backbone (`Projection.from_pretrained` y `project`).
- Inferencia en un solo paso de multiplicación de matrices, apta para lotes grandes.
- No realiza generación de texto, razonamiento, código, visión, tool calling ni razonamiento multi-paso: esas capacidades pertenecen al backbone y no se declaran aquí.
- No se declaran capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Compactación de índices vectoriales en producción: reducir de 768 a 256 dimensiones los embeddings de `google/embeddinggemma-2` almacenados en una base vectorial reduce el espacio en disco y la memoria en un factor aproximado de 3, con una sola multiplicación por vector al consultar o indexar.
- Reindexación retroactiva de colecciones existentes: si ya se dispone de millones de embeddings de 768 dimensiones, `Projection.project` los transforma sin volver a ejecutar el modelo de embeddings, lo que evita horas de cómputo de GPU.
- Búsqueda semántica en dispositivos con memoria limitada: vectores de 256 dimensiones (1 KB en float32 o 256 bytes cuantizados a int8) permiten mantener índices mayores en RAM en portátiles o entornos edge.
- Clasificación y agrupamiento de documentos: la preservación de distancias euclídeas hace que los pipelines de k-NN o clustering (k-means, HDBSCAN) sobre los vectores reducidos mantengan una estructura similar a la de los originales.
- Deduplicación y detección de near-duplicates a gran escala: la reducción de tamaño acelera el cálculo de similitudes por pares en corpus masivos, con la matriz aplicada como preprocesado.
- Pipelines de RAG con restricciones de latencia: la reducción de dimensionalidad acelera la búsqueda aproximada en FAISS, Milvus o Qdrant y reduce el ancho de banda entre el servicio de embeddings y la base vectorial.
- Evaluación rápida de la pérdida de calidad: comparar el rendimiento de recuperación con 768 y 256 dimensiones sobre un conjunto de validación propio antes de adoptar la proyección en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La proyección en sí es una matriz de 256 x 768 (196.608 parámetros, menos de 1 MB en float32): cabe en CPU y no requiere GPU.
- Si se usa `GeoPres.embed`, el coste real lo determina el backbone `google/embeddinggemma-2`, cuyos requisitos de VRAM no se detallan en la información disponible.
- Si se usa `Projection.project`, no se descarga el backbone y el consumo de memoria es el del lote de embeddings de entrada: por ejemplo, 1 millón de vectores de 768 dimensiones en float32 ocupa aproximadamente 2,9 GB, y la salida de 256 dimensiones aproximadamente 1 GB.
- No se dispone de estimaciones de latencia ni throughput publicadas; al ser una multiplicación de matrices, el coste por vector es del orden de 196.608 operaciones en coma flotante.
- Opciones de despliegue: la librería `geopres` (`pip install geopres`); no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.

## Comparativa con modelos similares

| Aspecto | geopres-1m-embeddinggemma-2-256 | PCA post-hoc sobre embeddinggemma-2 | embeddinggemma-2 sin reducir |
|---|---|---|---|
| Tipo | Proyección lineal entrenada (GeoPres) | Proyección lineal no supervisada | Backbone de embeddings |
| Dimension de salida | 256 | 256 (configurable) | 768 |
| Objetivo de entrenamiento | Preservar distancias euclídeas por pares | Maximizar varianza explicada | No aplica |
| Datos de entrenamiento | 1M de puntos | El propio corpus a indexar | No disponible |
| Coste de aplicación | Una multiplicación de matrices | Una multiplicación de matrices | Inferencia completa del modelo |
| Licencia | No disponible | Depende de la implementación | No disponible |

No se dispone de datos de benchmarks que permitan comparar la calidad de recuperación frente a PCA, MRL u otros métodos de reducción dimensional sobre el mismo backbone.

## Limitaciones y advertencias

- La licencia no está declarada en la ficha, por lo que no puede asumirse su uso comercial sin consultar al autor.
- El modelo se ha entrenado con 1 millón de puntos en lugar de los 10 millones del artículo de referencia; el propio autor advierte de esta diferencia, lo que puede implicar una preservación de distancias inferior a la reportada en el paper.
- La entrada debe ser exactamente embeddings de `google/embeddinggemma-2` calculados con el mismo pooling, normalización y prefijos que los datos de entrenamiento; usar otro backbone o cambiar el preprocesado invalida la proyección.
- No es un modelo generativo ni de razonamiento: no debe emplearse para tareas de generación, tool calling o agentes.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera de dominio; la reducción a 256 dimensiones puede degradar consultas muy específicas o de baja frecuencia.
- El repositorio figura con tamaño 0.0 GB y 0 descargas; conviene verificar la integridad y disponibilidad de los ficheros de pesos antes de integrarlo en un pipeline.
- La librería `geopres` debe estar instalada y su API puede cambiar; los ejemplos de la model card son la única referencia de uso disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-embeddinggemma-2-256
- Backbone: https://huggingface.co/google/embeddinggemma-2
- Artículo: https://arxiv.org/abs/2612.29450 (On Post-Hoc Dimensionality Reduction of Text Embeddings, EACL 2027)
- Repositorio de código: https://github.com/konstantinoskalyfommatos/geopres
- Paquete en PyPI: https://pypi.org/project/geopres/
