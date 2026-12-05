# kkalyfo/geopres-jina-embeddings-v2-small-en-64

## Resumen

`kkalyfo/geopres-jina-embeddings-v2-small-en-64` no es un modelo de lenguaje, sino una proyección lineal entrenada con la herramienta GeoPres que reduce la dimensionalidad de los embeddings producidos por `jinaai/jina-embeddings-v2-small-en` de 512 a 64 dimensiones. El autor es kkalyfo y el artefacto se publica como un mapa `W` de tamaño 64 x 512, entrenado para preservar las distancias euclídeas por pares entre los embeddings originales. El backbone está congelado y no se incluye en el repositorio.

El problema que resuelve es el coste de almacenamiento y de computación asociado a vectores densos de 512 dimensiones en bases de datos vectoriales e índices de búsqueda semántica. Al reducir a 64 dimensiones se obtiene una compresión de 8x en el tamaño de los vectores, manteniendo (según el autor) la estructura de distancias del espacio original. La inferencia consiste en una única multiplicación de matrices, lo que permite aplicarla en pipelines existentes sin reindexar con un modelo distinto.

La relevancia es doble: por un lado, permite reutilizar embeddings ya calculados con el backbone de Jina sin volver a codificar texto; por otro, se apoya en un artículo publicado en EACL 2027 sobre reducción de dimensionalidad post-hoc de embeddings de texto. El repositorio es de tamaño 0.0 GB porque solo contiene la matriz de proyección, no los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal (mapa W de 64 x 512) sobre embeddings congelados de un transformer |
| Parametros totales | 32.768 (matriz 64 x 512); el backbone no está incluido |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone Jina v2 small, no especificada en la información) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el backbone es de inglés según su nombre, pero no se confirma en la model card) |
| Licencia | no disponible |
| Formato de pesos | no disponible (se carga vía `geopres`, presumiblemente safetensors u otro formato serializado; no se especifica) |

## Arquitectura y entrenamiento

La arquitectura es una transformación lineal pura: una matriz `W` de 64 filas por 512 columnas que se aplica sobre embeddings de 512 dimensiones producidos por `jinaai/jina-embeddings-v2-small-en`. El backbone permanece congelado y no se entrena ni se modifica. El objetivo de entrenamiento es preservar las distancias euclídeas por pares entre los embeddings originales tras la proyección, según indica el autor en la model card.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de ajuste adicionales. Tampoco se detalla el proceso de optimización ni hiperparámetros. La innovación técnica destacable es el enfoque post-hoc: la proyección puede aplicarse sobre embeddings ya calculados sin necesidad de reencodificar el texto, lo que abarata la migración de índices vectoriales existentes.

## Capacidades

- Reducción de dimensionalidad de embeddings de 512 a 64 dimensiones mediante una multiplicación de matrices.
- Preservación de distancias euclídeas por pares, orientada a mantener la calidad de búsquedas por similitud.
- Aplicación sobre embeddings preexistentes sin descargar ni ejecutar el backbone (`Projection.project`).
- Encodificación y reducción en un solo paso si se usa la clase `GeoPres` (requiere el backbone de Jina).
- No genera texto, no razona, no ejecuta código ni soporta tool calling.
- No tiene capacidades multimodales, de agentes ni modo de razonamiento.

## Casos de uso

- Compresión de índices vectoriales existentes: si ya se dispone de una base de datos con embeddings de `jina-embeddings-v2-small-en` a 512 dimensiones, se aplica `Projection.project` para reducirla a 64 dimensiones y disminuir el uso de memoria y disco en un factor de 8, sin reencodificar el corpus.
- Búsqueda semántica de baja latencia en dispositivos con recursos limitados: vectores de 64 dimensiones reducen el coste de cálculo de similitud y el ancho de banda en la recuperación, útil en motores de búsqueda embebidos o en el borde.
- Deduplicación y clustering de documentos a gran escala: con vectores más pequeños, el coste de KNN o de algoritmos de clustering sobre millones de documentos disminuye proporcionalmente al tamaño del vector.
- Sistemas de recomendación basados en contenido: la proyección permite almacenar representaciones de ítems en memoria o en caché con menor huella, manteniendo la estructura de similitud para el ranking.
- Filtrado previo en pipelines RAG: usar la versión de 64 dimensiones para una primera etapa de recuperación barata y reservar el espacio completo o un re-ranking para la segunda etapa.
- Migración progresiva de infraestructura vectorial: al ser una transformación post-hoc, permite reducir el tamaño de los índices sin cambiar el modelo de embeddings subyacente ni el pipeline de ingestión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La proyección en sí requiere únicamente una multiplicación de matrices de 64 x 512; cabe en CPU y en cualquier GPU, incluso integrada.
- VRAM estimada para la proyección: menos de 1 MB para la matriz; el coste real depende del lote de embeddings a proyectar.
- Si se usa la clase `GeoPres` para encodificar texto, se necesita además ejecutar el backbone `jinaai/jina-embeddings-v2-small-en`, cuyos requisitos no se detallan en la información disponible.
- GPU recomendadas: no aplica para la proyección; para el backbone, cualquier GPU consumer reciente es suficiente según el tamaño típico de un modelo small, aunque no se confirma con datos.
- Opciones de despliegue: paquete `geopres` vía pip; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones de salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geopres-jina-embeddings-v2-small-en-64 | Proyección lineal post-hoc | 64 | no disponible | no disponible | Hugging Face |
| jinaai/jina-embeddings-v2-small-en | Modelo de embeddings | 512 | no disponible en esta ficha | no disponible | Hugging Face |
| PCA / reducción clásica sobre embeddings | Método estadístico | configurable | no aplica | no aplica | Implementación propia |

No se dispone de datos de rendimiento comparado con estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo es válido para embeddings generados por `jinaai/jina-embeddings-v2-small-en` con el mismo pooling, normalización y prefijos usados en el entrenamiento; otros embeddings producen resultados incorrectos.
- La reducción a 64 dimensiones implica pérdida de información; la preservación de distancias es aproximada y puede degradar tareas que dependan de matices finos.
- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido.
- No se especifican los idiomas cubiertos; el nombre del backbone sugiere inglés, pero no se confirma.
- No se documentan sesgos, tasas de alucinación ni evaluación cualitativa, al no ser un modelo generativo.
- El backbone no está incluido en el repositorio; su disponibilidad y licencia deben verificarse por separado.
- No hay información sobre robustez ante distribuciones de texto distintas a las del entrenamiento.

## Enlaces

- [Hugging Face: kkalyfo/geopres-jina-embeddings-v2-small-en-64](https://huggingface.co/kkalyfo/geopres-jina-embeddings-v2-small-en-64)
- [Backbone: jinaai/jina-embeddings-v2-small-en](https://huggingface.co/jinaai/jina-embeddings-v2-small-en)
- [Paper: On Post-Hoc Dimensionality Reduction of Text Embeddings (EACL 2027)](https://openreview.net/forum?id=vAWo3CIzqp)
- [Repositorio: github.com/konstantinoskalyfommatos/geopres](https://github.com/konstantinoskalyfommatos/geopres)
- [Paquete: pypi.org/project/geopres](https://pypi.org/project/geopres/)
