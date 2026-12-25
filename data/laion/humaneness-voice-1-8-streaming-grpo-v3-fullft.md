# laion/Humaneness-Voice-1.8-Streaming-GRPO-v3-FullFT

## Resumen

Humaneness Voice 1.8 Streaming GRPO v3d Anti-Groan EmoSwitch es un modelo de sintetizacion de voz (TTS) con capacidad de streaming simultaneo de entrada y salida, desarrollado por LAION. Combina un transformer Qwen3 de 4,13 mil millones de parametros con un transformer local MOSS-v2 de 12 libros de codigos vectoriales cuantizados (12-VQ) que opera a 12,5 Hz y genera audio a 48 kHz. Su caracteristica diferencial es el "Pure In-Stream Reference": permite clonar una voz transcribiendo un clip neutral de 4 a 8 segundos e inyectandolo como turnos previos del asistente en el flujo, sin cabecera `VOICE_REF:`.

El problema que resuelve esta version concreta (v3d) es la "inercia emocional" que afectaba a los checkpoints anteriores (GRPO v2): al clonar una voz y pedir cambios bruscos de emocion (panico, risa, llanto, sarcasmo), el modelo tendia a mantener un tono monotono. Para ello se aplica GRPO on-policy con "carry-forward" multi-chunk sobre trayectorias de 10 a 12 chunks con cambios emocionales en los cinco idiomas soportados (ingles, aleman, frances, espanol y neerlandes).

El modelo es relevante porque demuestra que el ajuste por refuerzo (GRPO) puede usarse para controlar prosodia, expresividad y vocalizaciones no verbales en un TTS de streaming, con una mejora medible en el benchmark interno SWITCH-10: el WER medio baja de 11,72 % a 9,31 %, la implementacion de vocalizaciones solicitadas sube del 22,2 % al 95,6 % y la similitud de hablante pasa de 0,6737 a 0,7027. Es un checkpoint experimental con licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (4,13B) + transformer local MOSS-v2 de 12-VQ a 12,5 Hz / 48 kHz |
| Parametros totales | 4.129.990.144 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo de 8,3 GB) |
| Idiomas soportados | en, de, fr, es, nl |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, con codigo personalizado (`moss_tts_local`) |

## Arquitectura y entrenamiento

El modelo es un TTS de streaming bidireccional: recibe chunks de texto mientras emite chunks de audio expresivo con latencia inferior al segundo. El backbone es un transformer Qwen3 de 4,13 mil millones de parametros conectado a un transformer local MOSS-v2 de 12-VQ que trabaja a 12,5 Hz y produce audio a 48 kHz. Esta arquitectura por libros de codigos vectoriales es la que permite la generacion discreta e incremental de audio.

El entrenamiento de esta version parte del checkpoint `laion/Humaneness-Voice-1.8-Streaming-GRPO-v2-FullFT` y aplica un ajuste completo (full fine-tuning) con GRPO on-policy sobre trayectorias de 10 a 12 chunks con cambios emocionales en los cinco idiomas. La recompensa combina cinco componentes: una cabeza de 40 emociones EARS-Medium con recompensa contrastiva de cambio (`z(target) - z(prev)`); realizacion de vocalizaciones EARS con limite de un burst por chunk y un clasificador de 53 clases con supresion explicita de vocalizaciones no solicitadas (umbral 0,48); una recompensa de genuinidad basada en EARS y VoiceCLAP junto con calidad de produccion calibrada mediante AudioBox; similitud de hablante; y un gating multiplicativo estricto de WER, stop y duracion. No se dispone de datos sobre composicion del dataset, numero de tokens de entrenamiento ni si hubo RLHF o DPO adicional fuera de GRPO.

## Capacidades

- Sintesis de voz expresiva con streaming simultaneo de entrada de texto y salida de audio, con latencia inferior al segundo.
- Clonacion de voz mediante "Pure In-Stream Reference": transcripcion de un clip neutral de 4 a 8 segundos inyectado como chunks previos del asistente, sin cabecera `VOICE_REF:`.
- Control de cambio emocional abrupto dentro de una misma trayectoria: panico, suspiro, risa, llanto, sarcasmo, asco, ira o alivio.
- Emision de vocalizaciones no verbales (vocal bursts) cuando se indican entre parentesis en el texto, con supresion de vocalizaciones no solicitadas.
- Direccion de actuacion mediante indicaciones en parentesis insertadas en el texto transmitido.
- Soporte multilingue en ingles, aleman, frances, espanol y neerlandes.
- No se documentan capacidades de tool calling, codigo, vision ni modos de razonamiento extendido.

## Casos de uso

- Agentes de voz conversacionales en tiempo real: el streaming bidireccional y la latencia sub-segundo permiten que el asistente empiece a hablar antes de que la respuesta completa este generada, lo que reduce la percepcion de espera en dialogos multi-turno.
- Audiolibros y narracion expresiva: las indicaciones de actuacion en parentesis permiten marcar cambios de emocion (tension, ironia, suspiro) dentro de un mismo parrafo y mantener una voz clonada coherente.
- Doblaje y localizacion multilingue: con soporte para en, de, fr, es y nl y clonacion de hablante, una misma voz de referencia puede reutilizarse en las cinco lenguas como punto de partida para pistas provisionales de doblaje.
- Personajes para videojuegos y experiencias interactivas: la capacidad de cambiar bruscamente de emocion en mid-stream encaja con dialogos reactivos a eventos del juego (susto, alivio, rabia) sin regenerar el clip completo.
- Prototipado de IVR y atencion al cliente: la clonacion con un clip de 4 a 8 segundos permite generar locuciones con la voz de marca y adaptar el tono segun la intencion detectada por el sistema.
- Accesibilidad y lectura en voz alta de notificaciones: el control de suspiros, risas y enfasis ayuda a transmitir urgencia o calma en avisos hablados, con salida a 48 kHz frente a los 16 a 24 kHz habituales en TTS convencionales.
- Investigacion en TTS expresivo y RL: el checkpoint y el esquema de recompensas (EARS, VoiceCLAP, AudioBox, WER gating) sirven de referencia reproducible para estudiar GRPO aplicado a prosodia.

## Benchmarks y rendimiento

Resultados del benchmark interno SWITCH-10 (10 trayectorias no vistas, 60 chunks en Pure In-Stream):

| Metric | GRPO v2 Full-FT (baseline) | GRPO v3d Anti-Groan EmoSwitch |
|---|---:|---:|
| WER medio (mediana) | 11,72 % (0,0 %) | 9,31 % (0,0 %) |
| Z de emocion objetivo | +0,793 | +1,222 |
| Contraste de cambio (`sw_dZ`) | -0,034 | +0,196 |
| Desajuste de ironia `sw_dZ` | -0,214 | +0,066 |
| Tasa de vocalizaciones solicitadas (>=0,45) | 22,2 % | 95,6 % |
| Falsos positivos de vocalizacion no solicitada (>=0,45) | 0,0 % | 6,7 % |
| Similitud de hablante | 0,6737 | 0,7027 |
| EARS Gen (0-6) | 4,221 | 4,421 |
| AudioBox PQ | 7,404 | 7,499 |

Los unicos datos de benchmarks publicados en la informacion disponible corresponden a esta comparativa interna contra el propio checkpoint anterior. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar de TTS frente a modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa basada en el tamano, 4,13 mil millones de parametros en FP16 requieren del orden de 8 GB solo para pesos, antes de cache y codec de audio; el repo ocupa 8,3 GB.
- GPU recomendadas: no disponibles. No se documenta compatibilidad verificada con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; no se confirma ni el formato de cuantizacion ni una ruta de inferencia cuantizada.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI. Los tags indican codigo personalizado (`moss_tts_local`) y la autonomia del repositorio, por lo que la ruta esperada es la inferencia con el codigo propio del modelo.
- Latencia y throughput: el autor afirma latencia inferior al segundo para el modo de streaming, sin cifras de throughput por GPU. La tasa de generacion es de 12,5 Hz en el dominio de tokens de audio y la salida es a 48 kHz.

## Comparativa con modelos similares

No se proporcionan comparativas con modelos de terceros en la informacion disponible. La unica referencia disponible es el checkpoint predecesor del mismo autor:

| Modelo | Parametros | Contexto | Licencia | Idiomas | Resultado en SWITCH-10 (WER / contraste de cambio) |
|---|---|---|---|---|---|
| Humaneness-Voice-1.8-Streaming-GRPO-v3-FullFT | 4,13B | no disponible | cc-by-4.0 | en, de, fr, es, nl | 9,31 % / +0,196 |
| Humaneness-Voice-1.8-Streaming-GRPO-v2-FullFT | no detallado | no disponible | no disponible | no disponible | 11,72 % / -0,034 |

## Limitaciones y advertencias

- Es un modelo experimental y en fase de desarrollo (denominado "Experimental" en la propia model card), no un artefacto listo para produccion.
- Los falsos positivos de vocalizacion no solicitada suben del 0,0 % al 6,7 %, por lo que puede insertar suspiros o sonidos no pedidos.
- Tasa de error de palabras del 9,31 % en el benchmark interno; en condiciones fuera de dominio cabe esperar degradacion adicional.
- El benchmark SWITCH-10 es interno y no ha sido validado por terceros.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no impone garantias de idoneidad.
- Riesgo de uso indebido de la clonacion de voz: la capacidad de clonar con 4 a 8 segundos de audio exige estrictos controles de consentimiento y marcas de procedencia en cualquier despliegue.
- No se documentan sesgos lingueisticos por idioma ni comportamiento fuera de los cinco idiomas listados.
- Al usar codigo personalizado (`custom_code`), la carga del modelo depende de la confianza en la implementacion del repositorio; conviene auditar el codigo antes de ejecutarlo en entornos productivos.
- No se documentan longitudes de contexto ni limites de duracion de la referencia de voz.
- El numero de descargas y likes es 0 en el momento de la consulta, lo que sugiere una adopcion muy temprana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v3-FullFT
- Checkpoint base: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v2-FullFT
- Demo interactiva de escucha y benchmarks: https://huggingface.co/spaces/laion/humaneness-voice-1.8-streaming-demo
- Muestras de audio: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v3-FullFT/resolve/main/samples/
- El resultado de busqueda web recuperado (fapgoat.com/sites/missax/) no guarda relacion con el modelo y se descarta como fuente.
