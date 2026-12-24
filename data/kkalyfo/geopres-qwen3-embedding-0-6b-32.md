# kkalyfo/geopres-qwen3-embedding-0.6b-32

## Resumen

`kkalyfo/geopres-qwen3-embedding-0.6b-32` es una matriz de proyección lineal de 32 x 1024 publicada por el usuario kkalyfo dentro del proyecto GeoPres, orientada a la reducción de dimensionalidad *post hoc* de embeddings de texto. No es un modelo de lenguaje completo: se aplica sobre los embeddings de 1024 dimensiones generados por `Qwen/Qwen3-Embedding-0.6B` (backbone congelado que no se incluye en el repositorio) y los proyecta a un espacio de 32 dimensiones.

La matriz se entrena para preservar las distancias euclídeas por pares entre los embeddings originales, de modo que la búsqueda por similitud tras la reducción mantenga el ordenamiento geométrico del espacio de partida. El principal interés reside en la reducción de 32x en el coste de almacenamiento y de operaciones en bases de datos vectoriales, con una inferencia que se reduce a un único producto matricial. El proyecto está respaldado por el artículo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (arXiv:2612.29450, EACL 2027) y una librería Python propia, `geopres`, disponible en PyPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz de proyeccion lineal (32 x 1024) sobre embeddings de `Qwen/Qwen3-Embedding-0.6B` |
| Parametros totales | 32.768 pesos en la matriz de proyeccion; el backbone (0,6B) no esta incluido |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del backbone, no documentada en la card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (dependen del backbone) |
| Licencia | no disponible |
| Formato de pesos | Propietario de la libreria `geopres` (no se indica safetensors ni GGUF); tamano del repo: 0,0 GB |

## Arquitectura y entrenamiento

El componente publicado es un mapa lineal `W` de dimensiones 32 x 1024, entrenado con el paquete GeoPres para conservar las distancias euclídeas por pares de los embeddings de `Qwen/Qwen3-Embedding-0.6B`. El backbone permanece congelado y se descarga aparte; la proyección actúa como filtro final tras la extracción de embeddings, con un coste de inferencia equivalente a una multiplicación matricial.

El entrenamiento depende de la pipeline de embeddings del backbone, incluyendo el pooling, la normalización y los prefijos utilizados en los datos de entrenamiento. Cualquier desviación en esas etapas produce una entrada fuera de distribución para la proyección. La model card no detalla el tamaño del corpus de entrenamiento, la composición del dataset ni si se aplicaron técnicas como DPO o RLHF (conceptos por otra parte ajenos a una matriz de proyección).

## Capacidades

- Proyección de embeddings de texto de 1024 a 32 dimensiones preservando distancias euclídeas por pares.
- Integración directa con el backbone `Qwen/Qwen3-Embedding-0.6B` mediante `GeoPres.embed(texto)`.
- Reducción de embeddings ya calculados en otros sistemas (TEI, base vectorial, job por lotes) mediante `Projection.project(embeddings)` sin descargar el backbone.
- Inferencia reducida a un único producto matricial, sin codificación de texto en el caso de la proyección.
- No dispone de capacidad de generación de texto, razonamiento, código, matemáticas ni tool calling propias; estas dependen del backbone.
- No se documentan capacidades multilingües, de visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica con huella mínima: indexar embeddings de 32 dimensiones en lugar de 1024 reduce 32x el coste de almacenamiento y acelera las operaciones vectoriales, manteniendo la geometría de similitud del espacio original.
- Recuperación en producción con bases vectoriales (FAISS, Qdrant, Milvus): la proyección transforma los vectores una sola vez en el momento de la ingesta y permite consultas más baratas en cómputo y memoria.
- Deduplicación a gran escala de documentos: comparar embeddings de 32 dimensiones por distancia euclídea reduce el coste del par a par frente a vectores de 1024 dentro del mismo pipeline de limpieza de corpus.
- Clustering y organizador de colecciones: técnicas como k-means o HDBSCAN funcionan mejor y más rápido en espacios de baja dimensión; la proyección GeoPres está entrenada para conservar precisamente estas relaciones de distancia.
- Sistemas de recomendación basados en contenido: el usuario no necesita reindexar si ya dispone de embeddings de Qwen3-Embedding-0.6B; aplica `Projection` sobre el batch almacenado y obtiene un índice compacto.
- Evaluación de pipelines de búsqueda con embeddings congelados: permite experimentar con dimensiones reducidas sin reentrenar el backbone y comparar la pérdida de calidad frente a la línea base de 1024 dimensiones.
- Servicios con embeddings precalculados en el borde (edge): al no descargar el backbone en el modo `Projection`, el componente se despliega en dispositivos con muy poca memoria y solo ejecuta la multiplicación matricial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La matriz de proyección ocupa 32.768 pesos: en float32 son aproximadamente 131 KB; en float16 o bfloat16, unos 65 KB. Cabe en cualquier CPU, GPU o incluso en un microcontrolador con memoria suficiente.
- El backbone `Qwen/Qwen3-Embedding-0.6B` (no incluido) puede ejecutarse en GPUs consumer (RTX 3060, RTX 4090, Apple Silicon con MPS) y en CPU; los requisitos exactos de VRAM del backbone no se detallan en la card.
- Opciones de despliegue: paquete `geopres` (`pip install geopres`) y, para el backbone, cualquier runtime compatible con `Qwen/Qwen3-Embedding-0.6B` (transformers, vLLM, TEI); la proyección puede aplicarse sobre salidas de esos sistemas mediante `Projection`.
- La inferencia de la proyección lanza una única multiplicación matricial; no se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| `kkalyfo/geopres-qwen3-embedding-0.6b-32` | Matriz 32x1024 (32.768 pesos); backbone Qwen3-Embedding-0.6B (0,6B) aparte | no disponible | Sin benchmarks publicados | no disponible | Propietario (`geopres`) |
| `Qwen/Qwen3-Embedding-0.6B` (backbone) | 0,6B | no disponible | no disponible en la informacion | no disponible en la informacion | safetensors (no confirmado en la informacion) |
| PCA / proyeccion aleatoria sobre embeddings | n x 1024 (sin entrenamiento) | no aplica | No preserva distancias de forma explícita | Libre | Espacio de pesos estándar (numpy, safetensors) |
| UMAP / t-SNE sobre embeddings | Estructuras no lineales de entrenamiento | no aplica | Buenas en visualización; malas en distancia euclídea global | Libre | No aplica |

No se han podido contrastar benchmarks frente a la línea base de 1024 dimensiones ni frente a otros métodos de reducción, porque la card no publica métricas.

## Limitaciones y advertencias

- No es un modelo de embeddings autónomo: requiere embeddings de `Qwen/Qwen3-Embedding-0.6B` calculados con el mismo pooling, normalización y prefijos que los datos de entrenamiento; cualquier otra pipeline invalida la proyección.
- La reducción de 1024 a 32 dimensiones implica pérdida de información; no se informan métricas de calidad en la model card.
- La licencia no está indicada en el repositorio ni en la model card, por lo que el uso comercial debe considerarse no autorizado hasta que el autor la especifique o se aclare.
- Idioma, contexto, cuantizaciones y benchmarks no están documentados: cualquier decisión de producción debe validarse internamente.
- El repositorio tiene 0,0 GB y 35 descargas, sin likes: el modelo está en una fase muy temprana de adopción y no hay evidencia de uso en producción.
- Persisten riesgos de sesgo y alucinación heredados del backbone, aunque el componente solo transforma la geometría de los vectores.
- La librería `geopres` es imprescindible para cargar los pesos; no hay soporte documentado para frameworks alternativos.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-qwen3-embedding-0.6b-32
- Backbone: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Paper: https://arxiv.org/abs/2612.29450
- Repositorio de codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete en PyPI: https://pypi.org/project/geopres/
