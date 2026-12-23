# babybirdprd/Qwen4-35B-A3B-Streaming-Ear

## Resumen

Qwen4-35B-A3B-Streaming-Ear es un adaptador de entrada de audio en streaming para el modelo de lenguaje Qwen4-35B-A3B, publicado por el usuario babybirdprd. Qwen4-35B-A3B no dispone de entrada de audio nativa; este proyecto le anade esa capacidad sin modificar los pesos del modelo base, de modo que la persona habla y Qwen4 responde o actua sobre el sonido directamente, sin un paso intermedio de transcripcion a texto.

El sistema se compone de tres piezas: un "oido" formado por el codificador de audio y las cinco primeras capas thinker de Qwen3-Omni-30B-A3B-Instruct (sin cambios), un adaptador de 59 millones de parametros que traduce los estados del oido a filas legibles por Qwen4 y que se inyecta en la salida de la capa 3 del decodificador de Qwen4, y un detector de pausas experimental de una sola capa lineal que estima la probabilidad de que el hablante haya terminado. El procesamiento se realiza en pasos de 320 ms para permitir uso en vivo.

La version 2 (21 de diciembre de 2026) amplia el entrenamiento del adaptador y del detector de pausas respecto a la version 1, que solo uso audiolibros de LibriSpeech, anadiendo unas 40 horas de habla diversa (reuniones, comandos de voz, llamadas telefonicas, acentos variados, habla espontanea, tartamudeos, voces sinteticas y ruido de fondo). El repositorio ocupa 22,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador multimodal sobre Qwen4-35B-A3B (MoE); el oido usa el codificador de audio y las capas thinker 0-4 de Qwen3-Omni-30B-A3B-Instruct |
| Parametros totales | Adaptador: 59 M; oido: codificador de audio (1,3 GB en BF16) + capas thinker 0-4 (6,2 GB en BF16); el modelo base Qwen4-35B-A3B pesa unos 114 GB en pesos completos |
| Parametros activos | No disponible (el modelo base es MoE, pero no se detalla el numero de parametros activos) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de Basalt usa `--max-context 32768`) |
| Tipos de cuantizacion | BF16 (codificador y capas thinker), FP32 (adaptador), FP8 (expertos del oido en el archivo Basalt), NVFP4 (packs Basalt del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) y `.basalt` (formato propio de Basalt) |

## Arquitectura y entrenamiento

El proyecto no entrena un modelo nuevo, sino que acopla un modulo de percepcion auditiva a un modelo de lenguaje existente. El "oido" reutiliza sin cambios el codificador de audio y las cinco primeras capas thinker de Qwen3-Omni-30B-A3B-Instruct, que se cargan en BF16 con los nombres de tensor originales. El adaptador, de 59 millones de parametros y entrenado especificamente para esta tarea, transforma los estados del oido en filas que Qwen4 puede leer, y esas filas se escriben en la salida de la capa 3 del decodificador de Qwen4 mediante un mecanismo de inyeccion (`inject`). El detector de pausas es una unica capa lineal experimental que lee el estado de Qwen4 en el sonido mas reciente y devuelve la probabilidad de que el hablante haya terminado de hablar.

El entrenamiento del adaptador en la version 2 partio de los clips de audiolibros de LibriSpeech de la version 1 y anadio unas 40 horas de habla adicional: reuniones grabadas desde el otro lado de la mesa, comandos de voz a ordenador o asistente del hogar, llamadas telefonicas a un banco, frases leidas con muchos acentos, habla espontanea, tartamudeos y reinicios, y voces sinteticas. Algunos clips se aumentaron con eco de sala, ruido de fondo o musica mezclada. No se indica en la informacion disponible el numero total de tokens de entrenamiento ni si se empleo RLHF o DPO. La innovacion tecnica principal es la inyeccion de estados de audio en una capa intermedia del decodificador sin alterar los pesos del modelo base, lo que permite usar el mismo adaptador con versiones originales o abliteradas de Qwen4-35B-A3B.

## Capacidades

- Entrada de audio en streaming: el sonido se procesa en pasos de 320 ms mientras la persona sigue hablando, pensado para uso en vivo.
- Respuesta directa sobre el audio sin paso intermedio de speech-to-text: el modelo puede responder o actuar sobre el sonido.
- Transcripcion: mediante la instruccion "Write down exactly what the speaker said." en `audio_prompt` se obtiene una transcripcion del audio.
- Deteccion de pausas o fin de turno: el detector de pausas (experimental) estima cuando el hablante ha terminado.
- Conversacion multimodal audio-texto: pipeline `audio-text-to-text`.
- Compatibilidad con el modelo base Qwen4-35B-A3B original y con versiones abliteradas o sin censura, sin fusion ni conversion de pesos.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (depende del modelo base Qwen4-35B-A3B, no se detalla en la model card).
- Capacidades multilingues: solo ingles.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo recibe audio en pasos de 320 ms y puede responder mientras el usuario habla, lo que permite interfaces conversacionales con baja latencia y sin transcripcion intermedia.
- Transcripcion de reuniones y llamadas: el adaptador esta entrenado con reuniones grabadas desde el otro lado de la mesa y llamadas telefonicas, por lo que es adecuado para generar transcripciones de audio con ruido de fondo o acentos variados.
- Comandos de voz para ordenador o asistente del hogar: el entrenamiento incluye comandos de voz dirigidos a ordenadores y asistentes, y el modelo puede actuar sobre la instruccion hablada.
- Deteccion de fin de turno en agentes conversacionales: el detector de pausas permite saber cuando el usuario ha terminado de hablar antes de generar la respuesta, evitando cortes prematuros en dialogo en vivo.
- Analisis de audio con modelos abliterados: al no modificar los pesos de Qwen4, el mismo adaptador funciona con versiones sin censura, util en entornos donde se requiere control total sobre las respuestas.
- Despliegue en hardware de consumo: mediante el pack Basalt con NVFP4 y el archivo `.basalt` del oido (4,8 GB), el sistema completo puede ejecutarse en una GPU de 16 GB de la serie RTX 50, lo que facilita prototipos locales de voz.
- Evaluacion de robustez de ASR: el conjunto de entrenamiento incluye tartamudeos, reinicios, voces sinteticas y ruido, lo que permite probar sistemas de reconocimiento de voz en condiciones adversas.

## Benchmarks y rendimiento

La model card menciona una comparativa de errores de palabra (word errors) entre la version 1 y la version 2, medida a traves de Basalt con el audio en pasos de 320 ms, pero el texto proporcionado se corta antes de mostrar los resultados numericos. No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- El oido (codificador de audio + capas thinker 0-4) ocupa aproximadamente 8 GB en GPU segun el ejemplo de PyTorch de la model card.
- El modelo base Qwen4-35B-A3B en pesos completos ocupa unos 114 GB, por lo que no cabe en GPU de consumo en BF16.
- Ruta Basalt: el sistema completo (Qwen4-35B-A3B en NVFP4 + oido en FP8) cabe en una GPU de 16 GB de la serie RTX 50 (NVIDIA RTX 50-series), segun la model card; el archivo `Qwen4-35B-A3B-Ear.basalt` ocupa 4,8 GB.
- GPU recomendadas: NVIDIA RTX 50-series para la ruta Basalt; para la ruta PyTorch con pesos completos se requiere hardware de gran memoria (no se especifica modelo concreto en la informacion disponible).
- Opciones de despliegue: PyTorch con `transformers` (requiere una version con `qwen3_omni_moe` y `qwen4_moe`), `accelerate`, `safetensors`, `numpy`, `soundfile`; o Basalt en la rama `qwen4-lora-speech` del fork de stepupgaming (Basalt 0.9.0). `ear.py` no funciona con archivos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el procesamiento se realiza en pasos de 320 ms para uso en vivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Streaming-Ear | Adaptador 59 M + oido (Qwen3-Omni) sobre Qwen4-35B-A3B | No disponible | Si (streaming, 320 ms) | Apache 2.0 | Hugging Face, 52 descargas |
| Qwen4-35B-A3B (base) | MoE, pesos completos ~114 GB | No disponible | No | No disponible en la informacion | Hugging Face |
| Qwen3-Omni-30B-A3B-Instruct | MoE, 30B | No disponible | Si (modelo omni completo) | No disponible en la informacion | Hugging Face |

La diferencia clave frente a Qwen4-35B-A3B es que el proyecto anade entrada de audio sin tocar los pesos del modelo base; frente a Qwen3-Omni-30B-A3B-Instruct, que es un modelo omni completo, aqui solo se reutiliza su codificador de audio y sus cinco primeras capas thinker como "oido" acoplado a Qwen4.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue declarado.
- El detector de pausas es experimental (una sola capa lineal) y puede fallar en condiciones no vistas.
- La version 1 solo se entreno con audiolibros de LibriSpeech; la version 2 amplia a unas 40 horas, pero el volumen total de datos de habla sigue siendo modesto.
- `ear.py` no funciona con archivos GGUF; la ruta PyTorch exige pesos completos de unos 114 GB.
- La ruta Basalt requiere un fork especifico de Basalt (rama `qwen4-lora-speech`) y una GPU NVIDIA RTX 50-series; el Basalt estandar no puede usar el oido.
- Solo se han probado dos packs Basalt concretos (original y abliterado); otros fine-tunes de Qwen4-35B-A3B pueden funcionar si no han cambiado mucho sus primeras capas, pero no estan verificados.
- El ejemplo de PyTorch no incluye bucle de microfono; `ear.py` procesa clips completos cortados en pasos de 320 ms, por lo que la integracion en vivo requiere trabajo adicional.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al depender del modelo base Qwen4-35B-A3B, hereda los sesgos y riesgos de este.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base (Qwen4-35B-A3B y Qwen3-Omni-30B-A3B-Instruct), no detalladas en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/babybirdprd/Qwen4-35B-A3B-Streaming-Ear
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base Qwen3-Omni-30B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Version abliterada de Qwen4-35B-A3B: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Pack Basalt original: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Pack Basalt abliterado: https://huggingface.co/Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt
- Pack todo-en-uno con oido (original): https://huggingface.co/babybirdprd/Qwen4-35B-A3B-Hears-NVFP4-Basalt
- Pack todo-en-uno con oido (abliterado): https://huggingface.co/babybirdprd/Qwen4-35B-A3B-Abliterated-Hears-NVFP4-Basalt
- Fork de Basalt con soporte de audio: https://github.com/stepupgaming/basalt/tree/qwen4-lora-speech
- Basalt original: https://github.com/jesdga95/basalt
- Documentacion de audio en Basalt: https://github.com/stepupgaming/basalt/blob/qwen4-lora-speech/docs/sound.md
