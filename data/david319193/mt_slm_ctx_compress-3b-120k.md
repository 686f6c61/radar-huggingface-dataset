# David319193/mt_slm_ctx_compress-3b-120k

## Resumen

`mt_slm_ctx_compress-3b-120k` es un modelo de lenguaje de 3.191.396.096 parámetros (aproximadamente 3,2 mil millones) desarrollado por el usuario David319193 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino mediante LoRA SFT del modelo base `ibm-granite/granite-4.0-h-micro` de IBM, especializado en una tarea muy concreta: la compactación de contexto de sesiones largas de agentes de programación en un resumen estructurado de nueve encabezados.

El problema que aborda es el de la gestión de ventanas de contexto en pipelines de agentes de código: cuando una sesión de agente acumula muchos turnos, el historial completo excede la ventana del modelo y es necesario condensarlo sin perder hechos verificables (identificadores, respuestas a sondas, líneas de código relevantes). Este modelo se entrena específicamente para producir ese resumen compacto en un formato fijo, lo que lo hace útil como componente de un sistema mayor de memoria o compresión de contexto.

La relevancia del modelo es acotada pero clara: no es un modelo de propósito general, sino una pieza de infraestructura para agentes. Su tamaño de 3,2 B parámetros y su arquitectura heredada del Granite 4.0 H Micro (etiquetada como `granitemoehybrid`) lo sitúan en el rango de modelos desplegables en hardware de consumo, lo que facilita su integración como paso de preprocesado en pipelines de agentes sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (hereda la del modelo base ibm-granite/granite-4.0-h-micro) |
| Parametros totales | 3.191.396.096 (3,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la etiqueta del nombre "120k" sugiere 120 000 tokens, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 tras el merge) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `granitemoehybrid` del `ibm-granite/granite-4.0-h-micro`, un diseño híbrido que combina capas de atención con capas de estado (MoE híbrido según la nomenclatura de IBM). El ajuste fino se realizó mediante LoRA SFT sobre el modelo base, con un merge posterior a bf16, lo que produce un checkpoint denso de 3,2 B parámetros en safetensors.

El entrenamiento se realizó sobre 873 objetivos generados por un profesor: resúmenes producidos por `Qwen3-30B-A3B-Instruct-2507-FP8` sobre sesiones de entrenamiento, enriquecidos con los hechos etiquetados del dataset y las respuestas a sondas copiadas de la propia sesión. Además, se eliminaron las líneas que nombraban identificadores ausentes en la sesión y se reescribió cada lista como una lista numerada y contada con un máximo de 12 entradas. El objetivo es que el modelo aprenda a producir el resumen de nueve encabezados que usa el "arena" (el sistema de agentes del autor) para compactar sesiones largas de programación. El registro de entrenamiento (receta, data card, fuentes, scripts y métricas por etapa) se publica en el directorio `training/` del repositorio.

## Capacidades

- Compactación de contexto: genera un resumen estructurado en nueve encabezados a partir de una sesión larga de agente de programación.
- Preservación de hechos verificables: el entrenamiento incluye hechos etiquetados y respuestas a sondas, por lo que el modelo está optimizado para retener identificadores y datos concretos de la sesión.
- Formato controlado: produce listas numeradas y contadas con un máximo de 12 entradas por lista.
- Generación de texto y resumen: capacidad general heredada del modelo base Granite 4.0 H Micro.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no está documentado como capacidad del modelo en sí; su rol es como componente de compactación dentro de un sistema de agentes.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Compactación de historial en agentes de código: el modelo recibe una sesión larga de un agente de programación y devuelve un resumen de nueve encabezados que se inyecta como memoria condensada en el siguiente turno, permitiendo continuar la sesión sin superar la ventana de contexto del modelo principal.
- Memoria a largo plazo en asistentes de IDE: integrado como paso de preprocesado, condensa el historial de edición de un proyecto para que el asistente recuerde decisiones, identificadores y respuestas previas sin arrastrar todo el transcript.
- Pipeline de resumen para auditoría de sesiones: al producir un formato fijo y numerado, facilita la revisión humana o automática de qué se hizo en una sesión de agente y qué hechos se conservaron.
- Compresión de contexto en sistemas multi-agente: cada subagente puede delegar la compactación de su propio historial a este modelo antes de pasar el testigo, reduciendo el coste de tokens en el modelo orquestador.
- Entrenamiento y evaluación de memorias de agentes: al ser un modelo pequeño y con receta pública (LoRA SFT sobre 873 objetivos), sirve como línea base reproducible para investigar técnicas de compactación de contexto.
- Despliegue local en entornos con requisitos de privacidad: al ser Apache 2.0 y de 3,2 B parámetros, puede ejecutarse en hardware propio sin enviar sesiones de código a APIs externas.
- Generación de resúmenes técnicos estructurados: más allá del dominio de agentes, el formato de listas contadas y numeradas puede reutilizarse para resumir documentación técnica o incidencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo referencia métricas por etapa en el directorio `training/` del repositorio, sin cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 6,4 GB solo para pesos (3,2 B × 2 bytes), más overhead de activaciones y KV cache; en cuantización de 8 bits, en torno a 3,2 GB; en 4 bits, alrededor de 1,6-2 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con concurrencia; RTX 4090 o RTX 3090 para inferencia individual en bf16.
- GPU de consumo: cabe en GPUs de consumo con 8 GB o más en cuantización de 8 bits, y en GPUs de 6-8 GB en 4 bits; en bf16 requiere al menos 8-10 GB libres.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (previa conversión a GGUF, no incluida en el repo), y transformers con safetensors para inferencia directa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,2 B | no disponible | Compactación de contexto de agentes | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | ~3 B (micro) | no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Instruct-2507-FP8 (profesor) | 30 B totales (MoE) | no disponible | Propósito general | no disponible | Hugging Face |

La comparación con el modelo base es la más directa: este checkpoint es un fine-tune del Granite 4.0 H Micro, por lo que comparte arquitectura y tamaño, pero está especializado en la tarea de compactación. Frente al profesor Qwen3-30B-A3B, el modelo es aproximadamente diez veces menor en parámetros totales, lo que justifica su uso como componente ligero en pipelines donde el profesor sería demasiado costoso de ejecutar por sesión.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para producir el resumen de nueve encabezados del "arena" del autor; fuera de ese formato su rendimiento como modelo general no está garantizado.
- Riesgo de alucinación: aunque el entrenamiento elimina líneas con identificadores ausentes y copia respuestas a sondas de la sesión, no hay garantía de que el resumen no introduzca hechos no presentes en el contexto original.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no se documentan idiomas soportados ni longitud de contexto efectiva; la etiqueta "120k" del nombre no está confirmada en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Granite 4.0 H Micro de IBM y de los datos de entrenamiento (resúmenes generados por Qwen3), cuya procedencia y licencia no se detallan.
- Madurez: el repositorio tiene 10 descargas y 0 likes, creado en noviembre de 2026; no hay evidencia de uso en producción ni evaluaciones independientes.
- Dependencia del pipeline: su utilidad real depende de que el sistema de agentes consuma exactamente el formato de nueve encabezados y listas numeradas que produce.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/David319193/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Modelo profesor (referencia): https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
