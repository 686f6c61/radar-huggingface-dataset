# clickpclick/modo-pusht-diffusion

## Resumen

modo-pusht-diffusion es una política de control visuomotor entrenada con el algoritmo Diffusion Policy y empaquetada en el ecosistema LeRobot de Hugging Face. El modelo resuelve una tarea concreta de manipulación robótica: empujar un bloque con forma de T hasta una zona objetivo. Lo desarrolla el usuario clickpclick y se distribuye como un checkpoint de 76.080.066 parámetros en formato safetensors, con un tamaño de repositorio de 0,3 GB.

A diferencia de un modelo de lenguaje, esta política consume observaciones visuales de 128x128 píxeles y un vector de estado de 2 dimensiones, y produce acciones de 2 dimensiones (más un delta de acción de 2 dimensiones). La arquitectura subyacente es un proceso de difusión generativo que modela la distribución de trayectorias de acción, lo que permite generar secuencias suaves y multimodales adecuadas para tareas de contacto rico.

Es relevante como ejemplo reproducible de imitación robótica de extremo a extremo: el dataset de entrenamiento (1000 episodios, 158.805 fotogramas a 50 FPS) y la configuración de entrenamiento (40.000 pasos, batch 64, Adam con learning rate 1e-4) están publicados, lo que facilita la replicación y el ajuste fino sobre el mismo robot `modo_pusher`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo de difusión para control visuomotor) sobre red neuronal; detalles internos de la red no disponibles |
| Parametros totales | 76.080.066 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, sin ventana de contexto textual; horizonte de acción no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La política sigue el método Diffusion Policy, que trata el control visuomotor como un proceso generativo de difusión: en lugar de predecir una acción única de forma determinista, el modelo aprende a generar trayectorias de acción multi-paso muestreando ruido y refinándolo iterativamente. Esto produce movimientos suaves y permite representar distribuciones multimodales de acciones, lo que resulta especialmente útil en manipulación con contacto físico. La entrada combina una imagen RGB de 3x128x128 y un estado de 2 dimensiones; la salida es una acción de 2 dimensiones junto con un delta de acción de 2 dimensiones.

El entrenamiento se realizó sobre el dataset clickpclick/modo-pusht-expert-lerobot-pixels, compuesto por 1000 episodios y 158.805 fotogramas grabados a 50 FPS para la tarea "Push the T-shaped block into the target zone". La configuración reportada es de 40.000 pasos de entrenamiento, batch size 64, optimizador Adam, learning rate 0,0001 y semilla 1000, usando LeRobot 0.7.1. No se especifica en la información disponible si hubo RLHF, DPO ni detalles sobre la composición exacta del dataset más allá de los episodios y fotogramas indicados.

## Capacidades

- Generación de trayectorias de acción para control visuomotor de un robot manipulador de tipo `modo_pusher`.
- Procesamiento de observaciones visuales (imagen RGB 3x128x128) y de estado proprioceptivo (vector de 2 dimensiones).
- Producción de acciones de 2 dimensiones y deltas de acción de 2 dimensiones.
- Ejecución de la tarea específica de empujar un bloque en forma de T hacia una zona objetivo.
- Integración con el pipeline de LeRobot para rollout en robot real mediante el comando `lerobot-rollout`.
- No dispone de tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües ni modos de pensamiento; es una política de robótica, no un modelo de lenguaje.

## Casos de uso

- Automatización de una celda de manipulación con robot `modo_pusher`: la política ejecuta la tarea de empuje del bloque en T de forma autónoma tras calibrar el robot y las cámaras, usando `lerobot-rollout` con la ruta del checkpoint.
- Replicación de experimentos de imitación robótica: investigadores pueden reproducir el entrenamiento a partir del dataset público y la configuración documentada (40.000 pasos, batch 64, lr 1e-4) para validar resultados.
- Base para ajuste fino en tareas de contacto rico: al ser una Diffusion Policy, sirve como punto de partida para entrenar variantes sobre nuevos objetos o posiciones, aprovechando la generación de trayectorias suaves.
- Docencia y demostraciones de aprendizaje por imitación: el repositorio incluye comandos de rollout y entrenamiento que permiten montar una práctica completa con LeRobot.
- Evaluación comparativa de políticas de difusión frente a políticas deterministas en tareas de empuje, usando el mismo dataset y robot.
- Integración en pipelines de investigación de robótica con Hugging Face Hub: el checkpoint puede cargarse directamente por identificador (`clickpclick/modo-pusht-diffusion`) en scripts de LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76 millones de parámetros en safetensors (0,3 GB de repositorio), la huella en memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, una GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería suficiente, aunque no se confirma en la model card.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del checkpoint, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia en robot, `lerobot-train` para entrenamiento), con soporte de dispositivo CUDA según la configuración de entrenamiento (`--policy.device=cuda`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de la misma categoría (políticas de difusión para el robot `modo_pusher` o tareas equivalentes) con datos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia no está especificada ("More Information Needed"), por lo que no se puede confirmar el uso comercial.
- No se han publicado resultados de evaluación en robot real; se desconoce la tasa de éxito de la política.
- Está entrenada para un robot y una tarea concretos (`modo_pusher`, empujar un bloque en T), por lo que no generaliza a otros robots u objetos sin reentrenamiento.
- Las cámaras y sus índices deben coincidir con las claves de observación del entrenamiento; una configuración distinta puede degradar el rendimiento.
- No hay información sobre sesgos, alucinación (no aplica en el sentido lingüístico) ni limitaciones idiomáticas, al no ser un modelo de lenguaje.
- El modelo se creó y actualizó en diciembre de 2026 según los metadatos, con 0 descargas y 0 likes, lo que sugiere escasa validación por parte de la comunidad.
- Para producción, conviene validar la política en el robot objetivo antes de desplegarla, dado que no hay métricas de éxito publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clickpclick/modo-pusht-diffusion
- Dataset de entrenamiento: https://huggingface.co/datasets/clickpclick/modo-pusht-expert-lerobot-pixels
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=clickpclick/modo-pusht-expert-lerobot-pixels
