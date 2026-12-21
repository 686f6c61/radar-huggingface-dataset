# AmphionLive/AmphionLive-1.0-9B

## Resumen

AmphionLive-1.0-9B es un modelo de interaccion de voz full-duplex multilingue desarrollado por AmphionLive. Procesa audio entrante en tramas de 80 ms mientras habla, lo que permite que el usuario interrumpa a mitad de respuesta, y con el harness de AmphionLive puede responder preguntas por voz, invocar herramientas y delegar tareas largas a un agente backend. Es el checkpoint mas grande de la familia (que incluye variantes de 0.6B, 1.7B y 4B, ademas de un Talker compartido) y esta orientado a uso de herramientas y delegacion a agentes de codigo.

Tecnicamente es un fine-tune con LoRA fusionado sobre XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (a su vez derivado de Qwen3.5-9B), con arquitectura de tipo qwen3_5_text. El paquete incluye el Thinker en BF16, el tokenizador, la plantilla de chat, un proyector de audio y cabezas duplex. El pipeline declarado es audio-to-audio y el repo ocupa 33.3 GB, con 8.953.803.264 parametros en los pesos.

Su relevancia actual radica en que ofrece una alternativa abierta (Apache 2.0) a sistemas propietarios de voz conversacional con interrupcion, y publica junto al modelo el dataset EmiliaDuplex y el codigo de servidor, lo que facilita reproducir el pipeline completo en hardware de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto qwen3_5_text con proyector de audio y cabezas duplex (Thinker BF16 + LoRA fusionado sobre MiMo-V2.6-Distill-Qwen-9B) |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal), FP8 (Thinker para SGLang-Omni), MLX 4-bit (bundle para Apple Silicon) |
| Idiomas soportados | multilingue (lista concreta no disponible) |
| Licencia | Apache 2.0 (contribuciones de AmphionLive); backbone MiMo y plantilla de chat bajo MIT; Qwen3.5-9B bajo Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 33.3 GB |
| Pipeline | audio-to-audio |
| Modelo base | XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B |
| Revision con adaptador LoRA sin fusionar | c3f73fd9285e0d4fb47147bdaec71c29f2131299 |
| Fecha de creacion / actualizacion | 2026-11-28 / 2026-12-20 |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone de texto MiMo-V2.6-Distill-Qwen-9B, de arquitectura qwen3_5_text, al que se le anaden un proyector de audio y cabezas duplex para la interaccion full-duplex. El checkpoint publicado fusiona el adaptador LoRA en el backbone; existe una revision separada (c3f73fd9) que conserva el adaptador sin fusionar junto al proyector de audio y las cabezas duplex, pensada para fine-tuning sobre el modelo base original. El procesamiento de audio se realiza en tramas de 80 ms, lo que habilita la interrupcion del usuario durante la respuesta.

El pipeline de inferencia combina este checkpoint con un codificador ASR en streaming (nvidia/nemotron-3.5-asr-streaming-0.6b) y un Talker compartido (AmphionLive/AmphionLive-1.0-Talker) que sintetiza la voz. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; si se publica el dataset EmiliaDuplex asociado al proyecto. La model card menciona etiquetas think heredadas de la plantilla de chat de MiMo.

## Capacidades

- Interaccion de voz full-duplex con tramas de audio de 80 ms y soporte de interrupcion a mitad de respuesta.
- Respuesta a preguntas por voz (voice Q&A) con audio de entrada y salida.
- Invocacion de herramientas (tool calling) a traves del harness de AmphionLive.
- Delegacion de tareas largas a un agente backend, incluida delegacion a agentes de codigo.
- Razonamiento de tipo think heredado de la plantilla de chat de MiMo (etiquetas think).
- Capacidades multilingues (idiomas concretos no disponibles).
- Integracion con un Talker compartido para sintesis de voz y con un ASR en streaming externo para la transcripcion.
- Cliente web en navegador para Q&A por voz y hosts adicionales configurables.

## Casos de uso

- Atencion al cliente telefonica con interrupcion: el modelo procesa audio en tramas de 80 ms y permite que el usuario corte la respuesta, lo que reproduce el comportamiento de una llamada real sin esperas artificiales.
- Asistente de voz para consultas tecnicas: el harness puede invocar herramientas (busqueda, calculo, acceso a APIs) mientras mantiene la conversacion hablada, adecuado para soporte de primer nivel.
- Delegacion a agentes de codigo por voz: el checkpoint de 9B esta orientado explicitamente a coding-agent delegation, de modo que el usuario puede dictar una tarea y el modelo la reenvia a un agente backend que la ejecuta.
- Automatizacion de tareas largas en segundo plano: el modelo responde de forma inmediata al usuario y delega el trabajo pesado al backend, util en asistentes personales o de productividad.
- Demo interactiva en navegador: el repo incluye un cliente web y un Space de Hugging Face, lo que permite evaluar el sistema sin montar infraestructura propia.
- Fine-tuning especifico de dominio: al publicarse el adaptador LoRA sin fusionar y el dataset EmiliaDuplex, es posible reentrenar sobre el backbone MiMo para dominios concretos (call centers, asistencia sanitaria, etc.).
- Despliegue en Apple Silicon: el bundle MLX 4-bit permite ejecutar el modelo en equipos Mac para prototipado local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es de memoria: el servidor completo alcanzo un pico de 28.4 GiB desde arranque en frio hasta una respuesta en streaming, sobre una A100 de 80 GB, usando el checkpoint BF16 y el Talker BF16 compartido.

## Requisitos de hardware

- VRAM estimada: aproximadamente 28.4 GiB en pico para el servidor completo en BF16 (checkpoint 9B + Talker BF16 + ASR en streaming), medido en A100 80 GB.
- GPU recomendadas: A100 80 GB (configuracion de referencia medida); H100 para mayor margen y throughput; GPUs de 40 GB o mas para BF16 sin cuantizar.
- Cabe en consumer GPU: no en BF16; el bundle MLX 4-bit esta pensado para Apple Silicon, no para GPU de consumo NVIDIA. No se documenta una cuantizacion GGUF para GPUs de consumo.
- Opciones de despliegue: servidor propio `python -m amphionlive1.batched_server` con configuracion YAML; SGLang-Omni con el Thinker FP8; MLX 4-bit en Apple Silicon; Hugging Face Spaces para demo.
- Dependencias del pipeline: nvidia/nemotron-3.5-asr-streaming-0.6b (ASR streaming) y AmphionLive/AmphionLive-1.0-Talker (sintesis de voz).
- Latencia y throughput: no disponibles; la unica referencia temporal es el tamano de trama de 80 ms del procesamiento de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-9B | 8.95B | no disponible | Si (tramas de 80 ms) | Apache 2.0 (backbone MIT) | Hugging Face, GitHub, Space |
| AmphionLive-1.0-4B | no disponible | no disponible | Si | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-1.7B | no disponible | no disponible | Si | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-0.6B | no disponible | no disponible | Si | Apache 2.0 | Hugging Face |
| MiMo-V2.6-Distill-Qwen-9B | 9B (aprox.) | no disponible | No (solo texto) | MIT | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas con sistemas propietarios de voz full-duplex en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones de robustez.
- La lista concreta de idiomas soportados no esta disponible; la model card solo indica que es multilingue.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones largas.
- El despliegue completo requiere tres artefactos (checkpoint 9B, ASR streaming y Talker) y un harness de servidor; no es un modelo autonomo de un solo archivo.
- El pico de memoria medido (28.4 GiB) implica que no cabe en GPUs de consumo de 24 GB en BF16; las alternativas cuantizadas documentadas son FP8 para SGLang-Omni y MLX 4-bit para Apple Silicon, no GGUF.
- La licencia es Apache 2.0 para las contribuciones de AmphionLive, pero el backbone MiMo y la plantilla de chat conservan terminos MIT y Qwen3.5-9B es Apache 2.0; conviene revisar los tres ficheros de licencia antes de uso comercial.
- El modelo depende de la plantilla de chat de MiMo y de etiquetas think heredadas; cambios en el harness o en el Talker pueden degradar la calidad de la interaccion.
- El rendimiento en streaming depende de la latencia del ASR externo y del Talker, no solo del checkpoint de 9B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Paper (arXiv 2612.13684): https://arxiv.org/abs/2612.13684
- Paper en Hugging Face: https://huggingface.co/papers/2612.13684
- Repositorio GitHub: https://github.com/AmphionTeam/AmphionLive
- Demo web: https://amphionlive.github.io/
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Space de inferencia: https://huggingface.co/spaces/hugging-apps/amphionlive
- Bundle MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-MLX-4bit
- Thinker FP8 para SGLang-Omni: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-FP8
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Revision con adaptador LoRA sin fusionar: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B/tree/c3f73fd9285e0d4fb47147bdaec71c29f2131299
- Modelo base MiMo-V2.6-Distill-Qwen-9B: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Backbone Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de despliegue en GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start
- Cliente web: https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md
- Familia completa de checkpoints: https://huggingface.co/AmphionLive
- Video de demo: https://github.com/user-attachments/assets/015eff0a-51cc-449b-afa2-a86dda7dd1e7?raw=1
