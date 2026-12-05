# chunbae27/act_pick_cube

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para robótica que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad del control. Este repositorio concreto, `chunbae27/act_pick_cube`, es una política entrenada con LeRobot sobre el robot `so_follower` (una variante del SO-100/SO-101 de bajo coste) para la tarea "Pick up the cube and place it on the right".

El modelo consume el estado articular de 6 dimensiones junto con dos cámaras (vista cenital y vista de muñeca, ambas a 480x640) y produce una acción de 6 dimensiones. Con 51,7 millones de parámetros, es un transformer compacto que cabe holgadamente en cualquier GPU consumer, incluso en CPU para inferencia a baja frecuencia.

Es relevante porque ejemplifica el flujo completo de LeRobot: grabación de datos de teleoperación, entrenamiento de una política ACT y despliegue en hardware real de bajo coste. El dataset asociado contiene 50 episodios y 18.472 frames a 30 FPS, un volumen pequeño que refleja el régimen típico de la robótica de imitación de laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; usa ventana de observación fija) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder. El encoder procesa las observaciones (estado articular de 6 dimensiones y las dos imágenes de 3x480x640) mediante un backbone visual tipo ResNet y proyecciones lineales; el decoder genera un chunk de acciones futuras de forma autorregresiva con consultas aprendidas. La innovación principal del método es predecir chunks de acciones en lugar de un único paso, lo que mitiga el error compounding típico de las políticas de imitación y permite un control más suave.

El entrenamiento se realizó con LeRobot 0.6.0 durante 100.000 pasos, batch size 8, optimizador AdamW con learning rate 1e-5 y semilla 1000. El dataset `chunbae27/pick-cube` contiene 50 episodios (18.472 frames a 30 FPS) de teleoperación sobre la tarea de recoger un cubo y colocarlo a la derecha. No se documenta uso de RLHF, DPO ni aumentación de datos adicional.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones (típicamente posición articular de un brazo de 6 DoF) a partir de estado y dos cámaras.
- Aprendizaje por imitación: reproduce la tarea "Pick up the cube and place it on the right" tal como fue teleoperada.
- Fusión multimodal: integra estado propioceptivo y dos vistas RGB (cenital y de muñeca) en una única política.
- Predicción de chunks de acciones: salida secuencial que reduce el jitter y mejora la estabilidad del control.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Pick-and-place de laboratorio: replicar la tarea de recoger un cubo y depositarlo a la derecha en un banco de pruebas con robot SO-100/SO-101 y dos cámaras, sirviendo como baseline reproducible para experimentos de imitación.
- Docencia y formación en robótica: usar el repo como ejemplo completo del pipeline LeRobot (grabación, entrenamiento, rollout) en cursos universitarios o talleres.
- Prototipado rápido de políticas: partir de esta política y reentrenar con `lerobot-train` sobre un dataset propio para adaptar la tarea a un nuevo objeto o posición.
- Benchmark interno de hardware: medir latencia de inferencia y estabilidad del control en distintas GPUs o en CPU antes de escalar a políticas mayores.
- Investigación en aprendizaje por imitación: comparar ACT con otras políticas de LeRobot (Diffusion Policy, VQ-BeT) sobre la misma tarea y dataset para estudiar robustez y tasa de éxito.
- Demostraciones de robótica de bajo coste: desplegar en ferias o demostraciones públicas donde se requiere un brazo asequible y una política ligera que corra en un portátil con GPU consumer.
- Recolección de datos aumentada: usar la política como inicialización para DAgger o correcciones humanas, reduciendo el número de episodios necesarios para nuevas variantes de la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (tabla de éxito vacía).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 51,7 M de parámetros; en la práctica el cuello de botella es el backbone visual y el preprocesado de dos imágenes de 480x640, que eleva el uso a 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB, como RTX 3050, RTX 4060, RTX 4090, A100 o H100; también funciona en CPU para inferencia a baja frecuencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), scripts Python con la librería `lerobot`, exportación a TorchScript/ONNX no documentada oficialmente.
- Latencia y throughput estimados: no disponibles; dependen del hardware, de la resolución de las cámaras y de la frecuencia de control del robot (30 FPS en entrenamiento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chunbae27/act_pick_cube | 51,7 M | estado 6D + 2 imagenes 480x640 | Pick-and-place de cubo | Apache 2.0 | Hugging Face (LeRobot) |
| ACT original (paper 2304.13705) | no disponible | estado + imagenes | Manipulacion general | codigo abierto (ver paper) | Paper + repos de referencia |
| Diffusion Policy (LeRobot) | variable segun config | estado + imagenes | Manipulacion general | Apache 2.0 (LeRobot) | Hugging Face (LeRobot) |
| VQ-BeT (LeRobot) | variable segun config | estado + imagenes | Manipulacion general | Apache 2.0 (LeRobot) | Hugging Face (LeRobot) |

La comparación directa con otras políticas concretas no está disponible porque este repo no publica métricas de éxito. Las alternativas citadas son métodos implementados en LeRobot que pueden entrenarse sobre el mismo dataset para comparar.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasa de éxito medida en robot real, por lo que no se puede afirmar robustez ni generalización.
- Dataset muy pequeño: 50 episodios y 18.472 frames son insuficientes para generalizar a posiciones, iluminación u objetos distintos a los del entrenamiento.
- Especificidad de hardware: la política está entrenada para `so_follower` con cámaras `overhead` y `wrist`; cambiar la cinemática, la resolución o los nombres de cámara invalida el modelo.
- Sin capacidades lingüísticas ni de razonamiento: no es un LLM y no debe usarse para tareas de texto, código o agentes.
- Riesgo de sobreajuste al entorno de grabación: cambios en la mesa, el cubo o la iluminación pueden degradar el rendimiento sin previo aviso.
- Sesgos de los datos de teleoperación: la política reproduce los sesgos del operador humano (velocidad, trayectorias, posiciones preferidas).
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación hace recomendable validar en el entorno de destino antes de producción.
- No se documentan cuantizaciones ni formatos alternativos; el despliegue está atado a la librería LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chunbae27/act_pick_cube
- Dataset de entrenamiento: https://huggingface.co/datasets/chunbae27/pick-cube
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=chunbae27/pick-cube
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
