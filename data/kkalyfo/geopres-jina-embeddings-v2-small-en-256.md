# kkalyfo/geopres-jina-embeddings-v2-small-en-256

## Resumen

`kkalyfo/geopres-jina-embeddings-v2-small-en-256` es una matriz de proyección lineal (256 x 512) entrenada con el método GeoPres para reducir embeddings del modelo `jinaai/jina-embeddings-v2-small-en` de 512 a 256 dimensiones preservando distancias euclídeas por pares. Lo publica el usuario kkalyfo, autor del trabajo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (arXiv:2612.29450, EACL 2027).

No es un modelo de lenguaje ni un encoder autónomo: es un artefacto de post-procesado que se aplica sobre embeddings ya calculados o que envuelve al backbone congelado mediante la librería `geopres`. Su relevancia práctica está en reducir a la mitad el coste de almacenamiento y búsqueda en bases de datos vectoriales sin reentrenar el encoder, manteniendo la geometría del espacio de representación original.

El repositorio pesa 0,0 GB (solo contiene la matriz de pesos y metadatos), acumula 62 descargas y fue creado el 23 de noviembre de 2026, con última actualización el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal (matriz W de 256 x 512) sobre backbone frozen `jinaai/jina-embeddings-v2-small-en` |
| Parametros totales | Matriz de 131.072 pesos (256 x 512); el backbone no está incluido |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; hereda la del backbone, no especificada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no especificado; los tags proponen `en` en el nombre) |
| Licencia | No disponible |
| Formato de pesos | No disponible explícitamente; carga mediante `geopres` (`from_pretrained`), tamaño de repo 0,0 GB |

## Arquitectura y entrenamiento

El modelo es un mapa lineal `W` de dimensión 256 x 512 entrenado con GeoPres para preservar distancias euclídeas por pares entre embeddings producidos por `jinaai/jina-embeddings-v2-small-en`. El backbone permanece congelado y no se distribuye dentro de este repositorio: la inferencia consiste en una única multiplicación de matrices.

La model card indica que los embeddings de entrada deben haberse calculado con el mismo pooling, normalización y prefijos que los datos de entrenamiento, aunque no detalla el número de tokens, la composición del dataset ni si se aplicó algún esquema de ajuste posterior. No se reportan innovaciones del backbone en esta ficha.

## Capacidades

- Reducción de dimensionalidad de embeddings: transforma vectores de 512 a 256 dimensiones mediante una multiplicación lineal.
- Preservación de distancias euclídeas por pares en el espacio reducido.
- Encode y reducción integradas mediante `GeoPres.from_pretrained(...)` y `.embed([...])`.
- Proyección de embeddings preexistentes sin descargar el backbone mediante `Projection.from_pretrained(...)` y `.project(...)`.
- Compatible con embeddings generados en TEI, bases de datos vectoriales o procesos por lotes, según la model card.
- No ofrece generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües propias.

## Casos de uso

- Compresión de índices vectoriales: aplicar la proyección a embeddings de 512 dimensiones para reducir a la mitad el espacio en disco y en memoria de una base de datos vectorial, manteniendo la estructura de vecinos.
- Aceleración de búsqueda por similitud: al operar con vectores de 256 dimensiones, el coste de la distancia euclídea y el tráfico entre servicios se reducen proporcionalmente, lo que beneficia a pipelines de recuperación con millones de documentos.
- Re-procesado de embeddings ya almacenados: si los embeddings originales de Jina residen en un vector store o se generaron en un job por lotes, la clase `Projection` permite transformarlos sin volver a ejecutar el backbone.
- Integración en sistemas de RAG: sustituir el encoder completo por la proyección cuando los documentos ya están indexados en 512 dimensiones, reduciendo la huella de memoria en la capa de recuperación.
- Experimentación académica en reducción de dimensionalidad post-hoc: reproducir el protocolo del paper (arXiv:2612.29450) sobre el backbone de Jina en tareas de recuperación, clustering o clasificación.
- Deduplicación y clustering a gran escala: al preservar distancias por pares, los umbrales de similitud calibrados en el espacio original se mantienen razonablemente en el espacio reducido, simplificando la detección de duplicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- La proyección en sí es una multiplicación de matrices 512 x 256 con 131.072 pesos, por lo que puede ejecutarse en CPU sin GPU.
- Si se usa el flujo `GeoPres.embed`, se necesita además ejecutar el backbone `jinaai/jina-embeddings-v2-small-en` (no incluido en este repositorio), cuyos requisitos de VRAM no están documentados aquí.
- No requiere GPU dedicada para la etapa de proyección; apta para entornos de inferencia en CPU y para contenedores con poca memoria.
- Opciones de despliegue: la librería `geopres` (instalable con `pip install geopres`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| kkalyfo/geopres-jina-embeddings-v2-small-en-256 | Proyección lineal sobre Jina v2 small | 256 | No disponible | Hugging Face, 62 descargas |
| jinaai/jina-embeddings-v2-small-en | Modelo de embeddings base | 512 | No disponible en esta ficha | Hugging Face (referenciado en la model card) |
| Otros modelos de reducción post-hoc de embeddings | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de generación: no produce texto, no razona ni ejecuta herramientas.
- Solo es válido para embeddings generados por `jinaai/jina-embeddings-v2-small-en`; la model card exige usar el mismo pooling, normalización y prefijos que en el entrenamiento.
- El backbone no está incluido en el repositorio; el flujo `GeoPres.embed` requiere descargarlo aparte.
- La licencia no aparece en la información disponible, por lo que debe verificarse antes de usarlo en producción o uso comercial.
- Los idiomas soportados no están documentados; el nombre del repositorio incluye `en`, pero no hay confirmación de cobertura multilingüe.
- No hay benchmarks publicados en la información disponible, así que no pueden compararse métricas de recuperación ni de preservación de distancias con alternativas.
- El proyecto es muy reciente (creado en noviembre de 2026) y con baja adopción (62 descargas, 0 likes), lo que aumenta el riesgo de falta de mantenimiento.
- El paper de referencia (arXiv:2612.29450) no ha sido verificado en esta ficha; los datos de entrenamiento y el protocolo experimental no son públicos en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-jina-embeddings-v2-small-en-256
- Backbone: https://huggingface.co/jinaai/jina-embeddings-v2-small-en
- Paper: https://arxiv.org/abs/2612.29450
- Código: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
- Librería: `pip install geopres`
