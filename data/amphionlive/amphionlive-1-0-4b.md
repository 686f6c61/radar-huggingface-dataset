# AmphionLive/AmphionLive-1.0-4B

## Resumen

AmphionLive-1.0-4B es un modelo de interacción de voz full-duplex desarrollado por AmphionLive, un derivado mediante ajuste fino de Qwen/Qwen3-4B. Su particularidad es que procesa audio entrante en tramas de 80 ms mientras habla, lo que permite la interrupción a mitad de respuesta por parte del usuario, algo que los modelos de voz conversacionales tradicionales basados en turnos no soportan de forma nativa.

El checkpoint publicado es un Thinker en BF16 con el adaptador LoRA fusionado sobre Qwen3-4B, junto con el tokenizador, la plantilla de chat, el proyector de audio y las cabezas duplex. El repositorio ocupa 9,0 GB y los metadatos del Hub indican 4.022.468.096 parámetros totales. La licencia es Apache 2.0, tanto para las contribuciones de AmphionLive como para el backbone Qwen3-4B.

Es relevante porque ofrece una alternativa abierta de tamaño medio (4B) para agentes de voz conversacionales con capacidad de llamada a herramientas y delegación de tareas a un agente backend, con despliegue documentado en GPU NVIDIA y un bundle MLX de 4 bits para Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3-4B) con proyector de audio y cabezas duplex |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (checkpoint principal); MLX 4-bit disponible como bundle separado |
| Idiomas soportados | no disponible (el modelo se describe como multilingüe en la model card, sin listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B como backbone y añade un proyector de audio y cabezas duplex para procesar flujo de audio bidireccional. El checkpoint principal tiene el adaptador LoRA fusionado en el Thinker en BF16; la revisión `d179bd15` conserva los pesos LoRA sin fusionar para ajuste fino, junto con el proyector de audio y las cabezas duplex, y debe usarse con el Qwen3-4B original.

El procesamiento de audio se realiza en tramas de 80 ms de forma concurrente con la generación de voz, lo que habilita la interrupción en mitad de una respuesta. La plantilla de chat incluida sigue el formato de Xiaomi MiMo. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. El conjunto de datos asociado publicado es EmiliaDuplex. Para la inferencia completa se combina este checkpoint con un Talker compartido (AmphionLive-1.0-Talker) y un encoder ASR en streaming (nemotron-3.5-asr-streaming-0.6b).

## Capacidades

- Interacción de voz full-duplex: entrada de audio en tramas de 80 ms simultánea a la salida de voz.
- Interrupción del usuario a mitad de respuesta.
- Respuesta a preguntas por voz.
- Llamada a herramientas (tool calling) dentro del harness AmphionLive.
- Delegación de tareas largas a un agente backend, con configuración para delegación a agentes de programación.
- Capacidad multilingüe (declarada en la model card, sin listado de idiomas).
- Modo Thinker con etiquetas think en el backbone Qwen3-4B.
- Integración con cliente de navegador para Q&A por voz.

## Casos de uso

- Atención al cliente por voz: el modelo puede mantener conversaciones habladas donde el usuario interrumpe para corregir o cambiar de tema, gracias al procesamiento en tramas de 80 ms y la duplexidad nativa.
- Asistente de voz en navegador: se conecta mediante el cliente web documentado en el repositorio para Q&A por voz sobre un servidor GPU.
- Agente de voz con herramientas: el harness permite invocar herramientas durante la conversación, útil para consultas de estado, reservas o búsquedas.
- Delegación a agentes de programación: la configuración del harness admite delegar tareas largas a un agente backend, por ejemplo para tareas de código iniciadas por voz.
- Investigación en interacción full-duplex: el checkpoint y el dataset EmiliaDuplex permiten reproducir y extender experimentos de voz bidireccional.
- Despliegue en Apple Silicon: el bundle MLX 4-bit permite ejecutar el modelo en equipos con chip de Apple para prototipado local.
- Evaluación comparativa de modelos de voz: la familia incluye 0.6B, 1.7B, 4B y 9B, lo que facilita estudiar el escalado en tareas de voz conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El servidor completo (checkpoint BF16 de 4B más Talker BF16 compartido) alcanzó un pico de 19,9 GiB desde arranque en frío hasta una respuesta en streaming sobre una A100 de 80 GB.
- GPU recomendada: A100 80 GB para el despliegue de referencia documentado; no se especifican otras GPU en la información disponible.
- No se indica si cabe en GPU de consumo; el pico de 19,9 GiB sugiere que una GPU de 24 GB podría ser insuficiente o muy justa para el stack completo BF16.
- Opciones de despliegue: servidor batched propio (`python -m amphionlive1.batched_server`) con el harness AmphionLive; bundle MLX 4-bit para Apple Silicon; demo en Hugging Face Spaces.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-4B | 4.022.468.096 | no disponible | Sí (tramas de 80 ms) | Apache 2.0 | Hugging Face, GitHub |
| AmphionLive-1.0-9B | no disponible | no disponible | Sí | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-1.7B | no disponible | no disponible | Sí | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-0.6B | no disponible | no disponible | Sí | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables fuera de la propia familia AmphionLive en la información proporcionada.

## Limitaciones y advertencias

- No se dispone de listado de idiomas soportados ni de datos de sesgos conocidos.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- La longitud de contexto no está indicada en la información disponible.
- El despliegue completo requiere componentes adicionales: Talker compartido (AmphionLive-1.0-Talker) y encoder ASR en streaming (nemotron-3.5-asr-streaming-0.6b), además del checkpoint principal.
- La plantilla de chat proviene de Xiaomi MiMo y conserva términos MIT; el backbone Qwen3-4B es Apache 2.0, por lo que hay que respetar ambas licencias.
- El pico de memoria de 19,9 GiB en A100 80 GB indica que el stack BF16 no es trivial de ejecutar en GPU de consumo.
- Los pesos LoRA sin fusionar están en una revisión concreta (`d179bd15`) y requieren el Qwen3-4B original como base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Revisión con LoRA sin fusionar: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B/tree/d179bd15affa2ec80acdf13ccef433fdd2922732
- Bundle MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B-MLX-4bit
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Familia de checkpoints: https://huggingface.co/AmphionLive
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/hugging-apps/amphionlive-full-duplex-voice
- Demo web: https://amphionlive.github.io/
- Repositorio GitHub: https://github.com/AmphionTeam/AmphionLive
- Guía de configuración GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start
- Cliente de navegador: https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md
- Paper (arXiv): https://arxiv.org/abs/2612.13684
- Paper en Hugging Face: https://huggingface.co/papers/2612.13684
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Plantilla de chat Xiaomi MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
