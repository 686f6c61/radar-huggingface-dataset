# lev615/all-MiniLM-L6-v2

## Resumen

all-MiniLM-L6-v2 es un modelo de codificación de frases (sentence embedding) desarrollado originalmente por el equipo de Sentence-Transformers de Hugging Face y republicado en este repositorio por el usuario lev615. Convierte frases y párrafos cortos en vectores densos de 384 dimensiones que capturan su significado semántico, lo que lo hace útil para búsqueda semántica, agrupamiento (clustering) y similitud entre frases. Es un modelo BERT de tipo MiniLM, con solo 22,7 millones de parámetros, lo que lo sitúa entre los codificadores más ligeros de su categoría.

El modelo parte del checkpoint preentrenado nreimers/MiniLM-L6-H384-uncased y se afina con un objetivo de aprendizaje contrastivo sobre más de 1.000 millones de pares de frases, agregados de conjuntos como S2ORC, StackExchange, MS MARCO, Natural Questions, SNLI, MultiNLI y varios datasets de embedding-data. El resultado es un codificador rápido y de baja huella de memoria que compite en tareas de recuperación semántica con modelos mucho más grandes.

Su relevancia actual radica en su eficiencia: al tener solo 6 capas, 384 dimensiones ocultas y una ventana efectiva de 256 tokens, se puede ejecutar en CPU y en GPUs de consumo con latencias muy bajas, lo que lo convierte en una pieza habitual en pipelines de RAG, deduplicación y motores de búsqueda vectorial. Este repositorio concreto (lev615/all-MiniLM-L6-v2) es una copia del modelo original con licencia Apache 2.0 y pesos en safetensors, ONNX, OpenVINO y Rust.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (MiniLM-L6, 6 capas, 384 dimensiones ocultas, 12 cabezas de atencion) |
| Parametros totales | 22.713.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado por defecto; entrenado con secuencias de 128 tokens) |
| Tipos de cuantizacion | no disponible de forma explicita; compatible con cuantizacion ONNX y OpenVINO |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, pytorch, tf, onnx, openvino, rust |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT con arquitectura MiniLM-L6: 6 capas de atencion multi-cabeza, 384 dimensiones ocultas, 12 cabezas de atencion y un vocabulario BERT uncased. Se inicializa desde nreimers/MiniLM-L6-H384-uncased y se afina con un objetivo contrastivo: dada una frase de un par, el modelo debe identificar cual de las frases muestreadas aleatoriamente del lote era su pareja real, aplicando entropia cruzada sobre la similitud coseno. La salida se obtiene mediante mean pooling con atencion a la mascara y normalizacion L2.

El afinamiento se realizo sobre mas de 1.000 millones de pares de frases, muestreados con probabilidades ponderadas de multiples datasets (S2ORC, StackExchange, MS MARCO, GooAQ, Yahoo Answers, CodeSearchNet, SearchQA, ELI5, SNLI, MultiNLI, WikiHow, Natural Questions, TriviaQA, sentence-compression, flickr30k-captions, altlex, simple-wiki, QQP, SPECTER, PAQ_pairs y WikiAnswers). Se entrenaron 100.000 pasos con batch de 1024 (128 por nucleo de TPU v3-8), learning rate 2e-5 con warmup de 500 pasos, optimizador AdamW y longitud de secuencia de 128 tokens. No se documenta uso de RLHF ni DPO; el entrenamiento es puramente auto-supervisado contrastivo.

## Capacidades

- Generacion de embeddings de frases y parrafos cortos en un espacio vectorial de 384 dimensiones.
- Similitud semantica entre frases y busqueda semantica (semantic search).
- Agrupamiento (clustering) y deduplicacion de textos por similitud coseno.
- Recuperacion de informacion (retrieval) en pipelines de RAG y motores vectoriales.
- Clasificacion de textos mediante embeddings como caracteristicas de entrada.
- Extraccion de caracteristicas (feature extraction) a nivel de token y de frase.
- Multilingue: no, solo ingles.
- Tool calling / function calling: no disponible (no es un modelo generativo).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar cada fragmento como vector de 384 dimensiones y recuperar los mas cercanos a la consulta del usuario, con latencias de milisegundos en CPU.
- Sistemas RAG (retrieval-augmented generation): usar el modelo como encoder del indice vectorial y del query para alimentar un LLM generativo con contexto relevante, gracias a su bajo coste computacional.
- Deduplicacion de registros: calcular similitud coseno entre pares de textos (titulos, descripciones, preguntas) y eliminar duplicados por encima de un umbral configurable.
- Clustering de tickets de soporte: agrupar incidencias por tematica sin etiquetas previas para enrutarlas automaticamente a los equipos adecuados.
- Deteccion de similitud entre preguntas en foros: identificar preguntas duplicadas o relacionadas en plataformas tipo StackExchange, donde el modelo fue entrenado con datos de ese dominio.
- Filtrado de contenido y moderacion: comparar mensajes entrantes con una lista de patrones problematicos para priorizar revision manual.
- Recomendacion de articulos o productos: generar embeddings de catalogo y de historial de usuario para calcular afinidad semantica sin depender de metadatos estructurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (22,7 M de parametros, unos 91 MB de pesos); en FP16 alrededor de 45 MB.
- GPU recomendadas: cualquier GPU moderna; funciona bien en A100, H100, RTX 4090, RTX 3090 y tambien en GPUs de gama baja como T4 o GTX 1650.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: sentence-transformers, Hugging Face Transformers, ONNX Runtime, OpenVINO, Text Embeddings Inference (TEI), llama.cpp no aplica (no es un modelo generativo), vLLM no aplica directamente.
- Latencia y throughput estimados: no disponibles de forma oficial; por tamano y arquitectura se espera un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|
| all-MiniLM-L6-v2 (este repo) | 22,7 M | 384 | 256 tokens | apache-2.0 | en |
| all-MiniLM-L12-v2 | ~33 M | 384 | 256 tokens | apache-2.0 | en |
| all-mpnet-base-v2 | ~109 M | 768 | 384 tokens | apache-2.0 | en |
| paraphrase-MiniLM-L6-v2 | ~22,7 M | 384 | 256 tokens | apache-2.0 | en |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, dimensiones y licencia.

## Limitaciones y advertencias

- Solo soporta ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Trunca las entradas a 256 tokens, por lo que documentos largos pierden informacion si no se fragmentan previamente.
- Es un encoder, no un modelo generativo: no produce texto ni responde preguntas directamente.
- Puede heredar sesgos presentes en los datasets de entrenamiento (Reddit, StackExchange, Yahoo Answers, etc.).
- Riesgo de falsos positivos en similitud coseno con textos cortos o ambiguos; conviene calibrar umbrales por caso de uso.
- La licencia Apache 2.0 permite uso comercial, pero el autor de este repositorio concreto (lev615) no ofrece garantias adicionales sobre la procedencia de los pesos.
- No se documentan resultados de benchmarks en este repositorio, por lo que la evaluacion debe hacerse contra el modelo original de sentence-transformers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lev615/all-MiniLM-L6-v2
- Modelo original: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo base: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Documentacion de Sentence-Transformers: https://www.SBERT.net
- Paper MiniLM (arXiv:2002.10957): https://arxiv.org/abs/2002.10957
- Paper Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Hilo del proyecto en Hugging Face: https://discuss.huggingface.co/t/train-the-best-sentence-embedding-model-ever-with-1b-training-pairs/7354
