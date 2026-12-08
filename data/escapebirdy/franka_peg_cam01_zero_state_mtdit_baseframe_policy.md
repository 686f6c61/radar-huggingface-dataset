# escapebirdy/franka_peg_cam01_zero_state_mtdit_baseframe_policy

## Resumen

`franka_peg_cam01_zero_state_mtdit_baseframe_policy` es una política de robótica (visuomotor policy) entrenada con LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica. La desarrolla el usuario `escapebirdy` y resuelve una tarea concreta: el ensamblaje de una clavija (peg) con un brazo Franka, a partir de observaciones de cámara en espacio de estado cero y en un marco de referencia base. No es un modelo de lenguaje: es un modelo de control que mapea observaciones visuales y de estado a acciones motoras.

La arquitectura declarada es `multi_task_dit` (multi-task diffusion transformer), un transformer de difusión condicionado por tareas y observaciones, con 249.043.722 parámetros en formato safetensors y un repositorio de 1,0 GB. Está entrenada sobre el dataset `escapebirdy/franka_peg_cam012_baseframe` y se publica bajo licencia Apache 2.0.

Su relevancia es práctica: ejemplifica el flujo completo de LeRobot para entrenar, publicar y desplegar políticas de manipulación robótica con un transformer de difusión, lo que permite reproducir experimentos de ensamblaje tipo peg-in-hole en un Franka y adaptarlos a otras tareas de inserción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | multi_task_dit (diffusion transformer multi-tarea) |
| Parámetros totales | 249.043.722 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | escapebirdy/franka_peg_cam012_baseframe |
| Tamaño del repositorio | 1,0 GB |
| Descargas | 283 |
| Fecha de creación | 2026-11-30 |
| Última actualización | 2026-12-07 |

## Arquitectura y entrenamiento

La política se basa en un diffusion transformer multi-tarea (`multi_task_dit`): un transformer que aprende a generar secuencias de acciones mediante un proceso de difusión, condicionado por las observaciones (imágenes de cámara y estado del robot) y por la identidad de la tarea. El nombre del modelo indica que opera en el marco de referencia base (`baseframe`) y con cámara 01 (`cam01`), con estado inicial cero (`zero_state`), lo que sugiere un condicionamiento específico sobre la pose inicial y la vista de la cámara.

El entrenamiento se realizó con LeRobot sobre el dataset `franka_peg_cam012_baseframe`, orientado a la tarea de inserción de clavija con un Franka. La model card no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO; estos datos figuran como no disponibles. Tampoco se documentan innovaciones técnicas adicionales más allá del uso de difusión sobre transformer para política visuomotora.

## Capacidades

- Control visuomotor de un brazo Franka para tareas de ensamblaje peg-in-hole.
- Generación de trayectorias de acción condicionadas por imágenes de cámara y estado del robot.
- Soporte multi-tarea: la arquitectura `multi_task_dit` permite condicionar por tarea dentro del mismo modelo.
- Operación en marco de referencia base (`baseframe`), lo que facilita la generalización a distintas poses iniciales.
- Entrenamiento y evaluación integrados en el ecosistema LeRobot (`lerobot-train`, `lerobot-record`).
- No dispone de tool calling, function calling, razonamiento multi-paso simbólico ni capacidades multilingües: es un modelo de control motor, no de lenguaje.

## Casos de uso

- Ensamblaje peg-in-hole en producción: la política ejecuta la inserción de una clavija en un orificio con un Franka, usando la cámara 01 como entrada visual y el marco base como referencia; es adecuada porque está entrenada específicamente sobre esa tarea y ese robot.
- Reproducción de experimentos de LeRobot: sirve como checkpoint de referencia para validar el pipeline `lerobot-train` y `lerobot-record` con la configuración `so100_follower`, permitiendo comparar resultados con otras políticas.
- Base para fine-tuning en tareas de inserción: al ser multi-tarea y Apache 2.0, se puede reentrenar sobre nuevos datasets de ensamblaje con distintas geometrías de clavija.
- Evaluación de políticas visuomotoras: útil como línea base en benchmarks internos de manipulación para medir éxito de inserción y robustez ante variaciones de pose.
- Investigación en difusión aplicada a robótica: permite estudiar el comportamiento de un diffusion transformer de 249 M de parámetros en control continuo de acciones.
- Prototipado en laboratorio: con 1,0 GB de pesos, se puede desplegar en un puesto de trabajo con GPU de gama media para pruebas de manipulación en un Franka real o simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 249 M de parámetros en safetensors (1,0 GB), la inferencia en precisión completa requiere del orden de 1-2 GB de VRAM, y en cuantización de 8 bits aproximadamente 0,5-1 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 4 GB de VRAM debería bastar para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, dado el tamaño del modelo.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`) y, en su caso, exportación a otros runtimes; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| franka_peg_cam01_zero_state_mtdit_baseframe_policy | 249.043.722 | no disponible | Peg-in-hole Franka | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot | no disponible | no disponible | Manipulación general | Apache 2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy | no disponible | no disponible | Manipulación visuomotora | variable | Repositorios de investigación |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico para una tarea y un robot (Franka, cámara 01, marco base); no es un modelo generalista y su rendimiento fuera de esa configuración no está garantizado.
- La model card está incompleta: indica "Model type not recognized" y no documenta parámetros de entrenamiento, composición del dataset ni métricas.
- No se han publicado benchmarks ni tasas de éxito, por lo que no se puede evaluar su robustez en producción.
- Riesgo de fallo ante cambios de iluminación, posición de cámara, geometría de la clavija o del orificio no cubiertos en el dataset de entrenamiento.
- Sesgos conocidos: no documentados; al entrenarse sobre un dataset limitado, puede sobreajustarse a las condiciones de recogida.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- No apta para tareas de lenguaje, razonamiento simbólico ni interacción conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/escapebirdy/franka_peg_cam01_zero_state_mtdit_baseframe_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/escapebirdy/franka_peg_cam012_baseframe
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
