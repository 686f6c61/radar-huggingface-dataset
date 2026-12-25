# alexLam03/EmbeddingGemma2-text-5bit-mlx

## Resumen
EmbeddingGemma2-text-5bit-mlx es una versión cuantizada a 5 bits, solo texto, en formato MLX del modelo de embeddings EmbeddingGemma 2 de Google, elaborada por alexLam03 a partir de la conversión BF16 de mlx-community. Su propósito es la búsqueda y el agrupamiento semántico (embedding) de documentos y consultas en Apple Silicon, con un peso de 186 MB.

El original EmbeddingGemma 2 convierte texto, imagen y audio en vectores de 768 dimensiones; esta réplica elimina los codificadores de visión y audio y cuantiza el codificador de texto y su tabla de embeddings a 5 bits afines (grupo de 64). El repo ocupa 0,2 GB y se distribuye con licencia Apache-2.0.

Su relevancia ahora radica en ofrecer resultados de recuperación prácticamente equivalentes al modelo BF16 completo (1489 MB) con una décima parte del tamaño, lo que permite índices de búsqueda vectorial en portátiles con chips de la serie M de Apple.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (codificador de texto de embedding_gemma2, cuantizado) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (pruebas truncadas a 512 tokens) |
| Tipos de cuantización | 5 bits afines, tamaño de grupo 64 |
| Idiomas soportados | Multilingüe (no se detallan los idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo base EmbeddingGemma 2, desarrollado por Google, es un codificador de embeddings que yace texto, imagen y audio en vectores de 768 dimensiones destinados a búsqueda y clustering. En esta versión solo se conserva el codificador de texto; los componentes de audio y visión quedan excluidos y así se indica en `config.json`.

La cuantización se realizó desde los pesos BF16 de `mlx-community/embeddinggemma-2-bf16`, no desde la versión de 8 bits: tanto el codificador de texto como la tabla de embeddings pasaron a 5 bits (cuantización afín, grupo de 64). También se redujo `tokenizer.json` de 32,2 MB a 13,6 MB sin cambios de contenido, eliminando el sangrado del original. No se detalla en la información disponible el corpus de entrenamiento original, el número de tokens ni si hubo RLHF o DPO; sí se afirma que el modelo fue entrenado con prefijos de tarea concretos.

## Capacidades
- Generación de embeddings de texto (feature-extraction) y similitud semántica.
- Búsqueda y recuperación de documentos (retrieval) mediante vectores normalizados.
- Agrupamiento (clustering) de textos a partir de similitudes coseno.
- Soporte multilingüe, con pruebas destacadas en inglés y ruso.
- Uso en Apple Silicon mediante MLX (Python con `mlx-vlm` y Swift con `mlx-swift-lm`).
- Requiere anteponer prefijos de tarea (`task: search result | query: ` y `title: none | text: `) durante la inferencia.
- Sin capacidades de visión, audio ni generación de texto; es exclusivamente un codificador de texto.

## Casos de uso
- Búsqueda semántica en aplicaciones locales de Apple Silicon: con 186 MB de pesos, se puede construir un índice vectorial sobre documentos del usuario y consultarlo sin conexión, usando los prefijos de tarea que espera el modelo.
- Motores RAG para asistentes de escritorio: integrar el modelo en un flujo de preguntas sobre un corpus propio, aprovechando que las diferencias con el BF16 en recuperación están contenido dentro del ruido experimental.
- Agrupamiento de correos o notas personales: generar embeddings de miles de textos y aplicar clustering por similitud coseno para organizar bandejas o carpetas automáticamente.
- Búsqueda multilingüe en portales pequeños: la evaluación en XQuAD inglés y ruso muestra tasas de acierto a top-1 del 93,28 % y 90,59 %, suficiente para preguntas frecuentes o kNN en varios idiomas.
- Integración en apps Swift nativas: mediante `mlx-swift-lm` y la exclusión de componentes de visión y audio, se puede embeber el modelo en una aplicación macOS o iOS para recomendaciones de contenido.
- Clasificación por similitud con etiquetas fijas: embeber las etiquetas de un catálogo una sola vez y comparar cada nueva entrada con la similitud coseno, reduciendo el coste a una única pasada por texto.

## Benchmarks y rendimiento
Resultados aportados por el autor (mlx-vlm 0.8.6, MLX 0.33.0, Apple M4 Pro, textos truncados a 512 tokens, prefijos de recuperación del propio modelo; SciFact: 300 consultas sobre 5183 abstracts; XQuAD: 1190 preguntas por idioma sobre 240 párrafos):

| Build | Pesos | SciFact nDCG@10 | XQuAD inglés top-1 | XQuAD ruso top-1 |
|---|---:|---:|---:|---:|
| Esta build, 5 bits | 186 MB | 85,32 | 93,28 % | 90,59 % |
| 8 bits, archivo de texto | 288 MB | 85,27 | 93,19 % | 90,59 % |
| BF16, todas las entradas | 1489 MB | 85,28 | 93,36 % | 90,84 % |

El autor indica que las diferencias entre builds están dentro del ruido experimental: en SciFact la build de 5 bits está a 0,05 puntos de la de 8 bits, con un intervalo de confianza del 95 % de -0,74 a +0,84. Se probó también 4 bits, con aproximadamente 1,4 puntos menos en una parte de SciFact, y no se publicó. No se han publicado resultados para otros idiomas distintos del inglés y el ruso.

## Requisitos de hardware
- Peso de los pesos: 186 MB en 5 bits, según la ficha del autor (repositorio de 0,2 GB); el BF16 asociado ocupa 1489 MB.
- Ejecución nativa en Apple Silicon mediante MLX; el entorno de medida fue un Apple M4 Pro.
- No se especifica VRAM ni memoria unificada mínima; el tamaño reducido sugiere que cabe en cualquier chip Apple con memoria unificada.
- Opciones de despliegue: Python con `mlx-vlm` (cargando el modelo con `load_embedding_model` y el tokenizador con Transformers) y Swift con `mlx-swift-lm` (excluyendo los componentes `.vision` y `.audio`).
- No se proporcionan datos de latencia ni de throughput.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama u otros motores fuera de MLX.

## Comparativa con modelos similares
| Modelo | Pesos | Dim. vector | SciFact nDCG@10 | Licencia | Formato |
|---|---:|---:|---:|---|---|
| EmbeddingGemma2-text-5bit-mlx (esta build) | 186 MB | 768 | 85,32 | Apache-2.0 | MLX safetensors |
| EmbeddingGemma2-8bit-mlx (texto) | 288 MB | 768 | 85,27 | Apache-2.0 | MLX safetensors |
| embeddinggemma-2-bf16 | 1489 MB | 768 | 85,28 | Apache-2.0 | MLX safetensors |

La build de 8 bits de alexLam03 añade entrada de imágenes y audio en tres archivos; la BF16 de mlx-community cubre todas las modalidades. Las tres comparten la misma dimensionalidad (768) y resultados dentro del margen de error. El autor advierte que no se deben mezclar builds dentro de un mismo índice, porque los vectores son cercanos (coseno aproximado de 0,995) pero no idénticos.

## Limitaciones y advertencias
- Solo procesa texto: no dispone de codificadores de visión ni de audio, ni genera texto.
- Requiere respetar los prefijos de tarea del modelo (`task: search result | query: `, `title: none | text: `); usarlo sin ellos degrada la recuperación.
- Los benchmarks solo cubren inglés y ruso; no hay evaluación en castellano ni en otros idiomas.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí hay riesgo de recuperar documentos semánticamente próximos pero incorrectos, especialmente con truncado a 512 tokens.
- No se deben mezclar vectores de builds distintos (5 bits, 8 bits, BF16) en un mismo índice.
- Licencia Apache-2.0 permite uso comercial; el modelo original es de Google y la conversión BF16 de mlx-community.
- El repositorio no tiene descargas ni likes en el momento de la consulta (0/0) y la información sobre parámetros totales o contexto no se verifica; no se recomienda inferir tamaño de pesos o VRAM a partir del recuento de parámetros.
- La información sobre tamaño de contexto y arquitectura interna no está disponible; los experimentos mencionados truncaron los textos a 512 tokens, por lo que el comportamiento más allá de ese límite no está documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alexLam03/EmbeddingGemma2-text-5bit-mlx
- Modelo base de Google: https://huggingface.co/google/embeddinggemma-2
- Versión BF16 de mlx-community: https://huggingface.co/mlx-community/embeddinggemma-2-bf16
- Build de 8 bits con imagen y audio: https://huggingface.co/alexLam03/EmbeddingGemma2-8bit-mlx
