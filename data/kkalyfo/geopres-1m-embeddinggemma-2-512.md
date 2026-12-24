# kkalyfo/geopres-1m-embeddinggemma-2-512

## Resumen

`kkalyfo/geopres-1m-embeddinggemma-2-512` es una proyección lineal post-hoc desarrollada por el usuario kkalyfo que reduce la dimensionalidad de los embeddings generados por `google/embeddinggemma-2` de 768 a 512 dimensiones. No es un modelo generativo, sino un artefacto de reducción dimensional entrenado mediante la librería GeoPres para preservar las distancias euclídeas por pares entre los embeddings originales.

El componente concreto es una matriz lineal `W` de dimensiones 512 x 768, entrenada sobre un millón de puntos de datos (frente a los 10 millones utilizados en el artículo asociado, publicado en EACL 2027). El backbone `google/embeddinggemma-2` permanece congelado y no se incluye en el repositorio, que ocupa 0.0 GB, por lo que el artefacto es únicamente la matriz de proyección.

Su relevancia radica en que permite reducir el coste de almacenamiento y de búsqueda en bases de datos vectoriales y pipelines de embeddings sin reentrenar el modelo subyacente: la inferencia se reduce a una única multiplicación de matrices sobre embeddings ya calculados o recién generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal (matriz W de 512 x 768) sobre embeddings de `google/embeddinggemma-2` |
| Parametros totales | No disponible como red neuronal; la matriz W contiene 393.216 pesos (512 x 768) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone `google/embeddinggemma-2`, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Matriz de proyeccion cargada con la libreria `geopres` (formato exacto no especificado) |

## Arquitectura y entrenamiento

El modelo consiste en un mapa lineal `W` de dimensiones 512 x 768 entrenado con GeoPres para proyectar embeddings de 768 dimensiones de `google/embeddinggemma-2` a un espacio de 512 dimensiones preservando distancias euclídeas por pares. El backbone permanece congelado y separado del repositorio: el artefacto distribuido contiene solo la matriz de proyección, de aproximadamente 393.216 pesos.

El entrenamiento se realizó sobre 1 millón de puntos de datos, una décima parte de los 10 millones empleados en el artículo de referencia. La entrada debe ser embeddings de `google/embeddinggemma-2` calculados con el mismo pooling, normalización y prefijos empleados en los datos de entrenamiento. No se reporta información sobre la composición del dataset, procesos de ajuste adicional ni innovaciones técnicas más allá del método GeoPres de reducción dimensional.

## Capacidades

- Reducción dimensional de embeddings de `google/embeddinggemma-2` de 768 a 512 dimensiones mediante una única multiplicación de matrices.
- Preservación de distancias euclídeas por pares en el espacio proyectado.
- Proyección de embeddings existentes sin re-codificaje (modo `Projection`), útil para matrices ya almacenadas en bases de datos vectoriales.
- Integración en pipelines de codificación (`GeoPres.embed`) que combinan el backbone congelado y la proyección.
- No es un modelo generativo: no realiza generación de texto, razonamiento, código, tool calling ni function calling.
- No dispone de modo thinking, visión, audio ni capacidades multilingües declaradas.
- Requiere que la entrada provenga de `google/embeddinggemma-2`; no admite embeddings de otros modelos.

## Casos de uso

- Reducción de costes de almacenamiento en bases de datos vectoriales: proyectar los embeddings de 768 a 512 dimensiones reduce el espacio ocupado por vector aproximadamente un 33% manteniendo las distancias euclídeas por pares, lo que conviene a índices ANN a gran escala.
- Migración de índices vectoriales existentes: el modo `Projection` permite proyectar colecciones ya calculadas con `google/embeddinggemma-2` sin re-codificar los textos ni descargar el backbone.
- Búsqueda semántica de baja latencia: la inferencia se reduce a una multiplicación de matrices 512 x 768, lo que abarata el coste por consulta en sistemas de retrieval de alta concurrencia.
- Sistemas RAG con restricciones de memoria: la reducción de dimensión disminuye el uso de memoria de los índices en entornos con limitaciones de RAM o VRAM significativas.
- Deduplicación y clustering de documentos: al preservarse las distancias por pares, las tareas de clustering, near-duplicate detection y ranking por similitud mantienen su comportamiento sobre los vectores proyectados.
- Pipelines de ingestión batch en entornos con coste de E/S: la proyección post-hoc permite procesar lotes de embeddings ya generados por TEI o por un job externo y almacenarlos en 512 dimensiones.
- Evaluación de recuperación en entornos con presupuesto limitado: al no descargar el backbone en modo `Projection`, puede integrarse en validaciones y tests sobre vectores preexistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La matriz W contiene 393.216 pesos; en fp32 ocupa aproximadamente 1,5 MB, por lo que la proyección cabe en CPU y en cualquier GPU consumer.
- El backbone `google/embeddinggemma-2` no está incluido y debe descargarse por separado; no se especifican sus requisitos de VRAM, pero se trata de un modelo de embeddings con backbone de tamaño no indicado en la información disponible.
- En modo `Projection` no se descarga el backbone y únicamente se ejecuta una multiplicación de matrices, ejecutable en CPU sin GPU.
- Opciones de despliegue: librería `geopres` (`pip install geopres`), integrable en pipelines de Python con TEI o jobs batch externos para la generación previa de embeddings.
- Latencia y throughput: no disponibles numéricamente; al tratarse de una única multiplicación de matrices sobre 393.216 pesos, el coste computacional es muy bajo en relación con la codificación del backbone.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| kkalyfo/geopres-1m-embeddinggemma-2-512 | Proyeccion lineal post-hoc | 512 | 393.216 pesos (matriz) | No disponible | No disponible en esta ficha | No disponible | Hugging Face (0 descargas) |
| PCA post-hoc sobre embeddings | Reduccion lineal | Configurable | No aplica | Depende del backbone | No disponible | No aplica | Implementacion propia |
| Truncamiento directo de dimensiones | Seleccion de subespacio | 512 | No aplica | Depende del backbone | No especificado | No aplica | Implementacion propia |

No se dispone de datos cuantitativos de rendimiento para realizar una comparativa de benchmarks con alternativas del mismo tipo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; hereda los sesgos del backbone `google/embeddinggemma-2` no reflejados en la model card.
- Riesgo de alucinación: no aplica directamente por no ser un modelo generativo, pero cualquier error de proyección impacta en tareas de recuperación dependientes de distancias euclídeas.
- Limitaciones de entrada: la entrada debe proceder de `google/embeddinggemma-2` con el mismo pooling, normalización y prefijos usados en el entrenamiento; otros embeddings producen resultados no válidos.
- Diferencia respecto al artículo: el mapa se entrenó con 1 millón de puntos en lugar de los 10 millones del paper (EACL 2027), por lo que la preservación de distancias puede diferir de los resultados publicados.
- Licencia: no especificada, lo que impide asumir permisos de uso comercial sin consultar al autor.
- Reproducibilidad: 0 descargas y 0 likes; no hay evidencia pública de validación externa del artefacto.
- No se distribuye el backbone: en modo `GeoPres.embed` es necesario descargar `google/embeddinggemma-2` por separado, con los requisitos de hardware que ese modelo imponga.
- En producción: al tratarse de una proyección post-hoc sobre un modelo concreto, cualquier cambio de versión de `google/embeddinggemma-2` o de los parámetros de normalización invalidará la proyección.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-embeddinggemma-2-512
- Backbone: https://huggingface.co/google/embeddinggemma-2
- Articulo: https://arxiv.org/abs/2612.29450
- Repositorio: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
