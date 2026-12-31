# galinilin/tinyasr-fr-de-transformers

## Resumen

TinyASR fr-de para Transformers es una conversion no oficial del pack `fr-de` de TinyASR, un modelo de reconocimiento automatico del habla (ASR) desarrollado por el equipo de TinyASR y publicado originalmente en el repositorio de TelegramMessenger. La conversion la firma el usuario galinilin y permite cargar el modelo directamente con Hugging Face Transformers en lugar de usar la libreria propia del autor. Genera transcripciones con puntuacion y mayusculas para frances y aleman.

El modelo tiene 62 millones de parametros (61.958.133 segun los metadatos del Hub), usa una arquitectura de transductor con encoder Zipformer y un mecanismo de decodificacion TDT (Token-and-Duration Transducer). El repositorio ocupa 0,2 GB y los pesos se distribuyen en safetensors float32 (248 MB), expandidos a partir del archivo INT4 original del autor, por lo que no contienen mas detalle que el archivo cuantizado de la libreria original.

Su relevancia radica en que ofrece una via de integracion estandar en Transformers (clase `AutoModelForTDT`) para un modelo de ASR muy pequeno, con licencia Apache 2.0 y resultados verificados identicos token a token al original en 400 transcripciones de FLEURS. Es util para quienes ya trabajan en el ecosistema Transformers y quieren un ASR ligero multilingue sin depender de la libreria propia de TinyASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor (encoder Zipformer + decodificador TDT, Token-and-Duration Transducer) |
| Parametros totales | 61.958.133 (aprox. 62 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (probado con clips de hasta 46 segundos) |
| Tipos de cuantizacion | Pesos publicados en float32 (expandidos desde INT4); soporte de cuantizacion adicional no disponible |
| Idiomas soportados | Frances (fr) y aleman (de) |
| Licencia | Apache 2.0 (pesos y codigo) |
| Formato de pesos | safetensors (float32, 248 MB) |

## Arquitectura y entrenamiento

El modelo es un transductor de voz a texto: un encoder Zipformer (procedente de icefall, de Xiaomi Corp., paper arXiv:2310.11230) procesa el audio y un decodificador TDT genera tokens de texto junto con duraciones. La decodificacion es greedy por defecto y la funcion de perdida es la TDT loss que Transformers ya implementa para Parakeet. El codigo de la conversion reutiliza partes del modelo Parakeet de Transformers y requiere `trust_remote_code=True` porque incluye codigo personalizado (`tiny_asr_tdt`, `custom_code`).

Los pesos publicados en este repositorio son los float weights del autor expandidos de vuelta desde su archivo INT4, no los pesos de entrenamiento originales. Segun el autor del modelo base, el entrenamiento se hizo principalmente con YODAS v3 (ESPnet, CC BY 3.0), una coleccion de audio de YouTube bajo licencias Creative Commons con mas de un millon de horas de habla multilingue. No se detalla en la informacion disponible si hubo RLHF, DPO u otras fases de ajuste, ni el numero exacto de tokens de entrenamiento.

Diferencias respecto al original: este repositorio solo incluye el modelo, sin transcripcion en vivo, deteccion de actividad de voz, beam search, marcas temporales por palabra ni troceado de grabaciones largas. Tampoco se coloca el token blank al inicio (a diferencia de la libreria del autor), lo que cambia 5 de 400 transcripciones y produce 850 palabras erroneas frente a 847. El modelo no empareja comillas ni anade puntos finales o mayusculas ausentes, cosa que si hace la libreria original.

## Capacidades

- Reconocimiento automatico del habla en frances y aleman, con puntuacion y mayusculas generadas por el propio modelo.
- Seleccion explicita del idioma mediante el parametro `language` (`fr` o `de`); el modelo no detecta el idioma automaticamente.
- Procesamiento por lotes: se puede pasar una lista de arrays de audio con un idioma comun o una lista de idiomas por elemento.
- Transcripcion de clips de hasta 46 segundos (probado en ese rango).
- Entrenamiento y ajuste fino: el procesador acepta transcripciones con `text=[...]` y `model(**inputs).loss` devuelve la TDT loss; se verificaron perdida y gradientes, aunque no se realizo un fine-tuning real.
- No incluye tool calling, capacidades de agente, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de notas de voz en frances y aleman: el modelo convierte grabaciones cortas (hasta 46 segundos) en texto con puntuacion, adecuado para apps de mensajeria o dictado donde el tamano de 62 M permite ejecucion en CPU.
- Subtitulado o indexacion de contenido en YouTube: al estar entrenado principalmente con YODAS v3 (audio de YouTube), encaja en pipelines de transcripcion por lotes de videos en frances o aleman, troceando previamente las grabaciones largas en pausas.
- Integracion en pipelines de Transformers: al cargarse con `AutoModelForTDT` y `AutoProcessor`, se puede insertar en un flujo Python existente que ya use Transformers para otros modelos, sin aprender una libreria nueva.
- Prototipado de busqueda por voz: para demos o pruebas de concepto de recuperacion de informacion sobre audio en frances o aleman, el modelo ofrece transcripcion ligera en CPU con pesos de 248 MB.
- Generacion de datasets de texto a partir de audio: el modo de entrenamiento con `text=[...]` permite usar el modelo como base para ajuste fino en dominios especificos (por ejemplo, vocabulario tecnico) una vez validados loss y gradientes.
- Procesamiento en entornos sin GPU: la conversion se probo en CPU en float32, por lo que es viable en servidores o dispositivos modestos donde no hay acelerador disponible, siempre que las grabaciones sean cortas y de habla leida.

## Benchmarks y rendimiento

Resultados medidos en FLEURS (habla leida, audio limpio), busqueda greedy, float32, CPU, comparando el original (codigo PyTorch del autor) con esta conversion:

| Idioma | Clips | Palabras erroneas, original | Palabras erroneas, esta repo | Mismo texto |
|---|---|---|---|---|
| Frances (`fr`) | 200 | 8,7 % | 8,7 % (intervalo 95 %: 7,6-9,8) | 200 de 200 |
| Aleman (`de`) | 200 | 8,5 % | 8,5 % (intervalo 95 %: 7,4-9,6) | 200 de 200 |

Notas: las mayusculas y la puntuacion no cuentan como errores; el intervalo del 95 % proviene de la eleccion aleatoria de clips; la comparacion se hizo en lotes de 8 con Transformers 5.27.1. La libreria del autor usa beam search y pesos INT4, por lo que sus tasas de error pueden diferir. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 61.958.133 parametros en float32 (248 MB de pesos), la huella es de aproximadamente 0,25 GB de pesos mas activaciones y estados; no hay datos medidos de VRAM.
- GPU recomendadas: no disponible; solo se probo en CPU en float32. No se probaron GPU ni semiprecision.
- Cabe en GPU de consumo: previsiblemente si por tamano, pero no esta verificado en la informacion disponible.
- Opciones de despliegue: Transformers 5.27.1 (o la version de desarrollo del 30 de diciembre de 2026, commit `ecff27c`) con `trust_remote_code=True`; tambien la libreria propia de TinyASR (https://github.com/dkaraush/tinyasr) para app movil, transcripcion en vivo o la descarga mas pequena. No hay soporte confirmado de vLLM, llama.cpp, Ollama ni TGI.
- Kernels: solo atencion basica; SDPA y Flash Attention no estan soportados en esta conversion.
- Latencia y throughput: no disponibles. Se menciona que la comparacion con el original se ejecuto en CPU con transformes 5.27.1 en lotes de 8, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Idiomas | Licencia | Integracion | Rendimiento (FLEURS) |
|---|---|---|---|---|---|---|
| TinyASR fr-de (esta repo) | 62 M | Clips hasta 46 s | fr, de | Apache 2.0 | Transformers (custom code) | 8,7 % WER fr / 8,5 % WER de |
| TinyASR fr-de original (TelegramMessenger/TinyASR) | 62 M | Clips hasta 46 s | fr, de | Apache 2.0 | Libreria propia TinyASR (INT4, beam search) | Mismos pesos base; errores pueden diferir por beam search e INT4 |
| Whisper (OpenAI) | no disponible en la info | no disponible | multilingue | MIT | Transformers, whisper.cpp, faster-whisper | no disponible |
| Parakeet / modelos TDT de NeMo | no disponible en la info | no disponible | no disponible | no disponible | Transformers (codigo base reutilizado) | no disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia e integracion.

## Limitaciones y advertencias

- Conversion no oficial: el autor de TinyASR no reviso ni aprobo este repositorio. Los problemas deben reportarse a galinilin, no al equipo original.
- Pesos expandidos desde INT4: no contienen mas detalle que el archivo cuantizado de la libreria original, por lo que no hay ganancia de precision frente a la version INT4.
- No hay deteccion automatica de idioma: el usuario debe pasar `language="fr"` o `language="de"`.
- Solo probado en CPU y float32; GPU y semiprecision no estan verificados.
- Solo atencion basica: SDPA y Flash Attention no estan soportados, lo que puede limitar el rendimiento.
- Grabaciones de mas de 46 segundos no estan probadas; hay que trocear en pausas.
- Entrenado con habla leida: se esperan mas errores con ruido, microfonos lejanos o conversacion libre.
- El modelo no empareja comillas ni anade puntos finales o mayusculas ausentes; la libreria original si lo hace.
- Diferencias en el inicio de la grabacion: no se coloca el token blank, lo que altera 5 de 400 transcripciones en FLEURS.
- `trust_remote_code=True` ejecuta codigo Python del repositorio en local; se recomienda revisar los archivos y fijar una version con `revision="<commit>"`.
- Una futura version de Transformers puede romper el codigo personalizado; si ocurre, usar la 5.27.1.
- Limitaciones de contexto e idioma: solo frances y aleman; no disponible el comportamiento en otros idiomas.
- Riesgo de sesgo y alucinacion: no hay datos especificos en la informacion disponible; como cualquier ASR, puede generar transcripciones plausibles pero incorrectas en audio degradado.
- Licencia Apache 2.0 permite uso comercial, pero el dataset de entrenamiento (YODAS v3, CC BY 3.0) exige cita academica segun la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/galinilin/tinyasr-fr-de-transformers
- Modelo base (TelegramMessenger/TinyASR): https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoints float32 fr-de del autor: https://huggingface.co/TelegramMessenger/TinyASR/tree/0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239/checkpoints/float32/fr-de
- Codigo de TinyASR: https://github.com/dkaraush/tinyasr
- Encoder Zipformer (icefall, Xiaomi Corp.): https://github.com/k2-fsa/icefall
- Paper de Zipformer: https://arxiv.org/abs/2310.11230
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Paper YODAS v3 (doi): https://doi.org/10.21437/Interspeech.2026-386
- Perfil del autor de la conversion: https://huggingface.co/galinilin
