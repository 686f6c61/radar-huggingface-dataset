# Alexislhb/StreamAPD-9B

## Resumen

StreamAPD-9B es un modelo de lenguaje y video en streaming desarrollado por Alexislhb (Alexios-hub) y publicado en Hugging Face. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-9B, adaptado mediante la metodología StreamAPD (Self-Improving Offline Video LLMs for Online Interaction via Agentic Policy Distillation). El modelo resuelve el problema de la interacción proactiva en vídeo en tiempo real: en lugar de esperar a que el usuario formule una pregunta sobre un clip completo, el modelo decide por sí mismo cuándo intervenir y qué responder mientras consume el flujo de vídeo.

La innovación principal es la incorporación de dos tokens especiales de decisión que permiten al modelo decidir en una única pasada autorregresiva si debe permanecer en silencio o responder. Con 9.409.813.744 parámetros totales, el modelo mantiene la arquitectura del Qwen3.5-9B sin modificaciones estructurales ni módulos de memoria adicionales, y se distribuye bajo licencia Apache-2.0.

Es relevante ahora porque aborda una carencia habitual en los modelos de vídeo: la mayoría están diseñados para comprender vídeo offline, no para interactuar en streaming. StreamAPD-9B mejora el rendimiento global en 9 benchmarks de vídeo en streaming de 35,70 a 48,84 (+13,13 puntos), con incrementos especialmente notables en tareas de interacción proactiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (adaptación de Qwen3.5-9B), sin modificaciones estructurales |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | No disponible (el ejemplo de despliegue usa bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

StreamAPD-9B parte de Qwen/Qwen3.5-9B y lo adapta sin cambios arquitectónicos, sin anotaciones de un profesor externo más potente y sin módulos de memoria adicionales. La adaptación consiste en la destilación de política agéntica (Agentic Policy Distillation) mediante auto-destilación: el propio modelo base genera trayectorias offline que se utilizan para entrenar el comportamiento online. El vocabulario se amplía con dos tokens especiales de decisión: `</Silence>` (ID 248077), que indica que el modelo debe permanecer en silencio y seguir observando los fotogramas entrantes, y `</Response>` (ID 248078), que indica que debe responder de inmediato con el texto que sigue.

La clave técnica es que ambas decisiones (cuándo hablar y qué responder) se emiten conjuntamente en una única pasada autorregresiva, lo que evita arquitecturas de dos etapas o clasificadores externos de turno. El modelo conserva el tokenizador, el procesador y la plantilla de chat del checkpoint base. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Comprensión de vídeo en streaming en línea, procesando fotogramas de forma continua.
- Decisión proactiva de turno: determina cuándo intervenir (`</Response>`) y cuándo mantenerse en silencio (`</Silence>`).
- Generación de respuestas de texto tras la decisión de responder, en la misma pasada autorregresiva.
- Procesamiento multimodal imagen-texto (`image-text-to-text`).
- Interacción conversacional multi-turno sobre flujo de vídeo.
- Compatible con endpoints de vLLM mediante API compatible con OpenAI.
- Capacidades de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia en directo en retransmisiones: el modelo observa el flujo de vídeo y decide cuándo emitir una alerta o comentario relevante, manteniéndose en silencio el resto del tiempo gracias a los tokens de decisión.
- Vigilancia y monitorización de vídeo: detección proactiva de eventos en cámaras de seguridad, donde el modelo solo responde cuando ocurre algo significativo, evitando falsos positivos por respuestas constantes.
- Accesibilidad en tiempo real: descripción automática y proactiva de escenas para personas con discapacidad visual, interviniendo solo cuando hay cambios relevantes en el flujo.
- Asistente en videollamadas o clases en línea: seguimiento del contenido visual y respuesta a preguntas contextuales mientras se desarrolla la sesión.
- Robots o agentes autónomos con percepción visual: el modelo puede integrarse en bucles de percepción-acción donde la decisión de intervenir es parte del comportamiento, sin necesidad de un clasificador de turno externo.
- Análisis de vídeo deportivo en vivo: comentario proactivo de jugadas o incidencias a medida que ocurren, con la ventana de contexto de 65.536 tokens para mantener el hilo de la retransmisión.
- Moderación de contenido en streaming: evaluación continua del flujo de vídeo y respuesta solo ante contenido que requiera intervención.

## Benchmarks y rendimiento

Resultados publicados en la Tabla 1 del paper (10 métricas sobre 9 benchmarks de vídeo en streaming):

| Benchmark | Qwen3.5-9B | StreamAPD-9B | Ganancia |
|---|---|---|---|
| OVO-Bench | 61,24 | 66,33 | +5,10 |
| StreamingBench Real-Time | 84,76 | 88,36 | +3,60 |
| OVBench | 46,70 | 60,17 | +13,47 |
| ODVBench | 56,52 | 63,63 | +7,10 |
| StreamingBench Proactive | 27,20 | 55,60 | +28,40 |
| PhoStream | 36,77 | 42,00 | +5,23 |
| OmniMMI | 14,80 | 25,93 | +11,13 |
| ViSpeak-Bench (0-5) | 0,82 | 2,00 | +1,18 |
| SPOT-Bench | 3,76 | 15,24 | +11,49 |
| IPIBench | 8,89 | 31,09 | +22,20 |
| **Overall** | **35,70** | **48,84** | **+13,13** |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18,8 GB solo para los pesos (tamaño del repo), más overhead de activaciones y caché KV; se recomienda al menos 24 GB para despliegue cómodo.
- GPU recomendadas: A100, H100 o GPUs con 24 GB o más de VRAM para bfloat16.
- En GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 con margen ajustado; en GPUs de 16 GB requeriría cuantización, para la cual no se especifican formatos disponibles.
- Despliegue: vLLM es la opción documentada por el autor (ejemplo con `--max-model-len 65536`, `--limit-mm-per-prompt '{"image":768,"video":0}'` y `--chat-template-content-format openai`). Compatible con endpoints OpenAI. Otros motores (llama.cpp, Ollama, TGI) no están documentados en la información disponible.
- Al parsear los tokens de decisión hay que usar `skip_special_tokens=False` y `return_token_ids=True`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| StreamAPD-9B | 9,41 B | 65.536 | Vídeo streaming con decisión proactiva de turno | Apache-2.0 |
| Qwen/Qwen3.5-9B (base) | 9 B (aprox.) | No disponible | Multimodal base sin interacción proactiva | Apache-2.0 |
| Alternativas de vídeo-LLM en streaming | No disponible | No disponible | No disponible | No disponible |

El único comparable directo documentado es el modelo base Qwen3.5-9B, sobre el que StreamAPD-9B mejora el Overall de 35,70 a 48,84. No se dispone de datos de otros modelos de vídeo en streaming en la información proporcionada.

## Limitaciones y advertencias

- Modelo con muy baja adopción (23 descargas, 0 likes en el momento de la consulta); no hay evidencia de uso en producción.
- No se especifican los idiomas soportados; el comportamiento multilingüe heredado de Qwen3.5-9B no está verificado en la model card.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en la descripción de eventos visuales ambiguos o de baja calidad.
- El comportamiento de silencio/respuesta depende de la correcta configuración del parseo de los tokens especiales; un manejo incorrecto (`skip_special_tokens` mal configurado) rompe la lógica de decisión.
- El ejemplo de vLLM limita el vídeo a 0 en `--limit-mm-per-prompt`, por lo que el despliegue documentado está orientado a imagen; el procesamiento de vídeo en streaming requiere configuración adicional no detallada.
- No se documentan sesgos conocidos, datos de entrenamiento ni proceso de alineación (RLHF/DPO) en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-9B; conviene revisar la licencia del base.
- No hay resultados de benchmarks independientes; todos los datos provienen del paper del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/Alexislhb/StreamAPD-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Página del proyecto: https://alexios-hub.github.io/StreamAPD-Page/
- Colección: https://huggingface.co/collections/Alexislhb/streamapd-6b10000c3fd2eff571290328
- Código: https://github.com/Alexios-hub/StreamAPD
- Licencia: https://huggingface.co/Alexislhb/StreamAPD-9B/blob/main/LICENSE
