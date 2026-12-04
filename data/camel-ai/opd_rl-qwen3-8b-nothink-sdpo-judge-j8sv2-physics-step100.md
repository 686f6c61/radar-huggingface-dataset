# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j8sv2-physics-step100

## Resumen

El modelo `opd_rl-qwen3-8b-nothink-sdpo-judge-j8sv2-physics-step100` es un checkpoint de investigación publicado por el equipo de camel-ai, resultado de un fine-tuning sobre el modelo base Qwen/Qwen3-8B mediante la técnica SDPO (Self-Distillation Policy Optimization) implementada en un fork de verl. El entrenamiento se realizó con el modo de razonamiento desactivado (thinking off), respuestas de hasta 8.192 tokens y 32 preguntas con 8 rollouts por paso, sobre datos del dominio de física del conjunto sciknoweval. Corresponde al paso global 100 del entrenamiento.

Se trata de un artefacto de investigación sin evaluación: el propio autor indica que estos checkpoints no han sido evaluados en el protocolo cruzado de dominios de opd_rl, y la etiqueta `not-evaluated` lo confirma. No es un modelo listo para producción, sino un punto intermedio de un experimento de alineación mediante autodestilización con máscara de tokens de un modelo juez.

La relevancia es metodológica: documenta una variante concreta de SDPO (la variante `judge-*`, que aplica una máscara de tokens basada en un modelo juez) aplicada a un modelo denso de 8.000 millones de parámetros. Su utilidad principal es reproducir o comparar experimentos de RLHF/RL con autodestilización, no el despliegue directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parametros totales | 8.000 millones (aproximado, segun modelo base Qwen3-8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-8B soporta contexto largo, pero este checkpoint no lo especifica) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en shards FSDP sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | shards FSDP de verl (`model_world_size_4_rank_*.pt`), sin convertir a formato Hugging Face |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3-8B, un transformer denso de 8.000 millones de parámetros, y se entrena con SDPO (Self-Distillation Policy Optimization) en un fork de verl del repositorio lasgroup/SDPO. La configuración concreta de este checkpoint es la variante `judge-*`: SDPO con una máscara de tokens proporcionada por un modelo juez, lo que restringe qué tokens contribuyen a la señal de entrenamiento. El modo de razonamiento está desactivado (thinking off) y las respuestas se generan con un límite de 8.192 tokens. Por cada paso se usan 32 preguntas con 8 rollouts, y este checkpoint corresponde al paso global 100.

Los datos de entrenamiento provienen del subconjunto de física de sciknoweval (`sciknoweval/physics`). El autor advierte que los ajustes exactos de las variantes judge, SRPO y OPD están en los scripts de trabajo de xinhua, que no se incluyen en el repositorio. No se especifica el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo fases adicionales de RLHF o DPO más allá del procedimiento SDPO descrito. El checkpoint se distribuye en el formato nativo de verl (shards FSDP con world size 4), no en safetensors ni GGUF, y requiere una conversión explícita con `verl.model_merger` (unos 40 GB de RAM) antes de poder cargarse con frameworks estándar.

## Capacidades

- Generación de texto y razonamiento en el dominio de física, heredadas del modelo base Qwen3-8B y ajustadas con datos de sciknoweval.
- Modo de razonamiento desactivado de forma explícita durante el entrenamiento (thinking off), por lo que las respuestas no incluyen cadenas de pensamiento extendidas.
- Capacidades multilingües heredadas de Qwen3-8B, aunque no se documentan en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio, thinking mode): no disponibles; el checkpoint es solo texto y con thinking off.

## Casos de uso

- Investigación en alineación con autodestilización: sirve como punto de comparación del paso 100 frente a otros checkpoints de la misma colección para estudiar la evolución de la política durante el entrenamiento SDPO con máscara de juez.
- Reproducción de experimentos SDPO: permite validar la implementación del fork de verl y la variante judge-* sobre Qwen3-8B en el dominio de física, comparando con las variantes SRPO y OPD.
- Análisis de la máscara de tokens del juez: al ser un checkpoint con judge-token-mask, se puede inspeccionar qué tokens reciben señal de entrenamiento y cómo afecta a la distribución de salida en preguntas de física.
- Estudio de la desactivación del razonamiento: útil para medir el impacto de entrenar con thinking off en tareas que normalmente se benefician de cadenas de pensamiento, como problemas de física.
- Base para continued training: al estar en formato FSDP y en un paso temprano (100), puede servir como inicialización para experimentos posteriores dentro del mismo proyecto opd_rl.
- Auditoría de artefactos de investigación: permite verificar el flujo de conversión de shards FSDP a Hugging Face y documentar prácticas de publicación de checkpoints intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que estos checkpoints no han sido evaluados en el protocolo cruzado de dominios de opd_rl, y la etiqueta `not-evaluated` lo confirma.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo denso de 8.000 millones en FP16 se requieren aproximadamente 16 GB de pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas por el autor; por tamaño, una A100 40 GB, H100 80 GB o RTX 4090 24 GB (en cuantización) serían suficientes para inferencia, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente en RTX 4090 con cuantización de 8 bits o inferior, aunque no está verificado ni documentado.
- Opciones de despliegue: el checkpoint debe convertirse primero a formato Hugging Face con `verl.model_merger`; después podría cargarse con vLLM, TGI o llama.cpp tras una conversión adicional a GGUF, pero nada de esto está documentado por el autor.
- Latencia y throughput estimados: no disponibles.
- Requisito de conversión: la conversión desde shards FSDP requiere aproximadamente 40 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-sdpo-judge-j8sv2-physics-step100 | 8.000 M (denso) | no disponible | no evaluado | Apache 2.0 | shards FSDP, requiere conversion |
| Qwen/Qwen3-8B (modelo base) | 8.000 M (denso) | contexto largo segun model card del base | evaluado por el autor del base | Apache 2.0 | safetensors en HF |
| Otros checkpoints opd_rl de camel-ai | 8.000 M (denso) | no disponible | convertidos y evaluados en la coleccion "opd_rl checkpoints" | Apache 2.0 | formato HF tras conversion |

La comparación con alternativas de la misma categoría (modelos densos de 8.000 millones ajustados con RL) no está disponible en la información proporcionada, salvo la referencia al modelo base y a los demás checkpoints de la colección opd_rl.

## Limitaciones y advertencias

- Checkpoint no evaluado: el autor declara explícitamente que no ha pasado por el protocolo de evaluación cruzada de opd_rl; no debe usarse como referencia de rendimiento.
- Formato no estándar: se distribuye en shards FSDP de verl, no en safetensors ni GGUF; requiere conversión con `verl.model_merger` y unos 40 GB de RAM.
- Configuración incompleta: los ajustes exactos de la variante judge-* están en scripts no incluidos en el repositorio, lo que dificulta la reproducibilidad exacta.
- Modo thinking off: el entrenamiento desactiva el razonamiento extendido, lo que puede degradar el rendimiento en tareas de física que se benefician de cadenas de pensamiento.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 8.000 millones; no hay evaluación específica de factualidad en este checkpoint.
- Sesgos: no documentados en la información proporcionada; se heredan los del modelo base Qwen3-8B y los del dataset sciknoweval/physics.
- Idiomas: no se documentan los idiomas soportados tras el ajuste; el comportamiento multilingüe puede diferir del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero al ser un artefacto de investigación sin evaluación, su uso en producción no está recomendado ni validado.
- Paso temprano: al ser el paso 100, la política puede estar infraentrenada respecto a checkpoints posteriores de la misma serie.

## Enlaces

- Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j8sv2-physics-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio SDPO referenciado: https://github.com/lasgroup/SDPO
- Framework verl: https://github.com/volcengine/verl
- Colección "opd_rl checkpoints" de camel-ai: no disponible como URL directa en la información proporcionada
- Dataset sciknoweval (subconjunto physics): no disponible como URL directa en la información proporcionada
