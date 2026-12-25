# Celarvel/BetterRecall-Embedding-1.2

## Resumen

BetterRecall-Embedding-1.2 es un modelo de embeddings multimodal (texto e imagen) desarrollado por Celarvel, afinado a partir de Google EmbeddingGemma 2 (licencia Apache 2.0). Su objetivo es acercar en un mismo espacio vectorial las capturas de pantalla y las frases con las que un usuario las buscaría, de modo que sea posible recuperar el historial de pantalla por significado y no solo por coincidencia exacta. La dimensión de los vectores de salida es 768.

La rama de texto es la torre de texto original de EmbeddingGemma 2, sin modificar, mientras que la rama de visión sí se ha afinado. Se ha entrenado con pantallas sintéticas de Windows (13 tipos, tema claro y oscuro, subtítulos en inglés y vietnamita) y con pantallas reales de escritorio, Office y móvil. Admite tres presupuestos de tokens por imagen (70, 140 y 280) y puede mezclar vectores generados con presupuestos distintos dentro del mismo índice.

La versión 1.2 solo actualiza la cabeza opcional de detección de NSFW: marca menos imágenes seguras como NSFW y detecta ligeramente más contenido NSFW que la cabeza de la versión 1.1. Los pesos de los embeddings y todos los resultados de recuperación son idénticos a los de las versiones 1.0 y 1.1, por lo que un índice ya construido no necesita re-embeberse. Se distribuye únicamente en formato ONNX, con variantes full y lite en fp32, fp16 e int8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de embeddings multimodal derivado de EmbeddingGemma 2 (torre de texto congelada de la base + torre de visión afinada), exportado a ONNX |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp32, fp16, int8 (variantes full y lite; la tabla de tokens `embed_tokens.bf16` en bf16) |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`text.onnx`, `vision.onnx`, `nsfw_head.onnx`), más `embed_tokens.bf16`, `tokenizer.model` (SentencePiece) y `manifest.json` |
| Dimensión del embedding | 768 (se recomienda normalizar) |
| Presupuestos de imagen | 70, 140 y 280 tokens por captura (pooling 3×3 de parches de 16 px) |
| Tamaño del repositorio | 2,7 GB |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo mantiene la torre de texto de EmbeddingGemma 2 sin cambios y afina únicamente la torre de visión, de modo que los vectores de texto son idénticos a los del modelo base. El flujo de inferencia se divide en dos grafos ONNX: el texto se tokeniza con plantillas específicas (`task: search result | query: {text}` para consultas y `title: none | text: {text}` para documentos), se añaden BOS y EOS, se consultan los ids en `embed_tokens.bf16` y se alimenta `text.onnx` con `inputs_embeds` y `attention_mask`. Para imágenes, se redimensiona la captura al presupuesto elegido y se pasa `pixel_values`, `position_ids` y `pool_weights` a `vision.onnx`, que devuelve tokens suaves que se envuelven con el prefijo y sufijo de imagen y se procesan también por `text.onnx`.

El entrenamiento de la parte de visión combina pantallas sintéticas de Windows (13 tipos, tema claro y oscuro, subtítulos en inglés y vietnamita) con capturas reales de escritorio, Office y móvil. Se entrenó a los tres presupuestos de tokens de imagen (70, 140 y 280), lo que permite mezclar presupuestos en un mismo índice sin re-embeber. Además, para preservar la recuperación de fotos generales se aplicó destilación frente al modelo base congelado sobre datos de repetición de fotos ("photo replay"). La versión 1.2 incorpora una cabeza NSFW opcional (`nsfw_head.onnx` y `nsfw_head.json`) que solo cambia el clasificador de contenido NSFW.

## Capacidades

- Generación de embeddings conjuntos de texto e imagen en un espacio vectorial de 768 dimensiones.
- Recuperación imagen-texto y texto-imagen: búsqueda de capturas de pantalla mediante descripciones en lenguaje natural ("the spreadsheet with the Q3 budget", "ảnh chụp màn hình trình duyệt").
- Búsqueda por contenido de pantallas, incluida la recuperación de una captura por la fotografía que contiene.
- Soporte multilengüe en inglés y vietnamita, tanto en consultas como en subtítulos de entrenamiento.
- Tres presupuestos de tokens de imagen (70, 140 y 280) compatibles entre sí en un mismo índice, para equilibrar precisión y latencia en equipos lentos.
- Modo lite exclusivamente de texto (solo `text.onnx`) que produce vectores compatibles con un índice construido con el modelo completo.
- Clasificación opcional de contenido NSFW mediante cabeza auxiliar.
- No es un modelo generativo: no produce texto ni responde preguntas, solo representaciones vectoriales para recuperación y tareas de feature extraction.

## Casos de uso

- Búsqueda en el historial de pantalla: indexar capturas del escritorio y recuperarlas con consultas descriptivas en inglés o vietnamita gracias a la alineación de capturas y frases en el espacio vectorial.
- Recuperación de documentos de Office por descripción: localizar hojas de cálculo o presentaciones a partir de una frase sobre su contenido, usando la variante full con presupuesto de 280 tokens para máxima precisión.
- Indexación de capturas en equipos con recursos limitados: emplear el presupuesto de 70 tokens o la variante lite/int8 para procesar capturas en un PC doméstico y recalcular después solo las entradas críticas a mayor presupuesto sin re-embeber el resto.
- Búsqueda de fotos por texto y de capturas por la foto que contienen: la destilación frente al base mantiene la recuperación de fotos generales (DOCCI, XM3600) mientras se gana en capturas.
- Moderación o filtrado previo de contenido: usar la cabeza NSFW opcional para marcar capturas antes de almacenarlas o mostrarlas en un buscador.
- Construcción de un índice flexible: mezclar vectores generados a distintos presupuestos (por ejemplo, mitad a 70 y mitad a 280 tokens) y seguir obteniendo una recuperación intermedia (R@1 sintético de 48,6 frente a 40,3 y 59,7).
- Integración en pipelines de búsqueda sobre aplicaciones de escritorio, como Word, Excel o PowerPoint, aunque con rendimiento moderado (GUI-360 R@10 entre 16,12 y 31,62 según presupuesto).

## Benchmarks y rendimiento

Los datos publicados corresponden a Recall (%) sobre conjuntos retenidos, en PyTorch bf16, comparando el modelo base (EmbeddingGemma 2) con la versión 1.0. Las versiones 1.1 y 1.2 mantienen exactamente los mismos números.

| Conjunto | Base 70 | 1.0 a 70 | Base 140 | 1.0 a 140 | Base 280 | 1.0 a 280 |
|---|---|---|---|---|---|---|
| pair_screen | 92,60 | **96,15** | 94,64 | **99,02** | 96,60 | **99,02** |
| pair_photo | 61,21 | **89,13** | 70,26 | **89,96** | 76,00 | **96,68** |
| synth R@1 (capturas sintéticas, inglés) | 31,53 | **40,33** | 41,30 | **50,27** | 51,00 | **59,63** |
| synth R@10 | 49,80 | **61,97** | 60,37 | **71,43** | 70,73 | **78,37** |
| synth_vi R@1 (subtítulos en vietnamita) | 24,50 | **31,07** | 31,90 | **40,43** | 41,60 | **49,10** |
| content R@10 | 72,83 | **76,75** | 75,32 | **77,74** | 75,92 | **78,11** |
| content_all R@10 | 52,40 | **56,57** | 59,70 | **63,80** | 65,33 | **68,53** |
| AgentNet R@10 (escritorios Windows/macOS) | **71,27** | 65,53 | **80,33** | 77,47 | **86,07** | 84,73 |
| AgentNet Ubuntu R@10 | 58,38 | **58,47** | **78,19** | 78,02 | 86,97 | **87,32** |
| GUI-360 R@10 (Word, Excel, PowerPoint) | 14,75 | **16,12** | 22,62 | **24,62** | 27,25 | **31,62** |
| Screen2Words R@10 (apps móviles) | 54,50 | **55,65** | 54,90 | **57,20** | 55,65 | **57,60** |
| DOCCI R@10 (fotos de stock) | 92,75 | 92,75 | 94,80 | **95,00** | 94,25 | 94,70 |
| XM3600 R@1, inglés | 75,10 | **75,90** | 73,00 | **76,60** | 71,40 | **75,30** |
| XM3600 R@1, vietnamita | 84,40 | **85,30** | 82,60 | **85,70** | 80,90 | **84,10** |

Regresión conocida: en escritorios reales de Windows y macOS (AgentNet) el modelo pierde entre 1,3 y 5,7 puntos, más acusadamente a 70 tokens. El resto de conjuntos gana o se mantiene.

## Requisitos de hardware

- Tamaño de los artefactos (descarga y disco): full/fp32 1,4 GB (text.onnx 548 MB + vision.onnx 672 MB); full/fp16 844 MB (275 MB + 337 MB); full/int8 782 MB (215 MB + 331 MB). Variantes lite: fp32 784 MB, fp16 523 MB, int8 466 MB. Cada carpeta incluye además la tabla `embed_tokens.bf16` de 256 MB.
- VRAM o RAM estimada para inferencia: no disponible en la información proporcionada; los pesos ONNX ocupan entre cientos de MB y 1,4 GB según variante, por lo que la huella de inferencia será de ese orden, pero no hay cifras publicadas.
- GPU recomendadas: no disponibles en la información proporcionada. Al ser un modelo de tipos ONNX de tamaño contenido, en principio cabe en GPU de consumo, pero el autor no especifica modelos concretos.
- Opciones de despliegue: Runtime de ONNX (los grafos `text.onnx` y `vision.onnx` se encadenan manualmente con `embed_tokens.bf16`, tokenizador SentencePiece y `manifest.json`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; además, no son modelos generativos, por lo que esos motores no aplican directamente.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que los presupuestos menores (70 tokens) están pensados para PCs lentos y conservan la mayor parte de la mejora.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en recuperación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BetterRecall-Embedding-1.2 | No disponible | No disponible | Ver tabla de benchmarks (AgentNet R@10 65,53–84,73; synth R@1 40,33–59,63) | Apache 2.0 | Hugging Face, ONNX |
| google/embeddinggemma-2 (base) | No disponible | No disponible | Línea base de la tabla anterior | Apache 2.0 | Hugging Face |
| Otros modelos de embedding multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables alternativos en la información proporcionada; la única alternativa documentada es el propio modelo base EmbeddingGemma 2, sobre el que este modelo mejora en prácticamente todos los conjuntos de capturas de pantalla a costa de una regresión moderada en escritorios reales de Windows y macOS.

## Limitaciones y advertencias

- Regresión en escritorios reales Windows/macOS: AgentNet baja entre 1,3 y 5,7 puntos frente al base, sobre todo a 70 tokens. El autor atribuye la causa al estilo de subtítulos de los datos de entrenamiento más que al presupuesto de imagen.
- Rendimiento bajo en aplicaciones de Office reales: GUI-360 R@10 queda entre 16,12 y 31,62 según presupuesto, muy por debajo de los conjuntos sintéticos.
- La torre de texto no está afinada: los vectores de texto son idénticos a los de EmbeddingGemma 2, por lo que cualquier limitación del base en texto se hereda; el modelo no aporta mejoras en recuperación textual pura.
- Idiomas: solo inglés y vietnamita; no hay soporte declarado para castellano ni otros idiomas.
- Calidad dependiente del presupuesto: el R@1 sintético varía de 40,33 (70 tokens) a 59,63 (280 tokens); en índices mixtos la precisión queda entre ambos extremos (48,6 en el ejemplo publicado).
- Sesgos y riesgo de alucinación: no hay información proporcionada sobre sesgos; como modelo de embeddings no genera texto, pero sí puede producir recuperaciones incorrectas o falsos positivos en la cabeza NSFW.
- Licencia Apache 2.0: permite uso comercial, pero las versiones 1.0 y 1.1 compartían pesos y resultados con la 1.2; conviene fijar la versión exacta de los artefactos en producción.
- Despliegue manual: los grafos ONNX requieren encadenar texto y visión, gestionar el tokenizador y aplicar las plantillas de prompt exactas (`task: search result | query:` y `title: none | text:`); los errores en estas plantillas degradan la recuperación.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso en producción por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Celarvel/BetterRecall-Embedding-1.2
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
