# fangfang777/act_toyblocks_decoder1_v1

## Resumen

El modelo `act_toyblocks_decoder1_v1` es una política de imitación basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación presentado en el paper arXiv 2304.13705 que predice fragmentos de acciones (action chunks) en lugar de pasos individuales. Lo desarrolla el usuario fangfang777 y se ha entrenado y publicado mediante LeRobot, el framework de robótica de Hugging Face, sobre el dataset `jimmy0214/toyblocks_sm_v1`. Su propósito es controlar un robot manipulador en una tarea concreta de manipulación de bloques de juguete, aprendiendo directamente de demostraciones teleoperadas.

Se trata de un modelo compacto, con 51.673.736 parámetros en formato safetensors y un repositorio de apenas 0,2 GB, lo que refleja su naturaleza de política especializada y no de modelo generativo de propósito general. La arquitectura ACT combina un codificador visual, un transformer que procesa la secuencia de observaciones y un decodificador que emite un chunk de acciones, lo que aporta estabilidad frente a errores acumulados en tareas de manipulación.

Su relevancia es acotada pero práctica: sirve como ejemplo reproducible de entrenamiento de políticas robóticas con LeRobot y como punto de partida para quien quiera replicar el flujo de entrenamiento y evaluación de ACT sobre un robot tipo SO-100. No es un modelo de lenguaje ni un modelo multimodal de uso general; es una política de control entrenada para una tarea y un entorno concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica, es una política robótica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que, en lugar de predecir una única acción por paso de tiempo, predice un chunk de varias acciones futuras a partir de las observaciones. La arquitectura típica combina un backbone visual para procesar las imágenes de las cámaras, un transformer codificador que integra la información de las observaciones y un decodificador que genera la secuencia de acciones. Este diseño reduce el error de compounding y mejora la estabilidad en tareas de manipulación de precisión.

El modelo se ha entrenado con LeRobot sobre el dataset `jimmy0214/toyblocks_sm_v1`, compuesto por demostraciones teleoperadas de una tarea de manipulación con bloques de juguete. No se dispone de información sobre el número de episodios, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos o regularización. Tampoco se documenta el uso de RLHF o DPO, algo esperable en un modelo de imitación supervisada. El entrenamiento se realiza con el comando `lerobot-train` y la política `act`, tal como indica la model card.

## Capacidades

- Control robótico de manipulación: genera secuencias de acciones (chunks) para un robot manipulador a partir de observaciones visuales y de estado.
- Aprendizaje por imitación: reproduce comportamientos aprendidos de demostraciones teleoperadas.
- Predicción de action chunks: emite varias acciones por inferencia, lo que mejora la estabilidad en tareas de contacto.
- Integración con LeRobot: entrenamiento, evaluación e inferencia mediante las herramientas `lerobot-train` y `lerobot-record`.
- Evaluación sobre robot real: la model card documenta el flujo de evaluación con `so100_follower` y un dataset de evaluación prefijado con `eval_`.
- No soporta tool calling, agentes multi-paso, razonamiento textual ni capacidades multilingües, ya que no es un modelo de lenguaje.

## Casos de uso

- Manipulación de bloques en entorno controlado: el modelo se usa para que un robot tipo SO-100 apile o coloque bloques de juguete, reproduciendo las trayectorias aprendidas del dataset `toyblocks_sm_v1`. Es adecuado porque la política está entrenada específicamente para esa tarea y ese montaje.
- Reproducción de experimentos de imitación: sirve como referencia para replicar un pipeline completo de LeRobot (entrenamiento, checkpoints y evaluación con `lerobot-record`), útil en docencia e investigación.
- Punto de partida para fine-tuning: al ser un checkpoint ACT entrenado, puede reutilizarse como inicialización para tareas similares de manipulación con pocos datos adicionales.
- Evaluación comparativa de políticas: permite comparar el rendimiento de ACT frente a otras políticas de LeRobot sobre el mismo dataset y robot.
- Demostración de despliegue en robot de bajo coste: el tamaño reducido (0,2 GB) facilita ejecutar la inferencia en hardware modesto conectado al robot.
- Generación de datasets de evaluación: el flujo documentado con `lerobot-record` y el prefijo `eval_` permite generar datos de evaluación estandarizados para medir la tasa de éxito de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 millones de parámetros, el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA es suficiente; la model card usa `--policy.device=cuda`. Una RTX 3060 o superior es más que suficiente para inferencia.
- Cabe en GPU de consumo: sí, con amplio margen; el cuello de botella real es el bucle de control del robot, no el modelo.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de checkpoints locales o del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_toyblocks_decoder1_v1 | 51,7 M | no disponible | Manipulación de bloques (ACT) | apache-2.0 | Hugging Face |
| Otras políticas ACT de LeRobot | variable | no disponible | Manipulación genérica | variable | Hugging Face |
| Políticas Diffusion Policy (LeRobot) | variable | no disponible | Manipulación | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una tarea y un montaje concretos (bloques de juguete, robot SO-100); no generaliza a otros objetos, entornos o robots sin reentrenamiento.
- Sin datos de evaluación publicados: no hay tasas de éxito ni métricas de rendimiento documentadas, por lo que no se puede valorar su fiabilidad en producción.
- Dependencia del dataset: el comportamiento queda limitado a la distribución de `jimmy0214/toyblocks_sm_v1`; cambios de iluminación, cámara o posición inicial pueden degradar el rendimiento.
- Riesgo de alucinación en el sentido de acciones erróneas: al ser una política de imitación, puede generar trayectorias no seguras fuera de la distribución de entrenamiento.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin información sobre sesgos, idiomas ni contexto: no aplica como modelo de lenguaje, pero conviene no confundirlo con un modelo generativo.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fangfang777/act_toyblocks_decoder1_v1
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/jimmy0214/toyblocks_sm_v1
