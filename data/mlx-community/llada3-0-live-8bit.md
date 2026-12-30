# mlx-community/LLaDA3.0-Live-8bit

## Resumen

LLaDA3.0-Live es un modelo de habla a habla (speech-to-speech) en tiempo real y full-duplex desarrollado por Inclusion AI. Esta ficha cubre la conversion independiente a 8 bits para Apple Silicon publicada por mlx-community, que empaqueta el modelo en formato MLX safetensors junto con un runtime propio para ejecutarlo en Macs con chip de la serie M.

El modelo resuelve el problema de mantener una conversacion hablada bidireccional: escucha audio de entrada, razona y sintetiza voz de salida, todo dentro del mismo bucle. La arquitectura separa dos componentes, Thinker y Talker, con capas de mezcla de expertos (MoE), y admite interrupciones durante la conversacion.

Su relevancia ahora radica en que permite ejecutar un sistema full-duplex de voz en local sobre hardware de consumo Apple, sin depender de APIs en la nube. La cuantizacion 8-bit reduce el peso combinado a unos 11,94 GB, con una asignacion pico medida de 12,22 GB en un M4 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); dos componentes: Thinker (con codificador de audio) y Talker (con MTP temporal y decodificador de forma de onda) |
| Parametros totales | No disponible de forma explicita; el repositorio ocupa 2,9 GB y la model card indica 11,94 GB de pesos en dos ficheros (formato original) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX affine packing, group size 64) en matrices BF16 grandes; routers, gates, convoluciones y normalizaciones en precision original; decodificador de forma de onda en FP32 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | No disponible para los pesos; runtime bajo MIT y codigo upstream bajo Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx |
| Pipeline | text-to-speech (segun metadatos; en la practica, speech-to-speech) |
| Audio de entrada | Mono, 16 kHz, procesado en bloques de 400 ms |
| Audio de salida | 24 kHz, sintetizado en tramas de 80 ms |
| Requisito de software | Python 3.11 o superior; probado con Python 3.13 y MLX 0.33.0 |

## Arquitectura y entrenamiento

El modelo se estructura en dos modulos. El Thinker integra el codificador de audio y ocupa 9.086.067.712 bytes (476 matrices empaquetadas); el Talker incluye el MTP temporal y el decodificador de forma de onda y ocupa 2.857.448.668 bytes (366 matrices empaquetadas). Ambos emplean mezcla de expertos, con los expertos apilados por proyeccion en la conversion MLX. Las matrices BF16 grandes se cuantizan a 8 bits con empaquetado affine de grupo 64, mientras que los routers MoE, gates, convoluciones y normalizaciones conservan su precision original y el decodificador de forma de onda permanece en FP32.

El runtime procesa audio mono de 16 kHz en bloques de 400 ms y sintetiza audio de 24 kHz en tramas de 80 ms, lo que permite inferencia duplex autoregresiva con estrategia greedy. La model card del paquete MLX no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El paquete no incluye decodificacion especulativa automatica, reindexado de KV para audio de larga duracion ni ejecucion externa de tareas.

## Capacidades

- Habla a habla en tiempo real con inferencia duplex (full-duplex) y estrategia greedy autoregresiva.
- Interrupciones durante la conversacion (probadas de forma local con un guion).
- Sintesis de voz (TTS) en formato corto, con salida en fichero WAV.
- Reconocimiento y respuesta hablada: responde preguntas grabadas en audio.
- Razonamiento textual integrado en el modulo Thinker.
- Idiomas: chino e ingles.
- Mezcla de expertos (MoE) para el calculo interno.
- Runtime standalone incluido, con servidor local en 127.0.0.1:8765 y acceso al microfono.
- El audio se procesa en local, sin salida a la nube.

## Casos de uso

- Asistente de voz local en Mac: ejecutar el runtime incluido y conversar por microfono con el servidor en 127.0.0.1:8765. Es adecuado porque toda la inferencia ocurre en el chip Apple Silicon y el audio no sale del equipo.
- Atencion al cliente prototipo en chino o ingles: gestionar conversaciones habladas bidireccionales con interrupciones, util para validar experiencias full-duplex antes de llevar un sistema a produccion.
- Accesibilidad para personas con movilidad reducida: interaccion por voz sin teclado, aprovechando el modo duplex y la capacidad de interrumpir.
- Pruebas de sintesis de voz (TTS) en pipelines offline: generar ficheros WAV desde texto con `llada_live_mlx tts`, por ejemplo para locuciones de demostracion o contenidos internos.
- Evaluacion de preguntas y respuestas por audio: pasar una pregunta grabada con `reply question.wav --language en` y obtener una respuesta hablada, util para comparar calidad de ASR y TTS combinados.
- Investigacion en modelos full-duplex sobre Apple Silicon: usar la conversion 8-bit y el runtime como banco de pruebas para estudiar latencia, eco y deteccion de turnos en hardware de consumo.
- Prototipado de agentes conversacionales en local: integrar el servidor del runtime en aplicaciones de escritorio que necesiten un interlocutor por voz sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica evaluacion reportada en la model card es una prueba manual: una pregunta en mandarino sobre la capital de China produjo la respuesta hablada correcta con una asignacion pico de 12,22 GB de memoria MLX en un M4 Pro. Tambien se probaron una interrupcion guionizada y la sintesis de voz en ingles. La propia model card advierte que estas comprobaciones no establecen paridad con benchmarks, latencia real con microfono ni precision general.

## Requisitos de hardware

- VRAM/unified memory: 12,22 GB de asignacion pico MLX medidas en un M4 Pro para el flujo de pregunta y respuesta; la model card indica 11,94 GB de pesos.
- Hardware probado: Apple M4 Pro con Python 3.13 y MLX 0.33.0. No hay datos para otros chips de la serie M; en modelos de 8 bits de peso comparable, se necesita al menos 16 GB de memoria unificada.
- Solo Apple Silicon: el paquete usa la libreria MLX y no incluye pesos GGUF ni versiones para CUDA.
- No cabe en GPU consumer convencionales tipo RTX 4090 por memoria (24 GB) salvo reempaquetado y runtime alternativos, que no estan disponibles en este repositorio.
- Despliegue: runtime MLX incluido (`llada_live_mlx serve`, `tts`, `reply`). No se proporcionan instrucciones para vLLM, TGI, llama.cpp ni Ollama.
- Latencia: el runtime trabaja con bloques de 400 ms de entrada y tramas de 80 ms de salida; no se publican cifras de latencia extremo a extremo ni throughput.
- Instalacion: `snapshot_download` del repositorio, `pip install ./runtime` y comprobacion de integridad con `shasum -a 256 -c SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlx-community/LLaDA3.0-Live-8bit | No disponible (11,94 GB en 8-bit) | No disponible | Sin benchmarks publicados | No disponible para pesos | Apple Silicon, runtime MLX incluido |
| inclusionAI/LLaDA3.0-Live (modelo base) | No disponible | No disponible | Sin benchmarks publicados en la informacion disponible | No disponible | Hugging Face, pesos originales |
| Alternativas de speech-to-speech open source | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia: no se indica una licencia explicita para los pesos; el runtime es MIT y el codigo upstream Apache 2.0, pero la conversion no anade derechos sobre pesos, tokenizadores ni voz. Es imprescindible revisar los terminos del modelo original antes de cualquier uso comercial.
- Riesgo de errores de escucha: la model card advierte de que el modelo puede oir mal el habla, pronunciar mal palabras e interrumpir incorrectamente.
- Solo chino e ingles: no hay soporte documentado para castellano.
- Sin benchmarks: no hay datos de MMLU, GSM8K ni similares que respalden el rendimiento; la unica prueba es manual.
- Runtime limitado: no incluye decodificacion especulativa automatica, reindexado de KV para audio largo ni ejecucion externa de tareas. Se recomienda usar el runtime incluido para este diseno de pesos.
- Dependencia de plataforma: requiere Apple Silicon y Python 3.11+; no hay camino de despliegue en servidor Linux con CUDA.
- Feedback acustico: el propio material recomienda auriculares para reducir el eco; la latencia real con microfono no ha sido validada.
- Privacidad y consentimiento: el audio se procesa en local, pero hay que obtener consentimiento para grabar y procesar audio y validar las respuestas antes de depender de ellas.
- Caracter de conversion: el repositorio tiene 0 descargas y 0 likes, y la model card indica que no se ha establecido paridad de calidad con el modelo original.

## Enlaces

- Repositorio en Hugging Face (conversion 8-bit): https://huggingface.co/mlx-community/LLaDA3.0-Live-8bit
- Modelo original: https://huggingface.co/inclusionAI/LLaDA3.0-Live
- Revision fijada del modelo original: https://huggingface.co/inclusionAI/LLaDA3.0-Live/tree/a6f6eff27417e24a8f90dd04bc9e58ec5f2a55e5
- Repositorio de la conversion MLX: https://github.com/flyfishxu/llada3-live-mlx
- Proyecto original: https://github.com/inclusionAI/LLaDA3.0-Live
- Paper: https://arxiv.org/abs/2612.44721
