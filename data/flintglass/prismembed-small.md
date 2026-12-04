# flintglass/PrismEmbed-Small

## Resumen

Flintglass PrismEmbed-Small es un modelo de embeddings bi-encoder de tipo Matryoshka, desarrollado por Flintglass y publicado bajo licencia Apache-2.0. Con 140 millones de parámetros, se construye sobre el backbone `jhu-clsp/mmBERT-small` y está diseñado como un codificador de frases para tareas de recuperación de información (retrieval) y generación aumentada por recuperación (RAG). Su propuesta central es ofrecer un modelo comercialmente seguro al 100 %, entrenado sin datos de MS MARCO, con una ventana de contexto nativa de 8.192 tokens y capacidad multilingüe declarada de más de 1.800 idiomas.

El modelo resuelve el problema de desplegar embeddings de alta calidad en entornos con restricciones de licencia (por el uso de MS MARCO en muchos modelos populares) y con requisitos de latencia y memoria propios de CPU o dispositivos edge. Para ello combina una arquitectura ModernBERT compacta con dimensiones de embedding truncables mediante Matryoshka (384, 256 y 128 dimensiones) y exportaciones ONNX listas para inferencia sin PyTorch.

Su relevancia actual radica en que compite con modelos mucho mayores: según la model card, supera a `all-MiniLM-L6-v2` en +7,82 puntos en la media de siete benchmarks y supera a `Qwen3-Embedding-0.6B` (4,3 veces más grande) en el benchmark LongDoc-8K, con una latencia en CPU de 107 ms por consulta de 256 tokens en modo INT8. Es, por tanto, una opción orientada a pipelines RAG de bajo coste con contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder (ModernBERT, backbone `jhu-clsp/mmBERT-small`) con Mean Pooling + L2 Normalize |
| Parametros totales | 140.493.696 (140M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE nativo) |
| Tipos de cuantizacion | ONNX FP32, ONNX INT8 (QUInt8 por canal); cuantizacion adicional via herramientas estándar de sentence-transformers/onnxruntime no documentada |
| Idiomas soportados | 1.800+ idiomas (vocabulario mmBERT de 256K); etiquetado como `en` y `multilingual` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx` FP32, 563 MB; `onnx/model_quantized.onnx` INT8, 534 MB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo bi-encoder sobre el backbone ModernBERT `jhu-clsp/mmBERT-small`, con pooling de media y normalización L2, y una dimensión de embedding de 384 que puede truncarse a 256 o 128 dimensiones gracias a Matryoshka Representation Learning. No requiere prefijos de prompt, lo que simplifica su integración como reemplazo directo en `sentence-transformers`.

El entrenamiento se realizó en dos etapas. La primera consistió en un preentrenamiento contrastivo bidireccional con InfoNCE simétrico y pérdida Matryoshka multiescala sobre 580.710 pares, durante 2 épocas, con negativos en lote de 384–512 entre GPUs, usando exclusivamente datasets Apache-2.0, MIT y CC-BY-4.0 (`allenai/gooaq` 350K, `qiaojin/PubMedQA` 115,6K, `miracl/miracl` 74,8K en 16 idiomas, `mr-tydi` 18,2K en 11 idiomas, `ServiceNow/repliqa` 13,7K y `Shitao/MLDR` 8,5K en 13 idiomas). La segunda etapa aplicó InfoNCE con negativos duros y destilación KL desde un teacher cross-encoder (`Qwen/Qwen3-Reranker-4B`, Apache-2.0) sobre 105.558 grupos de 8 documentos, en contextos de 1.024 a 8.192 tokens y en todos los prefijos Matryoshka. Se aplicó deduplicación SHA-256 estricta frente a los siete benchmarks de evaluación para evitar fuga de datos.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y recuperación densa.
- Recuperación de información (retrieval) zero-shot sobre corpus completos, incluido contexto largo de hasta 8.192 tokens.
- Embeddings Matryoshka truncables a 384, 256 y 128 dimensiones sin reentrenamiento.
- Soporte multilingüe declarado de más de 1.800 idiomas.
- Inferencia en CPU mediante ONNX Runtime sin dependencia de PyTorch, con paridad de coseno de 0,9975 en INT8.
- Integración directa con `sentence-transformers` y con Text Embeddings Inference (tag `text-embeddings-inference`).
- No soporta tool calling, agentes, visión ni audio: es un modelo exclusivamente de extracción de características (feature-extraction).

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar manuales y artículos con embeddings de 384 dimensiones y recuperar por similitud coseno, aprovechando el contexto de 8.192 tokens para fragmentos largos sin trocear en exceso.
- RAG sobre corpus científicos y biomédicos: el entrenamiento incluye PubMedQA y MIRACL, por lo que es adecuado para recuperar pasajes de literatura médica antes de pasarlos a un LLM generador.
- Despliegue en edge o CPU: con ONNX INT8 y 107 ms por consulta de 256 tokens en 4 hilos, encaja en servicios sin GPU o en dispositivos con recursos limitados.
- Deduplicación y clustering de documentos multilingües: los embeddings normalizados permiten agrupar textos por similitud en pipelines de limpieza de datos.
- Filtrado previo en sistemas de recomendación de contenido: calcular similitud entre consultas de usuario y catálogos de artículos con vectores truncados a 128 dimensiones para reducir memoria en la base de datos vectorial.
- Recuperación en aplicaciones comerciales con requisitos de licencia estrictos: al ser Apache-2.0 y no usar MS MARCO, puede integrarse en productos propietarios sin las restricciones de otros modelos.
- Segunda etapa de reranking ligera: combinado con los rerankers PrismRerank del mismo autor, forma un pipeline de dos etapas para búsqueda de alta precisión.

## Benchmarks y rendimiento

Resultados de recuperación densa zero-shot (NDCG@10) publicados en la model card, evaluados sobre el corpus completo de cada benchmark:

| Modelo | Parametros | Dim | Contexto max. | SciFact | NFCorpus | FiQA | ArguAna | TREC-COVID | BEIR-5 media | Mr.TyDi (11 idiomas) | LongDoc-8K | Media 7 | MRL 128d media 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `all-MiniLM-L6-v2` | 22M | 384 | 256 | 62,30 | 29,47 | 28,77 | 35,70 | 50,77 | 41,40 | 23,76 | 59,98 | 41,54 | 37,05 |
| `multilingual-e5-small` | 118M | 384 | 512 | 64,84 | 31,03 | 28,32 | 29,86 | 64,63 | 43,74 | 96,89 | 62,72 | 54,04 | 44,04 |
| `BAAI/bge-m3` | 568M | 1024 | 8.192 | 61,97 | 31,45 | 32,83 | 39,44 | 62,87 | 45,71 | 97,26 | 72,51 | 56,90 | 45,39 |
| `Qwen/Qwen3-Embedding-0.6B` | 600M | 1024 | 32K | 66,86 | 34,72 | 35,41 | 46,35 | 75,31 | 51,73 | 92,84 | 66,23 | 59,67 | 54,49 |
| **PrismEmbed-Small** | **140M** | **384** | **8.192** | **52,42** | **21,56** | **20,79** | **34,00** | **56,07** | **36,97** | **89,99** | **70,72** | **49,36** | **46,51** |
| PrismEmbed-Multilingual | 307M | 768 | 8.192 | 57,07 | 27,55 | 23,38 | 35,73 | 63,50 | 41,45 | 91,57 | 75,54 | 53,48 | 48,19 |
| PrismEmbed-Large | 395M | 1024 | 8.192 | 62,97 | 25,59 | 28,15 | 37,13 | 61,68 | 43,10 | 76,84 | 70,79 | 51,88 | 48,33 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 140M parámetros; en FP32 ocupa aproximadamente 0,56 GB y en INT8 unos 0,14 GB de pesos, por lo que la memoria necesaria es mínima incluso con overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre, incluidas RTX 3060, RTX 4090, A100 y H100; el modelo no requiere GPUs de datacenter.
- Cabe holgadamente en GPU de consumo y también funciona solo en CPU.
- Opciones de despliegue: `sentence-transformers`, `onnxruntime` (FP32 o INT8), Text Embeddings Inference (TGI), llama.cpp no aplica (no es modelo generativo) y Ollama no aplica.
- Latencia y throughput: 107 ms por consulta de 256 tokens en CPU con 4 hilos en modo INT8; no se publican datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Media 7 benchmarks | Notas |
|---|---:|---:|---:|---|---:|---|
| PrismEmbed-Small | 140M | 384 (MRL 256/128) | 8.192 | Apache-2.0 | 49,36 | Sin MS MARCO, multilingüe 1.800+ idiomas |
| `all-MiniLM-L6-v2` | 22M | 384 | 256 | Apache-2.0 | 41,54 | Muy ligero, contexto corto, menor rendimiento |
| `multilingual-e5-small` | 118M | 384 | 512 | MIT | 54,04 | Mejor media global, pero contexto de 512 y depende de prefijos |
| `BAAI/bge-m3` | 568M | 1024 | 8.192 | MIT | 56,90 | Usa MS MARCO, 4 veces más parámetros |
| `Qwen/Qwen3-Embedding-0.6B` | 600M | 1024 | 32K | Apache-2.0 | 59,67 | Mayor calidad global, 4,3 veces más parámetros |

## Limitaciones y advertencias

- En la media global de siete benchmarks (49,36) queda por debajo de `multilingual-e5-small` (54,04), `bge-m3` (56,90) y `Qwen3-Embedding-0.6B` (59,67); su ventaja se concentra en contexto largo y eficiencia, no en precisión absoluta.
- Rendimiento notablemente bajo en NFCorpus (21,56) y FiQA (20,79) frente a competidores, lo que limita su uso en dominios financiero y biomédico específicos pese al entrenamiento con PubMedQA.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la recuperación puede devolver pasajes irrelevantes si el corpus no se ajusta al dominio de entrenamiento.
- La cobertura de 1.800+ idiomas proviene del backbone mmBERT; la model card no aporta evaluaciones por idioma más allá de Mr.TyDi (11 idiomas), por lo que el rendimiento en idiomas de bajos recursos no está verificado.
- Aunque la licencia es Apache-2.0 y comercialmente segura, conviene revisar las licencias de los datasets de entrenamiento (Apache-2.0, MIT, CC-BY-4.0) si se redistribuye el modelo.
- El modelo tiene solo 26 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es aún muy limitada.
- No soporta generación de texto, tool calling ni agentes; su uso está restringido a extracción de características y similitud semántica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismEmbed-Small
- Demo en vivo (ONNX INT8 + explorador Matryoshka): https://huggingface.co/spaces/flintglass/PrismEmbed-Demo
- PrismEmbed-Multilingual: https://huggingface.co/flintglass/PrismEmbed-Multilingual
- PrismEmbed-Large: https://huggingface.co/flintglass/PrismEmbed-Large
- PrismRerank-Large: https://huggingface.co/flintglass/PrismRerank-Large
- PrismRerank-Multilingual: https://huggingface.co/flintglass/PrismRerank-Multilingual
- PrismRerank-Small: https://huggingface.co/flintglass/PrismRerank-Small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
