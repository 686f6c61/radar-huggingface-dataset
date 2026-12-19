# clcly/cnn-lm-babylm

## Resumen

CNN-LM es una familia de modelos de lenguaje causal de tipo convolucional (decoder-only, con convoluciones dilatadas y compuertas GLU, sin mecanismo de atención) desarrollada por el autor iseri_tomori bajo el identificador clcly. El proyecto se enmarca en el entorno BabyLM y explora si una arquitectura puramente convolucional puede competir con transformers a escalas de 55M, 122M y 250M parámetros, ofreciendo además variantes ajustadas para chat mediante SFT en múltiples etapas.

La versión más reciente y recomendada es la 55M v2 (55,38M parámetros, contexto de 512 tokens), reentrenada desde cero sobre un corpus deduplicado de 3,98B de tokens en una sola época, con datos de FineWeb-Edu, Cosmopedia-v2, PG-19, Wikipedia y BabyLM. El modelo se distribuye en checkpoints `.pt` con pesos en bruto y configuración de arquitectura embebida, bajo licencia Apache-2.0 y solo en inglés.

Su relevancia radica en dos aspectos: por un lado, demuestra que las arquitecturas convolucionales sin atención son viables para modelado de lenguaje causal a pequeña escala, con perplejidades competitivas y buenos resultados en BLiMP (73,44% en la base de 55M); por otro, incluye una auditoría de memorización explícita y un ajuste de calibración/honestidad que evita la recitación de texto de entrenamiento, algo poco habitual en modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN causal decoder-only con convoluciones dilatadas y GLU, sin atención |
| Parametros totales | 55,38M (v2); 122,01M (122); 250,79M (256) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (55M v2); 1024 tokens (122 y 256) |
| Tipos de cuantizacion | no disponible (pesos en `.pt` sin cuantizar; el autor no publica variantes GGUF ni cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (dict de PyTorch con `model`, `args`/`pretrained_args`, `step`, `val_loss`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only en el que se sustituye la autoatención por convoluciones dilatadas con compuertas GLU (gated linear units). La configuración del modelo 55M v2 es d_model 512, d_ff 1024, 8 capas, kernel_size configurable con tope de dilatación (`dilation_cap`) y longitud máxima de 512 tokens. El vocabulario es de 50.257 tokens. El checkpoint se carga con la clase `ConvLM` del repositorio del autor, pasando los hiperparámetros desde el diccionario `args` o `pretrained_args`.

El pretraining del 55M v2 usó 3,98B de tokens únicos en una sola época sin repetición: FineWeb-Edu (50,2%), Cosmopedia-v2 (25,1%), PG-19 (17,2%), Wikipedia (4,2%) y BabyLM (3,3%). Se eliminaron WikiText-103 y todos los datos de pretraining con formato `Question:/Answer:`, y se aplicó deduplicación a nivel de documento y descontaminación de preguntas de evaluación. El entrenamiento usó learning rate 8e-4 con decaimiento coseno, 262k tokens por paso y aproximadamente 6,3 horas en una RTX 4090D. El post-entrenamiento del chat se hizo en tres etapas: SFT amplio (UltraChat, QA factual, Dolly, OpenOrca), pulido de diálogo y ajuste final de honestidad/calibración. Se probó un run de DPO con UltraFeedback que fue descartado porque aumentaba la longitud de las respuestas y reducía la consistencia en QA, paráfrasis y honestidad.

## Capacidades

- Generación de texto causal en inglés con contexto de 512 tokens (55M) o 1024 tokens (122M y 256M).
- Modelado de lenguaje y evaluación de conocimiento lingüístico (BLiMP: 73,44% en la base de 55M v2).
- Respuesta a preguntas de formato abierto en modo chat (variantes `chat55-v2`, `chat122-mix`, `chat256-mix`).
- Conversación multi-turno básica con respuestas naturales y concisas (media de 7,7 tokens por respuesta en `chat55-v2`).
- Honestidad ante preguntas sobre entidades ficticias: el modelo responde "I don't have access to that information" (43,2% de honestidad en preguntas ficticias).
- No soporta tool calling ni function calling (no hay entrenamiento de instrucciones ni system prompts).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como baseline convolucional reproducible para comparar con transformers de igual tamaño en tareas de modelado de lenguaje y evaluación lingüística (BLiMP), gracias a que el código y las instrucciones de reproducción están publicados.
- Experimentos de BabyLM y adquisición del lenguaje: el modelo está entrenado parcialmente con el corpus BabyLM y permite estudiar cómo una arquitectura sin atención aprende regularidades sintácticas a escala reducida.
- Prototipado de chatbots ligeros en local: la variante `chat55-v2` ocupa 222 MB en disco y puede ejecutarse en CPU o en GPU consumer para demos de conversación con respuestas breves y honestas ante preguntas sin respuesta.
- Evaluación de memorización y privacidad en modelos pequeños: la auditoría incluida (0% de coincidencia exacta en continuaciones de 32 tokens, con precisión de tokens menor en prefijos de entrenamiento que en prefijos retenidos) lo convierte en un caso de estudio para medir recitación verbatim.
- Enseñanza y divulgación: el código de carga mínimo (unas pocas líneas de PyTorch) y la UI web local incluida en el repositorio facilitan explicar el funcionamiento interno de un LM causal sin atención en cursos o talleres.
- Generación de texto controlada en dominios acotados: al no recitar pasajes enciclopédicos y preferir respuestas conversacionales, puede usarse en tareas de generación breve donde se quiera evitar la copia literal de texto de entrenamiento.
- Benchmarking de eficiencia de convoluciones dilatadas: la comparación entre las variantes de 55M, 122M y 250M permite medir el escalado de perplejidad y de BLiMP en función del número de parámetros y de la ventana de contexto.

## Benchmarks y rendimiento

Modelos base:

| Modelo | Parametros | Contexto | Dev ppl | Test ppl | General ppl (FineWeb-Edu / Cosmopedia / Wikipedia / PG-19) | BLiMP |
|---|---|---|---|---|---|---|
| convlm55-v2 | 55,38M | 512 | 49,98 | 51,22 | 48,4 / 17,1 / 41,0 / 40,6 | 73,44% |
| convlm122 | 122,01M | 1024 | 37,13 | 41,07 | no disponible | 64,90% |
| convlm256 | 250,79M | 1024 | 36,88 | 39,94 | no disponible | 72,84% |

Modelos de chat (QA cerrado sobre 2.500 preguntas retenidas de SQuAD v2, HotpotQA y NQ Open, decodificación greedy):

| Modelo | QA EM | QA F1 | Lenient EM | Soft (F1 >= 0,5) | Tokens medios | BLiMP |
|---|---|---|---|---|---|---|
| chat55-v2 (final) | 1,52 | 5,60 | 3,64 | 4,00 | 7,7 | 72,60% |
| chat55-v2 (calibration alt) | 1,72 | 5,82 | 3,72 | 4,16 | 7,7 | 72,60% |
| chat122-mix | 1,20 | 3,97 | 2,64 | 2,24 | 15,4 | 66,52% |
| chat256-mix | 2,76 | 7,34 | 5,08 | 6,24 | 9,6 | 71,37% |
| old chat55-mix | 0,76 | 3,31 | 2,20 | 1,84 | 14,5 | 64,21% |

Otros datos publicados: honestidad ante preguntas ficticias de `chat55-v2` del 43,2%; sonda de naturalidad con 36,5 tokens de media sobre 16 prompts abiertos, 0% de respuestas vacías y ratio distinct-4 de 0,865. Auditoría de memorización (base 55M v2, continuación greedy de 32 tokens): 0% de coincidencia exacta tanto en prefijos de entrenamiento como retenidos, con precisión de tokens del 3,67% en prefijos de entrenamiento frente al 4,68% en prefijos retenidos.

## Requisitos de hardware

- VRAM estimada: el checkpoint 55M v2 pesa 222 MB en disco en precisión nativa; la inferencia en FP32 requiere aproximadamente 1 GB o menos de memoria, y en CPU es viable sin GPU.
- Checkpoint 122M: 488 MB en disco; 256M: 1,0 GB en disco. Todos caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para las variantes de 55M a 256M; el entrenamiento del 55M v2 se realizó en una RTX 4090D en unas 6,3 horas.
- Cabe en GPU consumer: sí, en todas las variantes publicadas (RTX 3060, RTX 4060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: el repositorio del autor incluye `src/chat.py` para inferencia por línea de comandos y una UI web local (`src/chat_ui.py`, no incluida en el snapshot público de GitHub). No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. No se publican mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLiMP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CNN-LM convlm55-v2 | 55,38M | 512 | 73,44% | Apache-2.0 | Hugging Face y GitHub |
| CNN-LM convlm122 | 122,01M | 1024 | 64,90% | Apache-2.0 | Hugging Face y GitHub |
| CNN-LM convlm256 | 250,79M | 1024 | 72,84% | Apache-2.0 | Hugging Face y GitHub |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada, por lo que la comparativa con alternativas de la misma categoría (por ejemplo, transformers de tamaño similar entrenados en BabyLM) queda como no disponible.

## Limitaciones y advertencias

- La capacidad de 55M parámetros limita el recuerdo de hechos en modo cerrado: hechos comunes pueden ser incorrectos (el ejemplo del autor muestra "capital of France" respondido como "France" en lugar de "Paris").
- La conversación trivial y los saludos pueden desviarse del tema o resultar demasiado cautelosos.
- No hay entrenamiento de instrucciones ni de system prompts, por lo que el control del comportamiento del modelo es limitado.
- El modelo solo está entrenado en inglés; no hay soporte multilingüe.
- Riesgo de alucinación en preguntas factuales: aunque el ajuste de honestidad reduce la recitación, el modelo sigue fallando en QA cerrado (EM de 1,52 en `chat55-v2`).
- El contexto es corto (512 tokens en la variante recomendada), lo que restringe tareas que requieran documentos largos.
- La variante `chat55-v2` prioriza respuestas breves (7,7 tokens de media), lo que puede ser insuficiente para tareas que exijan explicaciones extensas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no está diseñado ni validado para producción.
- Los pesos se distribuyen en formato `.pt` con `weights_only=False` en el ejemplo de carga, lo que requiere confiar en el origen del archivo al cargarlo.
- El repositorio tiene 0 descargas y 1 like en Hugging Face, y la UI web local no está incluida en el snapshot público de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/clcly/cnn-lm-babylm
- Repositorio GitHub (código y reproducción): https://github.com/clclyzybzjsq/CNN-LM
- Dataset BabyLM: https://huggingface.co/datasets/cambridge-climb/BabyLM
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset PG-19: https://huggingface.co/datasets/emozilla/pg19
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset OpenOrca: https://huggingface.co/datasets/Open-Orca/OpenOrca
- Dataset SQuAD v2: https://huggingface.co/datasets/rajpurkar/squad_v2
- Dataset HotpotQA: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Dataset NQ Open: https://huggingface.co/datasets/google-research-datasets/nq_open
