# devilloots/xero-video-assistant-135m

## Resumen

xero-video-assistant-135m es un ajuste fino (fine-tune) del modelo SmolLM2-135M-Instruct de HuggingFaceTB, publicado por el usuario devilloots bajo licencia Apache 2.0. El modelo está especializado en tareas de pregunta-respuesta sobre transcripciones de vídeo (video transcript Q&A), generación de resúmenes destacados (highlights), propuesta de cinco preguntas sugeridas, chat diario y rechazo estricto de preguntas fuera de contexto. Con 134.515.008 parámetros reales según los pesos en safetensors, se posiciona en la gama ultraligera de modelos de lenguaje, lo que permite su despliegue en entornos con recursos muy limitados.

La propuesta de valor del modelo no reside en su capacidad generalista, sino en su especialización: está entrenado para ceñirse a una transcripción de vídeo proporcionada como contexto y abstenerse de responder cuando la información solicitada no aparece en ella. Este comportamiento de rechazo estricto ante preguntas fuera de contexto es relevante para aplicaciones donde la fidelidad a la fuente es crítica, como la búsqueda dentro de contenido audiovisual o la generación de metadatos automáticos para plataformas de vídeo.

El modelo se distribuye en formato safetensors, con un tamaño de repositorio de 0,3 GB, y declara únicamente el idioma inglés. Fue creado y actualizado el 29 de noviembre de 2026. Su relevancia actual radica en explorar hasta qué punto un modelo de 135 millones de parámetros puede resolver tareas de grounding sobre transcripciones sin alucinar, un caso de uso cada vez más demandado en pipelines de procesamiento de vídeo a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-135M-Instruct, familia LLaMA) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizaciones estandar de llama.cpp/GGUF, aunque no se documentan en la model card) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct, un transformer decoder-only de la familia LLaMA con 134,5 millones de parámetros. SmolLM2 se entrena sobre un corpus multilingüe de billones de tokens y posteriormente se afina con instrucciones y preferencias (SFT y DPO), aunque la model card de este ajuste no detalla la composición exacta del dataset de preentrenamiento del modelo base ni el volumen de tokens utilizado.

Respecto al ajuste fino específico, la model card únicamente indica que el modelo ha sido entrenado para cinco tareas concretas: Q&A fundamentado sobre transcripciones de vídeo, generación de highlights, propuesta de cinco preguntas sugeridas, chat diario y rechazo estricto fuera de contexto. No se documentan el número de ejemplos de entrenamiento, la composición del dataset, la presencia de RLHF/DPO en esta fase ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto y respuesta a preguntas en inglés.
- Pregunta-respuesta fundamentada (grounded QA) sobre transcripciones de vídeo: responde utilizando exclusivamente el contenido de la transcripción proporcionada.
- Generación de resúmenes de highlights a partir de una transcripción.
- Propuesta de cinco preguntas sugeridas relacionadas con el contenido del vídeo.
- Chat conversacional de uso diario (daily chat).
- Rechazo estricto de preguntas fuera de contexto: el modelo está ajustado para abstenerse cuando la respuesta no está en la transcripción.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento explícito (thinking mode).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda dentro de vídeos: dado un vídeo con su transcripción, el modelo responde preguntas del usuario ("¿qué se dijo sobre el presupuesto?") citando únicamente el contenido transcrito, lo que reduce el riesgo de respuestas inventadas en herramientas de búsqueda audiovisual.
- Generación automática de metadatos para plataformas de vídeo: a partir de la transcripción, produce highlights y cinco preguntas sugeridas que pueden mostrarse como contenido relacionado o para mejorar el SEO del vídeo.
- Resúmenes de reuniones grabadas: al procesar la transcripción de una reunión, el modelo extrae los puntos destacados y genera preguntas de seguimiento para los asistentes.
- Asistente de chat para consumo de contenido: un chat diario integrado en una app de vídeo que responde dudas sobre el contenido visto, apoyándose en la transcripción como fuente de verdad.
- Moderación y control de calidad de transcripciones: el comportamiento de rechazo estricto permite detectar cuándo una pregunta no puede responderse con la transcripción disponible, señalando posibles lagunas en la transcripción o preguntas mal formuladas.
- Despliegue en dispositivos con recursos limitados: con 135 millones de parámetros y 0,3 GB de pesos, puede ejecutarse en CPU o en GPUs de gama baja para tareas de procesamiento por lotes de transcripciones a gran escala, donde el coste por inferencia es determinante.
- Prototipado rápido de pipelines de vídeo-a-texto: sirve como componente ligero en pruebas de concepto antes de escalar a modelos mayores, gracias a su licencia Apache 2.0 y su reducido tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en precisión completa (fp32, ~540 MB), ~270 MB en fp16/bf16 y del orden de 80-150 MB en cuantizaciones de 4 bits (estimación a partir del número de parámetros; no documentada por el autor).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo con holgura, aunque el modelo está sobredimensionado para ellas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en GPUs integradas.
- También puede ejecutarse en CPU, dado su reducido tamaño.
- Opciones de despliegue: transformers (PyTorch), llama.cpp, Ollama y vLLM son opciones plausibles para un modelo de esta familia; el autor no documenta ninguna integración específica.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia muy baja y un throughput alto en hardware moderno, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| xero-video-assistant-135m | 134,5 M | no disponible | Apache 2.0 | Hugging Face | Ajuste especializado en video transcript Q&A |
| SmolLM2-135M-Instruct (modelo base) | 135 M | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo generalista de instrucciones; sin especialización en vídeo |
| SmolLM2-360M-Instruct | 360 M | no disponible en esta ficha | Apache 2.0 | Hugging Face | Alternativa de mayor tamaño de la misma familia, con más capacidad general |
| Qwen2.5-0.5B-Instruct | 500 M | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo ligero multilingüe de mayor tamaño; no especializado en vídeo |

La comparación directa con alternativas especializadas en video Q&A no está disponible en la información proporcionada. El modelo base SmolLM2-135M-Instruct es la referencia más inmediata, ya que este ajuste parte de él y añade el comportamiento de grounding y rechazo estricto.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Al ser un modelo de 135 millones de parámetros, su capacidad de razonamiento, conocimiento general y coherencia en conversaciones largas es limitada en comparación con modelos de mayor tamaño.
- Riesgo de alucinación: aunque está ajustado para rechazar preguntas fuera de contexto, no se han publicado evaluaciones que cuantifiquen la tasa de rechazo correcto ni de falsos positivos; el comportamiento de abstención puede fallar en transcripciones ambiguas o muy largas.
- No se documenta la longitud máxima de contexto soportada, lo que impide garantizar el procesamiento de transcripciones de vídeos largos.
- No se documentan sesgos conocidos ni la composición del dataset de ajuste, por lo que no es posible evaluar sesgos de género, raza o ideológicos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre la calidad del ajuste.
- El modelo tiene muy poca tracción en Hugging Face (24 descargas, 0 likes en el momento de la consulta), lo que sugiere ausencia de validación por parte de la comunidad.
- No se documentan integraciones con frameworks de despliegue ni plantillas de chat específicas más allá de las heredadas del modelo base.

## Enlaces

- [Hugging Face: devilloots/xero-video-assistant-135m](https://huggingface.co/devilloots/xero-video-assistant-135m)
- [Modelo base: HuggingFaceTB/SmolLM2-135M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
