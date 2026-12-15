# AmphionLive/AmphionLive-1.0-9B

## Resumen

AmphionLive-1.0-9B es un modelo de interaccion por voz full-duplex y multilingue desarrollado por AmphionLive (AmphionTeam). Procesa audio entrante en tramas de 80 ms mientras habla, lo que permite que el usuario interrumpa a mitad de respuesta, y con el harness de AmphionLive puede responder preguntas por voz, invocar herramientas y delegar tareas largas a un agente backend. Es el checkpoint mas grande de la familia AmphionLive-1.0, que tambien incluye variantes de 0.6B, 1.7B y 4B, ademas de un Talker compartido.

Tecnicamente es un fine-tune del backbone XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (derivado a su vez de Qwen3.5-9B) con un adaptador LoRA fusionado en el checkpoint BF16, junto con tokenizer, plantilla de chat, proyector de audio y cabezas duplex. El modelo pesa 8.953.803.264 parametros y el repositorio ocupa 33,3 GB. La relevancia actual radica en que ofrece una pila abierta (licencia Apache 2.0 para las contribuciones de AmphionLive) de interaccion vocal full-duplex con soporte de tool calling y delegacion a agentes, un caso de uso poco cubierto por modelos abiertos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-9B via MiMo-V2.6-Distill-Qwen-9B) con proyector de audio y cabezas duplex |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal), FP8 (variante para SGLang-Omni), MLX 4-bit (bundle para Apple Silicon) |
| Idiomas soportados | Multilingue (idiomas concretos no disponibles) |
| Licencia | Apache 2.0 (contribuciones AmphionLive); backbone MiMo bajo MIT; Qwen3.5-9B bajo Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone de texto XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un transformer derivado de Qwen3.5-9B, al que se anaden un proyector de audio, cabezas duplex y un adaptador LoRA fusionado en los pesos BF16. El pipeline declarado es audio-to-audio y el tag de arquitectura del Hub es `qwen3_5_text`. La interaccion full-duplex se logra procesando el audio entrante en tramas de 80 ms de forma concurrente con la generacion de voz, lo que habilita la interrupcion a mitad de respuesta.

El entrenamiento parte de un fine-tune sobre el modelo base destilado de MiMo, con el adaptador LoRA entrenado por AmphionLive y posteriormente fusionado. La model card referencia el dataset EmiliaDuplex y el articulo arXiv:2612.13684 ("AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent"). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Para fine-tuning adicional se publica una revision (`c3f73fd9`) con los pesos LoRA sin fusionar junto al proyector de audio y las cabezas duplex.

## Capacidades

- Interaccion por voz full-duplex: procesa audio entrante en tramas de 80 ms mientras genera respuesta hablada, permitiendo interrupciones del usuario.
- Respuesta a preguntas por voz (voice Q&A) en modo multilingue.
- Tool calling y function calling a traves del harness de AmphionLive.
- Delegacion de tareas largas a un agente backend (coding-agent delegation), siendo este el checkpoint de la familia orientado a ese uso.
- Razonamiento y generacion de codigo heredados del backbone MiMo-V2.6-Distill-Qwen-9B.
- Modo de pensamiento (etiquetas think) segun la plantilla de chat heredada de Xiaomi MiMo.
- Capacidades de audio-to-audio con Talker compartido (AmphionLive-1.0-Talker) y encoder ASR en streaming (nvidia/nemotron-3.5-asr-streaming-0.6b) en el despliegue de referencia.

## Casos de uso

- Atencion al cliente por voz: el modelo gestiona conversaciones habladas multi-turno y permite que el cliente interrumpa en cualquier momento gracias al procesamiento en tramas de 80 ms, lo que reproduce el comportamiento de una llamada telefonica real.
- Asistentes de voz para agentes de codigo: con el harness configurado para delegacion, el usuario dicta una tarea por voz y AmphionLive-1.0-9B la envia a un agente backend de programacion, aprovechando que es el checkpoint mas grande de la familia y el recomendado para coding-agent delegation.
- Automatizacion de soporte tecnico con tool calling: el modelo invoca funciones (consulta de estado de pedidos, apertura de tickets, acceso a CRM) mientras mantiene el dialogo hablado, integrándose en el servidor batched_server de la documentacion.
- Interfaces de voz para kioscos y dispositivos embebidos: las variantes de 0.6B a 4B de la misma familia permiten desplegar en hardware mas limitado, mientras que la de 9B se reserva para entornos con GPU dedicada.
- Evaluacion e investigacion en interaccion full-duplex: el modelo y el dataset EmiliaDuplex sirven como referencia abierta para estudiar latencia, turn-taking e interrupciones en sistemas de voz.
- Prototipado de asistentes multilingues en navegador: el cliente web incluido en la documentacion permite conectar desde el navegador para probar voice Q&A sin desarrollar una interfaz propia.
- Fine-tuning sobre el adaptador LoRA: la revision con pesos sin fusionar permite adaptar el modelo a dominios concretos partiendo del backbone MiMo-V2.6-Distill-Qwen-9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medida de rendimiento reportada es el pico de memoria del servidor completo: 28,4 GiB desde arranque en frio hasta una respuesta en streaming sobre una A100 80 GB, usando el checkpoint BF16 y el Talker BF16 compartido.

## Requisitos de hardware

- VRAM estimada: el servidor completo con checkpoint BF16 y Talker BF16 alcanza un pico de 28,4 GiB en una A100 80 GB; el checkpoint solo pesa 33,3 GB en disco.
- GPU recomendadas: A100 80 GB es la configuracion de referencia medida; se requiere una GPU con al menos ~32 GB de VRAM para el despliegue BF16 completo.
- Variantes para hardware limitado: existe un bundle MLX 4-bit para Apple Silicon y un Thinker FP8 para SGLang-Omni, que reducen los requisitos de memoria.
- No cabe en GPU de consumo de 24 GB en BF16 con el Talker incluido; las variantes cuantizadas (FP8, MLX 4-bit) o los checkpoints menores de la familia (0.6B, 1.7B, 4B) amplian el rango de hardware posible.
- Opciones de despliegue: servidor propio `amphionlive1.batched_server` con configuracion YAML, SGLang-Omni (con la variante FP8) y MLX en Apple Silicon.
- Latencia y throughput: no disponibles; el modelo procesa audio en tramas de 80 ms, pero no se publican cifras de latencia extremo a extremo ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-9B | ~8,95B | No disponible | Voz full-duplex, tool calling, delegacion a agentes | Apache 2.0 (contribuciones) / MIT (backbone) | Hugging Face, codigo en GitHub |
| AmphionLive-1.0-4B | No disponible | No disponible | Misma familia, checkpoint menor | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-1.7B | No disponible | No disponible | Misma familia, checkpoint menor | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-0.6B | No disponible | No disponible | Misma familia, checkpoint menor | Apache 2.0 | Hugging Face |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9B | No disponible | Texto (base del fine-tune) | MIT | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos de voz full-duplex de terceros en la informacion proporcionada, por lo que la comparativa se limita a los miembros de la propia familia y al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5-9B y MiMo-V2.6, hereda los sesgos de esos backbones.
- Riesgo de alucinacion: no se reportan evaluaciones de fiabilidad; en tareas de tool calling y delegacion a agentes conviene validar las acciones antes de ejecutarlas.
- Idiomas: el modelo se declara multilingue, pero no se enumeran los idiomas soportados ni su calidad relativa.
- Longitud de contexto: no disponible, lo que impide planificar conversaciones largas con garantias.
- Licencia: las contribuciones de AmphionLive son Apache 2.0, pero el backbone MiMo retiene terminos MIT y Qwen3.5-9B es Apache 2.0; hay que respetar las tres capas de licencia en uso comercial.
- Dependencias de despliegue: el servidor de referencia requiere descargar por separado el encoder ASR en streaming (nemotron-3.5-asr-streaming-0.6b) y el Talker compartido (AmphionLive-1.0-Talker), ademas de configurar `encoder_path`, `dots_path` y `talker_bridge` en `config/model.yaml`.
- Memoria: el despliegue BF16 completo con Talker exige ~28,4 GiB de pico, por lo que no es viable en GPUs de consumo sin cuantizacion o sin usar checkpoints menores.
- El checkpoint principal lleva el LoRA fusionado; para fine-tuning hay que usar la revision `c3f73fd9` con el adaptador sin fusionar y el modelo base original.

## Enlaces

- Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Revision con adaptador LoRA sin fusionar: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B/tree/c3f73fd9285e0d4fb47147bdaec71c29f2131299
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Bundle MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-MLX-4bit
- Thinker FP8 para SGLang-Omni: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-FP8
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Checkpoints de la familia: https://huggingface.co/AmphionLive
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Codigo y documentacion: https://github.com/AmphionTeam/AmphionLive
- Guia de despliegue en GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start
- Cliente web: https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md
- Demo: https://amphionlive.github.io/
- Paper: https://arxiv.org/abs/2612.13684
- Paper en Hugging Face: https://huggingface.co/papers/2612.13684
