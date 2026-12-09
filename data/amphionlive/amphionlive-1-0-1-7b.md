# AmphionLive/AmphionLive-1.0-1.7B

## Resumen

AmphionLive-1.0-1.7B es un checkpoint compacto de interaccion de voz full-duplex desarrollado por el equipo AmphionLive. Se construye sobre Qwen/Qwen3-1.7B mediante un ajuste fino con un adaptador LoRA que queda fusionado en el modelo base, al que se anaden el tokenizador, la plantilla de chat, un proyector de audio y cabezas duplex. El modelo procesa audio entrante en tramas de 80 ms mientras sigue hablando, lo que permite que el usuario interrumpa a mitad de respuesta, una capacidad que lo distingue de los asistentes de voz por turnos.

La relevancia de esta version de 1.7B (1.720.574.976 parametros reales segun safetensors) radica en su huella de memoria reducida: el servidor completo alcanzo un pico de 15,2 GiB en una A100 de 80 GB con el checkpoint en BF16 y el Talker compartido, lo que lo hace apto para despliegues con recursos limitados frente a las variantes de 4B y 9B de la misma familia. Esta pensado para preguntas por voz, llamada a herramientas y delegacion de tareas largas a un agente de backend a traves del harness AmphionLive.

La licencia es Apache 2.0 para las contribuciones de AmphionLive y para el backbone Qwen3-1.7B, mientras que la plantilla de chat heredada de Xiaomi MiMo conserva terminos MIT. El modelo se distribuye en formato safetensors con un tamano de repositorio de 4,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B) con adaptador LoRA fusionado, proyector de audio y cabezas duplex |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); variante MLX 4-bit disponible en bundle separado |
| Idiomas soportados | multilingue (idiomas concretos no disponibles) |
| Licencia | Apache 2.0 (contribuciones AmphionLive y backbone Qwen3-1.7B); plantilla de chat MiMo bajo MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso, y anade un adaptador LoRA que se fusiona en los pesos del backbone. Sobre esa base se incorporan un proyector de audio, cabezas duplex y la plantilla de chat de Xiaomi MiMo. La interaccion full-duplex se logra procesando el audio entrante en tramas de 80 ms de forma simultanea a la generacion de la respuesta, lo que habilita la interrupcion a mitad de turno. El sistema completo depende de un encoder de audio externo (nvidia/nemotron-3.5-asr-streaming-0.6b) y de un modulo Talker compartido (AmphionLive-1.0-Talker) para la sintesis de voz.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor referencia el dataset EmiliaDuplex y el paper arXiv:2612.13684, donde presumiblemente se describen estos extremos, pero su contenido no se incluye en la informacion proporcionada.

## Capacidades

- Interaccion de voz full-duplex: procesa audio en tramas de 80 ms mientras habla, permitiendo interrupciones a mitad de respuesta.
- Respuesta a preguntas por voz dentro del harness AmphionLive.
- Llamada a herramientas (tool calling) durante la conversacion de voz.
- Delegacion de tareas largas a un agente de backend, con configuracion especifica del harness para delegacion a agentes de codigo.
- Capacidades multilingues (idiomas concretos no disponibles).
- Integracion con cliente de navegador para interaccion por voz.
- Modo Thinker en BF16 con el adaptador LoRA ya fusionado, lo que simplifica el despliegue.

## Casos de uso

- Asistencia por voz en tiempo real: el modelo gestiona conversaciones habladas con interrupcion natural gracias al procesamiento en tramas de 80 ms, adecuado para interfaces de voz que requieren baja latencia y turnos no rigidos.
- Agente de voz con delegacion a backend: en escenarios de soporte tecnico, el modelo puede responder preguntas simples por voz y derivar tareas complejas a un agente de codigo configurado en el harness.
- Preguntas y respuestas por voz en navegador: mediante el cliente web incluido, se puede desplegar un asistente de voz accesible desde el navegador sin cliente nativo.
- Prototipado de asistentes conversacionales: al ser un checkpoint compacto (15,2 GiB de pico en A100), permite iterar en entornos con una sola GPU sin necesidad de infraestructura de gran escala.
- Investigacion en interaccion full-duplex: sirve como base reproducible para estudiar interrupciones, solapamiento de turnos y latencia en sistemas de voz, con pesos abiertos y paper asociado.
- Despliegue en Apple Silicon: la variante MLX 4-bit permite ejecutar el modelo en hardware de Apple para demos y pruebas locales.
- Integracion en pipelines de agentes con voz: el tool calling y la delegacion permiten encadenar el modelo con servicios externos en flujos multi-paso activados por voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento operativo es el pico de memoria del servidor completo: 15,2 GiB desde arranque en frio hasta una respuesta transmitida, en una A100 de 80 GB con el checkpoint BF16 y el Talker compartido en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 15,2 GiB para el servidor completo en BF16 con el Talker compartido (medido en A100 80 GB). El checkpoint aislado ocupa 4,1 GB en repositorio.
- GPU recomendadas: A100 80 GB (medicion oficial). No se especifican otras GPU en la informacion disponible.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el pico de 15,2 GiB sugiere que podria requerir GPUs de gama alta con 16 GB o mas, pero no hay medicion oficial.
- Opciones de despliegue: servidor propio `amphionlive1.batched_server` del repositorio de codigo; bundle MLX 4-bit para Apple Silicon; requiere encoder de audio Nemotron streaming y el Talker compartido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-1.7B | 1,72B | no disponible | Si | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-0.6B | no disponible | no disponible | Si | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-4B | no disponible | no disponible | Si | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-9B | no disponible | no disponible | Si | Apache 2.0 | Hugging Face |

Las alternativas mas directas son las otras variantes de la misma familia (0.6B, 4B y 9B), que comparten arquitectura y harness pero difieren en tamano. No se dispone de datos de benchmarks para comparar rendimiento entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks que permitan evaluar su calidad frente a alternativas; la eleccion entre variantes de la familia no puede basarse en datos de rendimiento disponibles.
- El modelo depende de componentes externos (encoder de audio Nemotron streaming y Talker compartido) para funcionar, lo que anade complejidad de despliegue y posibles fuentes de fallo.
- La longitud de contexto no esta documentada, lo que limita la planificacion de conversaciones largas.
- Los idiomas concretos soportados no estan especificados, solo que es multilingue.
- Riesgo de alucinacion inherente a los modelos de lenguaje: no se documentan medidas especificas de mitigacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- La plantilla de chat heredada de Xiaomi MiMo conserva terminos MIT, que deben respetarse junto con la licencia Apache 2.0 del resto del modelo.
- El pico de memoria de 15,2 GiB medido en A100 no garantiza un comportamiento equivalente en GPU consumer; se requiere validacion propia.
- El modelo esta disenado para el harness AmphionLive; su uso fuera de ese entorno no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Bundle MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B-MLX-4bit
- Codigo y documentacion: https://github.com/AmphionTeam/AmphionLive
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Todos los checkpoints: https://huggingface.co/AmphionLive
- Paper: https://arxiv.org/abs/2612.13684
- Variante 0.6B: https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B
- Variante 4B: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Variante 9B: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Plantilla de chat MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Guia de despliegue GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start
- Cliente de navegador: https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md
- Hosts soportados: https://github.com/AmphionTeam/AmphionLive#get-started
- Demo en video: https://github.com/user-attachments/assets/015eff0a-51cc-449b-afa2-a86dda7dd1e7?raw=1
