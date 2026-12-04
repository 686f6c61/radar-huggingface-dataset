# kavin734/twohandedsort_act_20261203_164338

## Resumen

El modelo `twohandedsort_act_20261203_164338` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales. Lo publica el usuario kavin734 en Hugging Face y se ha entrenado con la librería LeRobot de Hugging Face sobre el dataset `kavin734/twohandedsort`, orientado a una tarea de clasificación con dos brazos robóticos.

Con 51.672.712 parámetros (aproximadamente 51,7 millones) y un tamaño de repositorio de 0,2 GB, es un modelo compacto pensado para control robótico en tiempo real, no para generación de texto. Emplea pesos en formato safetensors y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de robótica.

Su relevancia radica en que ejemplifica el flujo actual de entrenamiento de políticas robóticas de código abierto: datos de teleoperación, entrenamiento con LeRobot y despliegue directo sobre hardware tipo SO-100. Es un artefacto de investigación reproducible más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer para aprendizaje por imitación |
| Parametros totales | 51.672.712 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (típicamente un backbone tipo ResNet) con un transformer que predice trozos de acción (*action chunks*) de varios pasos futuros de forma conjunta. Esta predicción por bloques reduce el error de acumulación típico de las políticas paso a paso y suaviza la ejecución. El modelo se entrena con datos de teleoperación, aprendiendo a mapear observaciones (imágenes de cámaras y estado de las articulaciones) a comandos motores.

En este caso concreto, el entrenamiento se ha realizado con LeRobot sobre el dataset `kavin734/twohandedsort`, orientado a una tarea de clasificación con dos brazos. La model card no detalla el número de episodios, la composición del dataset ni si se aplicaron técnicas de regularización o aumentación de datos. Tampoco se especifica el número de tokens ni el esquema de RLHF/DPO, que no aplican a este tipo de política.

## Capacidades

- Control robótico por imitación: genera comandos de acción a partir de observaciones visuales y de estado de las articulaciones.
- Predicción de *action chunks*: emite secuencias cortas de acciones en lugar de pasos individuales, lo que mejora la estabilidad de la ejecución.
- Manipulación con dos brazos: entrenado específicamente para la tarea de clasificación `twohandedsort`.
- Integración con LeRobot: entrenamiento e inferencia mediante las herramientas `lerobot-train` y `lerobot-record`.
- Despliegue sobre robots tipo SO-100: la model card incluye un ejemplo de evaluación con `so100_follower`.
- No soporta tool calling, generación de texto, visión general ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Automatización de clasificación con dos brazos: el modelo ejecuta la tarea de ordenación sobre la que fue entrenado, recibiendo observaciones de cámara y estado articular y emitiendo comandos motores.
- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para comparar variantes de ACT sobre el mismo dataset.
- Prototipado rápido con LeRobot: permite entrenar y evaluar una política en pocas horas usando los comandos documentados en la model card.
- Benchmark de hardware de bajo coste: al tener solo ~51,7 M de parámetros, puede ejecutarse en GPUs de consumo y en robots de bajo presupuesto tipo SO-100.
- Reentrenamiento con datos propios: el flujo `lerobot-train --policy.type=act` permite adaptar la política a nuevas tareas de manipulación bimanual.
- Docencia y demostraciones: útil para ilustrar el ciclo completo teleoperación → entrenamiento → despliegue en robótica de código abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~51,7 M de parámetros y pesos safetensors, la huella es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; la model card usa `--policy.device=cuda` sin especificar modelo.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (0,2 GB de repositorio).
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de inferencia en local o desde el Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| twohandedsort_act (este) | 51,7 M | no disponible | Clasificación bimanual (ACT) | Apache 2.0 | Hugging Face |
| Otras políticas ACT en LeRobot | variable | no disponible | Manipulación por imitación | variable | Hugging Face |
| Políticas tipo Diffusion Policy | no disponible | no disponible | Manipulación por imitación | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada para una única tarea (`twohandedsort`) y no generaliza a otras tareas sin reentrenamiento.
- Dependencia del dataset: el rendimiento depende de la calidad y cobertura de los datos de teleoperación; no se documenta su composición.
- Sin datos de evaluación: no se publican métricas de éxito ni benchmarks, por lo que no puede validarse su robustez a priori.
- Sin información sobre sesgos: al no ser un modelo lingüístico, los sesgos relevantes serían de tipo físico (condiciones de iluminación, posiciones de objetos), no documentados.
- Riesgo de alucinación: no aplica en el sentido de los LLM, pero sí existe riesgo de acciones erróneas fuera de distribución.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las dependencias de LeRobot y del hardware objetivo.
- Idiomas y contexto: no aplica; el modelo no procesa lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/kavin734/twohandedsort_act_20261203_164338
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Dataset: https://huggingface.co/datasets/kavin734/twohandedsort
