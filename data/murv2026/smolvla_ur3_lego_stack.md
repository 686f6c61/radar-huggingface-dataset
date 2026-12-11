# murv2026/smolvla_ur3_lego_stack

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de instrucciones en lenguaje natural e imágenes de cámara. Este checkpoint concreto, `murv2026/smolvla_ur3_lego_stack`, es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un dataset específico de apilamiento de piezas de Lego con un brazo robótico UR3, lo que lo convierte en una política de control especializada en esa tarea concreta.

El modelo resuelve el problema de traducir observaciones visuales y comandos textuales en acciones motoras de bajo nivel para un robot, sin necesidad de ingeniería de control manual. Frente a los VLA de gran escala que requieren hardware de datacenter, SmolVLA apunta explícitamente a un despliegue en hardware de consumo, lo que reduce la barrera de entrada para laboratorios pequeños, prototipado rápido y robótica educativa.

Con 450 millones de parámetros y licencia Apache 2.0, este checkpoint es relevante para quienes trabajan en imitación robótica con LeRobot y quieren partir de una política ya entrenada en una tarea de manipulación concreta, en lugar de entrenar desde cero. Es un modelo de nicho, de investigación aplicada, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, implementada en LeRobot |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura de visión-lenguaje-acción que combina un codificador visual, un modelo de lenguaje compacto y una cabeza de acciones que produce comandos motores. El modelo base `lerobot/smolvla_base` fue preentrenado por Hugging Face; este checkpoint se obtiene por ajuste fino supervisado (imitation learning) sobre el dataset `murv2026/lego_stack_20261207_175319_train`, que contiene demostraciones de la tarea de apilamiento de Lego con un UR3.

El entrenamiento se realizó con la herramienta `lerobot-train` del ecosistema LeRobot. La model card no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos figuran como no disponibles. La innovación principal del modelo base, según el paper asociado (arXiv:2506.01844), es lograr un VLA competitivo con un coste computacional reducido y desplegable en hardware de consumo.

## Capacidades

- Control robótico de manipulación: genera acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural.
- Política de imitación especializada: ajustada específicamente para la tarea de apilamiento de piezas de Lego con un UR3.
- Integración con LeRobot: entrenamiento, evaluación e inferencia mediante las herramientas `lerobot-train` y `lerobot-record`.
- Entrada multimodal: procesa imágenes de cámara junto con el comando textual de la tarea.
- Despliegue en hardware de consumo: el modelo base está diseñado para ejecutarse en equipos asequibles.
- Tool calling, agentes, razonamiento multi-paso, capacidades multilingües o modo thinking: no disponibles o no aplicables a este tipo de modelo.

## Casos de uso

- Apilamiento automatizado de piezas: el modelo ejecuta la tarea concreta para la que fue entrenado, apilando piezas de Lego con un UR3 a partir de la observación de la escena.
- Prototipado de pipelines de imitación robótica: sirve como punto de partida para validar un flujo completo de entrenamiento y evaluación en LeRobot antes de escalar a tareas propias.
- Investigación en VLA de bajo coste: permite estudiar el comportamiento de un VLA compacto en una tarea de manipulación real sin necesidad de GPUs de datacenter.
- Docencia y robótica educativa: útil para demostrar aprendizaje por imitación con un brazo UR3 y un dataset acotado.
- Base para ajuste fino en tareas similares: al ser un checkpoint ya entrenado en manipulación, puede reutilizarse como inicialización para tareas de apilamiento o ensamblaje relacionadas.
- Evaluación comparativa de políticas: sirve como referencia en experimentos que comparen políticas VLA compactas frente a alternativas en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 450 millones de parámetros, la huella de pesos en precisión completa ronda 1,8 GB, y en cuantización de 8 bits aproximadamente 0,5 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas; el modelo base está pensado para hardware de consumo.
- Cabe en GPU de consumo: sí, según la descripción del modelo base, aunque no se detallan modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path` apuntando al checkpoint). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_ur3_lego_stack (este) | 450 M | no disponible | Apilamiento Lego con UR3 | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA general base | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot | no disponible | no disponible | Imitación robótica | no disponible | LeRobot |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para una única tarea (apilamiento de Lego con UR3); su comportamiento fuera de ese dominio no está garantizado.
- Sin datos de benchmarks: no hay métricas publicadas de éxito en la tarea, por lo que el rendimiento real no está validado de forma independiente.
- Sesgos: no documentados por el autor; al entrenarse con un dataset concreto, puede heredar sesgos de las demostraciones (posiciones, iluminación, condiciones de la mesa).
- Riesgo de fallo en condiciones distintas: cambios en la cámara, la iluminación o la disposición de las piezas pueden degradar el comportamiento.
- Idiomas: no se especifican los idiomas soportados en las instrucciones de texto.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero la idoneidad para producción no está avalada por el autor.
- Madurez: modelo recién publicado, con cero descargas y cero likes en el momento de la ficha; sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/murv2026/smolvla_ur3_lego_stack
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/murv2026/lego_stack_20261207_175319_train
