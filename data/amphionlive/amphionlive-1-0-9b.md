# AmphionLive/AmphionLive-1.0-9B

## Resumen

AmphionLive-1.0-9B es un modelo de interaccion de voz full-duplex multilingue desarrollado por AmphionLive (AmphionTeam), disenado para procesar audio entrante en tramas de 80 ms mientras genera voz de forma simultanea, lo que permite la interrupcion a mitad de respuesta por parte del usuario. Es el checkpoint mas grande de la familia AmphionLive 1.0 (que incluye variantes de 0.6B, 1.7B y 4B, ademas de un Talker compartido) y esta orientado a casos de uso con llamada a herramientas y delegacion de tareas a agentes de codigo.

El modelo parte de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B como backbone, al que se le ha integrado un adaptador LoRA fusionado (en este checkpoint), junto con tokenizer, chat template, proyector de audio y cabezas duplex. El backbone MiMo deriva a su vez de Qwen3.5-9B. El checkpoint pesa aproximadamente 8.950 millones de parametros y el repositorio ocupa 33,3 GB, lo que corresponde a pesos en BF16.

Su relevancia actual radica en que propone un pipeline abierto (licencia Apache 2.0 para las contribuciones de AmphionLive, MIT para el backbone MiMo) para construir agentes de voz con interrupcion en tiempo real, algo habitualmente reservado a soluciones propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-9B via MiMo-V2.6-Distill-Qwen-9B) con proyector de audio y cabezas duplex |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal), FP8 (variante para SGLang-Omni), 4-bit (bundle MLX para Apple Silicon) |
| Idiomas soportados | multilingue (idiomas concretos no disponibles) |
| Licencia | Apache 2.0 (contribuciones AmphionLive); backbone MiMo bajo MIT; Qwen3.5-9B subyacente bajo Apache 2.0 |
| Formato de pesos | safetensors; variantes FP8 y MLX-4bit |
| Tipo de pipeline | audio-to-audio |
| Modelo base | XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B |
| Tamano del repositorio | 33,3 GB |
| Fecha de creacion | 2026-11-28 |
| Ultima actualizacion | 2026-12-16 |

## Arquitectura y entrenamiento

AmphionLive-1.0-9B combina un backbone de lenguaje tipo transformer (MiMo-V2.6-Distill-Qwen-9B, derivado de Qwen3.5-9B) con un proyector de audio y cabezas duplex que permiten la interaccion bidireccional continua. El sistema procesa el audio entrante en tramas de 80 ms mientras emite voz, habilitando la interrupcion en mitad de una respuesta. El checkpoint principal incluye un Thinker en BF16 con el adaptador LoRA ya fusionado, junto con tokenizer, chat template, proyector de audio y cabezas duplex.

Para el despliegue completo en GPU NVIDIA se emplea un encoder ASR en streaming externo (nvidia/nemotron-3.5-asr-streaming-0.6b) y un Talker compartido (AmphionLive/AmphionLive-1.0-Talker), lo que implica que el sistema full-duplex real es una composicion de varios componentes y no solo el checkpoint de 9B. No se dispone de informacion detallada en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Se menciona el dataset EmiliaDuplex (en ediciones Full Stereo y Compact) como recurso asociado, pero sin cifras concretas de entrenamiento.

## Capacidades

- Interaccion de voz full-duplex: procesa audio entrante en tramas de 80 ms mientras habla, permitiendo interrupciones a mitad de respuesta.
- Preguntas y respuestas por voz (voice Q&A) en modo multilingue.
- Llamada a herramientas (tool calling) desde el flujo de voz.
- Delegacion de tareas de mayor duracion a un agente backend, incluyendo agentes de codigo.
- Razonamiento y generacion de texto heredados del backbone MiMo-V2.6-Distill-Qwen-9B.
- Capacidades de codigo y matematicas heredadas del backbone (sin datos especificos en la model card).
- Integracion con clientes de navegador y harness de agentes.
- Soporte de variantes cuantizadas (FP8 para SGLang-Omni, MLX 4-bit para Apple Silicon).

## Casos de uso

- Atencion al cliente por voz con interrupcion: el modelo puede gestionar conversaciones habladas donde el usuario interrumpe a mitad de respuesta, gracias al procesamiento en tramas de 80 ms y a las cabezas duplex.
- Asistente de voz para agentes de codigo: el harness permite delegar tareas largas (generacion, refactorizacion, ejecucion de comandos) a un agente backend mientras el usuario mantiene la conversacion por voz.
- Voice Q&A sobre documentacion tecnica: el modelo responde preguntas habladas sobre un corpus y puede invocar herramientas para recuperar informacion adicional.
- Automatizacion de tareas con tool calling: integracion con APIs externas (calendario, correo, busqueda) mediante function calling desde el flujo de voz.
- Recepcion telefonica automatizada: atencion de llamadas con capacidad de interrupcion y derivacion a un agente humano o backend cuando la tarea lo requiere.
- Prototipado de interfaces conversacionales en navegador: el cliente web incluido en el repositorio permite conectar el modelo y probar flujos full-duplex sin desarrollar infraestructura propia.
- Despliegue en Apple Silicon para demos locales: la variante MLX 4-bit permite ejecutar el modelo en equipos con chip de Apple para pruebas y demos.
- Investigacion en interaccion full-duplex: el codigo, el paper y el dataset EmiliaDuplex permiten reproducir y extender experimentos sobre interaccion por voz con interrupcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una medicion de consumo de memoria: el servidor completo alcanzo un pico de 28,4 GiB desde arranque en frio hasta una respuesta en streaming sobre una A100 de 80 GB, usando el checkpoint BF16 y el Talker BF16 compartido.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 28,4 GiB de pico para el servidor completo en BF16 (checkpoint 9B + Talker BF16 + encoder ASR streaming), medido en A100 80 GB.
- GPU recomendadas: A100 80 GB (medicion oficial); H100 o GPUs con al menos 40 GB de VRAM para el stack completo en BF16.
- Cabe en GPU consumer: no hay datos oficiales; el checkpoint BF16 de ~9B (unos 18 GB de pesos) mas el Talker y el encoder supera con holgura los 24 GB de una RTX 4090, por lo que no cabe en configuracion BF16 completa. La variante FP8 o cuantizaciones adicionales podrian reducir el requisito, pero no se han publicado mediciones.
- Opciones de despliegue: servidor propio `amphionlive1.batched_server` (incluido en el repositorio), SGLang-Omni (variante FP8), bundle MLX 4-bit para Apple Silicon. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; solo se indica el procesamiento en tramas de 80 ms para el audio entrante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-9B | ~8,95B | no disponible | Si (tramas de 80 ms) | Apache 2.0 + MIT (backbone) | Hugging Face, codigo abierto |
| AmphionLive-1.0-4B | ~4B (familia) | no disponible | Si | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-1.7B | ~1,7B (familia) | no disponible | Si | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-0.6B | ~0,6B (familia) | no disponible | Si | Apache 2.0 | Hugging Face |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9B | no disponible | No (texto) | MIT | Hugging Face |

La comparativa se limita a la propia familia AmphionLive y al backbone MiMo, ya que no se dispone en la informacion proporcionada de otros modelos full-duplex de codigo abierto con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo de lenguaje derivado de Qwen3.5-9B, puede generar contenido incorrecto, especialmente en respuestas habladas donde el usuario no dispone de tiempo para verificar.
- Sesgos conocidos: no se han documentado sesgos especificos en la model card; al heredar el backbone MiMo y Qwen3.5-9B, arrastra los sesgos de sus datos de entrenamiento.
- Idiomas: se declara multilingue, pero no se enumeran los idiomas soportados ni su calidad relativa.
- Contexto: no se especifica la longitud de contexto del backbone en la informacion disponible.
- Dependencia de componentes externos: el despliegue full-duplex requiere el encoder ASR en streaming (nvidia/nemotron-3.5-asr-streaming-0.6b) y el Talker compartido (AmphionLive/AmphionLive-1.0-Talker); el checkpoint de 9B por si solo no constituye el sistema completo.
- Licencias: las contribuciones de AmphionLive son Apache 2.0, pero el backbone MiMo conserva terminos MIT y Qwen3.5-9B es Apache 2.0; hay que verificar el cumplimiento de las tres capas en uso comercial.
- Requisitos de hardware: el stack completo en BF16 exige alrededor de 28,4 GiB de VRAM, lo que descarta GPUs consumer de 24 GB en esa configuracion.
- Estado del proyecto: creado en noviembre de 2026 y actualizado en diciembre de 2026; el ecosistema de despliegue (SGLang-Omni, MLX) puede estar en fase temprana.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan validar el rendimiento del modelo frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Paper (arXiv 2612.13684): https://arxiv.org/abs/2612.13684
- Paper en Hugging Face: https://huggingface.co/papers/2612.13684
- Repositorio GitHub: https://github.com/AmphionTeam/AmphionLive
- Demo page: https://emiliaduplex.github.io/
- Experiencia live: https://amphionlive.github.io/
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Dataset EmiliaDuplex-Compact: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex-Compact
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Revision con LoRA sin fusionar: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B/tree/c3f73fd9285e0d4fb47147bdaec71c29f2131299
- Variante MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-MLX-4bit
- Variante FP8: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-FP8
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Familia completa: https://huggingface.co/AmphionLive
- Variante 0.6B: https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B
- Variante 1.7B: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Variante 4B: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Guia de despliegue GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start
- Cliente de navegador: https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md
- Video demo: https://github.com/user-attachments/assets/015eff0a-51cc-449b-afa2-a86dda7dd1e7?raw=1
- Qwen3.5-9B (origen del backbone): https://huggingface.co/Qwen/Qwen3.5-9B
