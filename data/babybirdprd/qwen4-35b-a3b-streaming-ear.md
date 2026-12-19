# babybirdprd/Qwen4-35B-A3B-Streaming-Ear

## Resumen

Qwen4-35B-A3B-Streaming-Ear es un adaptador de entrada de audio en streaming para el modelo de lenguaje Qwen4-35B-A3B, publicado por el usuario babybirdprd. Qwen4-35B-A3B carece de capacidad de entrada de audio; este proyecto le anade una "oreja" que permite hablar directamente al modelo y que este responda o actue sobre el sonido sin pasar por un paso intermedio de transcripcion a texto y sin modificar los pesos propios de Qwen4.

El componente consta de tres piezas: el encoder de audio y las cinco primeras capas del "thinker" de Qwen3-Omni-30B-A3B-Instruct (sin cambios), un adaptador de 59 millones de parametros entrenado para traducir los estados de la oreja a filas legibles por Qwen4, y un detector de pausa experimental de una sola capa lineal. El adaptador se inyecta en la salida de la capa 3 del decodificador de Qwen4.

Esta disenado para uso en directo: el audio entra en pasos de 320 ms mientras la persona sigue hablando. El repositorio ocupa 17,3 GB e incluye pesos en safetensors (BF16 y FP32) y un paquete consolidado para el runtime Basalt. La licencia es Apache 2.0 y el unico idioma soportado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen4-35B-A3B (MoE, segun el nombre) con adaptador de audio acoplado a la capa 3 del decodificador; encoder de audio y 5 primeras capas thinker de Qwen3-Omni-30B-A3B-Instruct |
| Parametros totales | No disponible para el modelo base; el adaptador tiene 59M de parametros. El nombre indica 35B totales en Qwen4-35B-A3B |
| Parametros activos | No disponible (el nombre del modelo base indica A3B, es decir, aproximadamente 3B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de Basalt usa `--max-context 32768`) |
| Tipos de cuantizacion | BF16 (encoder y capas thinker), FP32 (adaptador), FP8 (expertos de la oreja en el paquete Basalt), NVFP4 (packs Basalt de Qwen4) |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (audio_encoder.safetensors, thinker_layers_0-4.safetensors, adapter.safetensors, turn_head.safetensors) y `.basalt` (Qwen4-35B-A3B-Ear.basalt) |

## Arquitectura y entrenamiento

El sistema es un acoplamiento modular sobre Qwen4-35B-A3B. La "oreja" reutiliza sin cambios el encoder de audio y las capas 0 a 4 del thinker de Qwen3-Omni-30B-A3B-Instruct, junto con 16 filas de embedding adicionales que necesita el prompt de la oreja. El adaptador, de 59M de parametros y entrenado especificamente para esta tarea, transforma los estados de la oreja en filas que Qwen4 puede leer, y estas se escriben en la salida de la capa 3 del decodificador de Qwen4 mediante el mecanismo `inject` que proporciona `ear.py`. El detector de pausa es una capa lineal experimental que lee el estado de Qwen4 en el sonido mas reciente y estima la probabilidad de que el hablante haya terminado.

El adaptador se entreno contra una version abliterated de Qwen4-35B-A3B, aunque la version original obtiene el mismo resultado de 40 de 40 en las pruebas. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El procesamiento de audio se realiza en pasos de 320 ms, lo que permite funcionar en modo streaming sin necesidad de disponer del clip completo. La carga de los archivos se verifico con transformers 5.28 (version de desarrollo).

## Capacidades

- Entrada de audio en streaming: el modelo recibe sonido en pasos de 320 ms mientras el usuario habla, sin transcripcion intermedia.
- Respuesta directa sobre audio: el modelo puede responder preguntas habladas o actuar sobre el sonido recibido.
- Generacion de transcripciones: mediante el prompt `text="Write down exactly what the speaker said."`.
- Deteccion de pausa (experimental): estima si el hablante ha terminado, util para turnos de conversacion.
- Compatibilidad con versiones originales y abliterated de Qwen4-35B-A3B sin fusionar ni convertir pesos.
- Integracion con API estilo OpenAI en Basalt: el audio se envia como parte `input_audio` con un WAV en base64.
- No se documentan capacidades de vision, tool calling ni razonamiento multi-paso especificas de este adaptador en la informacion disponible.

## Casos de uso

- Asistente de voz en tiempo real: el modelo procesa audio en pasos de 320 ms y responde con una latencia de aproximadamente 140 ms desde el final del sonido hasta el primer token, lo que permite conversaciones fluidas sin transcripcion intermedia.
- Transcripcion de audio a texto: usando el prompt de transcripcion, el sistema convierte voz en texto directamente, con una tasa de error de palabra mediana del 5% en LibriSpeech test-other (muestra de 9 clips).
- Deteccion de fin de turno en sistemas conversacionales: el detector de pausa permite decidir cuando el usuario ha terminado de hablar, evitando cortes prematuros en dialogos multi-turno.
- Integracion en pipelines de atencion al cliente: mediante la API de Basalt con audio en base64, se puede desplegar un asistente telefónico o de voz sobre una GPU de 16 GB.
- Evaluacion de modelos de voz sobre Qwen4: investigadores pueden anadir entrada de audio a cualquier fine-tune de Qwen4-35B-A3B sin modificar sus pesos, siempre que no haya alterado mucho las primeras capas.
- Prototipado de agentes que actuan sobre sonido: el modelo puede responder a comandos hablados y ejecutar acciones sobre el audio recibido, util en entornos de laboratorio o domotica.
- Analisis de reuniones: aunque con limitaciones (32% de error en AMI), el sistema puede procesar audio de reuniones con un microfono sobre la mesa para generar resumenes o transcripciones aproximadas.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| 40 preguntas habladas (voces sinteticas), respondidas correctamente | 40 de 40 |
| Las mismas preguntas con el audio de otra pregunta (control) | 0 de 40 |
| LibriSpeech test-other, error de palabra mediano (solo 9 clips) | 5% |
| AMI meetings, un microfono sobre la mesa, error de palabra mediano (solo 8 clips) | 32% |
| Velocidad en una RTX 5060 Ti (16 GB) con Basalt: ingesta de 320 ms de audio | 80 ms |
| Latencia desde el final del sonido hasta el primer token de respuesta | Aproximadamente 140 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen4-35B-A3B en pesos completos ocupa aproximadamente 114 GB; la oreja y el adaptador requieren unos 8 GB adicionales en PyTorch. En formato Basalt NVFP4, todo el sistema cabe en una GPU de 16 GB.
- GPU recomendadas: para pesos completos en PyTorch, se necesita una GPU con al menos 120 GB de VRAM (A100 80GB en configuracion multi-GPU o H100). Para el modo Basalt NVFP4, una RTX 5060 Ti de 16 GB es suficiente; se requiere una tarjeta NVIDIA RTX 50-series.
- Cabe en consumer GPU: si, en tarjetas RTX 50-series con 16 GB o mas usando el runtime Basalt con cuantizacion NVFP4.
- Opciones de despliegue: PyTorch con transformers (version que incluya `qwen3_omni_moe` y `qwen4_moe`, probado con 5.28 de desarrollo), y Basalt (rama `qwen4-lora-speech` del fork de stepupgaming, basado en Basalt 0.9.0). `ear.py` no funciona con archivos GGUF.
- Latencia y throughput estimados: 80 ms por cada 320 ms de audio ingerido y aproximadamente 140 ms desde el final del sonido hasta el primer token, medidos en una RTX 5060 Ti de 16 GB con Basalt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Streaming-Ear | Base 35B (A3B) + adaptador 59M | No disponible | Si (streaming, 320 ms) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-Omni-30B-A3B-Instruct | 30B (A3B) | No disponible | Si (nativo) | No disponible en la informacion | Hugging Face |
| Qwen4-35B-A3B (original) | 35B (A3B) | No disponible | No | No disponible en la informacion | Hugging Face |

El modelo se diferencia de Qwen3-Omni-30B-A3B-Instruct en que anade audio a Qwen4 sin modificar sus pesos, mientras que Qwen3-Omni ya incorpora audio de forma nativa. Frente a Qwen4-35B-A3B original, la unica diferencia es la capacidad de entrada de audio en streaming.

## Limitaciones y advertencias

- Solo ingles: no se entreno ni se soporta ningun otro idioma.
- El adaptador se entreno contra una version abliterated de Qwen4-35B-A3B; la version original obtiene el mismo resultado en las pruebas, pero no se garantiza el comportamiento con otros fine-tunes.
- Solo se probaron dos packs Basalt (original y abliterated NVFP4); otros fine-tunes pueden funcionar si no han cambiado mucho las primeras capas.
- `ear.py` no funciona con archivos GGUF.
- El detector de pausa es experimental.
- Las metricas de LibriSpeech y AMI se basan en muestras muy pequenas (9 y 8 clips respectivamente), por lo que la fiabilidad estadistica es limitada.
- El error de palabra del 32% en AMI meetings indica un rendimiento pobre en audio de reuniones con un solo microfono.
- El modo Basalt requiere la rama `qwen4-lora-speech` del fork de stepupgaming y una GPU NVIDIA RTX 50-series; el Basalt estandar no puede usar la oreja.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es un proyecto reciente o poco validado por la comunidad.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/babybirdprd/Qwen4-35B-A3B-Streaming-Ear
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version abliterated de ejemplo: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Pack Basalt original: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Pack Basalt abliterated: https://huggingface.co/Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt
- Paquete todo-en-uno Basalt original: https://huggingface.co/babybirdprd/Qwen4-35B-A3B-Hears-NVFP4-Basalt
- Paquete todo-en-uno Basalt abliterated: https://huggingface.co/babybirdprd/Qwen4-35B-A3B-Abliterated-Hears-NVFP4-Basalt
- Fork de Basalt con soporte de audio: https://github.com/stepupgaming/basalt/tree/qwen4-lora-speech
- Documentacion de audio en Basalt: https://github.com/stepupgaming/basalt/blob/qwen4-lora-speech/docs/sound.md
- Basalt original: https://github.com/jesdga95/basalt
