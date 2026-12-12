# AmphionLive/AmphionLive-1.0-1.7B

## Resumen

AmphionLive-1.0-1.7B es un checkpoint compacto de un modelo de interaccion de voz full-duplex multilingue desarrollado por AmphionLive. Se construye mediante un fine-tune con adaptador LoRA fusionado sobre el backbone de lenguaje Qwen3-1.7B, al que se anaden un proyector de audio, cabezas duplex y un tokenizador y chat template especificos. El modelo procesa audio entrante en tramas de 80 ms mientras habla, lo que permite la interrupcion a mitad de respuesta, una capacidad diferencial frente a los modelos de voz por turnos.

La relevancia de esta version de 1.7B estriba en su reducido requisito de memoria: el servidor completo, con el checkpoint BF16 y el Talker compartido en BF16, alcanzo un pico de 15,2 GiB en una A100 de 80 GB, lo que lo hace viable en GPUs de consumo con suficiente VRAM. El modelo forma parte de una familia con variantes de 0,6B, 4B y 9B, ademas de un Talker compartido y un bundle MLX de 4 bits para Apple Silicon.

La arquitectura combina el transformer decoder de Qwen3-1.7B con componentes de audio (proyector y cabezas duplex) y se distribuye bajo licencia Apache 2.0, con el chat template heredado de Xiaomi MiMo bajo terminos MIT. El modelo esta pensado para asistentes de voz conversacionales, llamada a herramientas y delegacion de tareas a agentes backend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-1.7B) con proyector de audio y cabezas duplex |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; bundle MLX de 4 bits disponible |
| Idiomas soportados | Multilingue (idiomas concretos no disponibles) |
| Licencia | Apache 2.0 (chat template MiMo bajo MIT) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,1 GB |
| Trama de audio | 80 ms |
| Modelo base | Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El modelo parte del backbone de lenguaje Qwen3-1.7B, un transformer decoder, sobre el que se aplica un fine-tune con adaptador LoRA que queda fusionado en los pesos finales. A este nucleo se anaden un proyector de audio que mapea las representaciones acusticas al espacio del modelo de lenguaje, y cabezas duplex que gestionan la entrada y salida de audio simultaneas. El checkpoint incluye ademas el tokenizador, el chat template (basado en Xiaomi MiMo) y los componentes necesarios para la inferencia de audio a audio.

La innovacion principal es el procesamiento full-duplex: el modelo consume audio en tramas de 80 ms mientras genera su propia respuesta, lo que habilita la interrupcion del usuario en mitad de una replica. El modelo se entrena sobre el dataset EmiliaDuplex, publicado por el mismo equipo. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO en la informacion proporcionada. En el despliegue, el modelo se apoya en un encoder ASR externo (nvidia/nemotron-3.5-asr-streaming-0.6b) y en el Talker compartido para la sintesis de voz.

## Capacidades

- Interaccion de voz full-duplex con procesamiento de audio en tramas de 80 ms.
- Interrupcion a mitad de respuesta por parte del usuario.
- Respuesta a preguntas por voz (voice Q&A).
- Llamada a herramientas (tool calling) a traves del harness AmphionLive.
- Delegacion de tareas largas a un agente backend.
- Conversacion multilingue (idiomas concretos no especificados).
- Integracion con cliente de navegador para interaccion por voz.
- Capacidad de delegacion a agentes de codificacion segun la documentacion del harness.

## Casos de uso

- Asistentes de voz conversacionales: el modelo gestiona dialogos hablados con interrupcion natural gracias al procesamiento full-duplex en tramas de 80 ms, adecuado para interfaces de atencion al cliente donde el usuario necesita corregir o cortar al asistente.
- Atencion al cliente telefonica: con el harness AmphionLive, el modelo puede responder consultas por voz y escalar casos complejos a un agente backend, manteniendo la conversacion fluida.
- Asistentes en dispositivos con GPU limitada: la version de 1.7B en BF16 cabe en GPUs de consumo con suficiente VRAM (pico de 15,2 GiB en el servidor completo), lo que permite desplegar voz conversacional en estaciones de trabajo locales.
- Automatizacion de tareas por voz con herramientas: el soporte de tool calling permite al modelo invocar funciones (calendario, busquedas, APIs) durante una conversacion hablada.
- Delegacion a agentes de codificacion: el harness permite configurar el modelo para delegar tareas de programacion a un agente backend, util en entornos de desarrollo asistido por voz.
- Demos y prototipado de interfaces de voz: el cliente de navegador y el bundle MLX de 4 bits facilitan pruebas rapidas en Apple Silicon y en entornos web.
- Investigacion en interaccion full-duplex: al ser open source bajo Apache 2.0, sirve como base para experimentos academicos sobre dialogos hablados con interrupcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el servidor completo alcanzo un pico de 15,2 GiB desde arranque en frio hasta una respuesta en streaming, usando el checkpoint BF16 y el Talker compartido en BF16.
- GPU recomendadas: A100 80 GB (medicion oficial); por el pico de memoria, es viable en GPUs con al menos 16 GB de VRAM.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM (por ejemplo, RTX 4080/4090 o superiores), aunque no se especifica una medicion exacta en estas tarjetas.
- Opciones de despliegue: servidor propio `amphionlive1.batched_server`; bundle MLX de 4 bits para Apple Silicon; cliente de navegador para interaccion por voz.
- Componentes adicionales requeridos: encoder ASR `nvidia/nemotron-3.5-asr-streaming-0.6b` y el Talker compartido `AmphionLive/AmphionLive-1.0-Talker`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-1.7B | 1,7B | No disponible | Si (tramas de 80 ms) | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-0.6B | 0,6B | No disponible | Si | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-4B | 4B | No disponible | Si | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-9B | 9B | No disponible | Si | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de voz de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fiabilidad.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones de larga duracion.
- Los idiomas concretos soportados no estan especificados; solo se indica que es multilingue.
- El despliegue requiere componentes adicionales (encoder ASR y Talker compartido) que anaden complejidad y consumo de memoria.
- El chat template proviene de Xiaomi MiMo y conserva terminos MIT, lo que conviene revisar para cumplimiento de licencias.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribucion y los terminos del template MIT.
- El modelo esta disenado para audio a audio; no se documentan capacidades de vision ni de texto puro mas alla del backbone Qwen3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Bundle MLX de 4 bits: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B-MLX-4bit
- Repositorio y documentacion: https://github.com/AmphionTeam/AmphionLive
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Todos los checkpoints: https://huggingface.co/AmphionLive
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Guia de configuracion GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start
- Cliente de navegador: https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md
- Hosts soportados: https://github.com/AmphionTeam/AmphionLive#get-started
- Paper: https://arxiv.org/abs/2612.13684
- Paper en Hugging Face: https://huggingface.co/papers/2612.13684
- Video de demo: https://github.com/user-attachments/assets/015eff0a-51cc-449b-afa2-a86dda7dd1e7?raw=1
- Chat template Xiaomi MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Revision original del adaptador: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B/tree/54d289e0cfd4b718e0fc07200a2bf1eb41fdc094
