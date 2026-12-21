# Abhay2310/vektor-82m

## Resumen

Vektor-82M es un modelo de embeddings de texto en ingles de 82,2 millones de parametros desarrollado por Abhay2310. Se trata de un encoder Transformer bidireccional de estilo ModernBERT, con tokenizador propio y preentrenamiento desde cero en PyTorch, seguido de una fase de entrenamiento contrastivo para aprendizaje de representaciones semanticas. El proyecto explora hasta donde puede llegar un encoder relativamente pequeno entrenado con un presupuesto de computo modesto (5,01 GPU-horas en total) en benchmarks estandar de embeddings.

El modelo genera embeddings de frases de dimension 576 mediante mean pooling y normalizacion L2, con una longitud maxima de secuencia de 512 tokens y un vocabulario de 32.000 tokens BPE a nivel de byte mas un token de mascara. Su relevancia radica en que documenta de forma reproducible el proceso completo de construccion de un encoder desde cero, incluyendo arquitectura, tokenizador, datos de entrenamiento y evaluacion comparativa frente a encoders preentrenados de tamano similar como Ettin-encoder-68m y DistilRoBERTa-base.

Es importante senalar que se trata de un modelo experimental y orientado a investigacion: el propio autor indica que no supera a modelos de embeddings consolidados como BGE-small o EmbeddingNandi en los benchmarks agregados reportados. Su valor es principalmente como referencia de ingenieria reproducible y como base para experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional estilo ModernBERT |
| Parametros totales | 82.188.864 (82,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con sentence-transformers y ModernBertModel de Hugging Face) |

## Arquitectura y entrenamiento

Vektor-82M es un encoder Transformer bidireccional de estilo ModernBERT implementado desde cero en PyTorch. La configuracion incluye 16 capas, dimension oculta de 576, 9 cabezas de atencion con dimension de cabeza 64, dimension feed-forward de 1536 con activacion GeGLU, codificacion posicional RoPE con theta de 160.000, normalizacion Pre-norm LayerNorm sin sesgo y atencion completa en todas las capas. El tokenizador es propio (reutilizado de un proyecto previo de LLM from scratch) y emplea BPE a nivel de byte con patron de pre-tokenizacion GPT-4, vocabulario de 32.000 tokens mas un token de mascara (matriz de embeddings rellenada a 32.064). Los embeddings de frase se obtienen con mean pooling seguido de normalizacion L2, resultando en vectores de dimension 576. Los pesos son cargables directamente en la implementacion estandar `ModernBertModel` de Hugging Face sin codigo personalizado, y el repositorio incluye un test de equivalencia entre la implementacion propia y la de Hugging Face.

El entrenamiento se dividio en dos fases. La primera fue preentrenamiento con objetivo MLM sobre aproximadamente 8.000 millones de tokens, con una tasa de mascara del 30%, usando un corpus compuesto por FineWeb-Edu (85%), CodeParrot-Clean (7%), FineMath (5%) y Cosmopedia (3%). La segunda fase fue entrenamiento contrastivo con Cached Multiple Negatives Ranking Loss (MNRL), batch size de 512, temperatura 0,05, aproximadamente 1 millon de pares de entrenamiento y dimensiones Matryoshka de 576, 256, 128 y 64. Los datasets contrastivos incluyeron MS MARCO (con negativos duros BM25), AllNLI, GooAQ, Natural Questions y SQuAD; se excluyo deliberadamente Stack Exchange para reducir el solapamiento entre entrenamiento y evaluacion. El computo total fue de 5,01 GPU-horas: 4,11 en H100 para el preentrenamiento MLM y 0,9 en L40S para el entrenamiento contrastivo, ambos en Modal.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion.
- Extraccion de caracteristicas (feature extraction) a nivel de token y de frase.
- Similitud de frases (sentence similarity) mediante similitud coseno sobre embeddings normalizados L2.
- Soporte de dimensiones Matryoshka: 576, 256, 128 y 64, lo que permite truncar embeddings para ahorrar almacenamiento y computo en busqueda vectorial.
- Capacidad multilingue: no disponible; el modelo esta entrenado y evaluado unicamente en ingles.
- Tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Busqueda semantica en corpus en ingles: el modelo genera embeddings de 576 dimensiones normalizados L2 que pueden indexarse en bases vectoriales (FAISS, Qdrant, Milvus) para recuperar documentos por similitud coseno; su contexto de 512 tokens lo hace adecuado para fragmentos de parrafo o frases.
- Deduplicacion y agrupacion de documentos: comparar embeddings de pares de textos para detectar duplicados o agrupar por similitud semantica en pipelines de limpieza de datos.
- Clasificacion de texto por similitud a prototipos: usar los embeddings como entrada a un clasificador ligero (regresion logistica, kNN) para tareas de moderacion o etiquetado con pocos ejemplos.
- Recuperacion aumentada en aplicaciones de preguntas y respuestas: indexar pasajes de una base de conocimiento y recuperar los mas relevantes para una consulta antes de pasarlos a un LLM generativo.
- Experimentacion academica y reproduccion de pipelines: el modelo sirve como referencia reproducible de un encoder entrenado desde cero, util para comparar tecnicas de entrenamiento contrastivo o de tokenizacion.
- Prototipado con dimensiones reducidas: gracias a las dimensiones Matryoshka (256, 128, 64), puede usarse en entornos con restricciones de memoria o latencia donde se prioriza velocidad sobre precision.
- Evaluacion de tecnicas de pooling y normalizacion: al ser un encoder sencillo y bien documentado, es adecuado como banco de pruebas para estudiar el efecto de mean pooling, normalizacion L2 o temperatura en el entrenamiento contrastivo.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica que el modelo fue evaluado frente a Ettin-encoder-68m y DistilRoBERTa-base bajo el mismo setup de entrenamiento contrastivo, y que no supera a modelos consolidados como BGE-small o EmbeddingNandi en los benchmarks agregados reportados, pero no se incluyen las cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,33 GB en FP32 (82,2 M de parametros x 4 bytes), unos 0,16 GB en FP16/BF16 y alrededor de 0,08-0,12 GB en cuantizacion de 8 o 4 bits. Los tipos de cuantizacion soportados no estan documentados en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en hardware integrado.
- Opciones de despliegue: sentence-transformers (libreria nativa), Hugging Face Transformers con `ModernBertModel`, Text Embeddings Inference (TEI, segun los tags del repositorio) y endpoints compatibles. No se menciona soporte de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible. El autor reporta 5,01 GPU-horas de entrenamiento (4,11 en H100 para MLM y 0,9 en L40S para contrastivo), pero no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Notas |
|---|---|---|---|---|---|
| Vektor-82M | 82,2 M | 512 | 576 (Matryoshka: 576/256/128/64) | Apache 2.0 | Entrenado desde cero; experimental |
| Ettin-encoder-68m | 68 M | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Encoder preentrenado usado como comparador en la evaluacion del autor |
| DistilRoBERTa-base | no disponible en la informacion (base de 82 M aprox. segun nombre) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Encoder preentrenado usado como comparador en la evaluacion del autor |
| BGE-small | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Modelo consolidado citado por el autor como referencia de rendimiento superior |

La comparativa detallada de rendimiento entre estos modelos no esta disponible en la informacion proporcionada; la model card solo indica cualitativamente que Vektor-82M no supera a BGE-small ni a EmbeddingNandi en los benchmarks agregados.

## Limitaciones y advertencias

- Modelo experimental y orientado a investigacion: el autor advierte explicitamente que no supera a modelos de embeddings establecidos como BGE-small o EmbeddingNandi.
- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles; su rendimiento en otros idiomas no esta documentado y previsiblemente sera pobre.
- Contexto limitado a 512 tokens: textos mas largos deben fragmentarse, lo que puede perder informacion global en documentos extensos.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero al entrenarse sobre FineWeb-Edu, CodeParrot-Clean, FineMath y Cosmopedia, puede heredar sesgos presentes en esos corpus.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings y no generativo, aunque los embeddings pueden reflejar asociaciones espurias del corpus de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: con solo 64 descargas y 0 likes en el Hub, el modelo carece de validacion comunitaria amplia; los logs de entrenamiento no se han publicado, lo que dificulta la auditoria del proceso; no se documentan tipos de cuantizacion ni cifras de latencia/throughput.
- Exposicion de datos de evaluacion: el autor excluyo Stack Exchange del entrenamiento contrastivo para reducir solapamiento con las tareas de evaluacion, pero no se detalla el conjunto de evaluacion completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhay2310/vektor-82m
- Codigo fuente, configuraciones y write-up tecnico: https://github.com/Abhay-J-Kashyap/vektor-82m
- Proyecto previo de LLM from scratch (origen del tokenizador): https://github.com/Abhay-J-Kashyap/LLM_from_scratch
- Ettin-encoder-68m (comparador): https://huggingface.co/jhu-clsp/ettin-encoder-68m
- DistilRoBERTa-base (comparador): https://huggingface.co/distilbert/distilroberta-base
