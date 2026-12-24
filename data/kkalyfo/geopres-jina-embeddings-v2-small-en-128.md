# kkalyfo/geopres-jina-embeddings-v2-small-en-128

## Resumen

`kkalyfo/geopres-jina-embeddings-v2-small-en-128` no es un modelo de lenguaje, sino una matriz de proyección lineal (128 x 512) entrenada con GeoPres para reducir la dimensionalidad de los embeddings de `jinaai/jina-embeddings-v2-small-en` de 512 a 128 dimensiones conservando las distancias euclídeas por pares. Permite usar el modelo base congelado como codificador y una simple multiplicación de matrices como reductor, sin reentrenar el backbone.

Lo publica el usuario kkalyfo y acompaña al trabajo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027), con librería propia `geopres` (también en PyPI y GitHub). Es relevante porque la reducción post-hoc de la dimensionalidad de los embeddings permite ahorrar memoria en bases de datos vectoriales y acelerar las búsquedas por similitud sin reentrenar el modelo de embeddings.

El repositorio ocupa 0,0 GB y no incluye el backbone. La licencia y los idiomas no están indicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal (matriz W de 128 x 512) sobre embeddings del backbone congelado |
| Parametros totales | 65 536 (128 x 512; la matriz de proyección; backbone no incluido) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del backbone, no indicado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (librería `geopres`, tamaño de repo 0,0 GB) |

## Arquitectura y entrenamiento

La pieza entrenada es un mapa lineal W de 128 x 512 entrenado con GeoPres para preservar las distancias euclídeas por pares entre los embeddings producidos por `jinaai/jina-embeddings-v2-small-en`. El backbone `jinaai/jina-embeddings-v2-small-en` no se incluye en el repositorio y permanece congelado; la inferencia se reduce a una multiplicación de matrices tras obtener el embedding de 512 dimensiones.

No hay información disponible sobre el conjunto de entrenamiento, número de pares, proceso de optimización ni datos de ajuste con RLHF/DPO. La condición para usarlo es que las embeddings de entrada se hayan calculado con el mismo pooling, normalización y prefijos que los datos de entrenamiento.

## Capacidades

- Reducción de dimensionalidad de embeddings de texto de 512 a 128 dimensiones mediante una proyección lineal entrenada.
- Preservación de distancias euclídeas por pares, orientada a mantener la calidad de búsquedas por similitud tras la reducción.
- Modo de codificación completo: `GeoPres.from_pretrained(...).embed(...)` codifica el texto y aplica la reducción en una sola llamada.
- Modo de proyección independiente: `Projection.from_pretrained(...).project(embeddings)` transforma embeddings ya existentes de forma (n, 512) a (n, 128) sin descargar ni ejecutar el backbone.
- Compatible con embeddings producidos por TEI, bases de datos vectoriales o trabajos por lotes.
- No es un modelo generativo: no hay generación de texto, razonamiento, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Indexación vectorial en bases de datos: sustituir embeddings de 512 dimensiones por versiones de 128 para reducir el tamaño del índice aproximadamente a la cuarta parte y disminuir la memoria y el tiempo de búsqueda.
- Re-indexación sin recodificar: aplicar `Projection.project()` sobre embeddings ya almacenados en una base vectorial evita volver a ejecutar el backbone, lo que permite migrar un índice existente a 128 dimensiones con un simple trabajo por lotes.
- Búsqueda semántica en entornos con poca memoria: en servicios desplegados con TEI o en máquinas con recursos limitados, la reducción a 128 dimensiones permite almacenar más documentos por unidad de memoria.
- Sistemas de recuperación (RAG) a gran escala: reducir la huella de los vectores almacenados para documentación técnica, sin cambiar el modelo de embeddings ni la tubería de codificación.
- Generación de features para clasificación: usar los vectores de 128 dimensiones como entrada compacta para modelos de clasificación o clustering de textos.
- Trabajos de deduplicación y clustering por lotes: calcular distancias euclídeas sobre vectores de 128 dimensiones en lugar de 512 para procesar corpus grandes con menor coste de cómputo por par.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 0,0 GB y solo contiene la matriz de proyección de 65 536 parámetros; la inferencia es una multiplicación de matrices por lote.
- La carga del backbone `jinaai/jina-embeddings-v2-small-en` solo es necesaria si se usa el modo `embed()`; el modo `project()` no descarga el backbone.
- VRAM estimada para la proyección: del orden de megabytes (repositorio de 0,0 GB), apta para CPU.
- VRAM para el backbone: no disponible en la información proporcionada.
- No se indican GPU recomendadas ni compatibilidad con GPU de consumo concretas.
- Opciones de despliegue: librería `geopres` (PyPI, `pip install geopres`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al tratarse de una única multiplicación de matrices, el coste dominante sería el del backbone o la lectura de los embeddings.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensionalidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| kkalyfo/geopres-jina-embeddings-v2-small-en-128 | Proyección lineal post-hoc | 128 (entrada 512) | no disponible | Hugging Face (`kkalyfo`), librería `geopres` |
| jinaai/jina-embeddings-v2-small-en | Modelo de embeddings (backbone) | 512 | no disponible en esta información | Hugging Face (`jinaai`) |
| Otras proyecciones GeoPres | Proyección lineal post-hoc | no disponible | no disponible | Hugging Face (`kkalyfo`) |

Datos de otros modelos de embeddings de menor dimensión: no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con embeddings de `jinaai/jina-embeddings-v2-small-en` calculados con el mismo pooling, normalización y prefijos que los datos de entrenamiento; otras embeddings no son válidas como entrada.
- No es un modelo de embeddings autónomo: sin el backbone no puede codificar texto.
- La licencia no está indicada en la información disponible; debe verificarse antes de cualquier uso comercial.
- Los idiomas soportados no están indicados; dependen del backbone.
- Al tratarse de una proyección lineal, la calidad en tareas concretas puede degradarse respecto a 512 dimensiones; no se publican métricas de evaluación.
- Sesgos y riesgo de alucinación: no aplicables a un modelo generativo; los sesgos proceden del backbone.
- La longitud de contexto y el formato de pesos no se detallan en un campo explícito, aunque la librería `geopres` gestiona la carga.

## Enlaces

- [Hugging Face: kkalyfo/geopres-jina-embeddings-v2-small-en-128](https://huggingface.co/kkalyfo/geopres-jina-embeddings-v2-small-en-128)
- [Backbone: jinaai/jina-embeddings-v2-small-en](https://huggingface.co/jinaai/jina-embeddings-v2-small-en)
- [Paper: On Post-Hoc Dimensionality Reduction of Text Embeddings (arXiv:2612.29450)](https://arxiv.org/abs/2612.29450)
- [Repositorio GitHub: geopres](https://github.com/konstantinoskalyfommatos/geopres)
- [Paquete PyPI: geopres](https://pypi.org/project/geopres/)
