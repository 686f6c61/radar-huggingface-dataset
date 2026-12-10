# ilab2021136/task3_v2

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación robótica. Este repositorio concreto, `ilab2021136/task3_v2`, es una política entrenada con LeRobot sobre un robot `so_follower` (SO-100/SO-101) para la tarea "Move all cubes from the basket to the paper".

El modelo consume el estado articular de 6 dimensiones y dos cámaras (vista superior y vista de muñeca, ambas a 480x640) y produce un vector de acción de 6 dimensiones. Con 51,67 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto pensado para inferencia en tiempo real sobre hardware de consumo, no para generación de texto.

Es relevante como ejemplo práctico de política robótica de código abierto con licencia Apache 2.0, entrenada sobre un dataset propio de 50 episodios y 54.682 fotogramas a 30 FPS. No obstante, se trata de un artefacto de investigación sin resultados de evaluación publicados, por lo que su utilidad queda limitada al dominio exacto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; ventana de observación definida por la configuración de ACT, no documentada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; LeRobot no documenta cuantizaciones para esta política) |
| Idiomas soportados | no aplica (modelo de robótica; las instrucciones de tarea son cadenas de texto en inglés, p. ej. "Move all cubes from the basket to the paper") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (codificador de imágenes para las dos cámaras) con un transformer que modela la secuencia de observaciones y emite un *chunk* de acciones futuras. La predicción por fragmentos, en lugar de paso a paso, es la innovación central del método: mitiga el sesgo de compounding error típico de las políticas de imitación y permite un control más suave. La entrada `observation.state` es un vector de 6 dimensiones y las dos entradas visuales son tensores `(3, 480, 640)`; la salida `action` es un vector de 6 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `ilab2021136/pick-cube_20261209_154111` (50 episodios, 54.682 fotogramas, 30 FPS), con 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta composición del dataset más allá de la tarea, ni uso de RLHF/DPO (no aplica en imitación supervisada). Tampoco se especifica la variante exacta de ACT (resolución del chunk, número de capas, dimensión del modelo).

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un robot `so_follower`.
- Percepción visual multimodal: procesa simultáneamente una cámara superior y una cámara de muñeca.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Ejecución de una tarea concreta condicionada por una instrucción textual ("Move all cubes from the basket to the paper").
- Predicción de fragmentos de acción (action chunking) para movimiento más estable.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni generación de texto libre.
- No dispone de capacidades multilingües ni de modo de razonamiento explícito.

## Casos de uso

- Automatización de pick-and-place en laboratorio: la política puede recoger cubos de una cesta y depositarlos sobre papel, replicando la tarea exacta de entrenamiento con el mismo robot y la misma disposición de cámaras.
- Banco de pruebas para investigación en imitación: sirve como referencia para comparar variantes de ACT, ajustes de chunk size o estrategias de data augmentation sobre un dataset pequeño y reproducible.
- Prototipado rápido con LeRobot: permite validar el pipeline `lerobot-rollout` y la integración hardware-software antes de escalar a tareas más complejas.
- Generación de datos sintéticos de evaluación: al ejecutar la política de forma repetida se pueden recolectar trayectorias para analizar fallos y sesgos del modelo.
- Educación y divulgación en robótica: ejemplo didáctico de entrenamiento de una política visuomotora con hardware asequible (SO-100/SO-101) y código abierto.
- Base para fine-tuning en tareas similares: al estar bajo Apache 2.0, puede reentrenarse sobre nuevos datasets de manipulación con la misma configuración de robot y cámaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (51,67 M de parámetros, ~0,2 GB de pesos); el cuello de botella real es el procesamiento de dos imágenes de 480x640 a 30 FPS.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; una RTX 3060/4060 es suficiente. Para entrenamiento se recomienda RTX 4090, A100 o H100 por el coste de 100.000 pasos con batch 8.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU NVIDIA modernas e incluso en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de política).
- Latencia y throughput: no disponibles; la model card no reporta métricas de tiempo de inferencia ni de frecuencia de control efectiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ilab2021136/task3_v2` (este) | 51,67 M | no disponible | sin evaluación publicada | Apache 2.0 | Hugging Face |
| Diffusion Policy (referencia LeRobot) | variable según configuración | no disponible | reportado en paper original, no en este repo | MIT/Apache según implementación | Hugging Face / GitHub |
| ACT original (paper 2304.13705) | ~80 M en configuraciones típicas | no disponible | reportado en paper (ALOHA) | MIT (código de referencia) | GitHub |

La comparación con alternativas concretas no está disponible con datos verificables en la información proporcionada; las cifras de Diffusion Policy y ACT original corresponden a sus publicaciones y no a este repositorio.

## Limitaciones y advertencias

- Sin resultados de evaluación: no hay evidencia publicada de tasa de éxito en el mundo real.
- Dominio muy restringido: entrenado para una única tarea, un único tipo de robot y una disposición fija de cámaras; no generaliza a otras tareas sin reentrenamiento.
- Dataset pequeño: 50 episodios y 54.682 fotogramas, lo que aumenta el riesgo de sobreajuste y de fallos ante cambios de iluminación, posiciones de objetos o distractores.
- Sensible a la calibración: cambios en la cámara, el puerto o la cinemática del robot invalidan la política.
- Sin capacidades de lenguaje: la instrucción textual solo actúa como condicionamiento de tarea; no hay comprensión semántica general.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación hace desaconsejable su despliegue en producción sin validación propia.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí de acciones incorrectas o inseguras en entornos no controlados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilab2021136/task3_v2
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
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
