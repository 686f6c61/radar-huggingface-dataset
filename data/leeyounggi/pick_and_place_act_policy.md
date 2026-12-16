# Leeyounggi/pick_and_place_act_policy

## Resumen

`pick_and_place_act_policy` es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv 2304.13705. La desarrolla el usuario Leeyounggi y se ha entrenado y publicado en el Hub mediante LeRobot, la librería de aprendizaje automático para robótica real de Hugging Face. El modelo resuelve una tarea concreta de manipulación: recoger y colocar objetos ("pickandplace") con un robot de tipo Alice M1 equipado con una cámara `left_view`.

A diferencia de un modelo de lenguaje, ACT es una política visuomotora: consume el estado articular del robot y una imagen de cámara, y produce un fragmento (chunk) de acciones de 21 dimensiones en lugar de un único paso, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El checkpoint tiene 51.699.349 parámetros y ocupa 0,2 GB en el repositorio, con pesos en formato safetensors.

Su relevancia es práctica: sirve como ejemplo reproducible de un flujo completo de imitación con LeRobot (grabación de datos, entrenamiento y despliegue en robot real) y como punto de partida para quien quiera adaptar una política ACT a su propia tarea. No es un modelo de propósito general ni tiene capacidades de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ACT (Action Chunking with Transformers) para imitación visuomotora |
| Parametros totales | 51.699.349 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política por observación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice chunks de acciones cortos en lugar de pasos individuales. La política combina un codificador visual (procesa la imagen `observation.images.left_view` de forma `(3, 360, 640)`) con un transformer que fusiona la observación visual con el estado del robot (`observation.state`, vector de 21 dimensiones, y `observation.full_state`, vector de 33 dimensiones) y genera como salida un vector `action` de 21 dimensiones. El mecanismo de chunking, junto con el ensamblaje temporal de los chunks, es la innovación principal del método y suele traducirse en tasas de éxito altas en tareas de manipulación teleoperada.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `Leeyounggi/pick_and_place`: 20 episodios, 159.286 frames a 30 FPS, tarea "pickandplace". La configuración fue de 20.000 pasos, batch size 16, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni datos adicionales fuera del dataset citado.

## Capacidades

- Generación de acciones de control para un robot Alice M1 en la tarea "pickandplace".
- Predicción de chunks de acción de 21 dimensiones a partir de estado articular e imagen.
- Fusión de observación visual (cámara `left_view`) con estado del robot (`observation.state` y `observation.full_state`).
- Ejecución autónoma de la política en bucle mediante `lerobot-rollout`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de entrada de audio.

## Casos de uso

- Automatización de pick-and-place en laboratorio: la política ejecuta la tarea "pickandplace" sobre un Alice M1 con la cámara `left_view`, usando chunks de acción para reducir el error acumulado en secuencias largas.
- Punto de partida para reentrenar con datos propios: el flujo `lerobot-train --policy.type=act` permite sustituir el dataset `Leeyounggi/pick_and_place` por grabaciones propias y obtener una política adaptada a otra tarea de manipulación.
- Evaluación de infraestructura de imitación: sirve para validar la cadena completa de LeRobot (instalación, calibración de hardware, grabación, entrenamiento y rollout) antes de invertir en un dataset mayor.
- Docencia y formación en robótica: ejemplo reproducible de ACT con configuración documentada (20.000 pasos, batch 16, AdamW, lr 1e-5) para explicar aprendizaje por imitación en robots reales.
- Benchmark interno de políticas: comparar la tasa de éxito de esta política frente a otras variantes ACT entrenadas con el mismo dataset y configuración.
- Integración en pipelines de investigación: usar el checkpoint como línea base en experimentos de manipulación con un solo punto de vista y estado articular de 21 dimensiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51,7 M de parámetros y una imagen de entrada de 3x360x640, el checkpoint de 0,2 GB es pequeño, pero no se documenta el consumo real.
- GPU recomendadas: no disponible. El entrenamiento se hizo con `--policy.device=cuda`, lo que implica uso de GPU NVIDIA, pero no se especifica modelo.
- Cabe en GPU de consumo: no disponible como dato confirmado; por tamaño de pesos es plausible en GPUs de consumo, pero no hay medición publicada.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=Leeyounggi/pick_and_place_act_policy`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints ACT ni políticas comparables con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Entrenada para una única tarea ("pickandplace") y un único robot (Alice M1); no se espera generalización a otras tareas, objetos o morfologías sin reentrenamiento.
- Depende de una sola cámara (`left_view`) y de las claves de observación exactas (`observation.state`, `observation.full_state`, `observation.images.left_view`); si los nombres o formas no coinciden, la política no funciona.
- Dataset pequeño: 20 episodios y 159.286 frames; es probable que la robustez ante cambios de iluminación, posiciones de objetos o distracciones sea limitada.
- Sin resultados de evaluación publicados, por lo que no hay evidencia cuantitativa de tasa de éxito en robot real.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingües ni de razonamiento simbólico.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Leeyounggi/pick_and_place_act_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/Leeyounggi/pick_and_place
- Artículo ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Leeyounggi/pick_and_place
