# isaac-stephens/dp_push_v1

## Resumen

dp_push_v1 es una política de control visuomotor entrenada con el algoritmo Diffusion Policy y publicada en Hugging Face por el usuario isaac-stephens bajo licencia Apache 2.0. No se trata de un modelo de lenguaje, sino de un modelo de robótica que trata el control motor como un proceso generativo de difusión: en lugar de predecir una única acción, genera trayectorias de acción multimodales y suaves, lo que lo hace especialmente adecuado para tareas de manipulación con contacto físico rico (empujar, insertar, ensamblar).

El modelo se ha entrenado y publicado con LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica. Está asociado al dataset isaac-stephens/so101_push_v1 y al robot SO-101 (variante del SO-100), un brazo robótico de bajo coste orientado a investigación y prototipado. El nombre "push_v1" sugiere una tarea de empuje de objetos.

Con 78.027.428 parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto que puede ejecutarse en hardware modesto. Su relevancia radica en ser un ejemplo reproducible de política de difusión para manipulación con LeRobot, una de las vías más activas para llevar aprendizaje por imitación a robots de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política visuomotora basada en difusión) |
| Parametros totales | 78.027.428 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de robótica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Diffusion Policy modela el control visuomotor como un proceso generativo de difusión: parte de ruido y lo va denoising iterativamente hasta obtener una secuencia de acciones. Esto permite representar distribuciones multimodales de acciones (varias formas válidas de realizar una tarea) y produce trayectorias suaves y coherentes en el tiempo, lo que mejora el rendimiento en tareas de manipulación con contacto. El paper de referencia es arXiv:2303.04137 (Chi et al.).

El modelo se ha entrenado mediante aprendizaje por imitación (behavior cloning) sobre el dataset isaac-stephens/so101_push_v1, recogido con el robot SO-101 y gestionado con LeRobot. No se dispone de información sobre el número de episodios, la composición exacta del dataset, si hubo aumentación de datos ni detalles del proceso de entrenamiento (épocas, learning rate, resolución de las cámaras). La model card indica que el entrenamiento se realizó con LeRobot, pero el ejemplo de comando que incluye usa `--policy.type=act`, lo que probablemente sea un residuo de plantilla y no refleje el tipo real de política (difusión).

## Capacidades

- Control visuomotor para manipulación robótica: genera secuencias de acciones a partir de observaciones visuales y del estado del robot.
- Producción de trayectorias multimodales y suaves gracias al proceso de difusión, adecuado para tareas con contacto.
- Aprendizaje por imitación: reproduce comportamientos aprendidos de demostraciones humanas.
- Integración con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación/inferencia con `lerobot-record`.
- Compatible con el robot SO-101 (y potencialmente SO-100) mediante la configuración de LeRobot.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Empuje de objetos sobre superficie plana: el modelo está entrenado específicamente para una tarea de push (según el nombre y el dataset), por lo que puede usarse como política de referencia para empujar objetos hacia una posición objetivo.
- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para comparar Diffusion Policy con otras políticas (ACT, VQ-BeT, etc.) en el mismo robot y dataset.
- Prototipado de manipulación con robots de bajo coste: el SO-101 es un brazo económico; esta política permite desplegar manipulación aprendida sin hardware caro.
- Docencia y formación: ejemplo completo de pipeline LeRobot (dataset, entrenamiento, evaluación) para enseñar robótica basada en aprendizaje.
- Benchmark interno de contacto rico: al ser una tarea de empuje, es útil para medir robustez ante variaciones de fricción, masa y posición inicial.
- Base para fine-tuning en tareas similares: al ser Apache 2.0 y compacto (78 M de parámetros), puede adaptarse a otras tareas de empuje o manipulación con pocos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 78 M de parámetros en safetensors (aproximadamente 312 MB en fp32), la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (RTX 3060, RTX 4090, A100, H100); para entrenamiento se recomienda al menos 8-12 GB de VRAM, aunque no se dispone de cifras oficiales.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs NVIDIA modernas; también podría ejecutarse en CPU para inferencia, aunque con mayor latencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), integración con el stack de Hugging Face; no se documentan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp_push_v1 (este) | 78 M | no aplica | no disponible | Apache 2.0 | Hugging Face |
| Políticas ACT en LeRobot | variable | no aplica | no disponible | según modelo | Hugging Face |
| Otras Diffusion Policy en LeRobot | variable | no aplica | no disponible | según modelo | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a categoría y licencia.

## Limitaciones y advertencias

- Modelo específico de robótica: no es un modelo de lenguaje ni un modelo multimodal general; no debe evaluarse con benchmarks de NLP.
- Entrenado para una tarea concreta (empuje sobre SO-101): su rendimiento fuera de esa distribución (otros objetos, otras superficies, otro robot) es incierto.
- Sin datos publicados de evaluación: no hay métricas de éxito, generalización ni robustez en la información disponible.
- Riesgo de sobreajuste al dataset de demostraciones: la variabilidad de posiciones, objetos y condiciones puede ser limitada.
- La model card contiene un comando de entrenamiento con `--policy.type=act`, lo que puede inducir a error sobre el tipo real de política; conviene verificar la configuración antes de reentrenar.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías; verificar la procedencia del dataset asociado.
- Sin información sobre sesgos: al ser un modelo de control, los "sesgos" se manifiestan como comportamientos indeseados ante situaciones no vistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isaac-stephens/dp_push_v1
- Dataset asociado: https://huggingface.co/datasets/isaac-stephens/so101_push_v1
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
