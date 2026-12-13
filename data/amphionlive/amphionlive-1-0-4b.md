# AmphionLive/AmphionLive-1.0-4B

## Resumen

AmphionLive-1.0-4B es un modelo de interaccion por voz full-duplex desarrollado por AmphionLive. Se trata de un ajuste fino (finetune) del backbone de texto Qwen3-4B al que se le incorpora un proyector de audio, cabezas duplex y un adaptador LoRA fusionado, dando lugar a un checkpoint de 4.022.468.096 parametros (aproximadamente 4B) en BF16. El modelo procesa audio entrante en tramas de 80 ms mientras sigue hablando, lo que permite la interrupcion a mitad de respuesta, una capacidad poco habitual en modelos de voz cascada.

El modelo resuelve el problema de la conversacion por voz natural y de baja latencia: responde preguntas habladas, invoca herramientas (tool calling) y delega tareas largas a un agente backend mediante el harness AmphionLive. Es relevante porque ofrece interaccion full-duplex en un tamano medio (4B) con licencia Apache 2.0, lo que facilita su despliegue en produccion y su uso en investigacion sobre agentes de voz.

La arquitectura combina el transformer de Qwen3-4B con componentes especificos de audio (proyector de audio y cabezas duplex), y se distribuye junto con un Talker compartido para la sintesis de respuesta. El contexto maximo no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B) con proyector de audio y cabezas duplex |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); bundle MLX 4-bit disponible por separado |
| Idiomas soportados | multiligue (idiomas concretos no disponibles) |
| Licencia | Apache 2.0 (backbone Qwen3-4B: Apache 2.0; plantilla de chat Xiaomi MiMo: MIT) |
| Formato de pesos | safetensors (repo de 9.0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only, y le anade un proyector de audio que mapea representaciones acusticas al espacio del modelo de lenguaje, ademas de cabezas duplex que gestionan la entrada y salida de audio de forma simultanea. El checkpoint publicado integra un Thinker en BF16 con el adaptador LoRA ya fusionado en Qwen3-4B, junto con el tokenizer, la plantilla de chat, el proyector de audio y las cabezas duplex. La plantilla de chat sigue el formato de Xiaomi MiMo.

El procesamiento full-duplex opera sobre tramas de 80 ms, lo que permite recibir audio mientras se genera la respuesta y posibilita la interrupcion del usuario a mitad de turno. El sistema completo utiliza un encoder ASR externo (nvidia/nemotron-3.5-asr-streaming-0.6b) y un Talker compartido (AmphionLive-1.0-Talker) para la sintesis de voz. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset (salvo la mencion al dataset EmiliaDuplex) ni si se empleo RLHF o DPO.

## Capacidades

- Interaccion por voz full-duplex: procesa audio de entrada en tramas de 80 ms mientras habla, permitiendo interrupciones a mitad de respuesta.
- Respuesta a preguntas habladas (voice Q&A) con generacion de audio de salida.
- Tool calling / function calling mediante el harness AmphionLive.
- Delegacion de tareas largas a un agente backend (multi-step reasoning a traves del harness).
- Capacidades multilingues (idiomas concretos no especificados).
- Integracion con cliente web y distintos hosts soportados.
- Capacidad de razonamiento heredada del backbone Qwen3-4B (no se detalla el modo thinking en la informacion disponible).

## Casos de uso

- Asistente de voz conversacional: el modelo gestiona dialogos hablados de varios turnos con interrupcion natural gracias a su procesamiento full-duplex en tramas de 80 ms, adecuado para interfaces de voz en tiempo real.
- Atencion al cliente telefonica: puede responder preguntas habladas y, mediante tool calling, consultar sistemas internos (pedidos, cuentas) mientras mantiene la conversacion fluida.
- Agente de voz con delegacion de tareas: el harness permite derivar tareas largas (por ejemplo, reservas o busquedas complejas) a un agente backend mientras el modelo mantiene el turno de voz.
- Asistente de accesibilidad: interaccion por voz manos libres con capacidad de interrumpir, util para usuarios con movilidad reducida.
- Prototipado de agentes de voz en investigacion: al ser Apache 2.0 y de 4B, permite experimentar con interaccion full-duplex sin costes de licencia.
- Integracion en aplicaciones web de voz: el cliente de navegador y el servidor batched permiten desplegar una demo de voz Q&A sobre una GPU A100.
- Despliegue en Apple Silicon: el bundle MLX 4-bit facilita pruebas locales en equipos Mac sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento operativo es el pico de memoria del servidor completo: 19,9 GiB desde arranque en frio hasta una respuesta transmitida, sobre una A100 80 GB con el checkpoint BF16 y el Talker BF16 compartido.

## Requisitos de hardware

- VRAM estimada: el servidor completo alcanzo un pico de 19,9 GiB en una A100 80 GB con checkpoint BF16 y Talker BF16; el checkpoint por si solo ocupa aproximadamente 8 GB en BF16 (repo de 9,0 GB).
- GPU recomendadas: A100 80 GB (medicion oficial); se requiere una GPU con al menos ~20 GB para el sistema completo segun la medicion publicada.
- Cabe en consumer GPU: no confirmado para el sistema completo; el bundle MLX 4-bit esta pensado para Apple Silicon.
- Opciones de despliegue: servidor batched propio (`amphionlive1.batched_server`), cliente web, harness AmphionLive; bundle MLX 4-bit para Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo procesa audio en tramas de 80 ms, lo que define la granularidad temporal de la interaccion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia de la familia, se listan los otros checkpoints de AmphionLive y el backbone:

| Modelo | Parametros | Tipo | Licencia |
|---|---|---|---|
| AmphionLive-1.0-4B | ~4B | audio-to-audio full-duplex | Apache 2.0 |
| AmphionLive-1.0-0.6B | ~0,6B | audio-to-audio full-duplex | Apache 2.0 |
| AmphionLive-1.0-1.7B | ~1,7B | audio-to-audio full-duplex | Apache 2.0 |
| AmphionLive-1.0-9B | ~9B | audio-to-audio full-duplex | Apache 2.0 |
| Qwen3-4B (backbone) | ~4B | texto | Apache 2.0 |

La comparacion de rendimiento frente a alternativas externas no esta disponible.

## Limitaciones y advertencias

- No se detallan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion inherente al backbone Qwen3-4B; no se documenta mitigacion especifica.
- Idiomas soportados no especificados: aunque se describe como multilingue, no se enumeran las lenguas cubiertas.
- Longitud de contexto no disponible, lo que limita la planificacion de conversaciones largas.
- El despliegue completo depende de componentes externos (encoder ASR nemotron y Talker compartido), lo que anade complejidad y requisitos de memoria.
- La plantilla de chat procede de Xiaomi MiMo y conserva sus terminos MIT; conviene revisar la trazabilidad de licencias en produccion.
- No hay benchmarks publicados que permitan validar calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Bundle MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B-MLX-4bit
- Codigo y documentacion: https://github.com/AmphionTeam/AmphionLive
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Todos los checkpoints: https://huggingface.co/AmphionLive
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Checkpoint 0.6B: https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B
- Checkpoint 1.7B: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Checkpoint 9B: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Plantilla de chat Xiaomi MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Paper (arXiv): https://arxiv.org/abs/2612.13684
- Paper en Hugging Face: https://huggingface.co/papers/2612.13684
- Guia de despliegue en GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start
- Cliente web: https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md
- Hosts soportados: https://github.com/AmphionTeam/AmphionLive#get-started
- Revision original del adaptador: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B/tree/d179bd15affa2ec80acdf13ccef433fdd2922732
- Video demo: https://github.com/user-attachments/assets/015eff0a-51cc-449b-afa2-a86dda7dd1e7?raw=1
