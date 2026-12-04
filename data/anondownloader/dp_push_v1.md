# anondownloader/dp_push_v1

## Resumen

`anondownloader/dp_push_v1` es una política de robótica basada en Diffusion Policy, publicada en Hugging Face por el usuario anondownloader y entrenada con la librería LeRobot de Hugging Face. El modelo resuelve el problema del control visuomotor en manipulación robótica: en lugar de predecir una única acción determinista, trata la generación de acciones como un proceso de difusión generativa, lo que produce trayectorias de acción suaves y multimodales, especialmente adecuadas para tareas con contacto físico intenso.

El modelo tiene 78.027.428 parámetros (dato real extraído de los pesos en safetensors) y un tamaño de repositorio de 0,3 GB. Está entrenado sobre el dataset `anondownloader/so101_push_v1`, lo que sugiere una tarea de empuje (push) con un robot SO-101, el brazo de bajo coste del ecosistema LeRobot. La licencia es Apache 2.0.

Es relevante ahora porque forma parte del ecosistema creciente de políticas robóticas abiertas en LeRobot, que permiten entrenar y desplegar políticas de imitación en hardware asequible. No es un modelo de lenguaje: es un modelo de acción condicionado por observaciones visuales y propioceptivas, por lo que sus especificaciones y casos de uso difieren radicalmente de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política visuomotora generativa basada en difusión) |
| Parametros totales | 78.027.428 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por el dataset y la configuración de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot |
| Dataset de entrenamiento | anondownloader/so101_push_v1 |
| Pipeline | robotics |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, presentada en el paper arXiv 2303.04137. La idea central es modelar la distribución de acciones futuras como un proceso de difusión: una red neuronal aprende a invertir un proceso de ruido gaussiano para generar secuencias de acciones condicionadas por la observación (imágenes de cámara y estado del robot). Esto permite representar distribuciones multimodales de acciones, algo crítico en manipulación con contacto, donde existen varias soluciones válidas y una regresión determinista tiende a promediar trayectorias incorrectas.

El entrenamiento se realizó con LeRobot sobre el dataset `anondownloader/so101_push_v1`, que presumiblemente contiene demostraciones teleoperadas de una tarea de empuje con el robot SO-101. No se dispone de información sobre el número de episodios, la composición exacta del dataset ni si hubo aumentos de datos. La model card no documenta detalles de hiperparámetros, número de pasos de difusión ni arquitectura interna de la red de denoising (backbone visual, dimensión de embeddings, etc.).

## Capacidades

- Generación de trayectorias de acción multimodales y suaves mediante difusión, adecuadas para manipulación con contacto.
- Control visuomotor a partir de observaciones visuales (cámaras) y estado propioceptivo del robot.
- Ejecución de tareas de empuje (push) en el robot SO-101, según el dataset de entrenamiento.
- Integración nativa con LeRobot para entrenamiento (`lerobot-train`) y evaluación/inferencia (`lerobot-record`).
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico: es una política de control, no un modelo de lenguaje.
- No tiene capacidades multilingües ni modo de razonamiento (thinking mode).
- No se documentan capacidades de visión general (VQA, detección, etc.) más allá del uso de imágenes como condición de control.

## Casos de uso

- Manipulación con contacto en laboratorio: el modelo puede ejecutar tareas de empuje de objetos sobre una mesa con el SO-101, aprovechando la naturaleza generativa de la difusión para producir trayectorias suaves y robustas ante variaciones de posición del objeto.
- Investigación en imitación robótica: sirve como punto de partida para comparar Diffusion Policy frente a políticas deterministas (ACT, etc.) en tareas de contacto, reentrenando sobre nuevos datasets con `lerobot-train`.
- Prototipado rápido en hardware asequible: al estar entrenado para el SO-101 (brazo de bajo coste), permite desplegar políticas de imitación en entornos con presupuesto limitado sin GPU de gran tamaño, dado que el modelo ocupa 0,3 GB.
- Evaluación reproducible: el flujo `lerobot-record` con `--policy.path` permite reproducir la evaluación en 10 episodios y comparar métricas de éxito entre checkpoints.
- Base para fine-tuning en tareas de ensamblaje o apilado: la arquitectura de difusión es transferible a otras tareas contacto-intensivas reentrenando con demostraciones propias.
- Docencia y formación: ejemplo completo y ligero de pipeline LeRobot (dataset, entrenamiento, evaluación) para enseñar políticas de imitación en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 78 M de parámetros y pesa 0,3 GB en safetensors; en FP32 requiere aproximadamente 0,3 GB de pesos, más el coste de las activaciones y del backbone visual. Cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: RTX 3060/4060 o superiores para inferencia en tiempo real; A100/H100 no son necesarios para este tamaño, aunque pueden usarse para entrenamiento a mayor escala.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna (RTX 20xx en adelante) e incluso en CPU para inferencia lenta.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), integración con el robot SO-100/SO-101; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un LLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anondownloader/dp_push_v1 | 78.027.428 | Diffusion Policy (LeRobot) | no aplica | Apache 2.0 | Hugging Face |
| Políticas ACT en LeRobot | no disponible | Action Chunking Transformer | no aplica | Apache 2.0 (segun repo LeRobot) | Hugging Face / LeRobot |
| Diffusion Policy original (paper 2303.04137) | no disponible | Diffusion Policy | no aplica | no disponible | Paper y código de referencia |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en una única tarea (empuje con SO-101); no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas ni soporta instrucciones en lenguaje natural.
- Riesgo de sobreajuste al dataset `so101_push_v1`; el rendimiento fuera de la distribución de demostraciones (posiciones, iluminación, objetos) no está documentado.
- No se documentan sesgos, pero al ser un modelo entrenado con datos limitados de un robot concreto, su comportamiento está sesgado hacia las condiciones de recogida de datos.
- La model card contiene un ejemplo de entrenamiento con `--policy.type=act`, lo que puede inducir a error: el modelo publicado es de tipo diffusion, no ACT.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre seguridad física en entornos reales; el despliegue en robots requiere supervisión.
- No hay información sobre cuantizaciones ni optimizaciones de latencia para producción.

## Enlaces

- Hugging Face: https://huggingface.co/anondownloader/dp_push_v1
- Dataset: https://huggingface.co/datasets/anondownloader/so101_push_v1
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
