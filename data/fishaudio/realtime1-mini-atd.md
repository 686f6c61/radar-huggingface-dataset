# fishaudio/realtime1-mini-atd

## Resumen

Fish Audio Realtime1-Mini-ATD (`fishaudio/realtime1-mini-atd`) es el modelo de deteccion automatica de turno (Automatic Turn Detection, ATD) de la suite de agentes de voz speech-to-speech Fish Audio Realtime1-Mini, desarrollado por Fish Audio. Su funcion no es generar texto ni audio, sino decidir en tiempo real cuando el usuario ha terminado de hablar, cuando esta haciendo un backchannel que no debe interrumpir al asistente, cuando esta interrumpiendo (barge-in) y cuando reanuda su turno tras una pausa ambigua.

A diferencia de los detectores de actividad vocal (VAD) clasicos, que solo miden energia o probabilidad de voz, este modelo procesa la forma de onda bruta a 16 kHz junto con un token de estado del asistente (`asst_playing` o `asst_idle`) y emite cada 320 ms una distribucion de 8 probabilidades sobre estados de fondo y eventos de turno. Es relevante porque permite a un agente de voz iniciar el borrador de una respuesta antes de que el usuario acabe de forma definitiva, cancelarlo si el usuario continua y confirmar la reproduccion sin cortes artificiales, reduciendo la latencia percibida en conversaciones habladas.

El modelo tiene 4.864.492.416 parametros almacenados en safetensors (repo de 9,8 GB) y se deriva por ajuste fino de `Qwen/Qwen3.5-4B`. Se distribuye bajo la Fish Audio Community License v1.1 y declara soporte para once idiomas (en, zh, fr, de, it, ja, ko, pt, ru, es y, segun los tags, ar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida causal: encoder de audio causal de 32 capas + backbone de 24 capas Gated DeltaNet y 8 capas GQA; salida de 8 probabilidades fp32 |
| Parametros totales | 4.864.492.416 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 300 tramas por chunk de 320 ms (128 bins de log-mel); longitud de contexto en tokens no disponible |
| Tipos de cuantizacion | No disponible (la model card solo documenta BF16) |
| Idiomas soportados | en, zh, fr, de, it, ja, ko, pt, ru, es, ar (segun tags del Hub) |
| Licencia | Fish Audio Community License v1.1 (`license: other`) |
| Formato de pesos | safetensors, con codigo de usuario (`custom_code`); libreria transformers |

## Arquitectura y entrenamiento

La arquitectura es un pipeline causal de tres etapas. Primero, un encoder de audio causal de 32 capas consume la senal de microfono a 16 kHz en chunks de 320 ms, representados como un espectrograma log-mel continuo de 128 bins con ventana de 300 tramas, y produce 4 embeddings de audio por chunk. Despues, un backbone hibrido de 4,86 mil millones de parametros, con 24 capas Gated DeltaNet (atencion lineal con estado recurrente) y 8 capas de Grouped Query Attention, proyecta la secuencia a una salida de 8 vias en fp32. Finalmente, una cadena de decodificacion (`decode_chain.py`) traduce esas probabilidades a acciones discretas para el agente de voz.

El diseno recurrente/lineal en la mayoria de capas y el procesamiento por chunks solapados estan orientados a inferencia en streaming con coste constante, frente a un transformer denso que teria que reprocesar el historial de audio completo. El modelo base es `Qwen/Qwen3.5-4B`, sobre el que se realiza un ajuste fino para la tarea de deteccion de turno; la model card no detalla el volumen de datos de entrenamiento, la composicion del corpus ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta el procedimiento de cuantizacion ni versiones GGUF.

El mecanismo clave es la doble prediccion de fin de turno: `user_turn_end_eager` marca una pausa tras un enunciado semanticamente completo (el agente empieza a redactar sin reproducir) y `user_turn_end` confirma el fin tras una ventana de confirmacion o timeout de silencio; si el usuario vuelve a hablar, `user_turn_resumed` cancela el borrador y retrocede el turno no confirmado.

## Capacidades

- Deteccion de fin de turno en dos niveles (eager y confirmado) con ventana de confirmacion configurable.
- Deteccion de barge-in (`user_turn_taken`) para detener de inmediato una respuesta en curso.
- Discriminacion de backchannels no interruptores (`user_backchannel`, tipo "uh-huh") frente a acknoledgements reales.
- Distincion de sonido de terceros o fuentes no del usuario (`background_third_party`).
- Consumo de estado del asistente (`asst_playing` / `asst_idle`) suministrado por el llamador en cada chunk.
- Soporte de streaming por chunks de 320 ms sobre PCM mono float32 a 16 kHz, sin normalizacion de pico.
- Operacion multilingue en 11 idiomas declarados.
- Salida estructurada de 8 clases con probabilidades fp32, aptas para umbralizacion por parte del motor de agente.
- Integracion con transformers via `AutoModel` y `AutoTokenizer` y con motor de streaming propio (`AtdStreamingEngine`).
- No realiza generacion de texto, sintesis de voz ni vision: es un componente de senalizacion dentro de la suite.

## Casos de uso

- Agentes de voz en produccion con barge-in: el modelo permite cortar la respuesta en curso en cuanto el usuario toma la palabra (`user_turn_taken`), evitando que el asistente hable por encima del usuario con un simple umbral de energia.
- Reduccion de latencia percibida en asistente telefonico: al recibir `user_turn_end_eager` el orquestador puede lanzar el borrador del Thinker companion y tener la primera frase lista antes de la confirmacion, recortando el tiempo de respuesta desde el fin del habla.
- Atencion al cliente con conversaciones multi-turno: clasificar `user_backchannel` evita interrumpir al asistente cuando el usuario solo asiente, algo frecuente en soporte tecnico y reservas.
- Sistemas de voz manos libres en vehiculo o entornos ruidosos: la clase `background_third_party` filtra ruido y voces ajenas al usuario sin disparar turnos espureos.
- Pipeline de evaluacion de conversaciones grabadas: procesar audio 16 kHz offline con `quickstart.py` para anotar turnos, pausas y solapamientos y comparar contra fixtures de referencia.
- Orquestacion de agentes multimodales: el token de estado del asistente permite al planificador saber si hay audio sonando y decidir si cancela una respuesta parcial o espera confirmacion, integrandose con el modelo companion `realtime1-mini-thinker` y el TTS de Fish Audio.
- Revision de calidad de transcripciones y diarizacion ligera: las etiquetas por chunk generan marcas temporales de inicio y fin de turno utiles para segmentar audio de entrevistas o llamadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye un procedimiento de verificacion sobre un WAV de ejemplo de 8,58 segundos y 26 chunks, con `--preroll-chunks 4` y un fixture de referencia (`examples/reference_chunks_preroll4.jsonl`), sin metricas numericas de precision, recall ni comparaciones publicadas.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9,3 GiB por instancia del modelo, cifra explicitada por el autor y medida en una NVIDIA H200.
- GPU recomendadas por el autor: NVIDIA H200 para el entorno probado; cualquier GPU CUDA con soporte BF16 y ~10 GB de VRAM libre deberia ser suficiente.
- GPU de consumo: cabe en tarjetas con 12 GB o mas (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090) en BF16; en tarjetas de 8 GB no se documenta una cuantizacion oficial que lo permita.
- Dependencias de software: Python >= 3.10, `pip install -r requirements.txt`; funciona con PyTorch SDPA y `flash-attn`, `flash-linear-attention` y `causal-conv1d` son opcionales.
- Opciones de despliegue: motor de streaming propio (`streaming_engine.AtdStreamingEngine`), carga directa con `transformers` (`AutoModel`) y CLI `quickstart.py`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; dado el campo `custom_code` y la naturaleza de streaming no cabe asumir soporte directo.
- Latencia y throughput: no disponibles de forma numerica; el presupuesto de diseno es un chunk de 320 ms con 4 chunks de prerroll, lo que fija el retardo minimo de decision en torno a 1,28 s de contexto previo mas el chunk actual.
- Alimentacion de audio: PCM mono float32 a 16 kHz con amplitud original de microfono, sin normalizacion de pico; el cursor de muestras se calcula como `5120 * (k + 1) + 240`.

## Comparativa con modelos similares

| Aspecto | Fish Audio Realtime1-Mini-ATD | Detector VAD clasico (tipo Silero VAD) | Modelo de fin de turno basado en ASR + LLM |
|---|---|---|---|
| Parametros | 4,86 mil millones | Muy por debajo de 1 millon | Depende del LLM subyacente |
| Entrada | Audio 16 kHz + estado del asistente | Audio 16 kHz | Texto transcrito (requiere ASR) |
| Salida | 8 clases de evento/estado por chunk de 320 ms | Probabilidad de voz | Fin/no fin de turno |
| Semantica de turno | Eager end, resumed, backchannel, third party | No | Parcial, dependiente de la transcripcion |
| Licencia | Fish Audio Community License v1.1 | MIT o similar segun proyecto | Variable |
| Despliegue | BF16, ~9,3 GiB VRAM | CPU | GPU de mayor tamano |

El autor no publica comparaciones directas con otros detectores de turno. Las alternativas de la competencia no pueden contrastarse numericamente con la informacion disponible, por lo que no se aportan cifras comparativas.

## Limitaciones y advertencias

- No es un generador de contenido: solo produce etiquetas de turno; necesita un ASR, un planificador y un TTS para cerrar el ciclo de voz.
- Herramienta muy especifica de la suite Fish Audio: el token de estado del asistente debe suministrarlo el llamador y su uso coherente depende del motor de agentes.
- Licencia Fish Audio Community License v1.1, no de codigo abierto estandar; las condiciones de uso comercial, redistribucion y prohibiciones para la licencia no estan detalladas en la informacion disponible y deben revisarse antes de desplegar en produccion.
- No se documentan pesos cuantizados (GGUF, AWQ, GPTQ) ni soporte en runtimes de baja VRAM, lo que limita el despliegue en hardware de consumo.
- Riesgo de clasificaciones erroneas en solapes de voz y enaccentos o idiomas no cubiertos por el corpus de ajuste; no se publican tasas de error para respaldar la robustez en cada idioma declarado.
- La ventana de contexto de audio y la latencia de decision implicitas pueden ser insuficientes para discursos muy largos sin segmentar, y la precision en pausas muy cortas no esta medida.
- El modelo se ha probado en H200 segun el autor; el rendimiento en otras GPU, especialmente con entradas de audio distintas a las del fixture, no esta verificado publicamente.
- Al ser un modelo derivado de un LLM de 4B, hereda los sesgos del corpus de ajuste en la deteccion de voces y sonidos de terceros, sin auditoria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fishaudio/realtime1-mini-atd
- Modelo companion (Thinker): https://huggingface.co/fishaudio/realtime1-mini-thinker
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.21921
- Repositorio GitHub: https://github.com/fishaudio/fish-realtime
- Pagina de la suite Realtime1-Mini: https://fish.audio/realtime1-mini/
- Fish Audio / Live Agents: https://fish.ai
- Licencia: https://huggingface.co/fishaudio/realtime1-mini-atd/blob/main/LICENSE
- Sitos de terceros: https://fishaudio.org/en , https://fishaudio.art/fr/ , https://fishaudio.pro/fr/
