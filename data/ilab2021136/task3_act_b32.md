# ilab2021136/task3_act_b32

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para robótica que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación. Este repositorio concreto, `ilab2021136/task3_act_b32`, es una política entrenada con LeRobot sobre un robot de tipo `so_follower` (SO-100/SO-101) equipado con dos cámaras (vista superior y muñeca), para la tarea de mover cubos de una cesta a un papel.

El modelo consume el estado articular (vector de 6 dimensiones) y dos imágenes RGB de 480x640, y produce un vector de acción de 6 dimensiones. Se entrenó durante 150.000 pasos con batch de 16 sobre un dataset de 50 episodios y 54.682 fotogramas a 30 FPS, todo grabado mediante teleoperación. Es un modelo pequeño (51,7 millones de parámetros, ~0,2 GB) que cabe holgadamente en cualquier GPU consumer.

Su relevancia es práctica: demuestra el flujo completo de LeRobot para entrenar y desplegar políticas de imitación en robots de bajo coste, con licencia Apache 2.0 y pesos en safetensors. No es un modelo de lenguaje ni un VLM: es una política visuomotora especializada, por lo que sus capacidades están acotadas a la tarea y al robot con los que se entrenó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política visuomotora; ventana de observación definida por la configuración de ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no procesa lenguaje; la instrucción de tarea se pasa como texto al rollout) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación en robótica que, en lugar de predecir una acción por paso, predice un chunk de acciones futuras. Esto mitiga el problema de compounding error típico de las políticas paso a paso y permite un control más suave. La política combina un backbone visual (codificador de imágenes de las cámaras `top` y `wrist`) con un transformer que fusiona las observaciones visuales y el estado articular `(6,)` para emitir acciones `(6,)`. La entrada visual es de 3x480x640 por cámara.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `ilab2021136/pick-cube_20261209_154111`: 50 episodios, 54.682 fotogramas a 30 FPS, tarea "Move all cubes from the basket to the paper". Configuración: 150.000 pasos, batch 16, optimizador AdamW, learning rate 2e-05, semilla 1000. No se documenta composición adicional del dataset, aumento de datos ni fases de RLHF/DPO (no aplicables a este tipo de política). El método subyacente está descrito en el paper arXiv:2304.13705.

## Capacidades

- Control visuomotor de un robot `so_follower` a partir de dos cámaras (superior y muñeca) y el estado articular de 6 dimensiones.
- Predicción de chunks de acciones de 6 dimensiones para manipulación de objetos.
- Ejecución de la tarea específica "Move all cubes from the basket to the paper" en el entorno de entrenamiento.
- Integración con el stack LeRobot (`lerobot-rollout`, `lerobot-train`) y con el Hub de Hugging Face.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento en lenguaje natural.
- No tiene capacidades multilingües ni de generación de texto: es una política de robótica, no un LLM.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de las dos cámaras de entrada.

## Casos de uso

- Replicación de la tarea pick-and-place en un SO-100/SO-101: desplegar la política con `lerobot-rollout` para mover cubos de una cesta a un papel en un banco de pruebas, siempre que el robot y las cámaras coincidan con la configuración de entrenamiento.
- Base para fine-tuning en tareas similares: partir de estos pesos y reentrenar con `lerobot-train` sobre un dataset propio de manipulación de objetos pequeños, aprovechando que la política ya ha aprendido representaciones visuales útiles.
- Docencia y formación en aprendizaje por imitación: usar el repositorio como ejemplo completo de pipeline LeRobot (grabación, entrenamiento, rollout) en cursos de robótica.
- Prototipado rápido de automatización de laboratorio: integrar la política en una celda robotizada de bajo coste para tareas repetitivas de clasificación de piezas.
- Validación de hardware y calibración: ejecutar la política como prueba de humo para verificar que cámaras, brazos y puertos funcionan correctamente antes de entrenar políticas nuevas.
- Investigación en robustez visuomotora: evaluar cómo varía el éxito al cambiar posiciones de objetos, iluminación o distracciones, usando la política como línea base ACT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real (tabla de éxito vacía).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 millones de parámetros en fp32 el peso ronda los 0,2 GB, por lo que cualquier GPU con 4 GB o más es suficiente para la política (el consumo real lo dominan los buffers de imagen).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) o incluso CPU para inferencia; para entrenamiento se recomienda GPU con al menos 8-12 GB por el batch de imágenes.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas actuales.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch; no se documentan despliegues vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política de robótica).
- Latencia y throughput estimados: no disponibles; dependen del robot, las cámaras y la frecuencia de control (el dataset se grabó a 30 FPS).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ilab2021136/task3_act_b32` (este) | 51,7 M | 2 imágenes 480x640 + estado (6,) | Manipulación pick-and-place en SO follower | Apache 2.0 | Hugging Face (LeRobot) |
| ACT original (paper 2304.13705) | no disponible | Configurable | Imitación genérica con chunks de acción | según implementación | Paper y código de referencia |
| Políticas LeRobot de la comunidad (p. ej. Diffusion Policy) | variable | Variable | Manipulación | variable | Hugging Face (LeRobot) |

No se dispone de datos de rendimiento comparables publicados para este repositorio concreto; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: la política solo se ha entrenado para la tarea "Move all cubes from the basket to the paper" y el robot `so_follower`; fuera de ese entorno su comportamiento no está garantizado.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que no se puede afirmar su robustez.
- Dependencia de la configuración de hardware: los nombres de cámara (`top`, `wrist`), sus índices y la calibración deben coincidir con los del entrenamiento; cualquier cambio degrada el rendimiento.
- Dataset pequeño: 50 episodios y 54.682 fotogramas son limitados; probable sobreajuste al entorno y a las posiciones de los objetos vistas durante la grabación.
- Riesgo de fallo silencioso: al no haber evaluación, no se conocen los modos de fallo (caídas de objetos, colisiones, agarres fallidos).
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- No apta para tareas de lenguaje, razonamiento o generación de texto; no debe confundirse con un modelo de propósito general.
- Sin información sobre sesgos: no disponible, aunque al ser una política visuomotora los sesgos relevantes serían de entorno y datos, no lingüísticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilab2021136/task3_act_b32
- Dataset de entrenamiento: https://huggingface.co/datasets/ilab2021136/pick-cube_20261209_154111
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ilab2021136/pick-cube_20261209_154111
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
