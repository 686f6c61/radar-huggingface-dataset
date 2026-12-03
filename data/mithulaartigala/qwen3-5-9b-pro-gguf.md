# mithulaartigala/Qwen3.5-9b-pro-GGUF

## Resumen

Qwen3.5-9b-pro es un ajuste fino supervisado (SFT) desarrollado por CrowdMind (Dustin Loring) a partir del modelo base Qwen/Qwen3.5-9B. El checkpoint está orientado a flujos de trabajo agénticos, generación y modificación de código, uso de herramientas, automatización de terminal y razonamiento general. Conserva la estructura de mensajes multimodales de la familia Qwen3.5, lo que permite entradas de imagen y vídeo mediante el procesador y la plantilla de chat personalizada que se incluyen con el checkpoint.

La ficha que nos ocupa corresponde a la versión cuantizada en GGUF publicada por el usuario mithulaartigala, que convierte los pesos en safetensors del modelo original a formato GGUF. Esta conversión no añade entrenamiento ni ajuste adicional: reproduce el comportamiento del checkpoint SFT original en tres niveles de cuantización (Q4_K_M, Q5_K_M y Q6_K) más un proyector de visión compartido en F16.

El modelo cuenta con 8.953.803.264 parámetros totales, licencia MIT y un tamaño de repositorio de 20,5 GB. Es relevante porque ofrece, con licencia permisiva y en un tamaño que cabe en hardware de consumo, capacidades agénticas y de código que el modelo base no alcanza, con mejoras notables en benchmarks como SWE Pro (de 32,0 a 44,6) y AutomationBench (de 5,0 a 30,3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, multimodal con proyector de visión) |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (GGUF); proyector de visión en F16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen3.5 con aproximadamente 9.000 millones de parámetros. El checkpoint original de CrowdMind se obtuvo mediante ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-9B, sin que la model card detalle el número de tokens de entrenamiento ni la composición del dataset. La arquitectura conserva la estructura de mensajes multimodales de la familia, con soporte de imagen y vídeo a través de un procesador y una plantilla de chat personalizada que inserta los marcadores especiales de visión (vision_start, image_pad o video_pad, vision_end).

La innovación destacable no está en la arquitectura sino en el ajuste: el SFT está orientado a tareas agénticas y de código, y la plantilla de chat incorpora controles explícitos de razonamiento con tres niveles de esfuerzo (low, medium y xhigh) además de la posibilidad de desactivar el pensamiento por completo. La conversión a GGUF la realiza un tercero (mithulaartigala) sin reentrenamiento adicional, empleando los cuantizadores estándar de llama.cpp.

## Capacidades

- Generación de texto y razonamiento general con modo de pensamiento configurable (etiquetas think controladas por la plantilla).
- Tres niveles de esfuerzo de razonamiento: low, medium y xhigh, más modo sin pensamiento.
- Generación y modificación de código en flujos de trabajo de ingeniería de software.
- Ejecución de tareas agénticas de múltiples pasos.
- Uso de herramientas y function calling en flujos de automatización.
- Tareas de terminal y automatización de sistemas.
- Respuestas estructuradas.
- Comprensión multimodal de imágenes mediante el proyector de visión compartido.
- Comprensión multimodal de vídeo mediante la misma plantilla de chat.
- Compatibilidad con endpoints OpenAI a través de servidores como SGLang.

## Casos de uso

- Agente de automatización de terminal: el modelo puede interpretar instrucciones en lenguaje natural y ejecutar secuencias de comandos en entornos controlados, aprovechando su mejora en Terminal Bench 2.1 (de 27,0 a 37,1).
- Generación y modificación de código en producción: con soporte de tool calling y una puntuación de 44,6 en SWE Pro, puede integrarse en pipelines de revisión y parcheo de código.
- Automatización de tareas de oficina: su rendimiento en OfficeQA (19,5 frente a 9,0 del base) lo hace adecuado para extraer y procesar información de documentos estructurados.
- Agentes de flujo de trabajo con múltiples herramientas: Toolathlon-Verified sube a 35,2, lo que respalda su uso en orquestación de herramientas encadenadas.
- Asistente de razonamiento con esfuerzo configurable: permite ajustar el coste computacional según la tarea, usando low para consultas simples y xhigh para verificación exhaustiva.
- Análisis de imágenes y vídeo en conversación: el proyector F16 compartido permite adjuntar contenido visual en el mensaje de usuario para tareas de descripción o extracción de información.
- Evaluación de candidatos y tareas de empleo simulado: JobBench pasa de 2,6 a 18,3, lo que sugiere utilidad en simulaciones de tareas laborales estructuradas.

## Benchmarks y rendimiento

Resultados publicados en la model card del checkpoint SFT original:

| Dominio | Benchmark | Metrica | Qwen3.5-9B | Qwen3.5-9b-pro (SFT) |
|---|---|---|---:|---:|
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB en Q4_K_M, 6,5-7 GB en Q5_K_M y 7,5-8 GB en Q6_K, más el proyector de visión F16 (unos 1-2 GB adicionales si se usa multimodalidad).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para las cuantizaciones Q4 y Q5; Q6_K requiere al menos 10 GB para operar con comodidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; para el checkpoint original en safetensors, SGLang con soporte Qwen3.5 y endpoints compatibles con OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9b-pro (GGUF) | 8,95B | no disponible | MIT | GGUF | Objeto de esta ficha; SFT agéntico |
| Qwen/Qwen3.5-9B | 9B aprox. | no disponible | no disponible | safetensors | Modelo base; peor rendimiento agéntico segun la model card |
| CrowdMind/Qwen3.5-9b-pro | 8,95B | no disponible | MIT | safetensors | Checkpoint SFT original; misma calidad, mayor peso en disco |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5-9B, hereda los sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; el modo de razonamiento xhigh puede mitigarlo parcialmente pero no lo elimina.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución; conviene conservar el aviso de copyright.
- La plantilla de chat personalizada no admite contenido de imagen o vídeo en el mensaje de sistema; debe colocarse en el mensaje de usuario.
- No sustituir la plantilla de chat incluida por una genérica: afecta al formato de conversación, al control del pensamiento y a los marcadores multimodales.
- Esta conversión GGUF no ha sido reentrenada ni validada por el autor original del checkpoint; los benchmarks publicados corresponden al checkpoint SFT en safetensors, no necesariamente a la versión cuantizada.
- El repositorio tiene 0 likes y fue creado recientemente (29 de noviembre de 2026), por lo que la validación comunitaria es limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mithulaartigala/Qwen3.5-9b-pro-GGUF
- Modelo base del checkpoint SFT: https://huggingface.co/CrowdMind/Qwen3.5-9b-pro
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Documentación de instalación de SGLang: https://docs.sglang.io/get_started/install.html
