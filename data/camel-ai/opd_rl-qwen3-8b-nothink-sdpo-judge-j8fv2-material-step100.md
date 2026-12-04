# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j8fv2-material-step100

## Resumen

El modelo `opd_rl-qwen3-8b-nothink-sdpo-judge-j8fv2-material-step100` es un checkpoint de investigación publicado por el equipo de camel-ai dentro del proyecto opd_rl. Se trata de un ajuste fino del modelo base Qwen/Qwen3-8B mediante una variante de aprendizaje por refuerzo denominada SDPO (self-distillation policy optimization), implementada sobre un fork de verl del repositorio lasgroup/SDPO. El checkpoint corresponde al paso 100 de entrenamiento sobre un conjunto de datos identificado como "material", con el modo de razonamiento (thinking) desactivado.

El modelo se distribuye en formato bruto de shards FSDP de verl (`model_world_size_4_rank_*.pt`), no convertido a formato Hugging Face, y no ha sido evaluado en el protocolo cross-domain del proyecto opd_rl. Por tanto, debe considerarse un artefacto de investigación reproducible más que un modelo listo para producción. Su interés radica en documentar el proceso de entrenamiento con SDPO y la variante "judge" (SDPO con máscara de tokens basada en un modelo juez) sobre un modelo denso de 8.000 millones de parámetros.

La relevancia actual es metodológica: permite a investigadores reproducir y comparar configuraciones de RL (SDPO frente a GRPO, con y sin máscara de juez) sobre una base conocida como Qwen3-8B, con licencia Apache 2.0 y un tamaño de repositorio de 32,8 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parámetros totales | 8.000 millones (modelo base Qwen3-8B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa respuestas de hasta 8.192 tokens) |
| Tipos de cuantización | no disponible (checkpoint en formato bruto FSDP, sin versiones GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards FSDP de verl (`model_world_size_4_rank_*.pt`), requiere conversión a Hugging Face |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer densa de Qwen3-8B, sin modificaciones estructurales conocidas. El entrenamiento se realiza con SDPO (self-distillation policy optimization), una variante de optimización por política con autodestilización, sobre un fork de verl del repositorio lasgroup/SDPO. La configuración concreta de este checkpoint incluye el modo thinking desactivado, respuestas de hasta 8.192 tokens y 32 preguntas con 8 rollouts por paso. La variante "judge" indica que se aplica una máscara de tokens basada en un modelo juez durante el cálculo de la pérdida de SDPO.

El checkpoint corresponde al paso global 100 del conjunto de datos "material" (ruta de origen `sciknoweval/material/sdpo-j8fv2-material-100-qwen3-8b/global_step_100`). No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO. Los detalles exactos de la configuración del juez, SRPO y OPD se encuentran en los scripts de trabajo del autor (xinhua), que no están incluidos en este registro. El modelo no ha sido evaluado en el protocolo cross-domain de opd_rl.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3-8B.
- Modo thinking desactivado en este checkpoint (no genera cadenas de razonamiento explícitas).
- Entrenado con SDPO con máscara de juez, orientado a tareas de conocimiento científico ("material").
- Soporte de tool calling y function calling: no confirmado en la información disponible (depende del modelo base).
- Capacidades de agente y razonamiento multi-paso: no confirmadas en este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Investigación en RL para LLM: servir como checkpoint intermedio reproducible para estudiar la evolución del entrenamiento con SDPO y máscara de juez sobre Qwen3-8B, comparando el paso 100 con otros pasos de la misma serie.
- Reproducción de experimentos de autodestilización: permite a grupos de investigación replicar la configuración "judge" y analizar su efecto frente a variantes GRPO o SRPO.
- Evaluación de metodologías de RL: útil como punto de partida para medir la influencia de la máscara de juez en la calidad de las respuestas generadas en dominios científicos.
- Estudio de dominios científicos: el dataset "material" sugiere un enfoque en conocimiento de materiales; puede emplearse para analizar cómo el ajuste RL afecta a respuestas técnicas en ese dominio.
- Base para ajuste posterior: al estar bajo licencia Apache 2.0, puede servir como inicialización para experimentos propios de fine-tuning o RL, previa conversión a formato Hugging Face.
- Análisis de artefactos de entrenamiento: útil para estudiar el formato de shards FSDP de verl y validar pipelines de conversión y merging de checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El propio autor indica que estos checkpoints no han sido evaluados en el protocolo cross-domain de opd_rl.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: unos 8-9 GB; en 4 bits: unos 5-6 GB (estimaciones para el modelo base Qwen3-8B, no verificadas para este checkpoint).
- GPU recomendadas para entrenamiento o merging: A100 80 GB o H100; el proceso de conversión de shards FSDP requiere unos 40 GB de RAM según la model card.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 para inferencia; en GPUs de 8-12 GB requeriría cuantización, que no está publicada para este checkpoint.
- Opciones de despliegue: no hay versiones GGUF, Ollama ni TGI publicadas; sería necesario convertir primero con `verl.model_merger` a formato Hugging Face y después aplicar vLLM, llama.cpp o similar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Evaluación |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-sdpo-judge (este) | 8.000 M | no disponible | Apache 2.0 | FSDP bruto | No evaluado |
| Qwen/Qwen3-8B (base) | 8.000 M | no disponible en esta ficha | Apache 2.0 | safetensors | Evaluado por el autor original |
| Otros checkpoints opd_rl convertidos | 8.000 M (serie) | no disponible | Apache 2.0 | Hugging Face | Evaluados en protocolo opd_rl |

La comparación con alternativas de la misma categoría (modelos densos de 8.000 M ajustados con RL) queda limitada porque este checkpoint no está evaluado y no se distribuye en formato estándar. Los demás checkpoints de la colección "opd_rl checkpoints" de camel-ai, ya convertidos y evaluados, son la referencia más directa.

## Limitaciones y advertencias

- Checkpoint de investigación no evaluado: el autor indica explícitamente que no ha pasado el protocolo cross-domain de opd_rl; no debe usarse en producción sin evaluación propia.
- Formato no estándar: se distribuye como shards FSDP de verl, no como safetensors; requiere conversión con `verl.model_merger` y unos 40 GB de RAM.
- Sin cuantizaciones publicadas: no hay versiones GGUF, AWQ ni GPTQ, lo que limita el despliegue en hardware de consumo.
- Modo thinking desactivado: no genera cadenas de razonamiento explícitas, lo que puede afectar a tareas que se beneficien de ellas.
- Riesgo de alucinación: inherente a los modelos de 8.000 M ajustados con RL; no hay datos de evaluación que lo cuantifiquen.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base Qwen3-8B.
- Idiomas soportados: no especificados; no se garantiza un rendimiento multilingüe más allá del modelo base.
- Configuración de entrenamiento incompleta: los detalles del juez, SRPO y OPD están en scripts externos no incluidos en el registro, lo que dificulta la reproducibilidad exacta.
- Licencia Apache 2.0: permite uso comercial, pero al ser un checkpoint no evaluado, la responsabilidad de validación recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j8fv2-material-step100
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio SDPO de referencia: https://github.com/lasgroup/SDPO
- Framework verl: https://github.com/volcengine/verl
- Colección "opd_rl checkpoints" de camel-ai: no disponible como URL directa en la información proporcionada
