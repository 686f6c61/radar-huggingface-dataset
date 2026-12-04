# escapebirdy/franka_rope_cam012_zero_state_mtdit_baseframe_policy

## Resumen

`franka_rope_cam012_zero_state_mtdit_baseframe_policy` es una política de control robótico entrenada con LeRobot y publicada en Hugging Face por el usuario escapebirdy. No se trata de un modelo de lenguaje, sino de un modelo de imitación (imitation learning) que mapea observaciones visuales y de estado del robot a acciones motoras, en el contexto de una tarea concreta de manipulación con un brazo Franka y una cuerda (rope).

El modelo emplea una arquitectura `multi_task_dit` (multi-task diffusion transformer, según la etiqueta declarada por el autor), con 277.355.274 parámetros totales y un repositorio de 1,1 GB en formato safetensors. Se ha entrenado sobre el dataset `escapebirdy/franka_rope_cam012_baseframe`, que combina las cámaras 0, 1 y 2 con una representación de estado en marco base (base frame) y estado cero (zero state).

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un pipeline completo de entrenamiento y evaluación con LeRobot para una tarea de manipulación diestra. Es útil para quien quiera replicar el flujo, comparar configuraciones de política o reutilizar los pesos como punto de partida en tareas similares de deformable manipulation.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `multi_task_dit` (diffusion transformer multitarea, según etiqueta del autor) |
| Parámetros totales | 277.355.274 |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible (no aplica a política robótica) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | LeRobot |
| Pipeline | robotics |
| Dataset de entrenamiento | `escapebirdy/franka_rope_cam012_baseframe` |
| Tamaño del repositorio | 1,1 GB |
| Descargas | 17 |
| Likes | 0 |

## Arquitectura y entrenamiento

La model card declara el nombre de modelo `multi_task_dit` y la etiqueta `multi_task_dit`, lo que apunta a una arquitectura de tipo diffusion transformer (DiT) adaptada a múltiples tareas. No se detalla en la información disponible el número de capas, la dimensión de los embeddings, el mecanismo de atención ni la estrategia exacta de difusión (DDPM, flow matching, etc.). Tampoco se especifica si el modelo condiciona acciones sobre un horizonte de predicción concreto ni cómo se agregan las tres cámaras (cam 0, 1 y 2) en la entrada.

El entrenamiento se ha realizado con LeRobot sobre el dataset `franka_rope_cam012_baseframe`. Los detalles sobre número de episodios, frecuencia de control, composición del dataset y posibles fases de RLHF/DPO no están disponibles en la información proporcionada. La nomenclatura "zero_state" y "baseframe" sugiere que las observaciones de estado se expresan en el marco base del robot y que el estado inicial se normaliza o se fija a cero en algún punto del pipeline, pero esta interpretación no viene confirmada por la model card.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones motoras a partir de observaciones visuales (tres cámaras) y de estado del robot.
- Manipulación de objetos deformables: el dataset de entrenamiento se centra en una tarea con cuerda (rope) sobre un brazo Franka.
- Condicionamiento multimodal: integra entradas de imagen (cam 0, 1, 2) y estado del robot en marco base.
- Ejecución de políticas en bucle cerrado mediante `lerobot-record` con un robot `so100_follower` (según el ejemplo de la model card).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo; no aplican a este tipo de modelo.
- No se declara modo thinking, visión general, audio ni otras capacidades fuera del control robótico.

## Casos de uso

- Replicación del pipeline de entrenamiento: sirve como ejemplo funcional de `lerobot-train` con `--policy.type` y dataset propio, útil para validar la instalación de LeRobot y el flujo de checkpoints.
- Punto de partida para fine-tuning: los pesos pueden reutilizarse como inicialización en tareas de manipulación de cuerdas o deformables con configuración similar de cámaras y estado en marco base.
- Evaluación comparativa de políticas: permite contrastar el rendimiento de `multi_task_dit` frente a otras políticas de LeRobot (ACT, Diffusion Policy) sobre el mismo dataset.
- Investigación en imitation learning: útil para estudiar el efecto de la representación de estado (zero state, base frame) y del número de cámaras en el éxito de la tarea.
- Docencia y divulgación: ejemplo real y descargable de política robótica entrenada con LeRobot, con comandos de entrenamiento y evaluación incluidos en la model card.
- Integración en un banco de pruebas de laboratorio: despliegue sobre un Franka o un `so100_follower` para medir latencia y tasa de éxito en la tarea de cuerda antes de escalar a producción.
- Base para experimentos de multi-task learning: al declararse como `multi_task_dit`, puede servir para probar variantes de condicionamiento por tarea sobre el mismo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, 277 M de parámetros en fp32 ocupan aproximadamente 1,1 GB de pesos, a lo que hay que sumar activaciones y buffers de imagen; en fp16/bf16 el peso se reduce a unos 0,55 GB, pero esta estimación no está confirmada por el autor.
- GPU recomendadas: no disponible. La model card solo indica `--policy.device=cuda` en el ejemplo de entrenamiento.
- Compatibilidad con GPU de consumo: no confirmada. Por tamaño de parámetros, cabría en GPUs consumer con suficiente VRAM, pero no hay datos oficiales de latencia ni de memoria pico.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`) según la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `escapebirdy/franka_rope_cam012_zero_state_mtdit_baseframe_policy` | 277.355.274 | no aplica | Apache 2.0 | Hugging Face (17 descargas) |
| Políticas ACT de LeRobot | no disponible | no aplica | según checkpoint | Hugging Face / LeRobot |
| Diffusion Policy (referencia) | no disponible | no aplica | según implementación | Repositorios de investigación |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada. La comparación se limita a la disponibilidad y licencia; no se han publicado métricas de éxito ni benchmarks en la model card.

## Limitaciones y advertencias

- La model card contiene el texto genérico de plantilla de LeRobot ("Model type not recognized — please update this template"), por lo que faltan detalles técnicos esenciales sobre arquitectura y entrenamiento.
- El ejemplo de entrenamiento de la model card usa `--policy.type=act`, mientras que el modelo declarado es `multi_task_dit`; esta inconsistencia puede inducir a error al replicar el flujo.
- El ejemplo de evaluación usa `--robot.type=so100_follower`, pero el dataset y el nombre del modelo hacen referencia a un Franka; conviene verificar la configuración real del robot antes de desplegar.
- No se documentan sesgos, tasas de éxito, condiciones de iluminación ni variabilidad de la tarea; el riesgo de fallo en entornos distintos al de entrenamiento es alto.
- No se especifican requisitos de calibración de cámaras ni de definición del marco base, lo que puede afectar a la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero al ser una política entrenada sobre un dataset concreto, la generalización fuera de esa tarea no está garantizada.
- No hay información sobre cuantización ni sobre despliegue en hardware de bajo consumo.
- El número de descargas (17) y de likes (0) indica adopción muy baja; no hay evidencia externa de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/escapebirdy/franka_rope_cam012_zero_state_mtdit_baseframe_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/escapebirdy/franka_rope_cam012_baseframe
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
