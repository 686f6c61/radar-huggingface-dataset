# c5bill98/blue-40-random

## Resumen

`c5bill98/blue-40-random` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y publicada en el Hub mediante la librería LeRobot. El modelo lo ha subido el usuario c5bill98 y está pensado para controlar un robot del tipo `so_follower` equipado con dos cámaras (`wrist` y `top`), prediciendo directamente las acciones del robot a partir del estado articular y las imágenes.

La tarea concreta para la que se ha entrenado es "Grab the blue octagon", con un conjunto de datos de 40 episodios y 13 646 fotogramas grabados a 30 FPS. El modelo tiene 42 951 046 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo sitúa en la categoría de políticas ligeras que pueden ejecutarse en tiempo real en hardware de consumo o en el propio ordenador que controla el robot.

Su relevancia es acotada: no es un modelo de lenguaje generalista, sino un ejemplo reproducible de extremo a extremo del flujo de trabajo de LeRobot (grabación de datos, entrenamiento ACT, despliegue con `lerobot-rollout`). Resulta útil como referencia para quienes quieran entender cómo se estructura una política ACT en el Hub y qué metadatos acompañan a un checkpoint de robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 42 951 046 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; es una política de imitación, no un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la model card indica "[More Information Needed]") |
| Formato de pesos | safetensors (librería `lerobot`) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tipo de robot | `so_follower` |
| Cámaras | `wrist`, `top` |
| Entrada `observation.state` | STATE, forma `(6,)` |
| Entrada `observation.images.wrist` | VISUAL, forma `(3, 480, 640)` |
| Entrada `observation.images.top` | VISUAL, forma `(3, 480, 640)` |
| Salida `action` | ACTION, forma `(6,)` |
| Dataset de entrenamiento | `c5bill98/blue-40-random` |
| Episodios | 40 |
| Fotogramas | 13 646 |
| Frecuencia de captura | 30 FPS |
| Tarea | "Grab the blue octagon" |
| Pasos de entrenamiento | 100 000 |
| Tamaño de lote | 8 |
| Optimizador | adamw |
| Tasa de aprendizaje | 1e-05 |
| Semilla | 1000 |
| Versión de LeRobot | 0.7.2 |
| Tamaño del repositorio | 0,2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación descrito en el artículo arXiv:2304.13705. En lugar de predecir una acción por paso, el modelo predice un chunk de acciones futuras de una sola vez, lo que reduce el error de acumulación y suaviza la ejecución en robots reales. La arquitectura combina un codificador de imágenes (para las dos vistas `wrist` y `top` de 480×640) con un transformer que fusiona las representaciones visuales con el estado articular de 6 dimensiones y genera el chunk de acciones de 6 dimensiones.

El entrenamiento se ha realizado con LeRobot 0.7.2 sobre el dataset `c5bill98/blue-40-random`: 40 episodios teleoperados, 13 646 fotogramas a 30 FPS, 100 000 pasos de optimización con AdamW, lote de 8, tasa de aprendizaje 1e-05 y semilla 1000. No se documenta en la información disponible si hubo aumentos de datos, regularización adicional ni fases de refinamiento posteriores. Tampoco se especifica la composición exacta del dataset más allá de la tarea "Grab the blue octagon".

## Capacidades

- Control robótico por imitación: genera chunks de acciones de 6 dimensiones para un robot `so_follower` a partir de estado articular y dos vistas de cámara.
- Percepción visual multimodal: procesa simultáneamente las cámaras `wrist` y `top` a resolución 480×640.
- Ejecución en tiempo real: el tamaño del modelo (42,9 M de parámetros, 0,2 GB) permite inferencia a 30 FPS en hardware modesto.
- Integración con LeRobot: se ejecuta mediante `lerobot-rollout` y se reentrena con `lerobot-train`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de robótica, no un modelo de lenguaje.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Recogida de objetos en laboratorio: el modelo ejecuta la tarea "Grab the blue octagon" sobre un `so_follower` con cámaras `wrist` y `top`; es adecuado porque ha sido entrenado específicamente para esa tarea con 40 episodios teleoperados.
- Punto de partida para aprendizaje por imitación: sirve como checkpoint de referencia para comparar curvas de entrenamiento ACT con 100 000 pasos, lote 8 y lr 1e-05 antes de entrenar políticas propias.
- Validación de pipelines de LeRobot: permite comprobar la instalación, el cableado de cámaras y la calibración del robot antes de grabar datos nuevos, ejecutando `lerobot-rollout` con `--strategy.type=base`.
- Docencia y formación en robótica: ejemplo completo y reproducible del flujo grabación-entrenamiento-despliegue con un modelo pequeño (0,2 GB) que cabe en cualquier equipo.
- Benchmark interno de éxito en tareas de picking: aunque la model card no reporta tasas de éxito, el modelo puede usarse como línea base para medir mejoras al ampliar el dataset o cambiar hiperparámetros.
- Prototipado de automatización de manipulación: al predecir chunks de acciones, reduce el jitter típico de políticas paso a paso y facilita integrar el control en lazos de 30 FPS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, número de ensayos ni comparativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 42,9 M de parámetros y pesos en safetensors (0,2 GB en el repo), la inferencia cabe holgadamente en GPUs de consumo (menos de 2 GB de VRAM en fp32).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; para entrenamiento con lote 8 y dos cámaras a 480×640 se recomienda una RTX 3060 o superior, aunque no se documenta el hardware usado.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 4060 o superiores; también puede ejecutarse en CPU para inferencia a 30 FPS dado el tamaño reducido.
- Opciones de despliegue: `lerobot-rollout` (inferencia) y `lerobot-train` (entrenamiento), ambos de la librería `lerobot` 0.7.2; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; el modelo está diseñado para operar a 30 FPS (frecuencia del dataset), pero no se reportan mediciones reales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de políticas comparables en la información proporcionada. Se indica "no disponible" para la comparativa con alternativas de la misma categoría (otras políticas ACT o de imitación en LeRobot).

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `c5bill98/blue-40-random` | 42,9 M | no aplica | no disponible | no disponible | Hugging Face Hub |
| Alternativas ACT en LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible |
| Alternativas de imitación (p. ej. Diffusion Policy) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se ha entrenado con 40 episodios de una única tarea ("Grab the blue octagon"), por lo que su generalización a otras posiciones, objetos o iluminaciones es muy limitada.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erróneas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; es una política de robótica sin capacidades lingüísticas.
- Restricciones de licencia: la licencia no está especificada ("[More Information Needed]"), por lo que no se puede garantizar su uso comercial sin consultar al autor.
- Caveats para producción: no hay evaluación publicada de tasa de éxito; el modelo depende de la calibración exacta del robot `so_follower` y de las cámaras `wrist` y `top`; cambios en la resolución, en los índices de cámara o en el montaje pueden invalidar el comportamiento.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- La fecha de creación indicada (2026-12-25) es futura respecto a la información habitual del Hub; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/c5bill98/blue-40-random
- Dataset de entrenamiento: https://huggingface.co/datasets/c5bill98/blue-40-random
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=c5bill98/blue-40-random
- Artículo ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
