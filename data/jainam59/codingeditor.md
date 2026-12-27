# Jainam59/codingeditor

## Resumen

Sugarcane-10M (publicado en el repositorio `Jainam59/codingeditor`) es un modelo de lenguaje conversacional de aproximadamente 9,99 millones de parametros entrenado integramente desde cero por el autor Jainam59. Se trata de un transformer decoder-only de 7 capas con dimension 320, atencion de 5 cabezas (head dim 64), MLP SwiGLU de 864 unidades, RMSNorm, RoPE y embeddings atados, con una ventana de contexto de solo 256 tokens y tokenizer BPE a nivel de byte de 4.096 tokens entrenado sobre los propios datos.

El modelo se entrena en dos fases: un preentrenamiento de unos 303M de tokens sobre TinyStories (V2, historias infantiles generadas por GPT-4) y un ajuste fino conversacional de unos 13M de tokens sobre unas 39K conversaciones construidas a partir de plantillas de personalidad escritas a mano y preguntas reales de everyday-conversations-llama3.1-2k. Todo el entrenamiento se realizo en un Apple M5 de 24 GB usando PyTorch con `torch.compile` sobre MPS, sin pesos preentrenados ni la libreria `transformers`.

Su relevancia es fundamentalmente didactica y de investigacion: demuestra que es posible construir un asistente conversacional funcional a escala TinyStories con muy pocos recursos, incluyendo un comportamiento deliberado de rechazo honesto ("I'm sorry, I don't know") para mitigar alucinaciones en un modelo que, por capacidad, no puede conocer hechos. Tiene 0 descargas y 1 like en Hugging Face, y no dispone de datos de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (7 capas, dim 320, 5 cabezas, head dim 64, SwiGLU MLP 864, RMSNorm, RoPE, embeddings atados) |
| Parametros totales | 9,99M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp32; el entrenamiento uso bf16 en precision mixta) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), acompanado de `model.py`, `tokenizer.py`, `tokenizer.json`, `config.json` y `chat.py` |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de inspiracion Llama: 7 capas, dimension de modelo 320, 5 cabezas de atencion de 64 dimensiones, MLP SwiGLU con dimension intermedia 864, normalizacion RMSNorm, embeddings rotatorios (RoPE) y embeddings de entrada/salida atados. El tokenizer es un BPE a nivel de byte con un vocabulario de 4.096 tokens entrenado desde cero sobre los datos de entrenamiento. El formato de chat es `<|endoftext|><|user|>…<|end|><|assistant|>…<|end|>`.

El entrenamiento parte de inicializacion aleatoria: preentrenamiento de 75 minutos con prediccion del siguiente token sobre TinyStories V2 durante 9.698 pasos (318M tokens procesados), con el checkpoint publicado en el paso 9.250 (~303M tokens), pasando la loss de validacion de 8,32 en inicializacion aleatoria a 1,352. Despues, ajuste fino conversacional de 6 minutos en el paso 400 (~13M tokens, aproximadamente 3,7 pasadas sobre un conjunto de chat de 3,5M de tokens) calculando la loss solo sobre las respuestas del asistente; este conjunto combina plantillas de personalidad hechas a mano (saludos, identidad, emociones, acontecimientos vitales tristes y felices, agradecimientos, disculpas, chistes, rechazos educados), unas 5,4K preguntas reales de everyday-conversations-llama3.1-2k y preguntas generadas de hechos, matematicas y codigo respondidas sistematicamente con "I'm sorry, I don't know", y relatos cortos de TinyStories como respuestas a peticiones de historias. La loss de validacion final fue 0,511. Optimizador AdamW (beta 0,9/0,95, weight decay 0,1) con warmup y cosine LR (2e-3 en preentrenamiento, 5e-4 en ajuste fino), batch 128 × 256 tokens. No se indica uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles con personalidad definida: educada, amable y honesta.
- Saludos, agradecimientos, disculpas y reconocimiento de su propia identidad como modelo de IA y de que puede equivocarse.
- Rechazo explicito y sistematico de preguntas factuales, matematicas y de programacion mediante la plantilla "I'm sorry, I don't know", disenado para reducir alucinaciones.
- Generacion de historias infantiles cortas y sencillas, inspiradas en el dominio de TinyStories.
- Respuestas empaticas y breves ante situaciones emocionales (duelo, tristeza, buenas noticias).
- No dispone de tool calling, function calling, modo de razonamiento por pasos, soporte multilingue ni capacidades de vision o audio.
- No implementa agentes ni razonamiento multi-paso; no sabe escribir codigo ni resolver operaciones aritmeticas (se indica explicitamente en la model card).

## Casos de uso

- Demostraciones didacticas de entrenamiento de LLM desde cero: el repositorio incluye `model.py`, `tokenizer.py` y `chat.py`, lo que permite inspeccionar la arquitectura completa, reproducir el pipeline de tokenizacion y ejecutar el entrenamiento en un portatil Apple Silicon para estudiar cada componente.
- Aplicaciones de bajo coste en microcontroladores, dispositivos empotrados o entornos de CPU: con 9,99M de parametros y pesos fp32, el modelo ocupa alrededor de 40 MB en disco y puede ejecutarse en hardware con menos de 1 GB de RAM, siendo apto para asistentes de saludos y acompanamiento muy ligeros.
- Evaluacion de estrategias de seguridad y refusal en modelos pequenos: el comportamiento de rechazo basado en plantillas es un caso de estudio sobre como inducir rechazo consistente en modelos con capacidad factual casi nula sin depender de moderacion externa.
- Investigacion sobre personalidad y estilo conversacional con datos sinteticos: la combinacion de plantillas manuales e historias de TinyStories permite estudiar como una personalidad "polite, kind, honest" emerge con 13M de tokens de ajuste fino.
- Prototipos de chat con memoria corta y proposito acotado: con 256 tokens de contexto, es adecuado para turnos sueltos (consultas de identidad, saludos, respuestas empaticas) que no requieren historial largo.
- Generador de microcuentos para prototipos infantiles o de juguete: puede producir historias cortas y sencillas para pruebas de interfaz, sintesis de voz o videojuegos en los que el modelo actue como narrador rudimentario.
- Aula y talleres: por su tamano, es viable lanzar el ajuste fino en minutos y mostrar en directo la evolucion de la loss, el efecto del ajuste conversacional y los limites del escalado a 10M de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos de rendimiento reportados son las losses de validacion durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Loss de validacion en inicializacion aleatoria | 8,32 |
| Loss de validacion tras preentrenamiento (paso 9.250, ~303M tokens) | 1,352 |
| Loss de validacion tras ajuste fino conversacional (paso 400, ~13M tokens) | 0,511 |
| Tokens de preentrenamiento | ~303M publicados (318M procesados en 9.698 pasos) |
| Tokens de ajuste fino | ~13M (~3,7 pasadas sobre 3,5M de tokens) |
| Numero de conversaciones de ajuste | ~39K |

## Requisitos de hardware

- Inferencia en CPU: suficiente para un modelo de 9,99M de parametros; los pesos fp32 ocupan aproximadamente 40 MB, por lo que puede ejecutarse en cualquier equipo moderno con menos de 1 GB de RAM.
- VRAM estimada: inferior a 1 GB en cualquier configuracion (el modelo completo en fp32 son ~40 MB de pesos; con activaciones y overhead de atencion over 256 tokens, el uso total realista es de unos cientos de MB).
- Cabe sin problema en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, GPU integradas de Apple Silicon o incluso GPU de portatiles de gama baja.
- Opciones de despliegue: el repositorio incluye un script `chat.py` que ejecuta inferencia directamente con PyTorch (`pip install torch safetensors regex`) y un `tokenizer.py` propio; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI. No existe checkpoint GGUF publicado.
- Latencia y throughput: no se han publicado medianas ni cifras de rendimiento; el entrenamiento completo se ejecuto en un MacBook con Apple M5 (24 GB) usando MPS y `torch.compile`, lo que da una idea del bajo requisito computacional, pero la inferencia no se ha medido en la documentacion disponible.
- Formato de ejecucion: requiere portar `model.py` a los runners estandar para usar herramientas externas, ya que la arquitectura usa clases PyTorch propias y no `transformers`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sugarcane-10M (Jainam59/codingeditor) | 9,99M | 256 tokens | Transformer decoder-only, 7 capas, dim 320 | Desde cero: TinyStories + everyday-conversations | Apache 2.0 | Hugging Face, pesos safetensors, script `chat.py` |
| TinyStories 1M (Eldan y Li) | ~1M | no disponible | Transformer pequeno | TinyStories (GPT-4) | CDLA-Sharing-1.0 (dataset) | Referencia en paper y repositorios asociados |
| TinyStories 33M (Eldan y Li) | ~33M | no disponible | Transformer pequeno | TinyStories (GPT-4) | CDLA-Sharing-1.0 (dataset) | Referencia en paper y repositorios asociados |
| SmolLM-135M (Hugging Face) | 135M | 2.048 tokens | Transformer decoder-only moderno | Preentrenamiento masivo multi-corpus + SFT | Apache 2.0 | Hugging Face, integracion con transformers y GGUF |

La comparativa directa con TinyStories es qualitative: ambos son modelos de escala minima entrenados sobre historias infantiles, pero Sugarcane-10M anade ajuste fino conversacional y un uso reducido del vocabulario (4.096 tokens frente a los tokenizers mas amplios de los modelos TinyStories originales, para los que no consta esta cifra). Frente a SmolLM-135M, el salto de tamano (14x) y de contexto (8x) implica que en tareas generales SmolLM-135M es muy superior, mientras que Sugarcane-10M solo compite en escenarios de embedding educativo o ultra-bajo consumo. No constan benchmarks comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- Conocimiento del mundo practicamente nulo: el modelo rechaza la mayoria de preguntas factuales con "I'm sorry, I don't know", pero puede ocasionalmente responder de forma erronea a lo que habria debido rechazar.
- Solo ingles, con vocabulario simple por haberse entrenado mayoritariamente sobre historias infantiles.
- Ventana de contexto de 256 tokens: las conversaciones largas se truncan y no hay mecanismo de memoria persistente.
- Las historias generadas pueden ser repetitivas o carecer de coherencia logica.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento en tareas estandar, solo losses de validacion.
- Uso comercial permitido por la licencia Apache 2.0, pero el modelo es inadecuado para aplicaciones medicas, legales, financieras o de seguridad; la propia model card desaconseja explicitamente su uso para tareas importantes.
- Al ser un modelo de juguete/educativo, no dispone de filtros de seguridad externos ni de mitigaciones para jailbreak, y su tokenizer propio limita la interoperabilidad con herramientas estandar que esperan formato `transformers`.
- Repositorio con escasa traccion (0 descargas, 1 like en el momento de la redaccion) y sin soporte comunitario documentado; no hay garantia de mantenimiento ni de actualizaciones.
- El nombre del repo (`codingeditor`) no se corresponde con el nombre del modelo (Sugarcane-10M) ni con sus capacidades, ya que el modelo no escribe codigo; conviene no confundirlo al referenciarlo.
- Al ejecutar el modelo hay que instalar el codigo del repositorio (`model.py`, `tokenizer.py`, `chat.py`); conviene revisar esos archivos antes de usarlos en entornos de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jainam59/codingeditor
- Dataset de preentrenamiento: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset de ajuste conversacional: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Licencia CDLA-Sharing-1.0 (TinyStories): https://cdla.dev/sharing-1-0/
- Referencia del paper TinyStories (Eldan y Li, 2023): no disponible (no se enlaza en la model card)
