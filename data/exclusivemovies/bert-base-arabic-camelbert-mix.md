# ExclusiveMovies/bert-base-arabic-camelbert-mix

## Resumen
CAMeLBERT-Mix es un modelo BERT base preentrenado para árabe que combina tres variantes lingüísticas: árabe estándar moderno (MSA), árabe dialectal (DA) y árabe clásico (CA). Lo desarrolla el laboratorio CAMeL Lab (Nueva York University Abu Dhabi) y la versión redistribuida bajo el identificador `ExclusiveMovies/bert-base-arabic-camelbert-mix` mantiene la arquitectura y los pesos de la familia CAMeLBERT.

El modelo resuelve el problema de disponer de una representación única que cubra tanto registro formal y clásico como dialectos egipcio, del Golfo y levantino, algo poco habitual en modelos árabes especializados en una sola variante. Su uso principal es el ajuste fino supervisado en tareas de PNL árabe, además de modelado de lenguaje enmascarado (fill-mask) y clasificación de pares de frases.

Con aproximadamente 109 millones de parámetros y una ventana de contexto de 512 tokens, se posiciona como un encoder compacto y desplegable en GPU de consumo, relevante para investigaciones sobre variantes del árabe y para pipelines de extracción y clasificación de texto en este idioma.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (12 capas, self-attention bidireccional) |
| Parámetros totales | 109.081.344 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrenado con 128 tokens en el 90 % de los pasos y 512 en el resto) |
| Tipos de cuantización | No disponible de forma oficial; admite cuantización estándar a través de PyTorch y de formatos derivados (FP16, INT8, GGUF vía conversión externa) |
| Idiomas soportados | Árabe (MSA, dialectal egipcio, del Golfo y levantino, y clásico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; también disponibles checkpoints para PyTorch, TensorFlow y JAX |

## Arquitectura y entrenamiento
El modelo es un BERT base estándar con 12 capas de encoder, 12 cabezas de atención y dimensión oculta de 768, con un vocabulario WordPiece de 30.000 tokens entrenado sobre el conjunto completo de 167 GB de texto. El preentrenamiento siguió la implementación original de BERT de Google con *whole word masking* y un factor de duplicación de 10, sin conversión a minúsculas y sin eliminación de acentos.

Los datos proceden de tres corpus diferenciados: MSA (Arabic Gigaword Fifth Edition, Abu El-Khair, OSIAN, Wikipedia árabe y OSCAR sin barajar), DA (colección dialectal descrita en el paper) y CA (OpenITI v2020.1.2). El texto se normalizó eliminando caracteres no árabes, diacríticos y kashida mediante CAMeL Tools, y se segmentó por frases con un segmentador heurístico.

El entrenamiento se realizó sobre un único TPU v3-8 durante 1.000.000 de pasos en total: los primeros 90.000 con batch de 1.024 y el resto con batch de 256. El número máximo de predicciones por secuencia se fijó en 20 para secuencias de 128 tokens y en 80 para secuencias de 512. No se especifica entrenamiento adicional con RLHF o DPO, lo cual es esperable en un encoder de tipo BERT.

## Capacidades
- Modelado de lenguaje enmascarado (fill-mask) sobre texto árabe en cualquiera de las tres variantes cubiertas.
- Predicción de siguiente frase (next sentence prediction).
- Extracción de características textuales para uso como backbone en tareas downstream.
- Ajuste fino supervisado en tareas como NER, POS tagging, análisis de sentimiento, identificación de dialecto y clasificación de poesía.
- Capacidad multilingüe limitada al árabe; no se reporta soporte para otras lenguas.
- Cobertura simultánea de árabe clásico, estándar moderno y dialectos egipcio, del Golfo y levantino.
- No es un modelo generativo en sentido estricto: no incluye *thinking mode*, visión ni audio, ni dispone de bloques tool calling o función de agentes propios.

## Casos de uso
- Reconocimiento de entidades nombradas en prensa árabe: ajustar la última capa con el conjunto de entrenamiento supervisado y usarlo para extraer personas, lugares y organizaciones en textos con mogta mezcla de registro formal y dialecto.
- Análisis de sentimiento en redes sociales: al cubrir dialectos del Golfo, egipcio y levantino, puede entrenarse para clasificar opiniones en publicaciones informales donde otros modelos MSA rinden peor.
- Identificación de dialecto: fine-tuning como clasificador multiclase (MSA, egipcio, del Golfo, levantino, clásico) para enrutar peticiones en plataformas de atención al cliente por región.
- Clasificación de poesía clásica: el componente CA permite trabajar con textos históricos sin perder adaptación al dominio clásico, útil para tareas de catalogación y análisis literario.
- Búsqueda semántica y recuperación de información en árabe: extracción de embeddings de documentos y consultas para montar sistemas de búsqueda en corpus árabes o como ranking de pares en motores de búsqueda.
- Etiquetado POS para pipelines de PNL: generador de etiquetas morfológicas en sistemas de procesamiento árabe previos a motores de resumen o extracción de información.
- Pretratamiento para modelos generativos: uso como encoder de entradas o reordenador de candidatos en sistemas RAG en árabe que después generan texto con otro modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card del modelo original remite al paper [The Interplay of Variant, Size, and Task Type in Arabic Pre-trained Language Models](https://arxiv.org/abs/2103.06678) para los resultados experimentales de la familia CAMeLBERT, pero esos números no están incluidos en la información proporcionada y no se deben deducir.

## Requisitos de hardware
- Inferencia en FP32: aproximadamente 0,4 GB de pesos, más activaciones; se recomiendan ≥ 1,5 GB de VRAM para máscaras multisecuencia.
- Inferencia en FP16/BF16: en torno a 0,2 GB de pesos, cabe en GPU de consumo con 4 GB o más.
- Cabe en GPU de consumo como la RTX 3060 (6 GB), RTX 4060 Ti (8 GB), RTX 4070 (12 GB) y superiores; también funciona en CPU con tiempos de respuesta aceptables para lotes pequeños.
- Para entrenamiento y fine-tuning con batch moderado se recomienda una RTX 3090/4090 (24 GB) o tarjetas de centro de datos como A100 o H100 si se requiere mayor paralelismo.
- Opciones de despliegue: transformers (PyTorch, TensorFlow, JAX), vLLM no aplica por no ser un modelo causal generativo, pero la parte de extracción de características puede servirse vía TorchServe, Triton o FastAPI; conversión a ONNX recomendable para CPU. La cuantización a INT8 mediante transformers aporta reducción de memoria sin dependencia de llama.cpp.
- Latencia y throughput estimados: no disponible en la información proporcionada; para un modelo de 109 M de parámetros en GPU de consumo se espera un rendimiento del orden de cientos de secuencias por segundo en lotes, pero sin datos oficiales no se cuantifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Variantes cubiertas | Licencia |
|---|---|---|---|---|
| CAMeLBERT-Mix (este) | 109 M | 512 | CA, DA, MSA | Apache 2.0 |
| CAMeLBERT-MSA | 109 M | 512 | Solo MSA | Apache 2.0 |
| CAMeLBERT-DA | 109 M | 512 | Solo dialectal | Apache 2.0 |
| CAMeLBERT-CA | 109 M | 512 | Solo clásico | Apache 2.0 |

No se dispone en la información proporcionada de comparaciones numéricas con modelos fuera de la familia CAMeLBERT (por ejemplo, AraBERT o MARBERT); no se pueden afirmar diferencias de rendimiento sin esa fuente. Las variantes dentro de la familia comparten arquitectura y difieren únicamente en la distribución del corpus de preentrenamiento, siendo Mix la única que cubre simultáneamente las tres.

## Limitaciones y advertencias
- El modelo no es un generador de texto libre: solo realiza fill-mask y next sentence prediction, por lo que no debe presentarse como un chatbot o generador autónomo.
- Riesgo de alucinación: aunque no es un modelo generativo tradicional, sus predicciones en masked language modeling pueden ser plausibles pero incorrectas en texto factual; supervisar en aplicaciones críticas.
- Sesgos heredados de los corpus: Gigaword, OSCAR y Wikipedia vienen de fuentes periodísticas y web con distribución desigual entre países y registros, lo que introduce sesgos geográficos y temáticos.
- Cobertura dialectal: se reportan egipcio, del Golfo y levantino; otros dialectos árabes (por ejemplo magrebí o sudanés) no se declaran cubiertos.
- Ventana de 512 tokens máxima: no apto para documentos largos en una sola pasada sin troceado previo.
- Solo idioma árabe: no se ha entrenado para otras lenguas, por lo que el rendimiento en código mixto o texto multilingüe es limitado.
- Licencia Apache 2.0: permite uso comercial, redistribución y modificación, con atribución y sin restricciones adicionales; el modelo se redistribuye bajo el identificador del usuario ExclusiveMovies, lo que conviene verificar frente a la fuente original CAMeL-Lab antes de desplegarlo.
- En producción conviene revisar la reputación del repositorio redistribuidor (el modelo original pertenece a CAMeL-Lab) y validar los pesos con los del repositorio de referencia antes del despliegue.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/ExclusiveMovies/bert-base-arabic-camelbert-mix
- Repositorio original de CAMeL-Lab: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper: https://arxiv.org/abs/2103.06678
- Código de fine-tuning: https://github.com/CAMeL-Lab/CAMeLBERT
- Implementación original de BERT: https://github.com/google-research/bert
- CAMeL Tools: https://github.com/CAMeL-Lab/camel_tools
- OpenITI (v2020.1.2): https://zenodo.org/record/3891466
- Arabic Gigaword Fifth Edition: https://catalog.ldc.upenn.edu/LDC2011T11
- Abu El-Khair Corpus: http://www.abuelkhair.net/index.php/en/arabic/abu-el-khair-corpus
- Wikipedia árabe (arquivo): https://archive.org/details/arwiki-20190201
- OSCAR corpus: https://oscar-corpus.com/
