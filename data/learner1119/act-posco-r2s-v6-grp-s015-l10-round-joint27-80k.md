# learner1119/act-posco-r2s-v6-grp-s015-l10-round-joint27-80k

## Resumen

El modelo `act-posco-r2s-v6-grp-s015-l10-round-joint27-80k` es una política de imitación entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4, publicada por el usuario `learner1119`. No es un modelo de lenguaje, sino una política robótica de una sola tarea ("one-task policy"): el control de un brazo robótico con mano articulada para trasladar un saggar (una bandeja cerámica refractaria) desde su posición hasta la bandeja izquierda. Resuelve el problema de generar comandos articulares continuos y precisos a partir de observaciones visuales y de estado en un entorno simulado de MuJoCo.

El modelo se enmarca en la familia de experimentos POSCO v6, comparando tres estrategias de datos (TP, MP y GRP). Esta variante concreta (GRP, "Gaussian random path band") se entrena con episodios en los que la trayectoria ejecutada se perturba con una banda gaussiana alrededor de la ruta planificada (sigma 0.15 rad, escala de longitud 1.0 s), lo que introduce variabilidad controlada en la demostración. La etiqueta de entrenamiento es el comando efectivamente ejecutado, no la trayectoria planificada, lo que busca mejorar la robustez frente a desviaciones reales.

El checkpoint final se alcanza tras 80.000 pasos de entrenamiento en una única NVIDIA B200, con un tamaño de repositorio de 1,0 GB. Es relevante para investigadores en aprendizaje por imitación robótica que quieran reproducir o comparar políticas ACT con aumentación de datos basada en bandas gaussianas, aunque su aplicabilidad fuera del entorno simulado concreto es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, pesos completos) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

La arquitectura es ACT (Action Chunking with Transformers), implementada en LeRobot 0.4.4. El modelo predice bloques ("chunks") de 30 pasos de acción de forma conjunta, lo que reduce el error de acumulación típico de las políticas paso a paso. El espacio de estado y acción es `joint27`: 7 articulaciones del brazo operativo más 20 articulaciones de la mano, con objetivos articulares absolutos. La entrada visual combina dos cámaras (cabeza y muñeca operativa) renderizadas en MuJoCo con resolución de 192 x 336 píxeles, y las imágenes se normalizan con media y desviación estándar.

El entrenamiento usa el dataset `MP_MuJoCo_GRP v6`, compuesto por episodios MP v6 ejecutados con una banda de trayectoria gaussiana aleatoria alrededor de la ruta planificada (sigma de 0.15 rad, escala de longitud de 1.0 s, con banda lejana y banda cercana al agarre). Se emplean los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`) y los episodios redondos de los layouts compartidos de entrenamiento; se reservan 10 layouts reales por tarea para evaluación. La optimización usa AdamW con tasa de aprendizaje 5e-5 y batch de 32, semilla 42, durante 80.000 pasos con checkpoint cada 10.000. No se documenta el uso de RLHF ni DPO, algo esperable en una política de imitación supervisada.

## Capacidades

- Control robótico de una tarea única: trasladar el saggar redondo con el brazo y la mano izquierdos hasta la bandeja izquierda.
- Generación de comandos articulares absolutos para 27 articulaciones (7 del brazo más 20 de la mano).
- Predicción de acciones en chunks de 30 pasos, lo que aporta suavidad y consistencia temporal.
- Percepción visual multimodal a partir de dos cámaras (cabeza y muñeca) con resolución 192 x 336.
- Robustez ante variaciones de trayectoria gracias al entrenamiento con banda gaussiana (sigma 0.15 rad).
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.
- No dispone de capacidades de visión general, audio ni generación de texto.

## Casos de uso

- Investigación en aprendizaje por imitación: sirve como referencia reproducible de una política ACT entrenada con aumentación de datos por banda gaussiana, útil para comparar contra variantes TP y MP del mismo experimento POSCO v6.
- Manipulación robótica simulada en MuJoCo: permite ejecutar la tarea de traslado del saggar en el simulador y medir tasas de éxito sobre los 10 layouts reales reservados.
- Estudio de robustez ante perturbaciones: la banda gaussiana de entrenamiento permite analizar cómo varía el comportamiento cuando la trayectoria real se desvía de la planificada.
- Benchmark de políticas de una sola tarea: puede integrarse en pipelines de evaluación de LeRobot para contrastar arquitecturas o hiperparámetros (chunk 30, lr 5e-5, batch 32).
- Análisis de control fino de mano articulada: el espacio `joint27` con 20 articulaciones de mano permite estudiar el agarre y la liberación del objeto en simulación.
- Reproducción de experimentos: dado que el checkpoint incluye pesos y estadísticas de normalización, se puede reanudar el entrenamiento o evaluar el modelo con el script `posco_act_task_train.py`.
- Docencia y formación: ejemplo didáctico de pipeline completo (datos, entrenamiento, checkpoint, evaluación) en robótica con aprendizaje profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 1,0 GB, por lo que el checkpoint completo cabe holgadamente en GPUs de consumo con 8 GB o más.
- GPU recomendadas para entrenamiento: una NVIDIA B200 fue suficiente para los 80.000 pasos según la model card.
- GPU para inferencia: cualquier GPU con al menos 4-8 GB de VRAM debería poder cargar el modelo; también es viable en CPU para pruebas, aunque con mayor latencia.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `model.pt`), PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v6-grp-s015-l10-round-joint27-80k | ACT (LeRobot 0.4.4) | no disponible | chunk de 30 acciones | no disponible | Hugging Face (0 descargas) |
| Variantes TP y MP del mismo experimento POSCO v6 | ACT | no disponible | no disponible | no disponible | no disponibles en la informacion proporcionada |
| Otras políticas ACT de LeRobot | ACT | variable | chunk configurable | Apache 2.0 (LeRobot) | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas, objetos ni entornos distintos del simulado en MuJoCo para el traslado del saggar.
- Entrenado exclusivamente en simulación: el salto a un robot real (sim-to-real) no está documentado y requeriría validación adicional.
- Sesgos conocidos: no disponibles; al ser una política de imitación, hereda los sesgos y limitaciones de las demostraciones y del planificador de trayectorias subyacente.
- Riesgo de alucinación: no aplica en el sentido de los modelos de lenguaje, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- Restricciones de licencia: la licencia no está especificada, por lo que no se puede garantizar su uso comercial sin consultar al autor.
- Idiomas: no aplica; no procesa ni genera texto.
- Dependencia de la versión de LeRobot 0.4.4 y del script `posco_act_task_train.py` para cargar correctamente pesos y estadísticas.
- El checkpoint incluye estadísticas de normalización; usar otras estadísticas alteraría el comportamiento del modelo.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v6-grp-s015-l10-round-joint27-80k
- LeRobot (librería base): https://github.com/huggingface/lerobot
- Paper de ACT (Action Chunking with Transformers): https://arxiv.org/abs/2304.13705
- MuJoCo (simulador): https://mujoco.org
