# ExclusiveMovies/DeepSeek-R1-Distill-Qwen-32B-corrected-20261213

## Resumen

DeepSeek-R1-Distill-Qwen-32B-corrected-20261213 es un espejo del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-32B (revisión `711ad2ea`, del 24 de febrero de 2025), publicado por el usuario ExclusiveMovies el 13 de diciembre de 2026. Se trata de un modelo denso de razonamiento de 32.763.876.352 parámetros, obtenido por destilación de DeepSeek-R1 sobre la base Qwen2.5-32B. Según la propia model card, todos los pesos, el índice de safetensors (771 tensores) y el tokenizador son idénticos byte a byte al repositorio original; tan solo difieren el README, el archivo `.gitattributes` y la figura de benchmarks. El sufijo "corrected" del nombre no corresponde a ninguna corrección efectiva: se conserva únicamente para no romper referencias existentes.

El modelo resuelve tareas de razonamiento complejo (matemáticas, código, lógica multi-paso) mediante cadenas de pensamiento largas aprendidas por destilación de un modelo entrenado con aprendizaje por refuerzo a gran escala. Su relevancia radica en que ofrece un rendimiento cercano a o1-mini dentro de la categoría de modelos densos de ~32B, lo que permite desplegarlo en una sola GPU de gama alta o en configuraciones multi-GPU de consumo, algo inviable con los modelos MoE de cientos de miles de millones de parámetros.

La licencia declarada en el repositorio es `proprietary-exclusive-movies-ltd` (etiquetada como "other"), si bien la propia tarjeta advierte de que dicha licencia no se aplica a los pesos, que conservan la licencia del modelo original DeepSeek-R1 (MIT según el repositorio de DeepSeek).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, decoder-only) con razonamiento en cadena de pensamiento |
| Parámetros totales | 32.763.876.352 (~32,8B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | `proprietary-exclusive-movies-ltd` (metadatos del Hub; la model card indica que la licencia del espejo no se aplica a los pesos, que son del modelo original DeepSeek-R1, MIT) |
| Formato de pesos | safetensors (8 shards, índice de 771 tensores) |

## Arquitectura y entrenamiento

El modelo es un transformer denso del linaje Qwen2 (etiqueta `qwen2` en el Hub) de 32,8B de parámetros, destilado a partir de DeepSeek-R1. En el pipeline original de DeepSeek-R1, el modelo base se entrena con dos fases de ajuste supervisado (SFT) y dos fases de aprendizaje por refuerzo (RL) encaminadas a descubrir mejores patrones de razonamiento y alinear con preferencias humanas. La versión destilada transfiere esas capacidades de razonamiento sobre una arquitectura Qwen2 densa, manteniendo el formato de cadena de pensamiento con etiquetas think.

La model card original documenta que los destilados se entrenan sobre la base de Llama y Qwen. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni los detalles exactos del proceso de destilación. El repositorio espejo no introduce ningún cambio técnico respecto a upstream: los ocho shards de pesos, el índice y el tokenizador son idénticos byte a byte a la revisión `711ad2ea`. Se eliminó un shard duplicado mal nombrado (shard 8 con un cero ausente en el nombre) que no aparecía en el índice y cuya suma SHA-256 coincidía con el shard canónico.

## Capacidades

- Generación de texto conversacional y razonamiento explícito mediante cadenas de pensamiento (etiquetas think).
- Razonamiento matemático y resolución de problemas de varios pasos.
- Generación y análisis de código.
- Razonamiento lógico y tareas de verificación/reflexión (autoverificación y revisión de respuestas).
- Soporte de conversación multi-turno en formato chat (pipeline `text-generation`, tag `conversational`).
- Compatible con `text-generation-inference` y endpoints tipo API (`endpoints_compatible`).
- Capacidades adicionales de tool calling, agentes o multimodalidad: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia matemática y educativa: el modelo puede generar demostraciones paso a paso y cadenas de razonamiento largas, útil en tutores automáticos de matemáticas de bachillerato o universidad donde se requiere justificar cada paso.
- Generación y revisión de código: apto para completar funciones, explicar errores y proponer refactorizaciones, aprovechando su rendimiento en benchmarks de código documentado por DeepSeek.
- Automatización de análisis lógico y auditoría de argumentos: en pipelines de revisión de documentos técnicos donde se necesita razonamiento verificable (con trazas de pensamiento inspeccionables).
- Investigación en IA open source: como baseline denso de razonamiento de 32B para estudios comparativos con modelos MoE o cadenas de razonamiento, en entornos de una sola GPU o multi-GPU de consumo.
- Despliegue propio en entornos con requisitos de privacidad: al ejecutarse localmente (por ejemplo con TGI o vLLM) permite procesar datos sensibles sin salida a la nube, con la ventaja de que los pesos son de licencia MIT heredada del upstream.
- Evaluación y benchmarking de infraestructura: por su tamaño (8 shards, ~65,5 GB en el repositorio) sirve como carga representativa para validar despliegues de LLM en producción con cuantización o tensor parallelism.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card hace referencia a una figura (`figures/benchmark.jpg`) y afirma que DeepSeek-R1-Distill-Qwen-32B supera a OpenAI-o1-mini en varios benchmarks y alcanza resultados estado del arte en la categoría de modelos densos, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada en bf16/fp16 con pesos completos: ~65,5 GB solo de pesos, lo que exige al menos 80 GB de VRAM o activar tensor parallelism en dos GPUs.
- GPU recomendadas: una GPU de 80 GB (H100, A100 80GB) o dos GPU de 48 GB / 24 GB con tensor parallelism; con cuantización de 4 bits la huella se reduce a aproximadamente 16-20 GB, cabiendo en una RTX 4090 (24 GB) o una L40S (48 GB).
- Cabe en GPU de consumo (RTX 4090, RTX 3090) únicamente con cuantización agresiva (4/8 bits), no disponible en este repositorio en formato GGUF.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y vLLM (tags `transformers`, `text-generation-inference`, `endpoints_compatible`); llama.cpp u Ollama requerirían cuantizar los pesos a GGUF por cuenta propia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Razón de comparación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-32B-corrected-20261213 (este) | 32,8B densos | No disponible | — | Metadatos: propietaria; pesos upstream: MIT | Hub (espejo) |
| DeepSeek-R1-Distill-Qwen-32B (upstream) | 32,8B densos | No disponible | Repositorio original del que este es espejo exacto | MIT | Hub |
| Modelos de la familia destilada: DeepSeek-R1-Distill-Llama-70B | No disponible en la información | No disponible | Alternativa densa de mayor tamaño del mismo pipeline de destilación | No disponible en la información | Hub (citado en la model card como parte de la familia) |
| OpenAI-o1-mini | No disponible (cerrado) | No disponible | Referencia cerrada contra la que DeepSeek afirma mejoras en benchmarks | Propietaria | Servicio cerrado |

## Limitaciones y advertencias

- Riesgo de alucinación propio de los modelos de razonamiento: las cadenas de pensamiento pueden generar pasos incorrectos o repetitivos; DeepSeek documenta que los modelos de la familia R1 pueden entrar en repeticiones interminables, tener poca legibilidad o mezclar idiomas (problemas descritos para R1-Zero y mitigados parcialmente en R1).
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni rendimiento fuera de tareas de razonamiento.
- La licencia declarada en el Hub es propietaria (`proprietary-exclusive-movies-ltd`); aunque la card aclara que esa licencia no se aplica a los pesos (los pesos conservan la licencia del upstream, MIT), el uso comercial debe verificarse contra el repositorio original de DeepSeek-R1 antes de producción.
- El sufijo "corrected" del nombre es engañoso: no hay corrección alguna respecto a upstream; cualquier pipeline que dependa de esa promesa debe saberlo.
- El repositorio ha sufrido modificaciones recientes (eliminación de un shard duplicado el 20 de diciembre de 2026), por lo que conviene fijar la revisión en despliegues reproducibles.
- La ventana de contexto no se especifica en la información disponible; no asumir valores no documentados.
- El tamaño del repo (65,5 GB) y la ausencia de variantes cuantizadas en este repo encarecen el despliegue en hardware de consumo sin pasos adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ExclusiveMovies/DeepSeek-R1-Distill-Qwen-32B-corrected-20261213
- Repositorio original (upstream): https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Organización DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Repositorio DeepSeek-R1 (código y licencia MIT): https://github.com/deepseek-ai/DeepSeek-R1
- Paper DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1/blob/main/DeepSeek_R1.pdf
- Homepage de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Discord de DeepSeek AI: https://discord.gg/Tc7c45Zzu5
- Twitter/X de DeepSeek AI: https://twitter.com/deepseek_ai
