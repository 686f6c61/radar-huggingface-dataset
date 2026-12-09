# error-404-userNotFound/neurosama_oss

## Resumen

Neurosama OSS es un ajuste fino (fine-tune) del modelo Gemma 4 12B IT de Google DeepMind, publicado por el usuario error-404-userNotFound en Hugging Face. El modelo está orientado a interacción conversacional y se distribuye cuantizado a 4 bits en formato MLX, lo que lo hace específicamente utilizable en hardware Apple Silicon. Su relevancia es limitada: se trata de un trabajo en curso (la propia model card indica "Work in progress") con 27 descargas y sin métricas publicadas.

El modelo parte de una base de 12B parámetros (11.959.730.224 según los pesos en safetensors) y se ha entrenado sobre un dataset propio del mismo autor (`error-404-userNotFound/neurosama_oss_dataset`) mediante un adaptador denominado "Phase 21" que se ha fusionado en los shards de pesos originales de MLX. La arquitectura subyacente es `gemma4_unified`, la familia Gemma 4 de Google, aunque la información pública no detalla la arquitectura interna.

La licencia declarada es Apache 2.0, heredada del modelo base, lo que permite uso comercial. No obstante, la ausencia de benchmarks, de documentación técnica y de una model card completa hace que su evaluación rigurosa sea, por ahora, imposible más allá de los datos estructurales básicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (familia Gemma 4) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (cuantizacion MLX) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Gemma 4 12B IT de Google DeepMind. La model card indica que se ha entrenado un adaptador (denominado "Phase 21") que posteriormente se ha fusionado en los shards de pesos MLX originales y se han reempaquetado. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La única información sobre datos es la referencia al dataset propio `error-404-userNotFound/neurosama_oss_dataset`, sin detalles públicos sobre su contenido o tamaño.

La arquitectura concreta (`gemma4_unified`) no se describe en la información disponible: no se confirma si es un transformer denso, un MoE o una arquitectura híbrida, ni se detallan innovaciones técnicas como atención lineal o decodificación especulativa. El modelo se distribuye cuantizado a 4 bits en formato MLX, lo que implica que la inferencia está pensada para ejecutarse con MLX-VLM en Apple Silicon.

## Capacidades

- Generación de texto conversacional: el fine-tune está orientado explícitamente a interacción conversacional según la model card.
- Herencia de capacidades del modelo base Gemma 4 12B IT: se presume razonamiento, código y matemáticas, aunque no se documentan explícitamente en la información disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Prototipado de asistentes conversacionales en Mac: el modelo puede cargarse con MLX-VLM en Apple Silicon y usarse para experimentar con diálogo multi-turno en local, sin depender de servicios en la nube.
- Evaluación de fine-tunes sobre Gemma 4: sirve como caso de estudio para investigadores que quieran analizar cómo se comporta un adaptador fusionado sobre la base Gemma 4 12B IT en tareas conversacionales.
- Desarrollo de aplicaciones de escritorio para macOS: al estar en formato MLX 4-bit, puede integrarse en apps nativas de Apple Silicon que requieran un modelo de ~12B parámetros con huella de memoria reducida.
- Investigación sobre cuantización 4-bit en MLX: útil para medir la pérdida de calidad de un fine-tune conversacional tras cuantizar a 4 bits en comparación con el modelo base.
- Generación de respuestas en inglés para chatbots de nicho: dado que solo declara soporte de inglés, es adecuado para asistentes conversacionales en ese idioma en entornos controlados.
- Base para nuevos fine-tunes comunitarios: al ser Apache 2.0 y estar disponible en safetensors, puede servir como punto de partida para ajustes posteriores por parte de la comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al estar cuantizado a 4 bits y pesar 6,8 GB el repositorio, se estima un uso de memoria en torno a 7-8 GB para los pesos, más overhead de activaciones y KV cache (no confirmado oficialmente).
- GPU recomendadas: el modelo está empaquetado para MLX, por lo que el hardware objetivo son chips Apple Silicon (series M1, M2, M3, M4 y superiores). No se documenta soporte para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 16 GB de memoria unificada (estimación; no confirmado por el autor).
- Opciones de despliegue: MLX-VLM con soporte para `gemma4_unified` (requisito explícito de la model card). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Neurosama OSS (este) | ~12B | no disponible | Apache 2.0 | safetensors MLX 4-bit | Fine-tune conversacional, solo inglés, sin benchmarks |
| google/gemma-4-12B-it | ~12B | no disponible | Apache 2.0 | safetensors | Modelo base oficial, con documentación y evaluación de Google |
| Fine-tunes comunitarios de Gemma 4 | variable | variable | variable | safetensors/GGUF | Depende de cada autor; este carece de métricas publicadas |

No se dispone de información suficiente para comparar rendimiento numérico con alternativas, ya que no hay benchmarks publicados de este modelo.

## Limitaciones y advertencias

- Modelo en estado "Work in progress": la model card advierte explícitamente de que se actualizará, por lo que su comportamiento puede cambiar y no es estable para producción.
- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni ninguna otra métrica que permita evaluar su calidad frente al modelo base.
- Solo inglés: el campo `language` declara únicamente `en`, lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin evaluación específica no puede cuantificarse.
- Sesgos: no documentados; al derivar de Gemma 4 y de un dataset propio no descrito, los sesgos son desconocidos.
- Restricciones de plataforma: el formato MLX limita su uso a Apple Silicon; no es directamente desplegable en infraestructura NVIDIA sin conversión.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Reputación del autor: cuenta con 27 descargas y 0 likes, sin historial verificable de modelos previos, lo que reduce la confianza en la calidad del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/error-404-userNotFound/neurosama_oss
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/error-404-userNotFound/neurosama_oss_dataset
- Repositorio MLX-VLM: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
