# josefbrozovich/smolvla_so101

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado originalmente por Hugging Face, diseñado para controlar robots manipuladores a partir de instrucciones en lenguaje natural e imágenes de cámara. Este repositorio concreto, `josefbrozovich/smolvla_so101`, es un ajuste fino (fine-tuning) del modelo base `lerobot/smolvla_base` sobre un conjunto de datos propio de tareas de recogida de objetos con el brazo robótico SO-101, un robot educativo de bajo coste de la familia LeRobot.

El modelo resuelve el problema de la política de control robótico de extremo a extremo: dada una observación visual y una instrucción textual, genera las acciones motoras necesarias para completar la tarea. Su relevancia radica en que, con aproximadamente 450 millones de parámetros, es lo bastante pequeño para ejecutarse en hardware de consumo, lo que democratiza la experimentación con robótica de manipulación sin necesidad de clústeres de GPU.

Este checkpoint concreto está entrenado para la tarea específica de recoger un objeto con el SO-101, según indica el nombre del dataset de entrenamiento. Es, por tanto, un modelo de nicho orientado a la reproducción de una política concreta, no un modelo generalista. La información técnica disponible en la model card es muy limitada: no se detallan hiperparámetros de entrenamiento, composición del dataset ni resultados de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | visión-lenguaje-acción (VLA) basada en SmolVLA, según el paper arXiv:2506.01844 |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (las instrucciones de lenguaje natural dependen del dataset de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura de visión-lenguaje-acción que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones, siguiendo el diseño descrito en el paper arXiv:2506.01844. El objetivo del diseño original es lograr un rendimiento competitivo en tareas de manipulación robótica con un coste computacional reducido, de modo que pueda desplegarse en hardware de consumo. El modelo base `lerobot/smolvla_base` actúa como punto de partida y este checkpoint es un ajuste fino sobre él.

El entrenamiento de este checkpoint se realizó con la librería LeRobot sobre el dataset `josefbrozovich/so101_pickup_object_20261020_120104`, que contiene demostraciones de la tarea de recoger un objeto con el robot SO-101. No se dispone de información sobre el número de episodios, tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card no documenta hiperparámetros, número de pasos ni métricas de convergencia. La innovación técnica destacable es la propia propuesta de SmolVLA: un VLA compacto y eficiente en parámetros frente a alternativas de mayor tamaño.

## Capacidades

- Control robótico de manipulación: genera comandos de acción para el brazo SO-101 a partir de observaciones visuales e instrucciones de tarea.
- Percepción visual: procesa imágenes de cámara como entrada para condicionar la política de control.
- Comprensión de instrucciones en lenguaje natural: interpreta la descripción textual de la tarea, aunque limitada al vocabulario y las tareas vistas durante el ajuste fino.
- Ejecución de políticas de imitación: reproduce comportamientos aprendidos de demostraciones teleoperadas.
- Integración con el ecosistema LeRobot: entrenamiento, evaluación e inferencia mediante las herramientas `lerobot-train` y `lerobot-record`.
- Despliegue en hardware de consumo: el tamaño reducido del modelo permite inferencia en GPU de gama consumer.
- No se ha documentado soporte de tool calling, razonamiento multi-paso, agentes ni capacidades multilingües generales.

## Casos de uso

- Recogida de objetos con el SO-101: el modelo ejecuta la política entrenada para que el brazo robótico detecte y recoja un objeto concreto, siendo este su propósito principal y el único documentado en el dataset de entrenamiento.
- Laboratorios educativos de robótica: sirve como ejemplo reproducible de ajuste fino de un VLA sobre un robot de bajo coste, permitiendo a estudiantes entrenar y evaluar sus propias políticas con LeRobot.
- Prototipado rápido de tareas de manipulación: al partir de un modelo base preentrenado y requerir solo un dataset de demostraciones, permite iterar sobre nuevas tareas de pick-and-place en horas en lugar de semanas.
- Investigación en imitación de bajo coste: el tamaño de 450 millones de parámetros permite experimentar con variantes de la política en una sola GPU, facilitando estudios comparativos de hiperparámetros y datasets.
- Evaluación de pipelines de datos de teleoperación: el checkpoint sirve para validar la calidad de un dataset de demostraciones midiendo la tasa de éxito de la política resultante con `lerobot-record`.
- Demostraciones en ferias y divulgación: el despliegue en hardware asequible permite mostrar manipulación robótica guiada por lenguaje en entornos sin infraestructura de cómputo dedicada.
- Base para ajustes posteriores: puede actuar como punto de partida para nuevas tareas del SO-101 mediante fine-tuning adicional, aunque no se documenta su generalización fuera de la tarea original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones cuantitativas con otras políticas. El paper de SmolVLA (arXiv:2506.01844) contiene evaluaciones del modelo base, pero no de este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 millones de parámetros en precisión completa (fp32) se requieren aproximadamente 1,8 GB solo para los pesos; en fp16 o bf16, alrededor de 0,9 GB. El repositorio ocupa 2,7 GB, lo que sugiere que puede incluir pesos en fp32 y artefactos adicionales.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente para inferencia; una RTX 3060, RTX 4060 o superior es adecuada. Para entrenamiento se recomienda una RTX 4090 o una A100/H100 si se trabaja con lotes grandes.
- Cabe en GPU de consumo: sí, el tamaño del modelo lo permite en tarjetas de gama media como la RTX 3060 o superiores.
- Opciones de despliegue: la vía documentada es la librería LeRobot (`lerobot-record` con `--policy.path`). No se han publicado instrucciones para vLLM, llama.cpp, Ollama o TGI, que además no son adecuados para un modelo de política robótica.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| josefbrozovich/smolvla_so101 | 450 M | no disponible | Política de manipulación SO-101 (pick) | Apache 2.0 | Hugging Face (39 descargas) |
| lerobot/smolvla_base | no disponible en la información | no disponible | VLA generalista base para ajuste fino | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot | no disponible en la información | no disponible | Imitación para brazos SO-100/SO-101 | Apache 2.0 | Hugging Face / LeRobot |

La comparación con alternativas como OpenVLA u otros VLA de mayor tamaño no puede cuantificarse con los datos disponibles. SmolVLA se posiciona explícitamente como una alternativa compacta frente a VLA de miles de millones de parámetros, pero no se dispone de métricas de este checkpoint para respaldar la comparación.

## Limitaciones y advertencias

- Especialización extrema: el modelo está ajustado para una única tarea (recoger un objeto con el SO-101) y no se espera que generalice a otras tareas, objetos o entornos sin reentrenamiento.
- Dataset de entrenamiento no documentado: se desconoce el número de episodios, la variabilidad de condiciones de iluminación, posiciones de objetos y ruido, lo que impide estimar su robustez.
- Sin métricas de evaluación: no hay tasa de éxito publicada, por lo que no puede validarse su fiabilidad en producción.
- Riesgo de sobreajuste: con un único dataset y sin datos de validación reportados, es probable que la política memorice posiciones y condiciones concretas del entorno de entrenamiento.
- Dependencia del hardware: la política está acoplada a la cinemática y calibración del robot SO-101; cambios en la cámara, la iluminación o la mesa pueden degradar el rendimiento.
- Idiomas: no se documenta el idioma de las instrucciones; el modelo solo responderá a las formulaciones vistas en el dataset.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el uso en producción requiere validación propia.
- Madurez: 39 descargas y 0 likes indican un checkpoint experimental de un autor individual, no un modelo mantenido ni auditado.
- No apto para tareas de seguridad crítica: un fallo en la política puede provocar colisiones del brazo robótico; se requiere supervisión y paradas de emergencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/josefbrozovich/smolvla_so101
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/josefbrozovich/so101_pickup_object_20261020_120104
