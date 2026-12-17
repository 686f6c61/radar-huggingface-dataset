# AmphionLive/AmphionLive-1.0-0.6B

## Resumen

AmphionLive-1.0-0.6B es el checkpoint más pequeño de la familia AmphionLive, un modelo de interacción por voz full-duplex de código abierto desarrollado por AmphionLive. Se construye sobre Qwen/Qwen3-0.6B mediante un ajuste fino con un adaptador LoRA fusionado en el modelo base, al que se añaden un proyector de audio y cabezales de duplexidad. El modelo procesa audio entrante en tramas de 80 ms mientras habla, lo que permite la interrupción a mitad de respuesta por parte del usuario.

Su relevancia radica en que ofrece una arquitectura de voz full-duplex abierta y de bajo coste computacional, pensada para estudios de escalado y ablaciones dentro de la familia (que incluye variantes de 1.7B, 4B y 9B). Con 596 millones de parámetros y licencia Apache 2.0, es un punto de partida accesible para experimentar con agentes de voz conversacionales. La información disponible no detalla la longitud de contexto ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3-0.6B con LoRA fusionado, proyector de audio y cabezales de duplexidad |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card lo describe como multilingüe) |
| Licencia | Apache 2.0 (plantilla de chat Xiaomi MiMo bajo MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B como backbone (Thinker) en BF16, con un adaptador LoRA fusionado en los pesos. Sobre esa base se añaden un proyector de audio y cabezales de duplexidad que habilitan el procesamiento de audio entrante en tramas de 80 ms de forma simultánea a la generación de voz. La plantilla de chat sigue el formato de Xiaomi MiMo.

El pipeline declarado es audio-to-audio y el modelo está pensado para funcionar junto al harness AmphionLive, que integra un codificador ASR en streaming (nvidia/nemotron-3.5-asr-streaming-0.6b) y un módulo Talker compartido (AmphionLive-1.0-Talker). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El dataset asociado es EmiliaDuplex (con edición Compact).

## Capacidades

- Interacción de voz full-duplex: procesa audio entrante en tramas de 80 ms mientras genera respuesta, permitiendo interrupciones a mitad de turno.
- Respuesta a preguntas por voz (voice Q&A) a través del harness AmphionLive.
- Llamada a herramientas (tool calling) y delegación de tareas largas a un agente backend.
- Capacidad multilingüe según la model card (idiomas concretos no disponibles).
- Integración con cliente de navegador para interacción por voz.
- Diseñado para estudios de escalado y ablaciones de la familia AmphionLive.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo puede mantener conversaciones por voz con interrupción natural gracias al procesamiento en tramas de 80 ms, adecuado para interfaces conversacionales donde el usuario necesita corregir o cortar al asistente.
- Atención al cliente telefónica: integrado en el harness AmphionLive, gestiona preguntas por voz y puede delegar consultas complejas a un agente backend, reduciendo la necesidad de agentes humanos en consultas de primer nivel.
- Agentes de voz con acceso a herramientas: mediante tool calling, el modelo puede consultar APIs o sistemas externos durante una conversación hablada, útil en escenarios de soporte técnico guiado.
- Delegación a agentes de programación: el harness permite configurar la delegación de tareas a un agente de código, de modo que el modelo actúa como interfaz de voz para tareas de desarrollo.
- Investigación en modelos de voz full-duplex: al ser el checkpoint más pequeño de la familia, sirve para ablaciones y estudios de escalado comparando frente a las variantes de 1.7B, 4B y 9B.
- Prototipado de interfaces de voz en navegador: el cliente web documentado permite conectar el modelo a una página para demostraciones de Q&A por voz sin infraestructura propia compleja.
- Evaluación de pipelines de audio-to-audio: con el Talker compartido y el ASR en streaming, permite montar un pipeline completo de voz a voz para experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; la model card indica que el checkpoint de 0.6B no tiene todavía una medición verificada de memoria del servidor completo. Con 596 millones de parámetros en BF16, los pesos ocupan aproximadamente 1,2 GB, a lo que hay que sumar el ASR en streaming y el Talker.
- GPU recomendadas: no disponible en la documentación; el despliegue documentado se realiza en GPU NVIDIA con entorno CUDA.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, aunque no hay medición oficial del servidor completo.
- Opciones de despliegue: servidor propio `amphionlive1.batched_server` con configuración `config/model.yaml`; cliente de navegador documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-0.6B | 596 M | no disponible | Sí (tramas de 80 ms) | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-1.7B | no disponible | no disponible | Sí | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-4B | no disponible | no disponible | Sí | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-9B | no disponible | no disponible | Sí | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- No hay medición verificada de memoria del servidor completo para este checkpoint.
- No se especifican idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues multilingües o conversaciones largas.
- Riesgo de alucinación: no evaluado en la información disponible; al estar basado en un modelo de 0.6B, la fiabilidad factual puede ser limitada.
- La licencia Apache 2.0 permite uso comercial, pero la plantilla de chat Xiaomi MiMo conserva términos MIT que deben respetarse.
- Requiere el harness AmphionLive, un ASR en streaming y el Talker compartido para funcionar como sistema completo, lo que añade dependencias de despliegue.
- Orientado a estudios de escalado y ablaciones; no está pensado como checkpoint principal de producción dentro de la familia.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B
- Paper (arXiv): https://arxiv.org/abs/2612.13684
- Página del paper en Hugging Face: https://huggingface.co/papers/2612.13684
- GitHub AmphionLive: https://github.com/AmphionTeam/AmphionLive
- Página del proyecto: https://amphionlive.github.io/
- Demo EmiliaDuplex: https://emiliaduplex.github.io/
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Dataset EmiliaDuplex-Compact: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex-Compact
- Checkpoint 1.7B: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Checkpoint 4B: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Checkpoint 9B: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Plantilla de chat Xiaomi MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Guía de configuración GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start
- Cliente de navegador: https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md
