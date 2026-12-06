# kkalyfo/geopres-jina-embeddings-v2-small-en-128

## Resumen

GeoPres projection: jina-embeddings-v2-small-en → 128 dimensiones es un artefacto de reducción de dimensionalidad publicado por el usuario kkalyfo. No es un modelo de lenguaje ni un encoder de texto autónomo: es una matriz lineal `W` de 128 x 512 entrenada con la herramienta GeoPres para proyectar los embeddings de 512 dimensiones producidos por el backbone `jinaai/jina-embeddings-v2-small-en` a un espacio de 128 dimensiones, preservando las distancias euclídeas por pares entre vectores.

El propósito es reducir el coste de almacenamiento y de cómputo en bases de datos vectoriales y pipelines de búsqueda semántica sin reentrenar el encoder original. Al tratarse de una única multiplicación de matrices, la inferencia es prácticamente gratuita en comparación con el backbone, que permanece congelado y no se distribuye en este repositorio (el tamaño del repo es de 0,0 GB, coherente con un fichero de pesos de 128 x 512).

El trabajo se asocia al artículo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027) y al paquete `geopres` disponible en PyPI. Es relevante para equipos que ya operan con embeddings de Jina y quieren recortar el espacio ocupado por sus índices vectoriales manteniendo la geometría del espacio original, aunque la información pública del repositorio es muy escasa y no incluye métricas de calidad de la proyección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal post-hoc (matriz W de 128 x 512) sobre embeddings congelados de `jinaai/jina-embeddings-v2-small-en` |
| Parametros totales | 65.536 pesos en la matriz de proyección (128 x 512); el backbone no se incluye |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone, no documentada en este repositorio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el backbone es un modelo en inglés según su nombre) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,0 GB; se carga mediante la librería `geopres`) |

## Arquitectura y entrenamiento

La pieza central es una transformación lineal aprendida que mapea un vector de 512 dimensiones a uno de 128. Según la model card, la matriz se entrena con GeoPres para preservar las distancias euclídeas por pares entre los embeddings originales de Jina, es decir, el objetivo de optimización es de tipo geométrico (preservación de la estructura métrica del espacio de embeddings) y no una reconstrucción supervisada por tarea.

El backbone `jinaai/jina-embeddings-v2-small-en` permanece congelado y no forma parte de este repositorio. La model card advierte que la entrada debe calcularse con el mismo pooling, normalización y prefijos que los datos de entrenamiento, lo que implica que la proyección solo es válida para embeddings generados exactamente con esa configuración. No se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste adicional más allá del entrenamiento de la matriz.

## Capacidades

- Reducción de dimensionalidad de embeddings de texto de 512 a 128 dimensiones mediante una única multiplicación de matrices.
- Preservación de distancias euclídeas por pares entre vectores, orientada a mantener la calidad de búsquedas por similitud tras la compresión.
- Dos modos de uso: codificar texto y reducir en un solo paso (`GeoPres.embed`) o proyectar embeddings ya calculados en otro sistema (`Projection.project`).
- Proyección desacoplada del backbone: no requiere descargar ni ejecutar el modelo de Jina si los embeddings ya existen (por ejemplo, procedentes de TEI, una base de datos vectorial o un proceso por lotes).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: es un componente de infraestructura de recuperación.
- Capacidades multilingües: no disponible; el nombre del backbone indica inglés.

## Casos de uso

- Compactación de índices vectoriales: proyectar un índice existente de embeddings de Jina de 512 a 128 dimensiones reduce el almacenamiento en un factor de 4 y acelera la búsqueda por similitud en bases de datos vectoriales, aplicando `Projection.project` sobre los vectores ya almacenados.
- Búsqueda semántica de bajo coste en producción: usar `GeoPres.embed` para generar directamente vectores de 128 dimensiones en el pipeline de indexación, manteniendo coherencia geométrica con el espacio original.
- Sistemas de recuperación aumentada (RAG) con presupuesto de memoria ajustado: sustituir los embeddings de 512 dimensiones por la versión proyectada en el índice, reduciendo la huella de memoria en el servicio de recuperación sin reentrenar el encoder.
- Migración incremental de infraestructura: proyectar lotes de embeddings históricos calculados con TEI u otro servidor de inferencia, sin necesidad de redesplegar el backbone, para homogeneizar el índice a 128 dimensiones.
- Deduplicación y clustering de documentos a gran escala: las distancias euclídeas preservadas permiten agrupar documentos con métricas de similitud sobre vectores de menor dimensión, abaratando el cálculo de matrices de distancias.
- Prototipado y evaluación de arquitecturas de recuperación: comparar la calidad de recuperación con 128 frente a 512 dimensiones usando la misma base de embeddings, gracias a que la proyección es una operación barata y reversible en el flujo de experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable; la matriz de proyección ocupa unos 256 KB en precisión de 32 bits (65.536 pesos) y la operación es una multiplicación de matrices.
- GPU recomendadas: no se requiere GPU para la proyección; puede ejecutarse en CPU sin impacto apreciable. Si se usa el modo `GeoPres.embed`, el coste dominante es el del backbone de Jina, no la proyección.
- Cabe en cualquier GPU consumer e incluso en entornos sin acelerador, siempre que los embeddings de entrada ya estén calculados.
- Opciones de despliegue: paquete `geopres` de PyPI (`pip install geopres`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles de forma publicada; por la naturaleza de la operación (una multiplicación 512 x 128 por vector) se espera un coste muy inferior al de la codificación con el backbone.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kkalyfo/geopres-jina-embeddings-v2-small-en-128 | Proyección lineal post-hoc | 128 | 65.536 (matriz) | no disponible | no disponible | Hugging Face, 73 descargas |
| jinaai/jina-embeddings-v2-small-en | Encoder de texto (backbone) | 512 | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Alternativas de reducción (PCA, Matryoshka) | Reducción post-hoc o entrenada | variable | variable | no aplica | variable | no disponible |

No se dispone de datos públicos de rendimiento de este artefacto que permitan una comparación cuantitativa con alternativas; la comparativa se limita a características estructurales.

## Limitaciones y advertencias

- Solo es válido para embeddings generados por `jinaai/jina-embeddings-v2-small-en` con el mismo pooling, normalización y prefijos que los datos de entrenamiento; cualquier desviación invalida la preservación de distancias.
- La licencia no está declarada en el repositorio, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en producción.
- No se publican métricas de calidad de la proyección (por ejemplo, correlación de distancias o degradación en tareas de recuperación), por lo que el impacto en la calidad de búsqueda es desconocido.
- El backbone no se incluye en el repositorio; el usuario debe obtenerlo por separado y asumir su propia licencia y requisitos.
- El nombre del backbone sugiere un modelo orientado a inglés; no hay información sobre comportamiento multilingüe.
- Riesgo de sesgos y alucinación: no aplica directamente a la proyección, pero se hereda cualquier sesgo presente en los embeddings del backbone.
- El repositorio tiene un tamaño de 0,0 GB y muy poca actividad (73 descargas, 0 likes), lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-jina-embeddings-v2-small-en-128
- Backbone: https://huggingface.co/jinaai/jina-embeddings-v2-small-en
- Paper (OpenReview, EACL 2027): https://openreview.net/forum?id=vAWo3CIzqp
- Código: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
