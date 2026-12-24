# litert-community/LFM2.5-Embedding-350M

## Resumen

LFM2.5-Embedding-350M en formato LiteRT es la conversión a `.tflite` (y a `.litertlm`) del modelo de embeddings multilingüe LiquidAI/LFM2.5-Embedding-350M, realizada por la comunidad litert-community. Se trata de un bi-encoder denso de 350 millones de parámetros construido sobre el backbone híbrido LFM2 (convoluciones cortas con compuerta y atención de consultas agrupadas) que genera un único vector de 1024 dimensiones, L2-normalizado, por cada texto de entrada.

El objetivo del modelo es la recuperación de información, la búsqueda semántica y los pipelines de RAG en entornos sin conexión, ejecutándose íntegramente en CPU. La conversión a LiteRT (el runtime on-device de Google, antiguo TensorFlow Lite) permite desplegarlo en móviles Android, iPhone y equipos de escritorio con tamaños de fichero de entre 370 y 712 MB según la receta de cuantización.

Su relevancia actual radica en que traslada un encoder de calidad de servidor a hardware de borde con una pérdida de calidad medida prácticamente nula: la variante fp16 es bit a bit idéntica a la referencia PyTorch en fp32, y la variante int8 mantiene métricas de recuperación muy cercanas, con un pico de memoria de 1,2 GiB verificado en iPhone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder denso sobre backbone híbrido LFM2 (convoluciones cortas con compuerta + atención de consultas agrupadas) |
| Parametros totales | 350 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 dynamic-range (`wi8fc`: lineales y embedding en int8, convoluciones en float) y fp16 |
| Idiomas soportados | en, es, de, fr, it, pt, ar, sv, no, ja, ko (11 idiomas) |
| Licencia | lfm1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | TFLite (`.tflite`), LiteRT-LM (`.litertlm`); modelo base en safetensors/PyTorch |

## Arquitectura y entrenamiento

El modelo es un bi-encoder denso derivado de LiquidAI/LFM2.5-Embedding-350M, cuyo backbone LFM2 combina convoluciones cortas con compuerta y atención de consultas agrupadas (grouped-query attention). La conversión no modifica la arquitectura: agrupa las operaciones en un grafo TFLite con cuatro firmas estáticas de batch 1 y longitud variable fija (`embed_64`, `embed_128`, `embed_256`, `embed_512`), todas con salida `output_0` de tipo float32 y forma `[1, 1024]`.

El pooling y la normalización están integrados en el grafo: la salida corresponde al token de posición 0 (CLS) ya normalizado en L2, de modo que un producto escalar equivale a la similitud coseno. El relleno se anula dentro del grafo antes de las convoluciones y se enmascara en la atención, por lo que el vector resultante es idéntico bit a bit independientemente de la firma elegida (`embed_64` frente a `embed_512`). El contrato de inferencia exige prefijos asimétricos con espacio final (`query: ` para consultas y `document: ` para pasajes), tal como define `config_sentence_transformers.json` en el repositorio base. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de embeddings de texto: un vector de 1024 dimensiones, L2-normalizado, por texto.
- Similitud semántica entre frases y recuperación de información (pipeline `sentence-similarity`).
- Búsqueda semántica y construcción de índices vectoriales para RAG.
- Soporte multilingüe en 11 idiomas: inglés, español, alemán, francés, italiano, portugués, árabe, sueco, noruego, japonés y coreano.
- Prompts asimétricos específicos para consulta y documento.
- Pooling CLS y normalización L2 integrados en el grafo (sin postprocesado en host).
- Modo de firma estática de 64, 128, 256 o 512 tokens sin cambiar el vector de salida.
- Estrategias de desbordamiento de entrada: error por defecto, `TRUNCATE` o `CHUNK_AND_AVERAGE`.
- Recorte de dimensión de salida (`output_size=256` conserva las 256 primeras dimensiones).
- Ejecución totalmente offline en CPU mediante LiteRT y LiteRT-LM `EmbeddingEngine` (Python, C y Kotlin).
- No es un modelo generativo: no soporta tool calling, agentes, visión ni audio.

## Casos de uso

- Busqueda semantica offline en aplicaciones moviles: con 370 MB en int8 y un pico de 1,2 GiB, el modelo puede indexar y consultar notas, correos o documentos locales en un iPhone o un Android sin enviar datos a la nube.
- RAG en el dispositivo para asistentes personales: genera los embeddings de los pasajes con el prefijo `document: ` al indexar y los de la consulta con `query: ` al recuperar, manteniendo la privacidad del corpus completo.
- Deduplicacion y agrupacion de documentos en el cliente: la similitud coseno directa sobre los vectores CLS permite detectar duplicados o agrupar textos similares en aplicaciones de gestión documental.
- Filtrado de contenido y moderacion local: comparar la similitud de mensajes entrantes frente a una lista de ejemplos etiquetados permite bloquear contenido antes de cualquier transmisión de red.
- Busqueda en centros de datos o entornos air-gapped: la ejecución en CPU sin dependencias de red lo hace adecuado para índices de conocimiento internos donde no está permitido usar APIs externas.
- Recomendacion de contenido multilingue: los 11 idiomas soportados permiten comparar consultas en un idioma con catálogos en otro dentro del mismo espacio vectorial.
- Clasificacion zero-shot por similitud: incrustar prototipos por etiqueta y asignar la clase más cercana a cada texto entrante en pipelines de etiquetado por lotes.
- Sistemas de preguntas y respuestas sobre FAQ: recuperar la pregunta más similar del histórico para sugerir respuestas automáticas en aplicaciones de soporte sin conexión.

## Benchmarks y rendimiento

Métricas medidas frente a la referencia PyTorch fp32 (`Lfm2BidirectionalModel` + CLS + normalize) con las mismas entradas:

| Variante | STS17 Spearman (11 pares) | NanoSciFact nDCG@10 | recall@5 | hit@1 |
|---|---|---|---|---|
| PyTorch fp32 (referencia) | 0.6720 | 0.8540 | 0.920 | 0.780 |
| fp16 | 0.6720 | 0.8540 | 0.920 | 0.780 |
| int8 (wi8fc) | 0.6721 | 0.8 (valor truncado en la fuente) | No disponible | No disponible |

La variante fp16 es bit a bit idéntica a la referencia en todas las métricas. No hay datos publicados en la información disponible sobre benchmarks estándar comparativos tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings.

Rendimiento medido (CPU, un texto, conjunto de verificación de 10 textos de 6 a 70 tokens, mediana):

| Dispositivo | Runtime | Inicializacion | Por texto |
|---|---|---|---|
| Galaxy S26 (SM-S942Q, Android 16) | litertlm-android 0.17.0, Kotlin `EmbeddingEngine` | 1,86 s | 22-33 ms |
| Mac (M4 Max) | litert-lm 0.17.0, Python | 0,3 s | 19 ms (wi8fc) / 28 ms (fp16) |

## Requisitos de hardware

- VRAM/ram: la variante `wi8fc` ocupa 371 MB en disco (370 MB en `.litertlm`) con un pico medido de 1,2 GiB en iPhone; la variante fp16 ocupa 712 MB (647 MB en `.litertlm`) y requiere un pico de 5,8 GiB, aunque carga en un iPhone de 12 GB.
- GPU recomendadas: no requiere GPU; la inferencia está pensada para CPU. No hay datos publicados sobre aceleración en GPU, NPU o neural cores.
- Cabida en GPU de consumo: no aplica, el modelo está optimizado para CPU y se ejecuta en móviles.
- Opciones de despliegue: LiteRT (`com.google.ai.edge.litert:litert` en Android), LiteRT-LM `EmbeddingEngine` en Python, C y Kotlin (`com.google.ai.edge.litertlm:litertlm-android:0.17.0`, requiere Kotlin 2.4) y el modelo original en PyTorch vía el repositorio base. No se proporcionan instrucciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: entre 19 y 33 ms por texto en CPU (single text, 6 a 70 tokens); la inicialización es de 1,86 s en Galaxy S26 y 0,3 s en Mac M4 Max. No se publica throughput por lotes.
- Precisión de la conversión: una conversión sin modificar con `litert_torch.convert` coincidió con el original en 4e-7 sobre un Galaxy S26 (LiteRT 2.2.0, Android 16).

## Comparativa con modelos similares

No se han publicado en la información disponible datos comparativos con otros modelos de embeddings en formato LiteRT, como podrían ser familias de encoders ligeros tipo MiniLM o e5-small convertidas a on-device. Se detallan solo las diferencias internas entre las variantes del propio modelo:

| Variante | Tamano | Pico de memoria | Calidad frente a fp32 | Uso recomendado |
|---|---|---|---|---|
| int8 `wi8fc` (.tflite) | 371 MB | 1,2 GiB | STS17 0.6721; NanoSciFact 0.8 (truncado) | Movil y escritorio |
| fp16 (.tflite) | 712 MB | 5,8 GiB | Identica bit a bit | Escritorio |
| int8 `wi8fc` (.litertlm) | 370 MB | No disponible | Identica a la ruta `.tflite` (coseno 1.000000) | `EmbeddingEngine` |
| fp16 (.litertlm) | 647 MB | No disponible | No disponible | `EmbeddingEngine` |

## Limitaciones y advertencias

- Solo disponible para tokens de hasta 512; las entradas más largas devuelven un error por defecto y requieren configurar `TRUNCATE` o `CHUNK_AND_AVERAGE`.
- Los prefijos `query: ` y `document: ` con espacio final son obligatorios: omitirlos degrada los resultados de forma silenciosa.
- El pooling CLS y la normalización L2 ya están en el grafo; aplicarlos de nuevo corrompe los vectores.
- En LiteRT-LM `EmbeddingEngine` es obligatorio mantener `insert_special_tokens` en su valor por defecto (`True`): el tokenizador del runtime no ejecuta el post-procesador del tokenizador y desactivar la opción devuelve vectores incorrectos silenciosamente.
- La variante fp16 requiere 5,8 GiB de pico y puede provocar cierres por memoria en móviles aunque el fichero cargue; para dispositivos limitados debe usarse `wi8fc`.
- La licencia lfm1.0 no es una licencia open source estándar: es un acuerdo de licencia propio de Liquid AI cuyas condiciones de uso comercial deben revisarse en el archivo `LICENSE` antes de producción.
- No hay datos sobre sesgos ni sobre riesgos de alucinación, aunque al tratarse de un modelo de embeddings no genera texto.
- El modelo no es generativo ni soporta tool calling, agentes o multimodalidad.
- El tamaño del repositorio es de 5,6 GB, muy superior a los ficheros individuales, por lo que la descarga completa del repositorio debe considerarse antes de su uso.
- Algunos valores de la tabla de calidad de la variante int8 aparecen truncados en la model card, por lo que las métricas de recall y hit de esa variante no son verificables con la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/LFM2.5-Embedding-350M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M
- Benchmark de conversión LiteRT en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
