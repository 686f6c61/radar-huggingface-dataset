# AmphionLive/AmphionLive-1.0-9B

## Resumen

AmphionLive-1.0-9B es un modelo de interacción por voz full-duplex desarrollado por AmphionLive. Se trata del checkpoint más grande de la familia AmphionLive-1.0 y está especializado en uso de herramientas y delegación de tareas a agentes de código. El modelo procesa audio entrante en tramas de 80 ms mientras habla, lo que permite la interrupción a mitad de respuesta por parte del usuario, una capacidad poco habitual en modelos de voz conversacionales.

Técnicamente, el modelo parte de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un backbone de texto Qwen3.5-9B, sobre el que se ha aplicado un ajuste fino con un adaptador LoRA ya fusionado en los pesos. El paquete incluye el Thinker en BF16, el tokenizador, la plantilla de chat, el proyector de audio y las cabezas dúplex. Con 8.953.803.264 parámetros (aproximadamente 9B), se posiciona como la variante de mayor capacidad de una familia que también incluye versiones de 0.6B, 1.7B y 4B.

Su relevancia actual radica en que combina interacción de voz de baja latencia con capacidades de agente (tool calling y delegación a un backend), lo que lo hace adecuado para asistentes conversacionales que necesitan ejecutar acciones mientras mantienen una conversación natural. La licencia Apache 2.0 de las contribuciones de AmphionLive facilita su adopción comercial, aunque el backbone MiMo conserva términos MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-9B vía MiMo-V2.6-Distill) con proyector de audio y cabezas dúplex |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); FP8 (variante para SGLang-Omni); 4-bit MLX (bundle para Apple Silicon) |
| Idiomas soportados | multilingüe (sin listado explícito de idiomas) |
| Licencia | Apache 2.0 (contribuciones AmphionLive); backbone MiMo bajo MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone de texto MiMo-V2.6-Distill-Qwen-9B, que a su vez deriva de Qwen3.5-9B. Sobre esa base se ha aplicado un ajuste fino con un adaptador LoRA que aparece fusionado en los pesos publicados. El checkpoint incorpora además un proyector de audio (audio projector) y cabezas dúplex (duplex heads) que habilitan el procesamiento simultáneo de entrada y salida de audio. La arquitectura de interacción se apoya en un componente denominado Thinker (en BF16) y en un Talker compartido, distribuido como checkpoint separado (AmphionLive-1.0-Talker).

El entrenamiento se orienta a la interacción full-duplex: el modelo consume audio en tramas de 80 ms mientras genera su propia respuesta, lo que permite interrupciones en mitad de turno. El dataset asociado es EmiliaDuplex, publicado por el propio equipo. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni la presencia de fases de RLHF o DPO. La model card menciona un artículo (arXiv:2612.13684) que documenta el sistema completo, pero sus contenidos no se incluyen aquí.

## Capacidades

- Interacción de voz full-duplex: procesa audio entrante en tramas de 80 ms mientras habla, permitiendo interrupciones a mitad de respuesta.
- Respuesta a preguntas por voz (voice Q&A) en un pipeline audio-to-audio.
- Tool calling / function calling, según la model card.
- Delegación de tareas más largas a un agente backend (coding-agent delegation).
- Capacidades multilingües (el modelo se describe como multilingüe, sin listado de idiomas).
- Integración con un harness (AmphionLive harness) para orquestar voz, herramientas y agentes.
- Modo Thinker incluido en BF16 para el razonamiento del backbone de texto.

## Casos de uso

- Asistente de voz conversacional con interrupciones: gracias al procesamiento en tramas de 80 ms, el usuario puede cortar al modelo a mitad de respuesta, lo que resulta adecuado para atención al cliente telefónica o asistentes de escritorio donde la naturalidad del turno es crítica.
- Agente de voz con ejecución de herramientas: el soporte de tool calling permite que el modelo consulte APIs, bases de datos o servicios externos mientras mantiene la conversación hablada, por ejemplo para reservas o consultas de estado.
- Delegación a agentes de código: la variante de 9B está pensada para delegar tareas de coding-agent, de modo que un asistente de voz pueda lanzar tareas de programación a un backend y reportar el resultado oralmente.
- Atención al cliente automatizada: combinación de voz full-duplex y tool calling para gestionar conversaciones multi-turno con acceso a sistemas de ticketing o CRM.
- Asistentes embebidos en navegador: el cliente web documentado permite desplegar la experiencia de voz directamente en el navegador, útil para demos y productos ligeros.
- Prototipado en Apple Silicon: el bundle MLX 4-bit facilita probar el modelo en equipos Mac sin GPU NVIDIA, adecuado para desarrollo e investigación.
- Investigación en interacción full-duplex: el dataset EmiliaDuplex y el artículo asociado permiten reproducir y extender experimentos sobre diálogo de voz simultáneo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento operativo aportado es el consumo de memoria: el servidor completo alcanzó un pico de 28,4 GiB desde el arranque en frío hasta una respuesta transmitida, en una A100 de 80 GB, usando el checkpoint BF16 y el Talker BF16 compartido.

## Requisitos de hardware

- VRAM estimada: el servidor completo con checkpoint BF16 y Talker BF16 consume un pico de 28,4 GiB en una A100 de 80 GB (medición oficial del autor).
- GPU recomendadas: A100 80 GB para el despliegue BF16 de referencia; se menciona una variante FP8 para SGLang-Omni que reduce requisitos, aunque no se detalla su consumo.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo para el checkpoint BF16 completo; existe un bundle MLX 4-bit para Apple Silicon.
- Opciones de despliegue: servidor propio `amphionlive1.batched_server` (Python), SGLang-Omni para la variante FP8, MLX para Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Dependencias adicionales: se requiere un modelo ASR en streaming (nvidia/nemotron-3.5-asr-streaming-0.6b) y el checkpoint Talker separado (AmphionLive-1.0-Talker).
- Latencia y throughput: no disponibles más allá de la arquitectura de tramas de 80 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AmphionLive-1.0-9B | 8,95B | no disponible | Sí (tramas de 80 ms) | Sí | Apache 2.0 + MIT (backbone) | Hugging Face |
| AmphionLive-1.0-4B | no disponible | no disponible | Sí | no disponible | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-1.7B | no disponible | no disponible | Sí | no disponible | Apache 2.0 | Hugging Face |
| AmphionLive-1.0-0.6B | no disponible | no disponible | Sí | no disponible | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones detalladas de las variantes menores de la familia, por lo que la comparación se limita a tamaño y licencia.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real en tareas de razonamiento, código o matemáticas no está verificado de forma independiente.
- El modelo está especializado en interacción de voz; su uso como modelo de texto puro no está documentado.
- La longitud de contexto no está especificada, lo que dificulta planificar conversaciones largas o documentos extensos.
- El listado de idiomas soportados no está disponible; aunque se describe como multilingüe, no se garantiza cobertura concreta.
- Riesgo de alucinación inherente al backbone de texto y a la generación de audio; no se documentan mitigaciones específicas.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de Qwen3.5-9B y de datos de voz (EmiliaDuplex) pueden heredarse sesgos de esos corpus.
- Licencia: las contribuciones de AmphionLive son Apache 2.0, pero el backbone MiMo conserva términos MIT y Qwen3.5-9B es Apache 2.0; conviene revisar la cadena completa antes de uso comercial.
- El despliegue requiere componentes adicionales (ASR en streaming y Talker), lo que añade complejidad operativa y consumo de recursos.
- El pico de 28,4 GiB medido en A100 no incluye necesariamente todos los componentes en otros entornos; el consumo puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Bundle MLX 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-MLX-4bit
- Variante FP8 para SGLang-Omni: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-FP8
- Repositorio y documentación: https://github.com/AmphionTeam/AmphionLive
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Todos los checkpoints: https://huggingface.co/AmphionLive
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Variante 0.6B: https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B
- Variante 1.7B: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Variante 4B: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Artículo: https://arxiv.org/abs/2612.13684
- Página del paper en HF: https://huggingface.co/papers/2612.13684
- Guía de configuración GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#quick-start
- Cliente web: https://github.com/AmphionTeam/AmphionLive/blob/main/docs/get-started/hosts/web.md
- Hosts soportados: https://github.com/AmphionTeam/AmphionLive#get-started
- Vídeo de demo: https://github.com/user-attachments/assets/015eff0a-51cc-449b-afa2-a86dda7dd1e7?raw=1
