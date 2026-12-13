# escapebirdy/franka_peg_cam01_zero_state_mtdit_baseframe_policy

## Resumen

`franka_peg_cam01_zero_state_mtdit_baseframe_policy` es una política de robótica (policy) entrenada con LeRobot para tareas de inserción de clavija (peg insertion) sobre un brazo Franka, utilizando una única cámara (`cam01`) y estado inicial cero. El modelo lo publica el usuario `escapebirdy` en Hugging Face y se enmarca en la familia de políticas `multi_task_dit` (Multi-Task Diffusion Transformer), una arquitectura de imitación basada en difusión condicionada por observaciones multimodales.

Con 249.043.722 parámetros y un repositorio de 2 GB en formato safetensors, no es un modelo de lenguaje: es un controlador neuronal que mapea observaciones (imágenes de cámara y estado del robot) a acciones de control de bajo nivel. Su relevancia radica en que demuestra el flujo completo de LeRobot para entrenar, versionar y desplegar políticas de imitación reutilizables en brazos Franka, con licencia Apache 2.0 y artefactos listos para inferencia.

La model card es una plantilla genérica de LeRobot sin detalles específicos de entrenamiento, hiperparámetros ni datos de benchmark; toda la información técnica disponible proviene de los metadatos del repositorio y del dataset asociado `escapebirdy/franka_peg_cam012_baseframe`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-Task Diffusion Transformer (multi_task_dit) para políticas de imitación robótica |
| Parametros totales | 249.043.722 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | LeRobot |
| Pipeline | robotics |
| Dataset de entrenamiento | escapebirdy/franka_peg_cam012_baseframe |
| Tamaño del repositorio | 2.0 GB |
| Descargas | 425 |
| Fecha de creación | 2026-11-30 |
| Última actualización | 2026-12-12 |

## Arquitectura y entrenamiento

La política se basa en `multi_task_dit`, un Diffusion Transformer (DiT) adaptado a imitación multi-tarea en robótica. En este paradigma, el modelo aprende una distribución de acciones condicionada por observaciones (imágenes de cámara y estado del robot) mediante un proceso de difusión: parte de ruido y lo denoisa iterativamente hasta producir una secuencia de acciones de control. El sufijo `baseframe` indica que las acciones se expresan en el marco base del robot, y `zero_state` sugiere que la política se inicializa o condiciona con un estado inicial cero.

El entrenamiento se realizó con LeRobot sobre el dataset `escapebirdy/franka_peg_cam012_baseframe`, orientado a la tarea de inserción de clavija en un Franka. No se dispone de información sobre el número de tokens, episodios, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). La model card no documenta hiperparámetros de entrenamiento ni la configuración exacta del DiT.

## Capacidades

- Control robótico de bajo nivel: genera secuencias de acciones articulares para un brazo Franka en tareas de inserción de clavija.
- Imitación visual: condiciona las acciones en observaciones de una cámara (`cam01`), lo que permite aprendizaje a partir de demostraciones.
- Multi-tarea: la arquitectura `multi_task_dit` está diseñada para compartir un mismo modelo entre varias tareas del dataset.
- Representación en marco base: las acciones se predicen respecto al marco base del robot, lo que facilita la generalización entre posiciones.
- Integración con LeRobot: compatible con los comandos `lerobot-train` y `lerobot-record` para entrenamiento y evaluación.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües ni modo thinking.

## Casos de uso

- Inserción de clavija en línea de montaje: la política ejecuta la secuencia de aproximación y acoplamiento sobre un Franka, usando la cámara `cam01` para corregir la alineación en tiempo real.
- Evaluación de políticas de imitación: sirve como checkpoint de referencia para comparar variantes de `multi_task_dit` sobre el mismo dataset, gracias a su integración con `lerobot-record`.
- Investigación en aprendizaje por imitación: permite reproducir el pipeline completo de LeRobot (entrenamiento, versionado en Hub, inferencia) con una política de 249 M de parámetros.
- Prototipado de tareas de ensamblaje: el modelo se puede reentrenar con el dataset asociado para adaptar la inserción a nuevas geometrías de clavija.
- Benchmarking de control visual: al usar una sola cámara, es útil para medir la contribución de la visión frente a políticas con múltiples cámaras (`cam012`).
- Despliegue en laboratorio con hardware Franka: el checkpoint en safetensors se carga directamente en el stack LeRobot para experimentos de manipulación diestra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 249 M de parámetros en safetensors, la carga en precisión nativa requiere aproximadamente 1 GB de pesos, más memoria para activaciones y búferes de difusión.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con al menos 8 GB de VRAM (RTX 3060/4060, RTX 4090) debería ser suficiente para inferencia.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de PyTorch y safetensors; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (no aplicables a políticas robóticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `franka_peg_cam01_zero_state_mtdit_baseframe_policy` | 249 M | no aplica | Inserción de clavija (1 cámara) | Apache 2.0 | Hugging Face (LeRobot) |
| Variantes `multi_task_dit` del mismo autor (p. ej. con `cam012`) | no disponible | no aplica | Inserción de clavija (multicámara) | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot | no disponible | no aplica | Imitación robótica genérica | Apache 2.0 | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un dataset específico de Franka, la política puede sobreajustarse a la geometría, iluminación y posiciones de ese entorno.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero la política puede generar acciones fuera de distribución ante observaciones no vistas.
- Limitaciones de contexto o idioma: no aplica idioma; la ventana de observación y el horizonte de acciones no están especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Caveats para producción: la model card es una plantilla sin detalles de entrenamiento, evaluación ni seguridad; el despliegue en un robot real requiere validación física y protocolos de parada de emergencia.
- El modelo depende de la cámara `cam01` y del marco base; cambios en la configuración de sensores pueden degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/escapebirdy/franka_peg_cam01_zero_state_mtdit_baseframe_policy
- Dataset asociado: https://huggingface.co/datasets/escapebirdy/franka_peg_cam012_baseframe
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
