# kkalyfo/geopres-all-mpnet-base-v2-256

## Resumen

GeoPres es un artefacto de reducción de dimensionalidad publicado por el usuario kkalyfo que contiene una proyección lineal `W` de 256 x 768 entrenada para comprimir los embeddings del codificador de frases `sentence-transformers/all-mpnet-base-v2` de 768 dimensiones a 256, preservando las distancias euclídeas por pares entre vectores. No es un modelo de lenguaje generativo ni un encoder entrenado desde cero: el backbone MPNet base permanece congelado y no se distribuye en este repositorio, de modo que el usuario debe aportar sus propios embeddings de 768 dimensiones generados con el pooling, la normalización y los prefijos exactos empleados en entrenamiento.

La propuesta encaja en la línea de trabajo de post-hoc dimensionality reduction de embeddings de texto, documentada en el artículo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027) y en la librería `geopres` disponible en PyPI. La inferencia se reduce a una única multiplicación de matrices, lo que abarata el almacenamiento de índices vectoriales y acelera la búsqueda por similitud sin reentrenar el encoder.

El interés práctico radica en que permite recortar un tercio la dimensión de un espacio de 768 a 256 manteniendo la geometría relativa de los vectores, con un coste de cómputo marginal y sin acceso al modelo original durante la proyección. El repositorio tiene un tamaño de 0,0 GB, 41 descargas y ningún like en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal (matriz W de 256 x 768) sobre embeddings congelados de MPNet base |
| Parametros totales | 196.608 (matriz de 256 x 768); el backbone no se incluye en el repositorio |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del backbone `all-mpnet-base-v2`, no especificada en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No especificado; se distribuye como artefacto de la librería `geopres` |

## Arquitectura y entrenamiento

El artefacto es un mapa lineal `W` de dimensión 256 x 768 entrenado con GeoPres para preservar las distancias euclídeas por pares entre los embeddings de `sentence-transformers/all-mpnet-base-v2`. El backbone está congelado: no se reentrena ni se ajusta, y el repositorio no lo incluye. La operación en tiempo de inferencia es una única multiplicación de matrices, sin capas adicionales ni cabezales.

Los detalles de entrenamiento disponibles son escasos: la model card indica que `W` se entrenó con GeoPres sobre embeddings de `all-mpnet-base-v2` calculados con el mismo pooling, normalización y prefijos que los datos de entrenamiento, pero no publica número de tokens, composición del dataset, funciones de pérdida ni si hubo optimizaciones posteriores como RLHF o DPO. La referencia metodológica es el artículo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (arXiv:2612.29450, EACL 2027).

## Capacidades

- Proyección de embeddings de 768 a 256 dimensiones mediante una multiplicación matricial.
- Preservación de distancias euclídeas por pares entre embeddings, según la documentación del autor.
- Modo de uso integrado con el backbone: `GeoPres.from_pretrained(...)` codifica texto y proyecta en un solo paso.
- Modo de proyección aislada: `Projection.from_pretrained(...).project(embeddings)` transforma matrices ya calculadas sin descargar el backbone.
- Integración con la librería `geopres` instalable mediante `pip install geopres`.
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües propias; depende íntegramente de lo que aporte el backbone MPNet.

## Casos de uso

- Compresión de índices vectoriales: proyectar los embeddings de 768 a 256 dimensiones reduce aproximadamente un 67 % el almacenamiento en bases de datos vectoriales y el ancho de banda en consultas de búsqueda semántica, manteniendo la geometría relativa entre documentos.
- Búsqueda semántica a gran escala: al conservar distancias euclídeas por pares, el ranking por similitud sobre vectores de 256 dimensiones debería aproximarse al obtenido en el espacio original con un coste de distancia menor.
- Deduplicación y agrupamiento de corpus: la proyección permite calcular vecinos más cercanos y clustering sobre grandes volúmenes de documentos con vectores más compactos, sin reentrenar el encoder.
- Sistemas RAG con restricciones de memoria: en pipelines de recuperación aumentada, sustituir el índice de 768 por uno de 256 dimensiones libera memoria en el servicio de vectores y reduce la latencia de comparación.
- Proyección post-hoc en lotes: cuando los embeddings ya se generaron con TEI, un job por lotes o una base de datos vectorial, la clase `Projection` los transforma sin descargar ni ejecutar el backbone MPNet.
- Servicios de recomendación basados en similitud textual: artículos, documentos o consultas pueden indexarse en 256 dimensiones para recuperación aproximada antes de una reordenación más precisa con el modelo completo.
- Evaluación experimental de reducción dimensional: el artefacto sirve como punto de partida para reproducir resultados del artículo y comparar GeoPres con PCA, random projections u otros métodos de destilación de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para la proyección: una matriz float32 de 256 x 768 ocupa unos 0,75 MB; a efectos prácticos es despreciable en cualquier GPU o incluso en CPU.
- VRAM para generar los embeddings de entrada: la determina el backbone `all-mpnet-base-v2` (aproximadamente 109 millones de parámetros), no este repositorio; con lotes pequeños cabe en CPU y en GPUs de consumo.
- GPU: no requiere GPU dedicada para la proyección; para el backbone, cualquier GPU con unos pocos GB de VRAM es suficiente. No hay datos específicos de compatibilidad con A100, H100 o RTX 4090.
- Despliegue: la librería `geopres` (PyPI); puede integrarse en pipelines de inferencia de sentence-transformers, vLLM, TGI o TEI como paso posterior de proyección. No hay soporte documentado de GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; la operación es una multiplicación de matrices, por lo que la latencia debería ser mínima frente al coste de codificar texto con el backbone.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensión de salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoPres all-mpnet-base-v2 256 (este artefacto) | Proyección lineal post-hoc | 256 | No disponible | No disponible | Hugging Face, 41 descargas, 0 likes |
| sentence-transformers/all-mpnet-base-v2 | Encoder de frases (backbone) | 768 | No disponible | No disponible en esta información | Hugging Face, ampliamente utilizado |
| PCA lineal a 256 dimensiones sobre MPNet | Reducción lineal clásica | 256 | No disponible | No aplica | Implementación estándar en scikit-learn |
| Random projections a 256 dimensiones | Reducción aleatoria | 256 | No disponible | No aplica | Implementación estándar |

No se dispone de datos de rendimiento comparado para establecer una jerarquía cuantitativa entre estas alternativas.

## Limitaciones y advertencias

- Solo es válido con embeddings generados por `sentence-transformers/all-mpnet-base-v2` usando el mismo pooling, normalización y prefijos que en el entrenamiento; otros embeddings producen proyecciones sin garantía de preservación de distancias.
- El backbone no está incluido en el repositorio; el usuario debe obtenerlo por su cuenta.
- Repositorio con 0 likes y 41 descargas; no hay evidencia pública de validación por terceros ni de uso en producción.
- La licencia no está indicada, por lo que el uso comercial debe considerarse no autorizado hasta que el autor la aclare.
- No hay datos de idiomas soportados; las capacidades lingüísticas dependen por completo del backbone.
- Riesgo de alucinación no aplica directamente al no ser un modelo generativo, pero la pérdida de información por reducción a 256 dimensiones puede degradar tareas sensibles a matices finos.
- No se publican métricas de calidad de recuperación ni de preservación de distancias, por lo que la bondad de la proyección no está cuantificada en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kkalyfo/geopres-all-mpnet-base-v2-256
- Backbone: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Paper: https://arxiv.org/abs/2612.29450
- Código: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
