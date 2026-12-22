# jongstra/Muse-Glimmer-1.5-30B-Uncensored-QAD-Q4-MLX

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-QAD-Q4-MLX es una conversión cuantizada en 4 bits (formato MLX, orientada a Apple Silicon) del modelo multimodal Muse Glimmer 1.5 de 30B, con la edición direccional «OpenUncensored» fusionada en los pesos del lenguaje. Lo publica el usuario jongstra sobre la conversión vision-capable de Shiftedx, que a su vez parte del checkpoint oficial QAD INT4 de Meta. El resultado es un checkpoint image-text-to-text listo para ejecutarse en oMLX/mlx-vlm sin adaptadores adicionales.

El modelo resuelve dos necesidades concretas: ejecutar un VLM de 30B en hardware Apple con cuantización de 4 bits (QAD, quantization-aware distillation) y disponer de una variante con los filtros de rechazo atenuados para casos de uso que requieren respuestas sin negativas sistemáticas. Es relevante ahora porque incluye soporte de niveles de razonamiento (`low`, `medium`, `high`, `xhigh`, con `xhigh` por defecto) y compatibilidad con decodificación especulativa DFlash2 mediante un asistente de 4 bits separado, que según el autor eleva la generación de 35,1 a 62,1 tokens/s en un Mac Studio M2 Ultra.

El repo ocupa 18,2 GB y los pesos del modelo principal, 16,53 GB. La ficha se basa únicamente en la información disponible en Hugging Face; los datos no publicados se marcan como «no disponible».

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (VLM de tipo transformer, conversión MLX de Muse Glimmer 1.5) |
| Parámetros totales | 30B (según el nombre del checkpoint; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (se menciona un límite de 65.536 tokens en una prueba de generación) |
| Tipos de cuantización | INT4 (QAD, 4 bits), con activaciones FP16 opcionales en runtime |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Librería | mlx (mlx-vlm / oMLX) |
| Pipeline | image-text-to-text |
| Modelo base | Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX y OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored |
| Tamaño del repo | 18,2 GB (pesos del modelo: 16,53 GB) |
| Descargas / likes | 2.952 / 3 |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna (número de capas, atención, tipo de encoder visual) ni sobre el entrenamiento original de Muse Glimmer 1.5 en la información proporcionada. Lo que sí consta es el proceso de construcción de este checkpoint: parte de la conversión MLX con visión de Shiftedx, derivada del checkpoint oficial QAD INT4 de Meta, y sobre esos pesos de lenguaje se aplica la edición direccional «OpenUncensored», que modifica el comportamiento de rechazo sin necesidad de adaptadores LoRA.

La cuantización QAD (quantization-aware distillation) es la innovación técnica principal del checkpoint base: entrena los pesos para que la versión de 4 bits conserve el rendimiento del modelo original. A esto se añade el soporte de decodificación especulativa DFlash2 en oMLX 0.8.7, que requiere descargar por separado un asistente draft de 4 bits (1,71 GB) y activarlo en la configuración del modelo. El autor recomienda FP16 para activaciones en M1/M2 y dejar BF16 en otro hardware.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imagen y texto (pipeline image-text-to-text, con visión integrada en los pesos).
- Razonamiento configurable en cuatro niveles: `low`, `medium`, `high` y `xhigh` (por defecto), seleccionables por petición mediante `chat_template_kwargs.reasoning_effort`.
- Generación de código: el autor reporta pruebas con problemas de programación difíciles, evaluación multi-turno de nueve etapas y escenarios de herramientas simulados.
- Uso de herramientas (tool calling): se mencionan «tres escenarios de herramientas simulados» superados en las pruebas del autor.
- Capacidad de agente y razonamiento multi-paso: las pruebas multi-turno de nueve etapas así lo indican.
- Modo «uncensored»: edición direccional que reduce los rechazos del modelo original.
- Decodificación especulativa DFlash2 con asistente draft de 4 bits.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de programación local en Mac: con `xhigh` como nivel por defecto y DFlash2 activado, el modelo puede resolver problemas de código complejos en un Mac Studio M2 Ultra; el autor reporta 8 de 8 intentos superados en cuatro problemas difíciles.
- Edición de código rutinaria con baja latencia: usar `high` en lugar de `xhigh` acelera las tareas sencillas (30 min frente a 34 min 47 s en la carga de evaluación del autor), adecuado para iteraciones rápidas en un IDE.
- Análisis de imágenes en local sin nube: al ser un VLM image-text-to-text con visión, permite describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas sin enviar datos a servicios externos.
- Agentes con uso de herramientas: los escenarios de tool calling simulados que supera el modelo lo hacen apto para pipelines de agente que consultan APIs o ejecutan acciones encadenadas.
- Atención al cliente o chat multi-turno en dispositivo: conversaciones largas (hasta el límite observado de 65.536 tokens) con el modelo ejecutándose íntegramente en Apple Silicon.
- Investigación sobre alineación y censura: la variante «uncensored» permite estudiar el comportamiento del modelo sin los filtros de rechazo, útil para análisis comparativos de seguridad.
- Evaluación de cuantización QAD: como referencia práctica para medir la pérdida de calidad de INT4 frente al modelo original en tareas de código y visión.

## Benchmarks y rendimiento

El autor publica resultados propios en un Mac Studio M2 Ultra con oMLX 0.8.7. No son benchmarks estándar (MMLU, HumanEval, GSM8K) y la muestra es pequeña y seleccionada deliberadamente.

| Prueba | Resultado |
|---|---|
| Evaluación multi-turno de código (9 etapas) | `high` y `xhigh` superan las 9 etapas |
| 7 peticiones de código independientes | superadas con `high` y `xhigh` |
| 3 escenarios de herramientas simulados | superados con `high` y `xhigh` |
| Tiempo total de esa carga (`high`) | 30 min |
| Tiempo total de esa carga (`xhigh`) | 34 min 47 s |
| 4 problemas difíciles, 2 intentos cada uno (`xhigh`) | 8/8 superados en 1 h 37 min |
| 4 problemas difíciles, 2 intentos cada uno (`high`) | 4/8 superados en 1 h 52 min |

Velocidad de generación (prueba separada sobre el Q4 original sin editar, 256 tokens fijos, 3 ejecuciones):

| Configuración | Prompt corto | Prompt de 4.031 tokens |
|---|---|---|
| Sin DFlash2 | 35,1 tokens/s | 33,5 tokens/s |
| Con DFlash2 y FP16 | 62,1 tokens/s | 43,8 tokens/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos del modelo principal ocupan 16,53 GB en disco; el asistente DFlash2 añade 1,71 GB. La memoria necesaria en ejecución será superior a esos 16,53 GB por el contexto y las activaciones, pero no se publica una cifra exacta.
- Hardware objetivo: Apple Silicon (tags `apple-silicon`, `mlx`). El autor reporta pruebas en Mac Studio M2 Ultra; también menciona M1 y M2 con FP16 en activaciones.
- GPU consumer: no disponible para CUDA; el formato MLX no es directamente ejecutable en GPU NVIDIA.
- Opciones de despliegue: oMLX 0.8.7 (con DFlash2 opcional), mlx-vlm. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 35,1–62,1 tokens/s en prompt corto y 33,5–43,8 tokens/s en prompt de 4.031 tokens según DFlash2, medidos en M2 Ultra.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparativa se limita a características verificables.

| Modelo | Parámetros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| jongstra/Muse-Glimmer-1.5-30B-Uncensored-QAD-Q4-MLX | 30B (no verificado) | no disponible | Apache 2.0 | MLX INT4, Apple Silicon |
| Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX | 30B (no verificado) | no disponible | no disponible | MLX INT4, Apple Silicon |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B (no verificado) | no disponible | no disponible | no disponible |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B (no verificado) | no disponible | no disponible | INT4 (checkpoint oficial) |

## Limitaciones y advertencias

- El propio autor marca el modelo como «experimental» en los tags.
- La edición «uncensored» reduce los rechazos, lo que puede aumentar la probabilidad de contenido inapropiado o de respuestas a peticiones dañinas; requiere revisión y políticas de uso en producción.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad factual; en tareas de código el autor observa un intento de `high` que consumió casi media hora y alcanzó el límite de 65.536 tokens sin devolver código.
- Los benchmarks son internos, con muestra pequeña y problemas seleccionados deliberadamente; no son extrapolables a cargas generales.
- El soporte de idiomas no está documentado; no se garantiza calidad fuera del inglés.
- Restricción de plataforma: los pesos están en formato MLX y requieren Apple Silicon; no hay conversión GGUF ni soporte CUDA documentado.
- La licencia Apache 2.0 figura en el repo, pero no se aclara si cubre también los pesos derivados del modelo base de Meta ni las implicaciones de la edición «uncensored».
- DFlash2 requiere descargar un asistente separado y configurarlo manualmente; sin él el modelo funciona, pero con menor throughput.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/jongstra/Muse-Glimmer-1.5-30B-Uncensored-QAD-Q4-MLX
- Modelo base (conversión MLX con visión): https://huggingface.co/Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX
- Modelo base (edición uncensored): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Checkpoint oficial QAD INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Asistente DFlash2 4-bit: https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit
- Resultados de benchmarks del autor: BENCHMARKS.md (dentro del repo)
- Configuración de oMLX: omlx-settings.json (dentro del repo)
