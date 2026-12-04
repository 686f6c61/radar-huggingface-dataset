# escapebirdy/franka_peg_cam01_zero_state_mtdit_baseframe_policy

## Resumen

`franka_peg_cam01_zero_state_mtdit_baseframe_policy` es una política de control robótico entrenada con LeRobot por el usuario escapebirdy. No es un modelo de lenguaje: es un modelo de imitación (imitation learning) que mapea observaciones visuales y de estado a acciones de un brazo robótico Franka para una tarea de inserción de una clavija (peg insertion). La arquitectura declarada es `multi_task_dit` (multi-task diffusion transformer), un transformer de difusión orientado a políticas visomotoras.

El modelo cuenta con 249.043.722 parámetros en formato safetensors y un repositorio de aproximadamente 1,0 GB. Se distribuye bajo licencia Apache 2.0 y está pensado para ejecutarse dentro del ecosistema LeRobot, tanto para entrenamiento como para evaluación con `lerobot-record`. El dataset de entrenamiento asociado es `escapebirdy/franka_peg_cam012_baseframe`.

Su relevancia es acotada: se trata de un checkpoint experimental con 29 descargas y sin likes, orientado a reproducir una tarea concreta de manipulación. Resulta útil como referencia para quienes trabajan con políticas DiT en LeRobot sobre Franka, pero no es un modelo de propósito general ni un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | multi_task_dit (diffusion transformer para políticas visomotoras) |
| Parametros totales | 249.043.722 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo robótico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura indicada en los metadatos es `multi_task_dit`, es decir, un diffusion transformer (DiT) adaptado a políticas de imitación multitarea. En este tipo de modelos, la política genera secuencias de acciones condicionadas por observaciones (imágenes de cámara y estado del robot) mediante un proceso de difusión. El nombre del checkpoint sugiere el uso de una única cámara (`cam01`), un estado inicial cero (`zero_state`) y un sistema de referencia en la base del robot (`baseframe`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en imitation learning). El dataset asociado es `escapebirdy/franka_peg_cam012_baseframe`, que presumiblemente contiene demostraciones teleoperadas de la tarea de inserción de clavija. No se detalla el número de episodios ni la duración de las demostraciones.

## Capacidades

- Control visomotor de un brazo Franka para la tarea de inserción de clavija (peg insertion).
- Política de imitación multitarea entrenada sobre demostraciones del dataset `franka_peg_cam012_baseframe`.
- Procesamiento de observaciones visuales de una cámara (`cam01`) junto con el estado del robot.
- Generación de acciones en el espacio de referencia de la base del robot (`baseframe`).
- Integración nativa con el ecosistema LeRobot para entrenamiento, registro y evaluación.
- No dispone de tool calling, function calling, razonamiento multietapa, capacidades multilingües ni modo de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Reproducción de la tarea de inserción de clavija: ejecutar la política sobre un Franka real mediante `lerobot-record` con `--policy.path` apuntando al checkpoint, para validar el comportamiento aprendido en la tarea concreta.
- Punto de partida para fine-tuning: usar el checkpoint como inicialización y reentrenar con `lerobot-train` sobre un dataset propio de la misma tarea para adaptar la política a una celda de trabajo distinta.
- Evaluación comparativa de políticas DiT: servir como baseline `multi_task_dit` frente a políticas ACT u otras disponibles en LeRobot sobre el mismo entorno y dataset.
- Investigación en imitation learning: analizar el efecto de usar una sola cámara (`cam01`) y referencia en base (`baseframe`) frente a configuraciones multicámara.
- Docencia y prototipado en robótica: ejemplo reproducible de pipeline completo LeRobot (dataset, entrenamiento, registro y evaluación) para un caso de manipulación de precisión.
- Validación de infraestructura de despliegue: probar el flujo de carga de safetensors y ejecución de políticas en un robot so100/so101 o Franka dentro de LeRobot antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 249 M de parámetros en safetensors, los pesos ocupan aproximadamente 1,0 GB en fp32; en fp16 rondarían 0,5 GB. El consumo real depende del tamaño de las observaciones visuales y del número de pasos de difusión.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia; para entrenamiento se recomienda una RTX 3090/4090 o superior (A100/H100 para lotes grandes).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| franka_peg_cam01_zero_state_mtdit_baseframe_policy | 249 M | no aplica | Peg insertion (Franka) | Apache 2.0 | Hugging Face (29 descargas) |
| Políticas ACT en LeRobot | variable (típicamente 10-80 M) | no aplica | Manipulación general | Apache 2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy en LeRobot | variable | no aplica | Manipulación general | Apache 2.0 | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico para una tarea (inserción de clavija) y una configuración de cámara (`cam01`); no generaliza a otras tareas sin reentrenamiento.
- Entrenado sobre un dataset concreto (`franka_peg_cam012_baseframe`); su comportamiento fuera de esa distribución (iluminación, posiciones, objetos) es incierto.
- Sin información sobre sesgos, robustez ni tasa de éxito; no hay benchmarks publicados.
- La model card está generada con plantilla incompleta ("Model type not recognized"), lo que limita la documentación disponible.
- El ejemplo de entrenamiento de la model card usa `--policy.type=act`, que no coincide con la arquitectura `multi_task_dit` declarada; conviene verificar la configuración antes de reentrenar.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación formal desaconseja su uso en producción sin validación previa.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; cualquier expectativa en ese sentido es incorrecta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/escapebirdy/franka_peg_cam01_zero_state_mtdit_baseframe_policy
- Dataset asociado: https://huggingface.co/datasets/escapebirdy/franka_peg_cam012_baseframe
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
