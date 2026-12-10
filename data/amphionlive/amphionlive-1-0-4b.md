# AmphionLive/AmphionLive-1.0-4B

## Resumen

AmphionLive-1.0-4B es un modelo de interacción por voz full-duplex desarrollado por AmphionLive (equipo vinculado a la publicación arXiv 2612.13684). Se construye sobre el backbone de lenguaje Qwen3-4B mediante un ajuste fino con un adaptador LoRA ya fusionado en los pesos, al que se añaden un proyector de audio y cabezas específicas para el modo duplex. El modelo procesa audio entrante en tramas de 80 ms mientras sigue hablando, lo que permite la interrupción a media respuesta, una capacidad poco habitual en los asistentes de voz convencionales, que operan en modo por turnos estricto.

La propuesta resuelve el problema de la latencia y la naturalidad en la conversación hablada: en lugar de esperar a que el usuario termine, el modelo escucha de forma continua y puede reaccionar a interrupciones. Con el arnés (harness) de AmphionLive, además de responder preguntas por voz, puede invocar herramientas y delegar tareas largas a un agente backend, lo que lo sitúa como una capa de interacción para asistentes y agentes conversacionales.

Esta entrega de 4B es el checkpoint de tamaño medio dentro de una familia que incluye variantes de 0,6B, 1,7B y 9B, más un Talker compartido. Se distribuye en BF16 con safetensors, licencia Apache 2.0, y cuenta con un bundle MLX de 4 bits para Apple Silicon. Su relevancia actual radica en ser una opción abierta y de tamaño contenido para construir asistentes de voz full-duplex desplegables en hardware razonable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3-4B) con proyector de audio y cabezas duplex; Thinker BF16 con LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); MLX 4-bit (bundle separado para Apple Silicon) |
| Idiomas soportados | multilingüe (no se especifica la lista concreta de idiomas) |
| Licencia | Apache 2.0 (plantilla de chat MiMo bajo MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B como núcleo de lenguaje y le incorpora un adaptador LoRA que se ha fusionado en los pesos finales, junto con el tokenizador, la plantilla de chat, un proyector de audio y cabezas duplex. La interacción de voz se articula mediante un encoder de audio externo (Nemotron-3.5-ASR-streaming-0.6B en la configuración de despliegue) y un Talker compartido (AmphionLive-1.0-Talker) que se descarga por separado. La clave arquitectónica es el procesamiento de audio en tramas de 80 ms de forma simultánea a la generación de habla, lo que habilita el full-duplex y la interrupción.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. Sí se referencia el dataset EmiliaDuplex, presumiblemente empleado para el entrenamiento de la interacción duplex. La plantilla de chat sigue el formato de Xiaomi MiMo (licencia MIT), y se menciona una revisión original del adaptador en el repositorio. No hay más innovaciones técnicas documentadas (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Interacción de voz full-duplex: procesa audio entrante en tramas de 80 ms mientras habla, permitiendo interrupciones a media respuesta.
- Respuesta a preguntas por voz y conversación multi-turno hablada.
- Invocación de herramientas (tool calling) a través del arnés de AmphionLive.
- Delegación de tareas largas a un agente backend.
- Capacidades multilingües (sin lista concreta de idiomas disponible).
- Integración con cliente de navegador para preguntas y respuestas por voz.
- Configuración para delegación a agentes de codificación (coding-agent delegation) según la documentación del arnés.
- Capacidades heredadas del backbone Qwen3-4B (generación de texto y razonamiento), aunque no se detallan explícitamente en la model card.

## Casos de uso

- Asistentes de voz conversacionales: el modelo puede mantener diálogos hablados con interrupciones naturales gracias al procesamiento en tramas de 80 ms, adecuado para atención al cliente telefónica o asistentes domésticos.
- Preguntas y respuestas por voz en navegador: mediante el cliente web incluido, se puede desplegar un servicio de Q&A hablado sobre el servidor batched_server.
- Agentes de voz con acceso a herramientas: el modelo puede invocar herramientas a través del arnés, útil para consultar APIs, reservas o sistemas de ticketing durante una conversación hablada.
- Delegación a agentes backend: para tareas largas (por ejemplo, gestión de código o flujos de trabajo), el modelo delega en un agente y mantiene la conversación de voz con el usuario.
- Prototipado en Apple Silicon: el bundle MLX 4-bit permite experimentar con interacción de voz full-duplex en equipos Mac sin GPU NVIDIA.
- Investigación en interacción hablada: al ser abierto y de tamaño medio, sirve como base para estudiar full-duplex, latencia y turn-taking en conversación por voz.
- Integración en asistentes de accesibilidad: la interrupción natural y la respuesta hablada facilitan interfaces para usuarios con movilidad reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el servidor completo alcanzó un pico de 19,9 GiB desde arranque en frío hasta una respuesta transmitida, usando el checkpoint BF16 y el Talker BF16 compartido sobre una A100 80 GB.
- GPU recomendadas: A100 80 GB (medición oficial); se requiere capacidad suficiente para el checkpoint BF16 de 4B más el Talker y el encoder de audio.
- GPU de consumo: no se confirma que quepa en GPU de consumo; el pico de 19,9 GiB sugiere que una GPU de 24 GB podría ser ajustada, pero no está verificado en la información disponible. El bundle MLX 4-bit está pensado para Apple Silicon.
- Opciones de despliegue: servidor propio `amphionlive1.batched_server` desde el repositorio de código; cliente de navegador; bundle MLX para Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se documenta el pico de memoria de 19,9 GiB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, se puede comparar con su modelo base y con otras variantes de la propia familia:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AmphionLive-1.0-4B | 4,02B | no disponible | Apache 2.0 | Full-duplex con audio, proyector y cabezas duplex |
| Qwen3-4B (base) | ~4B | no disponible | Apache 2.0 | Solo texto; sin capacidades de audio ni duplex |
| AmphionLive-1.0-0.6B | 0,6B | no disponible | Apache 2.0 | Variante pequeña de la misma familia |
| AmphionLive-1.0-9B | 9B | no disponible | Apache 2.0 | Variante grande de la misma familia |

No se conocen modelos comparables de otros autores con datos verificables en la información disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al derivar de Qwen3-4B, podría heredar sesgos del backbone, pero no se confirma.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se cuantifica en la información disponible.
- La lista concreta de idiomas soportados no está disponible, aunque se describe como multilingüe.
- La longitud de contexto no está especificada.
- El despliegue requiere componentes adicionales (encoder de audio Nemotron y Talker compartido) que se descargan por separado; no es un modelo autocontenido.
- El pico de memoria de 19,9 GiB en BF16 limita el despliegue en GPUs de gama baja; el uso en producción exige planificación de memoria.
- Restricciones de licencia: los pesos propios y el backbone Qwen3-4B son Apache 2.0; la plantilla de chat MiMo retiene términos MIT, por lo que conviene revisar ambas licencias para uso comercial.
- No hay benchmarks publicados que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Bundle MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B-MLX-4bit
- Código y documentación: https://github.com/AmphionTeam/AmphionLive
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Todos los checkpoints: https://huggingface.co/AmphionLive
- Paper: https://arxiv.org/abs/2612.13684
- Página del paper en HF: https://huggingface.co/papers/2612.13684
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Plantilla de chat MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Variante 0.6B: https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B
- Variante 1.7B: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Variante 9B: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Guía de configuración GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start
- Cliente de navegador: https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md
- Hosts soportados: https://github.com/AmphionTeam/AmphionLive#get-started
- Vídeo de demo: https://github.com/user-attachments/assets/015eff0a-51cc-449b-afa2-a86dda7dd1e7?raw=1
