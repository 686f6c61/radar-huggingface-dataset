# alexjack001/mt_slm_ctx_compress-3b-120k

## Resumen

El modelo `alexjack001/mt_slm_ctx_compress-3b-120k` es un ajuste fino especializado del modelo base `ibm-granite/granite-4.0-h-micro` de IBM, desarrollado por el usuario alexjack001 para participar en la arena `ctx_compress-3b-120k` de la plataforma Microtensor. Su tarea concreta es la compactación de sesiones de agentes de programación: recibe una sesión completa de un agente de codificación de hasta 120.000 tokens, representada canónicamente dentro de etiquetas `session`, y genera un resumen de compactación estructurado en nueve secciones que debe respetar un presupuesto de tokens determinado.

El modelo parte de la arquitectura híbrida GraniteMoEHybrid de IBM y ha sido podado estructuralmente desde su configuración original hasta los 1.996.019.456 parámetros (aproximadamente 2B), reduciendo la MLP compartida de 8192 a 3328 dimensiones, y posteriormente sometido a un ajuste fino completo. La atención de la capa 5 se mantiene intacta por razones de procedencia. El resultado es un modelo de aproximadamente 2B parámetros con una ventana de contexto de 120.000 tokens, pensado para ejecutarse en entornos con recursos limitados.

La relevancia de este modelo radica en su especialización extrema: no es un modelo de propósito general, sino una herramienta de un solo uso dentro de un pipeline de agentes. Su licencia `microtensor-submission` y el hecho de que solo tenga 16 descargas y 0 likes indican que se trata de un artefacto de competición más que de un modelo listo para producción general. Aun así, ilustra una tendencia interesante: modelos pequeños y podados que resuelven tareas muy concretas de gestión de contexto en agentes autónomos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoEHybrid (transformer híbrido con mezcla de expertos), podado estructuralmente |
| Parametros totales | 1.996.019.456 (aproximadamente 2B) |
| Parametros activos | no disponible (el modelo base es MoE; no se especifica el número de parámetros activos tras la poda) |
| Longitud de contexto | 120.000 tokens (según la arena `ctx_compress-3b-120k`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `microtensor-submission` (other), enlace a https://www.microtensor.cloud/terms |
| Formato de pesos | safetensors |
| Modelo base | ibm-granite/granite-4.0-h-micro |
| Tamaño del repositorio | 4.0 GB |
| Decodificación | greedy, máximo 3.072 tokens nuevos, parada en `<|end_of_text|>` |

## Arquitectura y entrenamiento

El modelo se construye sobre `ibm-granite/granite-4.0-h-micro`, una arquitectura híbrida de tipo GraniteMoEHybrid que combina capas de atención con capas de mezcla de expertos. El autor aplica una poda estructural que reduce la MLP compartida de 8192 a 3328 dimensiones, dejando el modelo en 1.996.019.456 parámetros, y conserva sin cambios la atención de la capa 5 como referencia de procedencia. Tras la poda, se realiza un ajuste fino completo sobre el modelo podado, no un simple fine-tuning de adaptadores.

El entrenamiento se organiza en varias etapas documentadas en el repositorio: `stage5`, `stage7`, `round1` y `round3`, según el archivo `training/recipe.json`. El autor proporciona además `training/data/sources.json` con la composición del dataset y `training/runs/*/metrics.jsonl` con las métricas de entrenamiento. No se especifica en la información disponible el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. La tarea de entrenamiento es la compactación de sesiones de agentes de codificación: dado un contexto de hasta 120.000 tokens, el modelo debe producir un resumen con nueve encabezados dentro de un presupuesto de tokens, usando decodificación greedy y un máximo de 3.072 tokens nuevos.

## Capacidades

- Compactación de sesiones de agentes de programación: lee una sesión completa renderizada canónicamente dentro de etiquetas `session` y genera un resumen estructurado en nueve secciones.
- Gestión de contexto largo: soporta entradas de hasta 120.000 tokens, lo que permite procesar sesiones de agente extensas sin truncar.
- Generación de resúmenes con presupuesto de tokens: el modelo está entrenado para respetar un límite de tokens en la salida (máximo 3.072 tokens nuevos).
- Especialización en dominios de codificación: el material de entrenamiento se centra en sesiones de agentes de programación, por lo que su vocabulario y estructura de salida están orientados a ese dominio.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (thinking mode).
- Capacidades multilingües: no disponibles según la información proporcionada.

## Casos de uso

- Compactación de contexto en agentes de codificación autónomos: el modelo se integra en un pipeline de agente para resumir sesiones largas (hasta 120.000 tokens) y liberar espacio en la ventana de contexto de un modelo principal, permitiendo conversaciones multi-turno prolongadas sin perder información clave.
- Gestión de memoria en asistentes de programación: en un IDE o CLI con agente, el modelo puede resumir el historial de una sesión de depuración o refactorización para que el modelo principal retome la tarea con un contexto compacto.
- Evaluación en la arena Microtensor: el modelo está diseñado específicamente para la tarea `ctx_compress-3b-120k`, por lo que su uso principal es la competición y comparación con otros modelos en esa arena.
- Generación de resúmenes estructurados de sesiones técnicas: dado un log de sesión de agente, produce un resumen con nueve encabezados que puede archivarse como documentación de una sesión de trabajo.
- Preprocesamiento para pipelines de recuperación: el resumen compactado puede indexarse o almacenarse como memoria a largo plazo de un agente, reduciendo el coste de almacenamiento y búsqueda.
- Despliegue en entornos con recursos limitados: con aproximadamente 2B parámetros y pesos en safetensors de 4 GB, el modelo puede ejecutarse en GPUs de consumo (por ejemplo, RTX 4090 con 24 GB) usando cuantización, aunque no se documentan los formatos de cuantización soportados.
- Prototipado de técnicas de poda y fine-tuning: el repositorio incluye recetas de entrenamiento y métricas, lo que lo convierte en un ejemplo reproducible para investigadores interesados en poda estructural de modelos híbridos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor proporciona métricas de entrenamiento en `training/runs/*/metrics.jsonl`, pero no se incluyen en la información proporcionada los valores numéricos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.996.019.456 parámetros y pesos en safetensors de 4.0 GB, la inferencia en FP16 requeriría aproximadamente 4 GB de VRAM solo para los pesos, más el coste de la caché KV para contextos de hasta 120.000 tokens, que puede ser elevado.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cabría en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB), así como en A100 o H100 para contextos largos.
- ¿Cabe en GPU de consumo? Sí, por tamaño de parámetros (aproximadamente 2B), aunque la ventana de 120.000 tokens puede requerir gestión cuidadosa de la memoria KV.
- Opciones de despliegue: no se documentan en la información disponible (no se confirma soporte para vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alexjack001/mt_slm_ctx_compress-3b-120k` | 1.996.019.456 | 120.000 tokens | `microtensor-submission` | Hugging Face (16 descargas) |
| `ibm-granite/granite-4.0-h-micro` (modelo base) | no disponible en la información | no disponible en la información | no disponible en la información | Hugging Face (IBM) |
| Otros modelos de la arena `ctx_compress-3b-120k` | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (compactación de sesiones de agente) ni de sus resultados en la arena. La comparación con el modelo base es limitada porque no se proporcionan sus especificaciones completas.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado únicamente para la tarea de compactación de sesiones de agentes de codificación; su rendimiento en tareas generales de generación de texto, razonamiento o código no está documentado y probablemente sea limitado tras la poda y el fine-tuning especializado.
- Licencia restrictiva: la licencia `microtensor-submission` remite a los términos de Microtensor (https://www.microtensor.cloud/terms), que no se detallan en la información disponible. Es imprescindible revisar dichos términos antes de cualquier uso comercial.
- Riesgo de alucinación: como todo modelo generativo, puede inventar contenido en los resúmenes, especialmente en sesiones largas o con información ambigua. No se documentan mecanismos de verificación.
- Idiomas: no se especifican los idiomas soportados; el entrenamiento parece centrado en sesiones de codificación, probablemente en inglés.
- Contexto largo: aunque soporta hasta 120.000 tokens, el coste de memoria KV y la posible degradación en el extremo de la ventana no están documentados.
- Procedencia y reproducibilidad: el autor indica que la atención de la capa 5 se mantiene sin cambios por razones de procedencia, pero no se detalla el impacto de la poda en la calidad final.
- Madurez: con 16 descargas y 0 likes, es un artefacto de competición reciente (creado en diciembre de 2026) sin validación externa conocida.
- No se documentan formatos de cuantización ni herramientas de despliegue soportadas, lo que dificulta su integración en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alexjack001/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia Microtensor: https://www.microtensor.cloud/terms
- Repositorio de entrenamiento (referenciado en la model card): `training/recipe.json`, `training/data/sources.json`, `training/runs/*/metrics.jsonl` (dentro del repositorio de Hugging Face)
