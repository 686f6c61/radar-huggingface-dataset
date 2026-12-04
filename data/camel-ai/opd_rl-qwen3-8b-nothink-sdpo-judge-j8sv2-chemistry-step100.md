# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j8sv2-chemistry-step100

## Resumen

opd_rl-qwen3-8b-nothink-sdpo-judge-j8sv2-chemistry-step100 es un checkpoint de investigación publicado por el equipo de camel-ai dentro del proyecto opd_rl. Se trata de un ajuste fino del modelo base Qwen/Qwen3-8B (8.000 millones de parámetros, arquitectura transformer densa) entrenado con la variante SDPO (self-distillation policy optimization) sobre un fork de verl del repositorio lasgroup/SDPO, con el modo de razonamiento (thinking) desactivado y respuestas de hasta 8.192 tokens.

El checkpoint corresponde al paso 100 de un entrenamiento orientado al dominio de química, dentro del conjunto de evaluación SciKnowEval, usando 32 preguntas con 8 rollouts por paso. La variante "judge" aplica una máscara de tokens basada en un modelo juez sobre la pérdida de SDPO. El nombre codifica el método, los datos y el paso, pero no se han publicado los scripts de trabajo exactos que definen los hiperparámetros del juez.

Es relevante únicamente como artefacto de investigación reproducible: no ha sido evaluado en el protocolo cruzado de dominios de opd_rl, no está convertido a formato Hugging Face y no debe considerarse un modelo listo para producción. Su interés radica en estudiar dinámicas de self-distillation aplicadas a un modelo de 8B en dominios científicos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parametros totales | 8.000 millones (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el entrenamiento usó respuestas de hasta 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en shards FSDP sin convertir) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards FSDP de verl (`model_world_size_4_rank_*.pt`), no convertidos a safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de 8.000 millones de parámetros con atención estándar y modo thinking/not-thinking conmutable. Sobre esta base se aplica un ajuste fino con SDPO (self-distillation policy optimization), una variante de optimización por preferencias que destila las salidas del propio modelo en lugar de depender exclusivamente de recompensas externas. El entrenamiento se ejecutó con un fork de verl del repositorio lasgroup/SDPO, con thinking desactivado y respuestas de hasta 8.192 tokens.

La configuración concreta de este checkpoint usa 32 preguntas por paso con 8 rollouts cada una (256 muestras por paso), sobre el subconjunto de química de SciKnowEval, y corresponde al paso global 100. La variante "judge" introduce una máscara de tokens guiada por un modelo juez sobre la señal de SDPO; los hiperparámetros exactos del juez no están documentados en el registro. Los pesos se distribuyen como shards FSDP crudos (4 ranks), por lo que requieren conversión con `verl.model_merger` (backend FSDP) y aproximadamente 40 GB de RAM para producir un directorio en formato Hugging Face.

## Capacidades

- Generación de texto y razonamiento en modo not-thinking (el modo thinking está desactivado en este checkpoint).
- Razonamiento científico orientado a química, por el dominio del dataset de entrenamiento (SciKnowEval/chemistry).
- Capacidades heredadas de Qwen3-8B: código, matemáticas y conocimiento general, aunque no verificadas en este checkpoint.
- Soporte multilingüe heredado del modelo base, no validado en esta ficha.
- Tool calling y function calling: no disponible (no evaluado en este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no disponible (no evaluado).
- Capacidades especiales: no disponible.

## Casos de uso

- Investigación en self-distillation: reproducir el pipeline SDPO sobre Qwen3-8B y comparar dinámicas de entrenamiento con las variantes GRPO y SRPO del mismo proyecto.
- Estudio de máscaras de juez en RL: analizar cómo la máscara de tokens basada en modelo juez afecta a la pérdida y a la distribución de salidas en dominios científicos.
- Evaluación de checkpoints intermedios: usar el paso 100 como punto de control para trazar la evolución de la política a lo largo del entrenamiento en química.
- Benchmarking de dominios científicos: medir el efecto del ajuste fino en SciKnowEval/chemistry frente al Qwen3-8B original en modo not-thinking.
- Reproducibilidad de experimentos: servir como artefacto de referencia para validar forks de verl y el merger FSDP en entornos con al menos 40 GB de RAM.
- Ablaciones de hiperparámetros: comparar este checkpoint con las variantes `lr`, `srpo` y `opd-answer-only` del mismo proyecto para aislar el efecto de cada configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio autor indica que estos checkpoints no han sido evaluados en el protocolo cruzado de dominios de opd_rl.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; para un modelo denso de 8B en FP16 se requieren aproximadamente 16 GB, y en cuantización de 4 bits alrededor de 5-6 GB, pero estos valores no han sido verificados para este checkpoint.
- GPU recomendadas: no disponible; el entrenamiento usó shards FSDP con world size 4, lo que sugiere un nodo multi-GPU (por ejemplo, 4×A100 o equivalente).
- Cabe en GPU de consumo: probablemente sí tras convertir y cuantizar, pero no está documentado ni validado.
- Opciones de despliegue: requiere primero conversión con `verl.model_merger` (backend FSDP) a formato Hugging Face; después podría servirse con vLLM, TGI o llama.cpp tras la conversión y cuantización correspondiente, aunque no hay guías publicadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-sdpo-judge-j8sv2-chemistry-step100 | 8B (aprox.) | no disponible | No evaluado | Apache 2.0 | Shards FSDP sin convertir |
| Qwen/Qwen3-8B (base) | 8B | no disponible en esta ficha | Evaluado por el autor original | Apache 2.0 | Pesos Hugging Face |
| Otros checkpoints opd_rl (coleccion camel-ai) | 8B (aprox.) | no disponible | Convertidos y evaluados en el protocolo opd_rl | Apache 2.0 | Pesos Hugging Face |

## Limitaciones y advertencias

- Checkpoint de investigación sin evaluar: el autor declara explícitamente que no se ha aplicado el protocolo de evaluación cruzada de opd_rl.
- Pesos sin convertir: se distribuyen como shards FSDP crudos y requieren un paso de merger con verl y unos 40 GB de RAM antes de poder usarse con frameworks estándar.
- Modo thinking desactivado: no se debe esperar comportamiento de razonamiento extendido; las respuestas se generan en modo directo.
- Dominio restringido: el ajuste se realizó sobre química (SciKnowEval), por lo que puede degradar el rendimiento en otras tareas respecto al Qwen3-8B original.
- Hiperparámetros del juez no documentados: los scripts de trabajo no están incluidos en el registro, lo que dificulta la reproducibilidad exacta.
- Riesgo de alucinación: no evaluado; se hereda el comportamiento del modelo base sin validación específica.
- Sesgos: no documentados en la información disponible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la falta de evaluación y el formato de pesos lo hacen inadecuado para producción sin validación previa.
- Idiomas: no se especifican los idiomas soportados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j8sv2-chemistry-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio SDPO referenciado: https://github.com/lasgroup/SDPO (según la model card)
- verl (framework de entrenamiento): no disponible enlace directo en la información proporcionada
- Colección "opd_rl checkpoints" de camel-ai: no disponible enlace directo en la información proporcionada
- Dataset SciKnowEval: no disponible enlace directo en la información proporcionada
