# AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen
Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF, publicada por AtomicChat, del modelo base Qwen/Qwen4-35B-A3B. Se distribuye como un modelo multimodal de tipo image-text-to-text listo para ejecutarse con llama.cpp y otros motores compatibles con GGUF. La variante "Uncensored" indica que el modelo ha sido modificado mediante técnicas de abliteration (eliminación de las direcciones de rechazo) e imatrix para reducir los comportamientos de negativa del modelo original.

El modelo conserva la licencia Apache 2.0 del base y se ofrece en múltiples formatos y motores alternativos de AtomicChat (MLX para Apple Silicon, Basalt para RTX 50, GSQ-RCO, Unlooped y Strata). El repo, de 707,5 GB, agrupa muchas variantes de cuantización, lo que explica el alto número de descargas (18,9 millones) y likes (4.997) registrados en Hugging Face.

Es relevante porque permite ejecutar localmente un modelo multimodal de la familia Qwen4 con cuantización GGUF, pensado para usuarios que necesitan un modelo sin filtros de contenido y con soporte de imagen y texto en hardware de consumo o servidores propios.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen4-35B-A3B) |
| Parámetros totales | no disponible (el nombre sugiere 35B, no verificado) |
| Parámetros activos | no disponible (el sufijo A3B sugiere arquitectura MoE con ~3B activos, no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF en múltiples tamaños (el repo incluye GSQ-RCO con 24 tamaños adicionales); cuantizaciones concretas no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con variantes safetensors en el repo) |

## Arquitectura y entrenamiento
La model card no documenta detalles de la arquitectura del modelo base Qwen4-35B-A3B ni del proceso de cuantización más allá de las etiquetas `abliteration` e `imatrix`. La abliteration es una técnica de edición de pesos que identifica y neutraliza las direcciones de activación asociadas al rechazo de solicitudes, y imatrix se refiere al uso de matrices de importancia para calibrar la cuantización y preservar la calidad en modelos MoE.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto).

## Capacidades
- Generación de texto y conversación multi-turno (implícito en el pipeline image-text-to-text).
- Procesamiento de imágenes junto con texto (entrada multimodal).
- Comportamiento "uncensored": reducción de negativas ante solicitudes sensibles gracias a la abliteration.
- Compatibilidad con llama.cpp y ecosistema GGUF.
- Soporte de tool calling, agentes, razonamiento matemático y multilingüismo: no disponible en la información proporcionada.

## Casos de uso
- Inferencia local multimodal: ejecutar el modelo con llama.cpp en una estación de trabajo para analizar imágenes y generar descripciones o respuestas sin depender de API externas, aprovechando el formato GGUF.
- Investigación sobre seguridad y alineación: estudiar el efecto de la abliteration comparando las respuestas del modelo modificado con el base Qwen/Qwen4-35B-A3B en conjuntos de prompts de evaluación.
- Generación creativa sin filtros: escritura de ficción o guiones con temáticas que los modelos alineados suelen rechazar, usando la variante uncensored.
- Prototipado de asistentes de visión por computador: integración en pipelines que combinan OCR, descripción de escenas y preguntas sobre imágenes mediante la interfaz image-text-to-text.
- Despliegue en hardware de consumo: usar las cuantizaciones GGUF de menor tamaño para ejecutar el modelo en GPUs consumer o Apple Silicon (variante MLX disponible).
- Evaluación comparativa de cuantizaciones: el repo incluye múltiples variantes (GSQ-RCO, Unlooped, Basalt) que permiten medir el impacto de distintas técnicas de cuantización en calidad y velocidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; depende del tamaño de cuantización elegido y el repo no detalla los tamaños concretos.
- GPU recomendadas: no disponible; el autor referencia una variante Basalt para NVIDIA RTX 50 y MLX para Apple Silicon.
- Cabe en GPU consumer: probablemente con cuantizaciones bajas, pero no confirmado con datos del repo.
- Opciones de despliegue: llama.cpp (librería declarada), Atomic Chat (app del autor), MLX, Basalt, GSQ-RCO y Strata (motores alternativos del mismo autor).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF | no disponible (nombre sugiere 35B/A3B) | no disponible | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | no disponible | no disponible | Apache 2.0 | Hugging Face (Apple Silicon) |
| Qwen4-35B-A3B-Uncensored-Basalt | no disponible | no disponible | Apache 2.0 | Hugging Face (RTX 50) |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con alternativas de otros autores.

## Limitaciones y advertencias
- La abliteration puede degradar capacidades de razonamiento y aumentar la probabilidad de contenido dañino o inexacto; no hay evaluaciones publicadas que cuantifiquen este efecto.
- Riesgo de alucinación estándar en modelos de lenguaje; sin benchmarks disponibles no puede estimarse su magnitud.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no disponible; limita el diseño de aplicaciones con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte.
- El tamaño del repo (707,5 GB) implica descargas muy grandes si se clonan todas las variantes; conviene descargar solo el archivo GGUF necesario.
- El recuento de parámetros no está verificado y no debe inferirse el uso de VRAM a partir del nombre del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía del autor: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- App Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- API alternativa: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- Variante MLX: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Variante Basalt: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Variante GSQ-RCO: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Variante Unlooped: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF
- Variante Strata: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
