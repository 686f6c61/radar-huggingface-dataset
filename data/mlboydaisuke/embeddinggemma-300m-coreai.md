# mlboydaisuke/embeddinggemma-300m-CoreAI

## Resumen
EmbeddingGemma 300m Core AI es la exportación del modelo de embeddings `google/embeddinggemma-300m` de Google al formato `.aimodel` propietario de Core AI, el runtime on-device de Apple que sustituye a Core ML en iOS 27 y macOS 27. El modelo resuelve el problema de la búsqueda semántica y el RAG completamente en dispositivo, sin conexión a servidores externos: un único grafo estático ejecuta el pipeline completo de sentence-transformers (transformer, mean pooling, proyección densa y normalización L2) y devuelve un embedding normalizado de 768 dimensiones por llamada.

El export lo mantiene el usuario `mlboydaisuke` como parte de su Core AI Model Zoo, una colección de 75 modelos convertidos con recetas reproducibles. La relevancia de esta versión concreta reside en su integración con Apple Silicon y con el framework CoreAIKit (`TextEmbedder`), que aplica automáticamente los prefijos de prompt de recuperación (`task: search result | query: ` y `title: none | text: `) que utiliza el modelo original. El tamaño del repositorio es de 2.5 GB y la descarga es única y autónoma.

El modelo está pensado para desarrolladores de aplicaciones macOS/iOS que quieren implementar indexación y consulta semántica local de documentos con privacidad total, latencia de milisegundos y sin coste de inferencia en la nube. El export se distribuye exclusivamente en fp32 porque, según la model card, las versiones fp16 producen embeddings con NaN en dispositivo debido al desbordamiento de activaciones de Gemma3 en media precisión.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 3 (base de `google/embeddinggemma-300m`) exportado como grafo estático de Core AI; tamaño de parámetros del transformer no disponible en detalle |
| Parámetros totales | 300 millones (según nombre del modelo; cifra exacta no disponible) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 256 tokens (fijada en el contrato del grafo: `input_ids` de forma [1, 256]) |
| Tipos de cuantización | No disponible. El export se distribuye en fp32; la model card advierte que fp16 y autocast mixto producen NaN |
| Idiomas soportados | No disponible en el export (heredado del modelo upstream; consultar `google/embeddinggemma-300m`) |
| Licencia | Gemma Terms of Use (upstream); el script de conversión sigue el patrón de recetas de `apple/coreai-models` con licencia BSD-3-Clause |
| Formato de pesos | `.aimodel` (bundle Core AI con `embeddinggemma-300m_float32_static.aimodel`, tokenizer HF y `reference.json`); sin safetensors ni GGUF |

Otras especificaciones del contrato del grafo:

| Parámetro | Valor |
|---|---|
| Entrada `input_ids` | [1, 256], int32 (pad id 0, máscara 0 en padding) |
| Entrada `attention_mask` | [1, 256], int32 |
| Salida `embedding` | [1, 768], fp32, normalizada L2 |
| Precisión | fp32 (paridad con pipeline de SentenceTransformer hasta 6 decimales) |
| Uso de GPU/NPU | GPU o Neural Engine vía runtime Core AI de Apple |

## Arquitectura y entrenamiento
El export encapsula en un único grafo estático de Core AI el pipeline completo de embedding de `google/embeddinggemma-300m`: encoder transformer, mean pooling con máscara, proyección densa a 768 dimensiones y normalización L2. Como el grafo es estático, la secuencia de entrada está fijada a 256 tokens y se rellena con pad 0 y máscara 0, lo que simplifica la planificación del runtime y reduce el overhead de ejecución en dispositivo.

No se dispone en la información proporcionada de datos sobre el entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO o técnicas de atención innovadoras). La model card del export solo documenta el proceso de conversión: exportación con `coreai-torch` siguiendo los patrones de recetas de `apple/coreai-models`, con validación de paridad numérica mediante `reference.json` (cosenos de referencia frente al pipeline de torch). La elección de fp32 frente a fp16 responde a un hallazgo empírico de la conversión: las activaciones propias de arquitectura Gemma3 desbordan la precisión half en Neural Engine/GPU, produciendo NaN en los embeddings, por lo que el autor descarta las variantes de media precisión.

El repositorio incluye además el tokenizer en formato Hugging Face y no contiene pesos safetensors ni GGUF, únicamente el bundle `.aimodel` propietario. El autor maneja además una colección asociada de 75 modelos exportados a este formato y un repositorio público de peticiones de modelos.

## Capacidades
- Generación de embeddings de frases y documentos con fines de extracción de características (`feature-extraction`) y similitud semántica (`sentence-similarity`).
- Pipeline completo en grafo: transformer, mean pooling, proyección a 768 dimensiones y normalización L2 en una sola llamada.
- Prefijos de prompt de recuperación (`task: search result | query: ` y `title: none | text: `) aplicados automáticamente por `TextEmbedder` de CoreAIKit.
- Búsqueda semántica on-device con privacidad total: los datos no salen del dispositivo, ejecución en GPU o Neural Engine de Apple Silicon (iOS 27 / macOS 27).
- API Swift de fácil integración (`TextEmbedder.embed(document:)`, `TextEmbedder.embed(query:)`, `TextEmbedder.cosineSimilarity`).
- Paridad numérica verificada con el pipeline de SentenceTransformer en torch hasta 6 decimales.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, audio ni modo de razonamiento explícito; se trata exclusivamente de un modelo de embedding.

## Casos de uso
- Búsqueda semántica dentro de apps macOS/iOS: el desarrollador indexa los documentos del usuario generando embeddings con `TextEmbedder` y ejecuta recuperación por similitud coseno localmente, sin servidores ni peticiones de red, preservando la privacidad del contenido.
- RAG on-device en asistentes personales: el modelo literalmente acompaña al LLM local (por ejemplo, un Qwen3-8B exportado a Core AI, como indica la model card del runtime) extrayendo fragmentos relevantes del corpus del usuario antes de pasarlos al generador.
- Deduplicación y agrupación de documentos: la similitud coseno permite detectar notas, correos o archivos duplicados o semánticamente próximos en aplicaciones de gestión documental local.
- Clasificación semántica de tickets o mensajes: aunque no es un clasificador, los embeddings permiten construir clasificadores k-NN o prototipos sobre pocos ejemplos anotados, ejecutados íntegramente en el dispositivo.
- Recomendación de contenido local: en apps de lectura, música o noticias con corpus limitado, el embedding de 768 dimensiones permite construir un índice de recomendación por proximidad temática sin extracción de conocimiento.
- Filtrado de duplicados en pipelines de ingesta de datos: en flujos de preprocesado en Mac, el modelo sirve para detectar documentos casi idénticos antes de incorporarlos a un corpus de entrenamiento.
- Prototipado rápido de aplicaciones de análisis: al ser un bundle de 2.5 GB ejecutable con una API Swift de pocas líneas, encaja en pruebas de concepto en Mac con Apple Silicon sin necesidad de infraestructura.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La model card sí documenta dos métricas de validación y una referencia (no de calidad, sino de rendimiento del runtime):
- Paridad numérica: cross-runtime parity vs pipeline torch SentenceTransformer exacta hasta 6 decimales, verificada mediante `reference.json`.
- Estado de calidad: las variantes fp16 y autocast mixto producen NaN en dispositivo; solo fp32 se distribuye.
- Referencia del runtime (medida en otro modelo de la misma colección, Qwen3-8B 4-bit, no de este): 94 tokens/s de decodificación en GPU M4 Max, frente a 90 en MLX bajo el mismo protocolo (benchmark `apple-silicon-llm-bench`, macOS 27 beta 26A5353q, 2026-06-11). Estos datos no corresponden a EmbeddingGemma 300m Core AI.

## Requisitos de hardware
- Computadoras compatibles: Apple Silicon con macOS 27 o iOS 27, dado que el runtime Core AI solo existe en esas plataformas.
- VRAM / memoria unificada: no hay estimación específica publicada; el bundle `.aimodel` en fp32 ocupa parte de los 2.5 GB del repositorio (incluyendo tokenizer y archivo de referencia), por lo que conviene reservar del orden de ese orden de memoria unificada, sin cifra confirmada.
- GPU recomendadas: cualquier GPU de Apple Silicon expuesta por Core AI (GPU o Neural Engine). No se indican modelos concretos como M1, M2, M4 ni sus variantes.
- GPU de consumo: no procede; el export no es compatible con NVIDIA/AMD ni con CUDA y no incluye pesos GGUF ni safetensors.
- Opciones de despliegue: runtime Core AI (iOS 27 / macOS 27); SDK CoreAIKit (`TextEmbedder`) en Swift. Otros frameworks (llama.cpp, vLLM, TGI, Ollama) no son aplicables a este bundle.
- Latencia y throughput: no disponible. La model card no publica tiempos de ejecución ni throughput para este modelo.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| EmbeddingGemma 300m Core AI (este) | 300 M (cifra del nombre) | 256 tokens (contrato del grafo) | `.aimodel` (Core AI) | Gemma Terms of Use | On-device Apple Silicon; fp32 obligatorio por NaN en fp16; integración Swift |
| google/embeddinggemma-300m (upstream) | 300 M | no disponible en esta ficha | safetensors (Hugging Face, sentence-transformers) | Gemma Terms of Use | Modelo original en PyTorch; puede ejecutarse en CPU/GPU genéricas; sin contrato de grafo estático |
| Modelos de embedding on-device alternativos | No disponible | No disponible | Formatos como Core ML, GGUF o MLX | No disponible | No hay datos comparables en la información proporcionada |

La comparativa más relevante es contra el modelo upstream, dado que el export hereda arquitectura y licencia; la diferencia principal es de despliegue (formato `.aimodel` estático, 256 tokens, fp32, API Swift) frente a un checkpoint de sentence-transformers en PyTorch. No hay benchmarks publicados en esta ficha para comparar calidad de embeddings con otras opciones.

## Limitaciones y advertencias
- Precisión fija a fp32: las variantes fp16 y autocast mixto producen NaN en dispositivo según la model card; no se debe intentar optimizar a media precisión sin validar.
- Ventana limitada a 256 tokens fijada por el grafo estático: los documentos más largos deben fragmentarse y agregarse por pooling de embeddings antes de consultar.
- Requiere macOS 27 / iOS 27 con runtime Core AI: no es ejecutable en versiones anteriores del sistema ni en Linux, Windows o CUDA.
- Licencia Gemma Terms of Use: hay que revisar las cláusulas de uso comercial y la política de marcas y atribución del modelo upstream antes de distribuirlo en producción; el script de conversión, por su parte, sigue licencia BSD-3-Clause de las recetas de `apple/coreai-models`.
- Idioma y multilingüismo: la información de idiomas del export es "no disponible"; debe consultarse la model card de `google/embeddinggemma-300m` antes de asumir cobertura de idiomas distintos del inglés.
- Riesgo de alucinación no aplicable a un extractor de embeddings, pero sí lo es el sesgo herdado del modelo original (no documentado en la información disponible).
- Reputación del export: 123 descargas y 1 like; es un proyecto comunitario de conversión, no un release oficial de Google ni de Apple. Para producción conviene validar la paridad con el checkpoint original y fijar versiones del repositorio.
- La model card del export no publica benchmarks de calidad de recuperación (MTEB u otros), por lo que la idoneidad para dominios especializados debe evaluarse empíricamente.
- El repositorio incluye un `reference.json` con cosenos de referencia para pruebas de paridad, pero no documenta los valores concretos en el README.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/embeddinggemma-300m-CoreAI
- Modelo original: https://huggingface.co/google/embeddinggemma-300m
- Core AI Model Zoo (colección del autor, 75 modelos): https://huggingface.co/collections/mlboydaisuke/core-ai-model-zoo-6a7ff330f753e8dcae04671a
- CoreAIKit (SDK Swift con `TextEmbedder`): https://github.com/john-rocky/coreai-kit
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- Peticiones de modelos on-device: https://github.com/john-rocky/on-device-requests
- Repositorio de recetas de referencia de Apple: https://github.com/apple/coreai-models
- DeviceMark (líder on-device LLM): https://devicemark.github.io/
