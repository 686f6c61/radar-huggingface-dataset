# jmhf46/dp_push_v2

## Resumen

dp_push_v2 es una política de robótica visuomotora entrenada con LeRobot y publicada en Hugging Face por el usuario jmhf46. Implementa Diffusion Policy, un enfoque que modela el control visuomotor como un proceso generativo de difusión, produciendo trayectorias de acción multimodales y suaves que destacan en tareas de manipulación con contacto rico. El modelo está especializado en una tarea concreta de empuje (push) sobre el robot SO-101, según indica el dataset de entrenamiento asociado jmhf46/so101_push_v2.

A diferencia de los modelos de lenguaje, este artefacto no genera texto: es un checkpoint de control motor que mapea observaciones visuales y de estado del robot a secuencias de acciones. Con 266.622.884 parámetros y un tamaño de repositorio de 1,1 GB, es un modelo de tamaño medio diseñado para inferencia en tiempo real en un brazo robótico de bajo coste.

Su relevancia es práctica: Diffusion Policy se ha consolidado como una referencia para manipulación robótica con datos de demostración, y este checkpoint ofrece un ejemplo reproducible de entrenamiento y despliegue con el ecosistema LeRobot. La licencia Apache 2.0 facilita su reutilización y adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política visuomotora basada en difusión, según paper arXiv:2303.04137) |
| Parametros totales | 266.622.884 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre ventanas de observación de la política) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | jmhf46/so101_push_v2 |
| Tamano del repositorio | 1,1 GB |
| Fecha de creacion | 2026-12-04 |
| Fecha de actualizacion | 2026-12-04 |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, descrita en el paper arXiv:2303.04137. En lugar de predecir directamente una acción, la política aprende a generar trayectorias de acción mediante un proceso de difusión: parte de ruido y lo denoisa iterativamente condicionado por las observaciones (imágenes de cámara y estado del robot). Este diseño permite representar distribuciones multimodales de acciones y produce movimientos suaves y coherentes en el tiempo, lo que resulta especialmente útil en tareas de manipulación con contacto.

El entrenamiento se realizó con la librería LeRobot de Hugging Face sobre el dataset jmhf46/so101_push_v2, correspondiente a demostraciones de una tarea de empuje con el robot SO-101 (variante del SO-100). La model card no detalla el número de episodios, la composición del dataset, ni si se aplicaron técnicas de aumento de datos o ajuste fino adicional. No se especifican tampoco innovaciones adicionales más allá del propio esquema de difusión.

## Capacidades

- Control visuomotor: genera trayectorias de acción de múltiples pasos a partir de observaciones visuales y de estado del robot.
- Manipulación con contacto: adecuado para tareas de empuje y otras interacciones físicas donde la precisión y la suavidad de la trayectoria son críticas.
- Generación multimodal de acciones: el esquema de difusión permite representar varias soluciones válidas para una misma observación.
- Integración con LeRobot: entrenamiento, evaluación e inferencia mediante las herramientas lerobot-train y lerobot-record.
- Despliegue en robot SO-101: la model card muestra el uso con robot.type=so100_follower.
- No soporta tool calling, agentes de texto, razonamiento simbólico ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Automatización de tareas de empuje en laboratorio: el modelo ejecuta la política entrenada sobre el robot SO-101 para desplazar objetos, aprovechando la suavidad de las trayectorias generadas por difusión.
- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para comparar variantes de Diffusion Policy con el mismo dataset y configuración de LeRobot.
- Prototipado rápido de políticas robóticas: con el flujo lerobot-train y lerobot-record se puede reentrenar o evaluar el checkpoint en pocas horas sobre hardware de consumo.
- Docencia y formación en robótica: ejemplo práctico de entrenamiento y despliegue de una política visuomotora con datos de demostración.
- Benchmark interno de manipulación: útil como línea base para medir mejoras al cambiar la arquitectura, el dataset o el número de pasos de difusión.
- Recolección de datos de evaluación: el comando lerobot-record con prefijo eval_ permite generar episodios de evaluación estandarizados para analizar el comportamiento de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 266,6 M de parámetros en safetensors (1,1 GB de repositorio), la inferencia en precisión nativa requiere del orden de 1-2 GB de memoria, aunque el consumo real depende de la resolución de las cámaras y del número de pasos de difusión.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU consumer moderna (RTX 3060 o superior) debería ser suficiente para inferencia.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, aunque no hay confirmación del autor.
- Opciones de despliegue: LeRobot (lerobot-record para inferencia/evaluación, lerobot-train para reentrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jmhf46/dp_push_v2 (Diffusion Policy) | 266,6 M | no aplica | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| Políticas ACT de LeRobot | no disponible | no aplica | no disponible | según checkpoint | Hugging Face (ecosistema LeRobot) |
| Otras políticas Diffusion Policy en LeRobot | variable | no aplica | no disponible | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los modelos comparables pertenecen a la misma familia de políticas de imitación del ecosistema LeRobot (ACT, Diffusion Policy, VQ-BeT), pero no se aportan métricas de rendimiento de este checkpoint.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada para una tarea concreta (empuje sobre SO-101) y un dataset específico; no generaliza a otras tareas ni robots sin reentrenamiento.
- Sin métricas publicadas: no hay tasas de éxito, benchmarks ni evaluaciones cuantitativas en la model card, lo que impide valorar su rendimiento real.
- Dependencia del entorno: el comportamiento depende de la configuración de cámaras, iluminación, calibración del robot y del propio dataset de demostración.
- Riesgo de sobreajuste al dataset: con 0 descargas y sin documentación sobre el número de episodios, no se puede descartar un ajuste excesivo a las condiciones de recolección.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- No es un modelo de lenguaje: no dispone de capacidades de texto, tool calling ni razonamiento simbólico; cualquier expectativa en ese sentido es inadecuada.
- Model card incompleta: faltan detalles sobre composición del dataset, hiperparámetros de entrenamiento y procedimiento de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmhf46/dp_push_v2
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset de entrenamiento: https://huggingface.co/datasets/jmhf46/so101_push_v2
