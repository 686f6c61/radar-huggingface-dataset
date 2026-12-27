# DRT506/diffusion48

## Resumen

`DRT506/diffusion48` es una política de imitación basada en Diffusion Policy, publicada por el usuario DRT506 y entrenada con la librería LeRobot sobre el entorno de simulación `lerobot/so101-tabletop-mujoco`. El modelo controla un brazo robótico SO-101 en una tarea de pick-and-place: debe coger un cubo rojo y dejarlo dentro de una caja verde, con tres cubos distractores presentes en la escena. No es un modelo de lenguaje, sino un modelo de robótica que mapea observaciones (estado articular y dos cámaras RGB) a acciones (objetivos articulares absolutos).

La relevancia de esta ficha radica en que ejemplifica el flujo actual de entrenamiento y evaluación de políticas de difusión en robótica de bajo coste: dataset propio en Hugging Face, entrenamiento reproducible con LeRobot 0.6.1, evaluación en MuJoCo y comparación directa con ACT. El checkpoint ocupa 0,4 GB, tiene 89.244.790 parámetros y se distribuye bajo licencia Apache 2.0, lo que facilita su reutilización y auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión condicionada por observaciones, con codificadores visuales y red de ruido; `down_dims=[256, 512, 1024]`) |
| Parametros totales | 89.244.790 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el horizonte de acción es `n_action_steps=48`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, un enfoque que genera trayectorias de acción mediante un proceso de difusión condicionado por las observaciones. La entrada combina `observation.state` (5 ángulos articulares del brazo en grados y apertura del gripper en rango 0-100) con dos imágenes RGB de 480 x 640 (`observation.images.front` y `observation.images.wrist`). La salida es `action`: objetivos articulares absolutos en las mismas unidades que el estado observado. La red de ruido usa dimensiones descendentes `[256, 512, 1024]` y se infiere con DDIM en 15 pasos.

El entrenamiento se realizó durante 100.000 pasos sobre el dataset `DRT506/final-dataset`, con batch size 8, `n_action_steps=48`, semilla 1000 y LeRobot 0.6.1. No se documenta en la información disponible el número de tokens (no aplica), la composición exacta del dataset ni si hubo etapas de refinamiento posteriores al entrenamiento supervisado por imitación.

## Capacidades

- Control robótico de manipulación: genera trayectorias de acción para un brazo SO-101 en tareas de pick-and-place.
- Procesamiento multimodal de observaciones: integra estado proprioceptivo (articulaciones y gripper) con dos vistas RGB (frontal y de muñeca).
- Planificación de horizonte corto: produce secuencias de 48 pasos de acción por inferencia.
- Generalización a semillas no vistas del entorno de simulación MuJoCo, con una tasa de éxito del 81,3% en semillas no vistas.
- Inferencia rápida con DDIM: 15 pasos de difusión por acción.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en imitación robótica: sirve como línea base reproducible para comparar algoritmos de política (Diffusion Policy frente a ACT) en el mismo entorno y dataset, con logs por semilla disponibles en el repositorio de código.
- Benchmark de manipulación en simulación: el modelo permite evaluar de forma estandarizada tareas de pick-and-place con distractores en MuJoCo, útil para medir robustez ante variaciones de semilla.
- Prototipado de pipelines LeRobot: al estar entrenado con LeRobot 0.6.1 y publicarse en formato safetensors, se puede cargar directamente con `scripts/runit.py` del repositorio para validar flujos de entrenamiento e inferencia.
- Estudio de generalización a condiciones de fallo del experto: la métrica "Expert Fail" (52,6% de éxito) permite analizar cómo se comporta la política cuando la demostración de referencia es imperfecta.
- Docencia y formación en robótica: el tamaño reducido (0,4 GB) y la licencia Apache 2.0 facilitan su uso en cursos y talleres sobre políticas de difusión.
- Base para transferencia a hardware real: el modelo puede servir como punto de partida para políticas SO-101 en entornos físicos, aunque requeriría validación adicional fuera de MuJoCo.

## Benchmarks y rendimiento

Resultados publicados en la model card (éxito = el cubo rojo queda dentro de la caja verde; evaluación con DDIM, 15 pasos de inferencia):

| Categoría de semilla | Éxito |
|---|---|
| Trained (semillas con demostración en entrenamiento) | 26 / 31 (83,9%) |
| Expert Fail (el experto falló en al menos una recogida y no está en entrenamiento) | 10 / 19 (52,6%) |
| Unseen (cualquier otra semilla no vista) | 61 / 75 (81,3%) |
| Overall | 97 / 125 (77,6%) |

Comparación con ACT en las 74 semillas no vistas evaluadas por ambas políticas: ACT acertó 57 (77,0%) y Diffusion Policy 61 (82,4%). El autor indica que la diferencia es demasiado pequeña para establecer un ranking con confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 89,2 M de parámetros y pesos en safetensors (repo de 0,4 GB), la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con al menos 4 GB de VRAM debería ser suficiente para inferencia.
- Cabe en GPU consumer: sí, por el tamaño del checkpoint (0,4 GB) y el número de parámetros.
- Opciones de despliegue: LeRobot 0.6.1 (script `scripts/runit.py` del repositorio de código); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la inferencia usa DDIM con 15 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DRT506/diffusion48 (Diffusion Policy) | 89,2 M | 48 pasos de acción | 82,4% en 74 semillas no vistas; 77,6% global | Apache 2.0 | Hugging Face + repo de código |
| ACT (comparado por el autor) | No disponible | No disponible | 77,0% en las mismas 74 semillas no vistas | No disponible | No disponible |
| Otras políticas SO-101 | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable con datos en la información proporcionada es ACT, evaluado por el propio autor en el mismo entorno y conjunto de semillas. No se dispone de datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en simulación MuJoCo (`lerobot/so101-tabletop-mujoco`); no hay evidencia de transferencia a hardware real.
- La tasa de éxito cae al 52,6% en semillas donde el experto falló durante la recogida de datos, lo que indica sensibilidad a la calidad de las demostraciones.
- La diferencia frente a ACT (82,4% frente a 77,0%) no es estadísticamente concluyente según el propio autor.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código ni multilingüismo.
- No se documentan sesgos, riesgos de alucinación ni restricciones de uso comercial más allá de la licencia Apache 2.0.
- El modelo tiene 37 descargas y 0 likes en el momento de la consulta, por lo que su validación por la comunidad es limitada.
- No se documentan cuantizaciones ni requisitos de hardware específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DRT506/diffusion48
- Dataset de entrenamiento: https://huggingface.co/datasets/DRT506/final-dataset
- Repositorio de código, recogida de datos y evaluación: https://github.com/Maverick280306/Physical_AI_SO101_Manipulation
- Logs por semilla: https://github.com/Maverick280306/Physical_AI_SO101_Manipulation/tree/main/results
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
