# Cortex-SuperLab/Noeon-core

## Resumen

Noeon-core es un checkpoint de entrenamiento de una época de un Transformer denso denominado NOEON Engineer, publicado por Cortex-SuperLab bajo licencia Apache 2.0. El repositorio incluye los pesos en fp32 (model.safetensors), la configuración de arquitectura, un tokenizador BPE a nivel de byte (tokenizer.json) y los registros completos de entrenamiento (training_summary.json e history.json). El modelo tiene 135.834.496 parámetros totales y un tamaño de repositorio de aproximadamente 0.5 GB.

El entrenamiento se realizó sobre un corpus derivado del propio repositorio NOEON, con 3.461.120 tokens de entrenamiento y 3.473.408 tokens vistos en total, durante una única época. Se ejecutó en una Tesla T4 con autocast fp16 y activation checkpointing, con longitud de secuencia de 1.024 tokens, micro-batch de 8, acumulación de gradiente de 4 (batch efectivo de 32) y 106 pasos del optimizador. La pérdida final de entrenamiento fue 3,0164 y la de validación 3,7978 (perplejidad 44,60 sobre 32.768 tokens).

Es relevante ahora como ejemplo reproducible de un pipeline de preentrenamiento from-scratch con olmo-core, útil para investigadores que quieran auditar la receta, el tokenizador y las métricas, pero no como modelo de producción: el propio autor indica explícitamente que no es un benchmark ni una declaración de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (NOEON Engineer), entrenado con olmo-core |
| Parametros totales | 135.834.496 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

Se trata de un Transformer denso de 135,8 millones de parámetros, entrenado desde cero con el framework olmo-core. El repositorio incluye el código fuente, el tokenizador BPE a nivel de byte y el checkpoint de una época. La receta de entrenamiento utilizó una Tesla T4 con autocast fp16 y activation checkpointing, sin soporte de bf16 en esa GPU. La longitud de secuencia fue de 1.024 tokens, con micro-batch de 8 y acumulación de gradiente de 4, lo que da un batch efectivo de 32 y 106 pasos del optimizador.

El corpus de entrenamiento son 3.461.120 tokens extraídos del repositorio NOEON, y se vieron 3.473.408 tokens en total (una sola pasada). La pérdida final de entrenamiento fue 3,0164; la de validación, 3,7978, con una perplejidad de 44,60 sobre 32.768 tokens de validación. El pico de memoria asignada fue de 3,3660 GiB y el tiempo total de ejecución de 522,0 segundos. No se menciona en la información disponible el uso de RLHF, DPO, decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto autoregresiva (pipeline text-generation).
- Tokenización BPE a nivel de byte incluida en el repositorio.
- Entrenamiento reproducible desde cero con olmo-core.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado capacidad multilingüe ni idiomas concretos.
- No se ha documentado modo de razonamiento (etiquetas think), visión, audio ni otras modalidades.
- No se ha documentado evaluación en tareas downstream.

## Casos de uso

- Reproducción y auditoría de recetas de preentrenamiento: el repositorio incluye history.json con registros por paso y training_summary.json con métricas completas, lo que permite reproducir la curva de pérdida y verificar la receta en una T4 con 3,37 GiB de pico de memoria.
- Estudio de tokenizadores BPE a nivel de byte: tokenizer.json permite analizar la segmentación sobre el corpus NOEON y comparar con otros tokenizadores en tareas de investigación.
- Prototipado de pipelines olmo-core: sirve como caso de referencia para validar integraciones de entrenamiento con autocast fp16 y activation checkpointing antes de escalar a corpus mayores.
- Experimentos académicos de scaling laws a pequeña escala: 135,8 millones de parámetros y 3,47 millones de tokens vistos permiten calibrar curvas de pérdida en entornos de bajo presupuesto (una sola T4, 522 segundos).
- Pruebas de infraestructura de inferencia: los pesos en fp32 y safetensors permiten validar cargas en frameworks de serving (vLLM, TGI, llama.cpp tras conversión) sin depender de modelos grandes.
- Docencia y formación: el tamaño reducido y los artefactos completos (config, tokenizador, historial) lo hacen adecuado para explicar el ciclo completo de entrenamiento de un Transformer.
- Generación de texto exploratoria: el pipeline text-generation permite probar la salida del modelo, aunque la calidad no está garantizada por el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el run no constituye un benchmark ni una declaración de calidad. Las únicas métricas publicadas son de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Perdida final de entrenamiento | 3,0164 |
| Perdida de validacion | 3,7978 |
| Perplejidad de validacion | 44,60 (32.768 tokens) |
| Tokens de entrenamiento | 3.461.120 |
| Tokens vistos | 3.473.408 |
| Pasos del optimizador | 106 |
| Pico de memoria asignada | 3,3660 GiB |
| Tiempo total | 522,0 s |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 0,5 GB (135,8 M de parámetros); en fp16 bajaría a unos 0,27 GB. Con overhead de activaciones y KV cache para contexto de 1.024 tokens, cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32; la Tesla T4 es la GPU usada en entrenamiento.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o superiores, e incluso en GPUs de gama baja con suficiente VRAM.
- Opciones de despliegue: el checkpoint está en safetensors fp32; para vLLM, TGI o llama.cpp sería necesario convertir a los formatos soportados (no se proporciona GGUF en el repositorio).
- Latencia y throughput estimados: no disponible. El tiempo de entrenamiento (522 s para 106 pasos en T4) no es extrapolable a inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparación se limita a características estructurales frente a alternativas de tamaño similar de la familia olmo-core y Transformers pequeños de código abierto.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Noeon-core (Cortex-SuperLab) | 135,8 M | 1.024 | Apache 2.0 | Hugging Face, safetensors fp32 |
| OLMo (AI2), variantes pequeñas | No disponible en la informacion | No disponible | Apache 2.0 | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1.024 | MIT | Hugging Face |
| Pythia-160M (EleutherAI) | 162 M | 2.048 | Apache 2.0 | Hugging Face |

La comparación de rendimiento no está disponible porque Noeon-core no publica evaluaciones downstream. Frente a GPT-2 small y Pythia-160M, Noeon-core tiene un presupuesto de entrenamiento mucho menor (3,47 millones de tokens vistos frente a cientos de miles de millones en los modelos citados), por lo que no es comparable en calidad de generación.

## Limitaciones y advertencias

- Entrenado durante una sola época sobre un corpus pequeño derivado del repositorio NOEON (3,46 millones de tokens), no sobre un corpus de preentrenamiento de producción.
- Sin evaluación en tareas downstream ni benchmarks; el autor no reclama calidad.
- Riesgo elevado de alucinación y de generación incoherente por el bajo presupuesto de entrenamiento y la perplejidad de validación de 44,60.
- Sesgos conocidos: no disponibles, pero el corpus derivado de un repositorio concreto puede introducir sesgos de dominio.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Longitud de contexto limitada a 1.024 tokens según la secuencia de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no está validado para producción.
- El checkpoint está en fp32; no se incluyen pesos cuantizados ni GGUF.
- La receta usa fp16 por limitación de la T4 (sin bf16), lo que puede afectar la reproducibilidad en otras GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/Cortex-SuperLab/Noeon-core
- Repositorio olmo-core (framework de entrenamiento citado en las etiquetas): no disponible como enlace directo en la información proporcionada.
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
