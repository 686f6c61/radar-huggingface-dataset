# kkalyfo/geopres-1m-gte-multilingual-base-512

## Resumen

GeoPres es una proyección lineal entrenada por el usuario kkalyfo (repositorio geopres) que reduce la dimensionalidad de los embeddings generados por el modelo backbone Alibaba-NLP/gte-multilingual-base, pasando de 768 a 512 dimensiones. No es un modelo de lenguaje en sí, sino una matriz de proyección W de tamaño 512 x 768 que preserva las distancias euclídeas por pares entre los embeddings originales. El problema que resuelve es el coste de almacenamiento y búsqueda en bases de datos vectoriales: reducir la dimensión de los vectores permite ahorrar memoria y acelerar la búsqueda por similitud sin reentrenar ni modificar el encoder original.

La relevancia de esta ficha radica en que la proyección se ha entrenado con 1 millón de puntos de datos, en lugar de los 10 millones empleados en el artículo de referencia "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027). El backbone permanece congelado y no se incluye en el repositorio; la inferencia consiste en una única multiplicación de matrices. La librería geopres permite dos flujos: codificar texto y reducir en un paso, o proyectar embeddings ya calculados previamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz de proyección lineal (512 x 768) sobre embeddings de Alibaba-NLP/gte-multilingual-base |
| Parametros totales | 512 x 768 = 393.216 pesos en la matriz de proyección (backbone congelado no incluido) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (depende del backbone gte-multilingual-base, no especificado en la información) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (heredados del backbone no especificado) |
| Licencia | no disponible |
| Formato de pesos | no disponible (librería geopres; el repo ocupa 0.0 GB, se desconoce el formato exacto) |

## Arquitectura y entrenamiento

La pieza central es una transformación lineal W de 512 x 768 entrenada con la herramienta GeoPres para preservar las distancias euclídeas por pares entre los embeddings de entrada de 768 dimensiones y los de salida de 512. El backbone Alibaba-NLP/gte-multilingual-base está congelado y no se redistribuye en este repositorio; la proyección actúa exclusivamente como una capa post-hoc de reducción dimensional. La inferencia se reduce a una multiplicación de matrices, sin necesidad de descargar el encoder si las proyecciones se aplican a embeddings ya calculados.

El entrenamiento utilizó 1 millón de puntos de datos, frente a los 10 millones del artículo original "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027). La model card advierte que la entrada debe ser embeddings de Alibaba-NLP/gte-multilingual-base calculados con el mismo pooling, normalización y prefijos que los datos de entrenamiento. La librería permite el flujo `GeoPres.embed` (codifica y reduce) o `Projection.project` (solo proyecta embeddings preexistentes de 768 a 512).

## Capacidades

- Reducción de dimensionalidad de embeddings de texto de 768 a 512 dimensiones mediante una proyección lineal.
- Preservación de distancias euclídeas por pares entre vectores originales y proyectados.
- Aplicación directa sobre embeddings ya calculados sin descargar el backbone (clase `Projection`).
- Pipeline integrado de codificación y reducción en un solo paso (clase `GeoPres.embed`), que sí descarga el backbone.
- Aptitud para tareas de búsqueda por similitud, clustering y recuperación de información sobre vectores comprimidos.
- No dispone de generación de texto, tool calling, agentes ni capacidades multimodales: no es un modelo generativo.
- Idiomas y cobertura lingüística dependen del backbone gte-multilingual-base, no detallados en la información proporcionada.

## Casos de uso

- Compresión de bases de datos vectoriales: proyectar embeddings de 768 a 512 dimensiones reduce el espacio de almacenamiento un 33 %, útil para índices ANN a gran escala donde el coste de RAM es crítico.
- Búsqueda semántica de bajo coste: aplicar la proyección en una etapa post-hoc sobre embeddings ya indexados para acelerar la similitud coseno frente a vectores completos.
- Deduplicación de documentos a gran escala: las distancias por pares preservadas permiten detectar duplicados cercanos sobre vectores comprimidos sin pérdida significativa de calidad.
- Clustering de corpus multilingües: reducir la dimensión antes de ejecutar k-means o HDBSCAN sobre embeddings de gte-multilingual-base reduce el coste computacional por iteración.
- Evaluación rápida de embeddings precalculados: usar `Projection.from_pretrained` para experimentar con la reducción sin re-codificar textos ni descargar el backbone.
- Integración en pipelines de recuperación híbrida: proyectar las salidas del encoder en lote (batch job) y almacenar los vectores comprimidos en un vector database del que posteriormente se consultará.
- Recuperación de memoria en entornos con límites estrictos: cuando no cabe la base de embeddings completa en RAM, la versión de 512 dimensiones puede aliviar el cuello de botella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- La matriz de proyección tiene 512 x 768 = 393.216 pesos; su huella puede considerarse despreciable y caber en cualquier GPU consumer (p. ej. RTX 3060 o superiores) o incluso en CPU.
- No se especifica la VRAM del backbone Alibaba-NLP/gte-multilingual-base en esta información; si se usa `GeoPres.embed`, la memoria necesaria la dicta ese backbone (no disponible).
- El flujo `Projection.project` no necesita GPU ni descarga de backbone: es una multiplicación de matrices sobre la matriz W.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo. La librería mencionada es `geopres` instalable con `pip install geopres`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| kkalyfo/geopres-1m-gte-multilingual-base-512 | Proyección lineal sobre gte-multilingual-base | 512 | no disponible | Hugging Face + PyPI (geopres) |
| Alibaba-NLP/gte-multilingual-base | Backbone de embeddings | 768 | no disponible | Hugging Face (referenciado en la model card) |
| PCA / proyección aleatoria post-hoc | Reducción dimensional genérica | variable | según implementación | librerías ML estándar |
| Modelos de embeddings nativos de 512 dimensiones (p. ej. variantes compactas de sentence-transformers) | Encoders de embeddings | 512 | no disponible | Hugging Face |

Nota: no se dispone de datos comparativos de rendimiento ni de especificaciones detalladas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo es válida para embeddings de Alibaba-NLP/gte-multilingual-base: la entrada debe calcularse con el mismo pooling, normalización y prefijos que los datos de entrenamiento; con otro encoder la proyección no tiene garantía.
- Entrenada con 1 millón de puntos, frente a los 10 millones del artículo original, por lo que la preservación de distancias puede ser inferior a la reportada en el paper.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido.
- No incluye el backbone; si se necesita codificar texto directamente hay que descargar Alibaba-NLP/gte-multilingual-base aparte y respetar su licencia.
- El repo ocupa 0.0 GB y no se detalla el formato de pesos; conviene verificar la integridad del artefacto antes de integrarlo en producción.
- No es un modelo generativo: no alucina texto, pero tampoco ofrece respuestas; su salida es un vector de 512 dimensiones.
- Idiomas soportados dependen enteramente del backbone; no detallados aquí.
- Al ser una reducción post-hoc, existe pérdida de información inevitable al pasar de 768 a 512 dimensiones; su impacto cualitativo no se cuantifica en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-gte-multilingual-base-512
- Backbone: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Paper: https://arxiv.org/abs/2612.29450
- Código: https://github.com/konstantinoskalyfommatos/geopres
- PyPI: https://pypi.org/project/geopres/
