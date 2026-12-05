# mlboydaisuke/Granite-Embedding-97M-Multilingual-R2-CoreAI

## Resumen

Granite-Embedding-97M-Multilingual-R2-CoreAI es la exportación a Core AI del modelo de embeddings de IBM `ibm-granite/granite-embedding-97m-multilingual-r2`. Se trata de un codificador ModernBERT de 97 millones de parámetros que produce vectores unitarios de 384 dimensiones mediante pooling CLS y normalización L2, pensado para similitud semántica y recuperación de información multilingüe (incluye japonés e inglés entre sus idiomas). La exportación la firma `mlboydaisuke` y convierte los pesos originales en bundles `.aimodel` estáticos que se ejecutan en la GPU o el Neural Engine de dispositivos Apple con iOS 27 y macOS 27.

Su relevancia radica en que es el embedder más pequeño del catálogo Core AI (390 MB en fp32, frente a 1,2 GB de EmbeddingGemma-300m o 1,1 GB de Qwen3-Embedding-0.6B) y el primero de arquitectura encoder pura del catálogo, ya que el resto son decodificadores causales usados como encoder. Esto lo hace adecuado para búsqueda semántica totalmente local en el dispositivo, sin llamadas a servidor: la app de ejemplo reporta 16,5 ms por consulta en un iPhone 18 Pro.

El modelo no genera texto: una única pasada forward sobre una rejilla de longitud fija devuelve un vector. No hay bucle autorregresivo, ni caché KV, ni cabeza de lenguaje. Se ofrecen variantes con S=128 y S=512, en fp32 y con cuantización de pesos a 8 bits (w8), con bundles precompilados para iPhone 17 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder), 12 capas, hidden 384, 12 cabezas de 32 |
| Parametros totales | 97 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 o 512 tokens segun variante de exportacion (S) |
| Tipos de cuantizacion | fp32 y w8 (pesos a 8 bits con tabla fp32) |
| Idiomas soportados | multilingue, con japones e ingles entre los idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | `.aimodel` (Core AI); tokenizer en `tokenizer.json` |
| Vocabulario | 180.000 tokens |
| Dimension del embedding | 384 (CLS-pooled, L2-normalizado) |
| Atencion | global en capas 0, 3, 6, 9 (RoPE theta 150.000); local en las otras 8 (ventana deslizante de radio 64, RoPE theta 160.000) |
| MLP | GLU de 1536 con SiLU; todo sin bias (atencion, MLP, LayerNorm epsilon 1e-5) |
| Entrada | `input_ids` [1,S] int32, `attention_mask` [1,S] int32; batch = 1 |
| Salida | `embedding` [1,384] fp32 |
| Tokens especiales | CLS 179934, PAD 179935, SEP 179938 |

## Arquitectura y entrenamiento

La arquitectura es un encoder ModernBERT de 12 capas con dimensión oculta 384, 12 cabezas de atención de 32 dimensiones y un MLP GLU de 1536 con activación SiLU. Combina atención global en las capas 0, 3, 6 y 9 (RoPE con theta 150.000) con atención local de ventana deslizante de radio 64 en las ocho capas restantes (129 claves por consulta interior, RoPE theta 160.000). La capa 0 no tiene pre-norm de atención, ya que el LayerNorm de embeddings cumple esa función. El pooling es CLS seguido de normalización L2, ambos dentro del grafo exportado.

El contrato del grafo es estricto: entrada `input_ids` de forma [1,S] en int32 con padding a la derecha con el token 179935, máscara de atención [1,S] en int32, y salida `embedding` [1,384] en fp32. La tokenización exige el `tokenizer.json` del checkpoint con regex `Split(Isolated)`, `ByteLevel` sin espacio prefijo y BPE con `ignore_merges = true`; además, el cuerpo debe truncarse a S−2 antes de envolver con CLS y SEP, y el padding debe usar el token 179935 (no 0). La similitud se calcula por producto escalar entre vectores unitarios y no se contempla truncado de dimensiones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada; esos detalles corresponden al modelo base de IBM. La exportación en sí no reentrena: convierte y valida numéricamente contra el original, con una verificación de paridad que alcanza un coseno mínimo de 0,999999999999407 en fp32 y de 0,999410 en w8.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación (pipeline `sentence-similarity` y `feature-extraction`).
- Codificación de consultas y documentos en un único espacio vectorial de 384 dimensiones, con producto escalar como métrica.
- Soporte multilingüe, con japonés e inglés confirmados entre sus idiomas.
- Ejecución totalmente local en dispositivo (on-device) en Apple Silicon, sin dependencia de red.
- Inferencia de una sola pasada forward: sin generación autorregresiva, sin caché KV y sin cabeza de lenguaje.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica local en aplicaciones iOS y macOS: indexar notas, documentos o correos del usuario y recuperar por significado con consultas de 16,5 ms en un iPhone 18 Pro, sin enviar datos a un servidor.
- Deduplicación y agrupación de textos: calcular embeddings de un corpus y agrupar por similitud coseno para detectar duplicados o near-duplicates en pipelines de datos.
- Clasificación zero-shot por similitud: comparar el embedding de un texto con embeddings de etiquetas descriptivas y asignar la clase más cercana, útil para triaje de tickets o moderación básica.
- RAG en el dispositivo: usar el modelo como retriever en una arquitectura de recuperación aumentada donde el índice vive en el dispositivo y solo se envían al servidor los fragmentos recuperados, reduciendo exposición de datos.
- Filtrado y recomendación de contenido: comparar la similitud entre el perfil de un usuario y candidatos (artículos, productos) calculando embeddings en local con latencia de milisegundos.
- Enrutamiento de consultas multilingües: al soportar japonés e inglés, permite emparejar consultas en un idioma con documentos en otro dentro de un mismo espacio vectorial.
- Indexación incremental en segundo plano: con 5,54 ms por texto en S=128 (mediana en caliente), es viable reindexar lotes pequeños en tareas de background de iOS sin impacto perceptible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de recuperación (MTEB u otros) en la información disponible. La model card indica explícitamente que la calidad de recuperación frente a EmbeddingGemma-300m y Qwen3-Embedding-0.6B no se midió y que el conjunto de 35 textos, 4 consultas y 12 documentos es un instrumento de paridad, no un benchmark.

Los datos medidos disponibles son de rendimiento y paridad numérica en iPhone 17 Pro (iOS 27.0 build 24A437, GPU preferente, 105 muestras en caliente):

| Variante | S | Gate | Coseno minimo vs HF | Error maximo | Carga | Primera tras carga | Mediana en caliente | Huella pico |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| fp32 | 128 | 35/35 | 0,999999999999407 | 1,97e-7 | 81 ms | 23,1 ms | 5,54 ms | 640 MB |
| fp32 | 512 | 35/35 | 0,999999999999486 | 2,38e-7 | 586 ms | 39,9 ms | 20,99 ms | 640 MB |
| w8 / tabla fp32 | 128 | 35/35 | 0,999410 | 5,67e-3 | 61 ms | 25,3 ms | 6,64 ms | 555 MB |

La huella pico corresponde al proceso completo de la app, incluidos tokenizer y hashing de ficheros. El gate de tokenización valida contra `AutoTokenizer` con 681 textos × 2 rejillas = 1.362 casos.

## Requisitos de hardware

- Ejecución exclusiva en Apple Silicon con Core AI (iOS 27 / macOS 27); no hay variantes para CUDA, ROCm ni CPU x86.
- Huella pico medida en iPhone 17 Pro: 640 MB en fp32 y 555 MB en w8, incluyendo el proceso de la app.
- Bundles precompilados para iPhone 17 Pro (`h18p`) y bundles genéricos para macOS 27 e iOS 27; la app de ejemplo descarga la variante `ios/fp32-s128`.
- No requiere GPU de datacenter (A100, H100) ni tarjetas consumer tipo RTX 4090: el despliegue objetivo es el Neural Engine o la GPU integrada del dispositivo.
- Opciones de despliegue: carga nativa mediante `AIModel` con `AIModel.run` (no se usan las variantes `coreai-sequential` ni `coreai-pipelined` de Apple para modelos de lenguaje); exportación con `coreai-torch` y `coreai.llm.export` a bundles `.aimodel`.
- Latencia medida: 5,54 ms (S=128, fp32) y 20,99 ms (S=512, fp32) por texto en caliente; 6,64 ms en w8 con S=128. Throughput no publicado.
- Para referencia del runtime, la model card cita Qwen3-8B 4-bit a 94 tok/s en GPU de M4 Max, dato que no corresponde a este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Despliegue | Notas |
|---|---|---:|---|---|---|---|
| Granite-Embedding-97M-Multilingual-R2-CoreAI | 97 M | 384 | 128 o 512 | apache-2.0 | Core AI (Apple) | Encoder ModernBERT; 390 MB fp32; exportación de terceros |
| EmbeddingGemma-300m | 300 M | no disponible | no disponible | no disponible | no disponible | Citado en la model card como 1,2 GB; calidad relativa no medida |
| Qwen3-Embedding-0.6B | 0,6 B | no disponible | no disponible | no disponible | no disponible | Citado en la model card como 1,1 GB; decodificador causal usado como encoder; calidad relativa no medida |

La comparación de calidad de recuperación entre los tres no está publicada en la información disponible. La ventaja documentada del modelo Granite es el tamaño (390 MB frente a 1,2 GB y 1,1 GB) y su condición de encoder puro, que evita el coste de un decodificador causal.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; usarlo como generador es un error de categoría.
- Calidad de recuperación no medida frente a alternativas; la model card advierte que el conjunto de paridad no es un benchmark.
- La tokenización es frágil: usar un tokenizer estándar de sentence-transformers (que recorta espacios) o un BPE sin `ignore_merges` produce diferencias silenciosas. El padding con 0 en lugar de 179935 y el truncado tras añadir los especiales también rompen la paridad.
- Longitud de contexto limitada a S−2 tokens de cuerpo (126 o 510); los textos más largos se truncan sin aviso.
- Batch fijo de 1 en el grafo exportado; no hay procesamiento por lotes nativo.
- Dependencia de plataforma: requiere iOS 27 o macOS 27 y Core AI; no es portable a otros runtimes sin reconversión.
- La cuantización w8 introduce un error máximo de 5,67e-3 en coseno frente a fp32; aceptable para búsqueda, pero conviene validar en el caso de uso concreto.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base de IBM; no se documenta mitigación específica en la información disponible.
- Licencia Apache-2.0, que permite uso comercial, pero el autor de la exportación es un tercero (`mlboydaisuke`), no IBM; conviene verificar la procedencia de los bundles antes de producción.
- El modelo base referenciado es la revisión `835ad1408…` de `ibm-granite/granite-embedding-97m-multilingual-r2`; cambios en el original no se reflejan automáticamente.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Granite-Embedding-97M-Multilingual-R2-CoreAI
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Zoo card, receta y transcripción del gate: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/granite-embedding-97m/README.md
- Receta de tokenizer sin dependencia de HF: https://github.com/john-rocky/coreai-model-zoo/blob/main/conversion/granite_embedding/_granite_tokenizer.py
- App de ejemplo CoreAISearchiOS: https://github.com/john-rocky/coreai-samples/tree/main/CoreAISearchiOS
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- DeviceMark (leaderboard on-device): https://devicemark.github.io/
