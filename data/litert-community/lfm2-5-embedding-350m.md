# litert-community/LFM2.5-Embedding-350M

## Resumen

LFM2.5-Embedding-350M es un modelo de embeddings denso y bilingüe-multilingüe desarrollado originalmente por LiquidAI y convertido a LiteRT (el nuevo nombre de TensorFlow Lite) por la comunidad litert-community. Se trata de un bi-encoder que produce un único vector de 1024 dimensiones por texto, pensado para recuperación de información, búsqueda semántica y RAG. Su relevancia radica en que permite ejecutar embeddings multilingües completamente offline en CPU de dispositivos móviles y de escritorio, sin necesidad de GPU ni de conexión a servicios en la nube.

La arquitectura subyacente es LFM2, un backbone híbrido que combina convoluciones cortas con compuertas (gated short-convolutions) y atención con query agrupada (GQA). El modelo tiene 350 millones de parámetros, una longitud máxima de contexto de 512 tokens y soporta 11 idiomas: inglés, español, alemán, francés, italiano, portugués, árabe, sueco, noruego, japonés y coreano.

La conversión a LiteRT ofrece dos recetas de cuantización (int8 de rango dinámico y fp16) en formato `.tflite` y también como ficheros `.litertlm` para el motor `EmbeddingEngine` de litert-lm. El modelo base es `LiquidAI/LFM2.5-Embedding-350M` y la licencia es LFM1.0 (licencia propia de LiquidAI, marcada como "other" en Hugging Face).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder denso sobre backbone híbrido LFM2 (convoluciones cortas con compuertas + atención con query agrupada) |
| Parametros totales | 350 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 de rango dinámico (lineales y embedding en int8, convoluciones en float), fp16 con cómputo float |
| Idiomas soportados | en, es, de, fr, it, pt, ar, sv, no, ja, ko |
| Licencia | LFM1.0 (licencia propia, marcada como "other") |
| Formato de pesos | `.tflite` (LiteRT) y `.litertlm` (LiteRT-LM EmbeddingEngine); modelo base original en safetensors |
| Dimension del embedding | 1024 (CLS, L2-normalizado) |
| Firmas de entrada | `embed_64`, `embed_128`, `embed_256`, `embed_512` (batch-1, formas estáticas con padding a la derecha) |
| Tamano de ficheros | 371 MB (int8 `.tflite`), 712 MB (fp16 `.tflite`), 370 MB (int8 `.litertlm`), 647 MB (fp16 `.litertlm`) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder denso construido sobre el backbone LFM2 de LiquidAI, que combina capas de convolución corta con compuertas y capas de atención con query agrupada (grouped-query attention). La conversión a LiteRT preserva el modelo PyTorch sin modificaciones: según la model card, una conversión con `litert_torch.convert` coincide con el original hasta 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16). La salida es el vector del token CLS (posición 0), ya L2-normalizado dentro del grafo, de modo que un producto escalar simple equivale a similitud coseno.

La innovación técnica más destacable de esta conversión es que el padding se anula dentro del grafo antes de la convolución corta y se enmascara en la atención, de modo que el mismo texto procesado con `embed_64` y con `embed_512` devuelve un vector bit a bit idéntico (verificado en Mac y en dispositivo). El modelo requiere prompts asimétricos con espacio final: prefijo `query: ` para consultas y `document: ` para pasajes, tal como está almacenado en el `config_sentence_transformers.json` del repositorio base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de embeddings de texto: un vector de 1024 dimensiones por texto, L2-normalizado, listo para similitud coseno.
- Recuperación de información y búsqueda semántica multilingüe en 11 idiomas.
- Soporte para RAG (retrieval-augmented generation) con prompts asimétricos query/document.
- Ejecución completamente offline en CPU, sin GPU ni conexión de red.
- Inferencia en dispositivo móvil (Android, iOS) y escritorio (macOS, Linux, Windows).
- Múltiples firmas de longitud (64, 128, 256, 512 tokens) para ajustar el coste computacional al tamaño real del texto.
- Truncado y chunking configurables vía `EmbeddingOptions` (`TRUNCATE` o `CHUNK_AND_AVERAGE`).
- Reducción de dimensionalidad de salida opcional (`output_size=256` conserva las primeras 256 dimensiones).
- No dispone de tool calling, agentes, razonamiento multi-paso, visión ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en aplicaciones móviles offline: el modelo int8 (371 MB) cabe en un iPhone o Android de gama alta y permite indexar y consultar documentos locales sin enviar datos a la nube, con latencias de 22-33 ms por texto en un Galaxy S26.
- RAG en el borde para asistentes personales: usando los prefijos `query: ` y `document: ` se puede construir un índice vectorial local de notas, correos o PDFs y recuperar pasajes relevantes antes de invocar a un LLM, todo en CPU.
- Deduplicación y agrupación de documentos multilingües: al generar vectores comparables entre 11 idiomas, se pueden detectar duplicados o agrupar artículos por temática en pipelines de procesamiento por lotes en escritorio (19 ms por texto en un M4 Max con la variante int8).
- Moderación y clasificación de contenido en el dispositivo: los embeddings permiten comparar textos contra prototipos predefinidos para filtrar spam o contenido no deseado sin salir del terminal.
- Búsqueda dentro de aplicaciones de productividad (notas, correo, mensajería): la firma `embed_64` o `embed_128` reduce el coste para textos cortos manteniendo vectores idénticos a los de `embed_512`, lo que simplifica el diseño del índice.
- Sistemas de recomendación de contenido textual: similitud entre descripciones, titulares o resúmenes para sugerir artículos relacionados en aplicaciones sin backend dedicado.
- Análisis de sentimiento o clustering de reseñas en varios idiomas: los vectores normalizados permiten k-means o clasificadores lineales ligeros directamente en el dispositivo.

## Benchmarks y rendimiento

Calidad medida contra la referencia PyTorch fp32 (`Lfm2BidirectionalModel` + CLS + normalización) sobre las mismas entradas:

| Variante | STS17 Spearman (11 pares) | NanoSciFact nDCG@10 | recall@5 | hit@1 |
|---|---|---|---|---|
| PyTorch fp32 (referencia) | 0.6720 | 0.8540 | 0.920 | 0.780 |
| fp16 | 0.6720 | 0.8540 | 0.920 | 0.780 |
| int8 (wi8fc) | 0.6721 | 0.8490 | no disponible | no disponible |

Rendimiento de inferencia medido (CPU, texto único, conjunto de 10 textos de 6-70 tokens, mediana):

| Dispositivo | Runtime | Inicialización | Por texto |
|---|---|---|---|
| Galaxy S26 (SM-S942Q, Android 16) | litertlm-android 0.17.0, Kotlin `EmbeddingEngine` | 1.86 s | 22-33 ms |
| Mac (M4 Max) | litert-lm 0.17.0, Python | 0.3 s | 19 ms (wi8fc) / 28 ms (fp16) |

El consumo de memoria pico es de 1.2 GiB para la variante int8 y 5.8 GiB para fp16 (esta última carga en un iPhone de 12 GB pero con ese pico).

## Requisitos de hardware

- VRAM/RAM estimada: 1.2 GiB de pico para la variante int8; 5.8 GiB de pico para fp16.
- GPU: no requiere GPU; está diseñado para CPU. No se han publicado requisitos para aceleración GPU.
- Cabe en GPU de consumo: sí, pero no es su caso de uso; el objetivo es CPU de móvil y escritorio.
- Móviles verificados: iPhone (int8 bit-exact, pico 1.2 GiB; fp16 carga en iPhone de 12 GB con pico 5.8 GiB), Galaxy S26 (Android 16).
- Escritorio verificado: Mac M4 Max con litert-lm 0.17.0 en Python.
- Opciones de despliegue: LiteRT (`.tflite`) vía `litert-torch`/`litert_lm`; LiteRT-LM `EmbeddingEngine` (`.litertlm`) en Python, C y Kotlin (`com.google.ai.edge.litertlm:litertlm-android:0.17.0`, requiere proyecto Kotlin 2.4).
- Latencia: 22-33 ms por texto en Galaxy S26; 19 ms (int8) / 28 ms (fp16) en M4 Max.
- Inicialización: 1.86 s en Galaxy S26; 0.3 s en M4 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato edge |
|---|---|---|---|---|---|
| LFM2.5-Embedding-350M (LiteRT) | 350M | 512 | 11 | LFM1.0 | `.tflite`, `.litertlm` |
| LFM2.5-Embedding-350M (original LiquidAI) | 350M | 512 | 11 | LFM1.0 | safetensors |
| Otros modelos de embeddings de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de benchmarks comparativos con otros modelos de embeddings de la misma categoría (por ejemplo, familia BGE, E5 o GTE), por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Longitud máxima de contexto de 512 tokens; las entradas más largas producen error por defecto salvo que se configure `TRUNCATE` o `CHUNK_AND_AVERAGE`.
- Requiere estrictamente los prefijos asimétricos `query: ` y `document: ` con espacio final; omitirlos degrada silenciosamente la calidad de recuperación.
- El pooling CLS y la normalización L2 ya están dentro del grafo: volver a normalizar o hacer pooling adicional altera los resultados.
- En el motor `EmbeddingEngine`, `insert_special_tokens` debe mantenerse en `True`; desactivarlo devuelve vectores incorrectos porque el tokenizador del runtime no ejecuta el post-procesador del tokenizador.
- Licencia LFM1.0 (marcada como "other"): es una licencia propia de LiquidAI, no una licencia open source estándar; es necesario revisar sus términos para uso comercial.
- No se han publicado datos sobre sesgos, tasas de alucinación (no aplica directamente al ser un modelo de embeddings) ni evaluación específica por idioma más allá de los benchmarks citados.
- El rendimiento medido se limita a un conjunto de verificación de 10 textos de 6-70 tokens; no hay datos de throughput en lote a gran escala.
- La variante fp16 requiere 5.8 GiB de pico, lo que la hace inviable en muchos dispositivos móviles pese a cargar en un iPhone de 12 GB.

## Enlaces

- Hugging Face (conversión LiteRT): https://huggingface.co/litert-community/LFM2.5-Embedding-350M
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M
- Benchmark de referencia en Android (LiteRT 2.2.0): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
