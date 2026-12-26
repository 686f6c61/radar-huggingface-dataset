# moganai/MoganBERT-TR

## Resumen

MoganBERT-TR es un encoder de tipo ModernBERT de 149,4 millones de parametros entrenado desde cero para turco por el equipo de moganai (Furkan Yilmaz, Habibe Aleyna Tasdemir y Muhammed Faruk Gozay). Cuenta con una ventana de contexto de 8.192 tokens y una arquitectura de 22 capas, dimension oculta 768 y 12 cabezas de atencion con atencion alterna local/global. El tokenizador es un SentencePiece Unigram de 50.048 tokens entrenado especificamente para turco.

Su principal novedad es el preentrenamiento con un curriculo de dos fases CLM (causal language modelling) seguido de MLM (masked language modelling), en lugar del MLM puro habitual en encoders BERT. Se entreno sobre 237,3 mil millones de tokens con 4 GPU H100, partiendo de un corpus compuesto aproximadamente por un 73 % de turco, un 17 % de ingles y un 10 % de codigo.

El modelo se publica bajo licencia Apache 2.0 y forma parte de una familia de tres checkpoints junto a MoganBERT-Embed (embeddings de vector unico) y Mogan-ColBERT-TR (recuperacion multi-vector). Su relevancia radica en ser uno de los pocos encoders turcos con contexto largo (8.192 tokens) entrenados desde cero con una arquitectura moderna, lo que lo hace adecuado para tareas de comprension, clasificacion y extraccion en turco donde los modelos basados en BERT clasico quedan limitados a 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, atencion alterna local/global) |
| Parametros totales | 149.409.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | turco (tr) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MoganBERT-TR sigue la arquitectura ModernBERT: 22 capas, dimension oculta 768, 12 cabezas de atencion y atencion alterna local/global. Emplea RoPE (rotary position embeddings) con un theta global escalado a 160k durante la fase de anealing, lo que permite extender el contexto desde 1.024 hasta 8.192 tokens. El tokenizador es un SentencePiece Unigram de 50.048 tokens disenado para turco.

El preentrenamiento se llevo a cabo sobre 4 GPU H100 con 237,3 mil millones de tokens. El curriculo consta de dos fases: los primeros 16,6 % del entrenamiento usan modelado de lenguaje causal (CLM) y el resto modelado de lenguaje enmascarado (MLM), con la transicion realizada dentro de la fase estable de un schedule WSD (warmup-stable-decay). El anealing extiende el contexto de 1.024 a 8.192 tokens y reduce la tasa de mascara al 10 %. Este checkpoint concreto decae la porcion final con contexto de 1.024 tokens. El corpus se construyo a partir de FineWeb2, registros WARC crudos de Common Crawl y fuentes impresas o institucionales, filtrados con un clasificador de calidad fastText destilado de un BERT turco afinado. No se menciona el uso de RLHF o DPO, algo coherente con un modelo solo encoder.

## Capacidades

- Relleno de mascaras (fill-mask) sobre texto en turco, pipeline principal declarado en la model card.
- Extraccion de representaciones contextuales para clasificacion, etiquetado de secuencias y tareas de comprension en turco.
- Ajuste fino (fine-tuning) para tareas supervisadas de NLP en turco, con `classifier_pooling="mean"` recomendado porque `[CLS]` no se preentrena en ModernBERT (no hay NSP).
- Comprension de contexto largo de hasta 8.192 tokens, utile para documentos largos en turco.
- Capacidad multilingue limitada: entrenado con un 17 % de ingles y un 10 % de codigo, aunque el modelo solo declara turco como idioma soportado.
- No es un modelo generativo ni de chat: no soporta tool calling, function calling, uso de agentes ni razonamiento multi-paso.
- No incluye vision, audio ni modo de pensamiento.

## Casos de uso

- Clasificacion de documentos turcos: el modelo puede ajustarse para tareas de clasificacion de texto (sentimiento, temas, spam) con entrada de hasta 8.192 tokens, eliminando el troceado obligado de modelos con 512 tokens.
- Extraccion de informacion de documentos legales o administrativos en turco: el contexto largo permite procesar contratos o expedientes completos en una sola pasada para NER o extraccion de entidades.
- Deteccion de reclamaciones y verificacion de texto en turco: util como encoder base para modelos de clasificacion de veracidad o deteccion de noticias falsas sobre articulos completos.
- Motor de busqueda y recuperacion en turco: aunque el modelo base no es adecuado para similitud coseno directa (es anisotropo), sirve como sustrato para fine-tuning en ranking, o bien se complementa con MoganBERT-Embed y Mogan-ColBERT-TR de la misma familia.
- Analisis de resenas y opiniones en comercio electronico turco: el modelo puede clasificar grandes volumenes de resenas cortas con un coste computacional bajo (149M parametros).
- Sistemas de moderacion de contenido en turco: clasificacion de comentarios y publicaciones para detectar toxicidad o contenido inapropiado con un encoder ligero adecuado para despliegue en produccion.
- Investigacion academica en NLP turco: modelo base publico con entrenamiento documentado (curriculo CLM-MLM, 237,3B tokens) para experimentos reproducibles sobre arquitecturas encoder modernas.

## Benchmarks y rendimiento

La model card menciona evaluaciones en TrGLUE (8 tareas, 5 semillas oficiales, usando el script oficial `run_trglue.py`) y TabiBench (28 conjuntos de datos, 8 categorias), con los resultados presentados en imagenes y en el articulo arXiv. Los valores numericos concretos no estan disponibles como texto en la informacion proporcionada, por lo que no se reproducen. La model card advierte que TabiBench usa una sola semilla, de modo que diferencias inferiores a un punto no deben interpretarse como un orden fiable.

No se han publicado resultados de benchmarks en texto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): alrededor de 1,2 GB de pesos (149,4M × 4 bytes), mas memoria para activaciones; con fp16/bf16, aproximadamente 300 MB de pesos.
- GPU recomendadas para entrenamiento: el preentrenamiento se realizo con 4 GPU H100; para fine-tuning, una A100 (40/80 GB) o una RTX 4090 (24 GB) son suficientes para tareas de clasificacion con secuencias de 8.192 tokens en bf16.
- Cabe en GPU de consumo: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4070, etc.) puede realizar inferencia en bf16; incluso con 4 GB se puede ejecutar en cuantizacion de 8 bits.
- Opciones de despliegue: transformers (pipeline fill-mask), y al ser un encoder estandar compatible con el ecosistema transformers deberia ser desplegable con TGI; no se publican pesos GGUF, por lo que llama.cpp y Ollama no estan soportados de forma directa sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MoganBERT-TR | 149,4M | 8.192 | apache-2.0 | Hub de Hugging Face |
| MoganBERT-Embed | 149M | 8.192 (heredado, no confirmado) | apache-2.0 | Hub de Hugging Face |
| Mogan-ColBERT-TR | 148,9M | no disponible | apache-2.0 | Hub de Hugging Face |

Otros encoders turcos como BERTurk o modelos basados en BERT-base (contexto tipico de 512 tokens) no se incluyen en la comparativa porque no se aportan datos especificos de ellos en la informacion disponible. No hay datos de rendimiento numericos en la informacion proporcionada que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo solo encoder: no genera texto, no soporta chat, tool calling ni razonamiento multi-paso, por lo que no debe usarse para tareas generativas.
- El encoder base es anisotropo y no es adecuado para similitud coseno directa; para embeddings o recuperacion deben usarse MoganBERT-Embed o Mogan-ColBERT-TR.
- `[CLS]` no esta preentrenado (ModernBERT no usa NSP); en fine-tuning conviene usar pooling por media (`classifier_pooling="mean"`).
- El entrenamiento incluye un 17 % de ingles y un 10 % de codigo, pero el modelo solo declara soporte para turco; no se garantiza calidad multilingue.
- Riesgo de alucinacion no aplicable al uso como encoder, pero si lo es el sesgo de los datos web (Common Crawl, FineWeb2) y de las fuentes impresas e institucionales empleadas.
- Los resultados de TabiBench son de una sola semilla y no deben usarse para ordenar modelos por diferencias menores a un punto.
- La licencia apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar la documentacion del autor en moganai.com por si existen terminos adicionales de uso.
- Este checkpoint concreto decae su porcion final con contexto de 1.024 tokens; el maximo de 8.192 debe validarse por tarea antes de asumir su rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moganai/MoganBERT-TR
- Pagina del modelo: https://moganai.com/en/models/moganbert-tr
- Articulo arXiv: https://huggingface.co/papers/2608.25768
- Coleccion MoganBERT: https://huggingface.co/collections/moganai/moganbert
- MoganBERT-Embed: https://huggingface.co/moganai/MoganBERT-Embed
- Mogan-ColBERT-TR: https://huggingface.co/moganai/Mogan-ColBERT-TR
- Datasets: https://huggingface.co/datasets/moganai/mogan-turkish-web y https://huggingface.co/datasets/moganai/turkishfineweb2-cleaned
- Apoyo al autor (Buy Me a Coffee): https://buymeacoffee.com/moganai
