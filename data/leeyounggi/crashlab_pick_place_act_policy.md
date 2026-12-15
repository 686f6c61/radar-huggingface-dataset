# Leeyounggi/crashlab_pick_place_act_policy

## Resumen

`crashlab_pick_place_act_policy` es una política de imitación robótica basada en el método ACT (Action Chunking with Transformers), publicada por el usuario Leeyounggi en Hugging Face y entrenada con la librería LeRobot. El modelo aprende una tarea concreta de «pick and place» a partir de 87 episodios de datos teleoperados (355.675 fotogramas a 30 FPS) recogidos con un robot Alice M1 y una única cámara denominada `left_view`.

A diferencia de los modelos de lenguaje, esta política no genera texto ni razona de forma general: consume el estado del robot (vector de 21 dimensiones) y una imagen RGB de 3×360×640, y produce un vector de acción de 21 dimensiones que representa un fragmento de trayectoria (action chunk). El método ACT, descrito en el paper arXiv:2304.13705, predice secuencias cortas de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación.

Su relevancia es acotada pero práctica: sirve como ejemplo reproducible de un pipeline completo de imitación con LeRobot (dataset, entrenamiento de 80.000 pasos y despliegue mediante `lerobot-rollout`), con pesos en formato safetensors y licencia Apache 2.0. El repositorio ocupa 0,2 GB y los metadatos del Hub indican 51.699.349 parámetros en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación con codificador visual y decodificador de chunks de acción |
| Parametros totales | 51.699.349 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de robótica; ventana de observación e historial definida por la configuración ACT de LeRobot) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT: un codificador visual procesa la imagen `observation.images.left_view` (3×360×640) y se combina con el estado propioceptivo `observation.state` (21 dimensiones) para alimentar un transformer que predice un chunk de acciones de forma (21,). El entrenamiento se realizó con LeRobot 0.6.0 durante 80.000 pasos, con batch size 16, optimizador AdamW, learning rate 1e-05 y semilla 1000, sobre el dataset `Leeyounggi/crashlab_pick_place` (87 episodios, 355.675 fotogramas a 30 FPS, tarea «pick and place»).

No se documenta en la información disponible el número de tokens de entrenamiento (no aplica), la composición del dataset más allá de los episodios y fotogramas indicados, ni si se aplicaron técnicas de RLHF o DPO (no procede en imitación supervisada). Tampoco se detallan innovaciones adicionales más allá del propio mecanismo de action chunking del método ACT.

## Capacidades

- Control robótico por imitación para la tarea «pick and place» sobre robot Alice M1.
- Entrada multimodal: estado propioceptivo de 21 dimensiones e imagen RGB de una cámara (`left_view`, 3×360×640).
- Salida de chunks de acción de 21 dimensiones para ejecución en bucle cerrado a 30 FPS.
- Ejecución mediante `lerobot-rollout` con estrategia `base` (sin grabación de episodios) o con grabación.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de entradas de audio.

## Casos de uso

- Automatización de pick and place en laboratorio: el modelo ejecuta la tarea aprendida sobre un Alice M1 con la cámara `left_view`, replicando las trayectorias teleoperadas de los 87 episodios de entrenamiento.
- Prototipado de pipelines de imitación con LeRobot: sirve como referencia para validar el flujo `lerobot-train` → `lerobot-rollout` antes de entrenar políticas propias con datasets mayores.
- Evaluación de reproducibilidad: al estar publicados los hiperparámetros (80.000 pasos, batch 16, AdamW, lr 1e-05, semilla 1000) y el dataset, permite reproducir el entrenamiento y comparar resultados.
- Benchmark interno de manipulación: puede usarse como línea base para medir tasas de éxito de nuevas políticas en la misma tarea y con el mismo robot.
- Docencia y formación en robótica de imitación: ejemplo completo y ligero (0,2 GB) para explicar action chunking, codificación visual y despliegue en robot real.
- Integración en flujos de recogida y colocación de objetos en entornos controlados: adecuado cuando la posición de objetos, iluminación y robot son similares a los del dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real (tasas de éxito por tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y una entrada de imagen de 3×360×640, el modelo es ligero y cabe holgadamente en GPUs de consumo, aunque no se publica una cifra concreta.
- GPU recomendadas: no disponible; el entrenamiento se realizó con `--policy.device=cuda`, sin especificar modelo de GPU.
- Cabe en GPU de consumo: previsiblemente sí (por tamaño de pesos y entrada), pero no se confirma en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=Leeyounggi/crashlab_pick_place_act_policy`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput estimados: no disponible; la ejecución está pensada para control a 30 FPS según la tasa del dataset.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Leeyounggi/crashlab_pick_place_act_policy` | Política ACT (LeRobot) | 51,7 M | no aplica | Sin evaluación publicada | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot (genéricas) | Política ACT | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy (LeRobot) | Política de difusión | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face / LeRobot |
| Políticas π0 / OpenVLA (referencia general) | VLA | no disponible en esta búsqueda | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada; la comparativa se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser una política de imitación, hereda las condiciones del dataset (posiciones, iluminación, robot y cámara concretos).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento (nuevos objetos, posiciones o iluminación).
- Limitaciones de contexto o idioma: no aplica idioma; la política está ligada a una única cámara (`left_view`) y a un robot Alice M1 con estado de 21 dimensiones.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales.
- Caveats para producción: no hay evaluación publicada de tasa de éxito, el dataset es pequeño (87 episodios), el repositorio tiene 0 descargas y 0 likes (posible falta de validación comunitaria) y la fecha de creación indicada es 2026-12-15, lo que conviene verificar antes de confiar en los metadatos.
- La configuración de ejemplo de `lerobot-rollout` usa cámaras de 640×480 mientras que la observación entrenada es 3×360×640; es necesario ajustar la resolución y los nombres de cámara a las claves de observación del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Leeyounggi/crashlab_pick_place_act_policy
- Dataset: https://huggingface.co/datasets/Leeyounggi/crashlab_pick_place
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Leeyounggi/crashlab_pick_place
