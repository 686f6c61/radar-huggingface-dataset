# Liu7389/act_cup_v1

## Resumen

act_cup_v1 es una política de imitación basada en ACT (Action Chunking with Transformers), entrenada con la librería LeRobot de Hugging Face y publicada por el usuario Liu7389. El modelo resuelve el problema de control robótico a partir de demostraciones teleoperadas: en lugar de predecir una acción por paso, predice fragmentos cortos de acciones (chunks), lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación como apilar vasos (cup stacking).

El artefacto ocupa 0,2 GB en el repositorio y contiene 51.673.736 parámetros en formato safetensors, lo que lo sitúa en la categoría de políticas ligeras ejecutables en hardware de consumo. Se entrenó sobre el dataset Liu7389/cup-stacking-v1 y se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual es acotada pero clara: es un ejemplo reproducible de extremo a extremo del pipeline de LeRobot (entrenamiento, subida al Hub y evaluación con `lerobot-record`), útil para quien quiera validar una política ACT en un robot SO-100 o similar sin partir de cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación con codificador visual y decodificador de acciones por chunks |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control; ventana definida por el horizonte de chunk y el historial de observaciones configurado en LeRobot) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un codificador visual (típicamente ResNet) para procesar las observaciones de cámara y un decodificador transformer que genera un chunk de acciones futuras de forma conjunta. La innovación principal del paper (arXiv:2304.13705) es predecir k acciones simultáneamente en lugar de una sola: esto mitiga el sesgo de compounding error típico de las políticas paso a paso y permite frecuencias de control más bajas con mayor precisión. Además, ACT emplea una variable latente de estilo (CVAE) para capturar la variabilidad de las demostraciones humanas.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO, ya que no aplican a este tipo de política. El entrenamiento se realizó con `lerobot-train` sobre el dataset Liu7389/cup-stacking-v1, con soporte opcional de seguimiento mediante Weights & Biases. El modelo se publicó el 24 de diciembre de 2026 y no registra descargas ni likes en el Hub.

## Capacidades

- Control robótico por imitación: genera chunks de acciones a partir de observaciones visuales y de estado del robot.
- Ejecución de tareas de manipulación entrenadas específicamente para apilar vasos.
- Integración nativa con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.
- Compatible con robots tipo SO-100 follower (según el ejemplo de la model card).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües, de visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Apilado de vasos en laboratorio: la política predice chunks de movimiento a partir de la cámara del robot y ejecuta la tarea de forma autónoma tras el entrenamiento con demostraciones teleoperadas.
- Validación de pipelines de imitación en LeRobot: sirve como referencia reproducible para comprobar que el flujo `lerobot-train` → Hub → `lerobot-record` funciona antes de entrenar políticas propias.
- Prototipado en robots de bajo coste (SO-100): con 51,7 M de parámetros y 0,2 GB de pesos, cabe en GPUs de consumo y permite iterar rápidamente en montajes de escritorio.
- Benchmark interno de políticas ACT: útil como baseline para comparar éxito y latencia frente a nuevas versiones o datasets propios de apilado.
- Educación e investigación en aprendizaje por imitación: ejemplo mínimo y autocontenido de ACT entrenado con datos teleoperados, adecuado para prácticas docentes.
- Evaluación de robustez ante variaciones de iluminación o posición: al ejecutarse con `--episodes=10` sobre el robot real, permite medir tasas de éxito y detectar fallos sistemáticos antes de escalar el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tasas de éxito, curvas de entrenamiento ni comparativas numéricas frente a otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 1-2 GB en fp32 dado el tamaño (51,7 M de parámetros); no se documentan requisitos oficiales.
- GPU recomendadas: no disponible. Cualquier GPU NVIDIA con soporte CUDA es suficiente; la model card usa `--policy.device=cuda`.
- Cabe en GPUs de consumo (RTX 3060, 4060, 4090) con amplio margen.
- Opciones de despliegue: LeRobot en Python (`lerobot-record`), con ejecución local o desde el Hub de Hugging Face.
- Latencia y throughput: no disponibles. El paper de ACT reporta éxito alto en tareas de manipulación, pero no se han publicado métricas específicas para esta política.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liu7389/act_cup_v1 | 51,7 M | no disponible | no disponible | Apache 2.0 | Hugging Face Hub (0 descargas) |
| Otras políticas ACT en LeRobot | variable | no disponible | no disponible | depende del repo | Hugging Face Hub |
| Políticas Diffusion Policy (LeRobot) | variable | no disponible | no disponible | depende del repo | Hugging Face Hub |
| Políticas SmolVLA (LeRobot) | variable | no disponible | no disponible | Apache 2.0 (según repo) | Hugging Face Hub |

No se dispone de comparativas numéricas reproducidas entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Tarea muy específica: la política está entrenada exclusivamente para apilar vasos en el entorno del dataset Liu7389/cup-stacking-v1; no generaliza a otros objetos ni escenarios sin reentrenamiento.
- Sin métricas de éxito publicadas: no hay evidencia cuantitativa de robustez fuera del dataset de entrenamiento.
- Dependencia del entorno: cambios en iluminación, cámara, calibración del robot o posición inicial pueden degradar el rendimiento.
- Sin soporte lingüístico: no es un modelo de lenguaje ni de visión general; no debe emplearse para tareas de texto o razonamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de seguridad física; cualquier despliegue en robótica real requiere supervisión humana.
- Repositorio recién publicado (0 descargas, 0 likes): no hay comunidad que haya validado el checkpoint.
- No se documentan variantes cuantizadas ni compatibilidad con motores como vLLM o TensorRT-LLM, que no aplican a políticas robóticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Liu7389/act_cup_v1
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset de entrenamiento: https://huggingface.co/datasets/Liu7389/cup-stacking-v1
