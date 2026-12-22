# mrpero23/g05_sort1

## Resumen

`mrpero23/g05_sort1` es un checkpoint de política robótica de imitación (visión-lenguaje-acción) publicado por el usuario mrpero23 en Hugging Face, obtenido mediante fine-tuning del modelo base `lerobot/g05_so101`, que a su vez deriva de G0.5 de Galaxea. G0.5 es un modelo visión-lenguaje-acción que genera texto de cadena de pensamiento y acciones de robot en un único flujo autorregresivo sobre un backbone Qwen3.5.

El modelo está especializado en una única tarea: "sort cubes based on colors" (clasificar cubos por color), entrenado sobre un dataset propio de 100 episodios y 140.937 fotogramas a 30 FPS, con un total de 26.000 pasos de entrenamiento. Consume el estado articular del robot (6 dimensiones) y tres cámaras de 256x256 píxeles, y produce un vector de acción de 6 dimensiones para un robot `so_follower` (SO-101).

Su relevancia es acotada: no es un modelo de propósito general, sino un ejemplo reproducible de fine-tuning de una VLA sobre LeRobot 0.7.0 para una tarea de manipulación concreta. El repositorio ocupa 110 GB y se distribuye bajo la licencia comunitaria de G0.5, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-acción (VLA) autorregresiva sobre backbone Qwen3.5; cadena de pensamiento y acciones en un único flujo |
| Parametros totales | No disponible (el recuento de parámetros del Hub está sin verificar y no debe inferirse del tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (G0.5 Community License Agreement, solo uso no comercial) |
| Formato de pesos | safetensors |
| Tipo de robot | so_follower (SO-101) |
| Camaras | fix, grip (más empty_1 como entrada visual) |
| Entrada observation.state | STATE, forma (6,) |
| Entrada observation.images.fix | VISUAL, forma (3, 256, 256) |
| Entrada observation.images.empty_1 | VISUAL, forma (3, 256, 256) |
| Entrada observation.images.grip | VISUAL, forma (3, 256, 256) |
| Salida action | ACTION, forma (6,) |
| Libreria | lerobot 0.7.0 |
| Tamano del repositorio | 110,0 GB |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de G0.5: un modelo visión-lenguaje-acción que emite texto de razonamiento (cadena de pensamiento) y comandos de acción del robot en una misma secuencia autorregresiva, apoyado sobre un backbone de la familia Qwen3.5. En esta ficha no se dispone de detalles adicionales sobre el número de capas, dimensiones ocultas, mecanismo de atención ni sobre el proceso de entrenamiento original de G0.5.

El fine-tuning se realizó con LeRobot 0.7.0 sobre el dataset `mrpero23/sort1_20261220_122137_no_fix1`: 100 episodios, 140.937 fotogramas a 30 FPS, tarea "sort cubes based on colors". La configuración de entrenamiento fue de 26.000 pasos, batch size 16, optimizador AdamW, learning rate 8e-05 y semilla 1000. No se documenta el uso de RLHF, DPO ni refuerzo por recompensa; el procedimiento es de aprendizaje por imitación supervisada a partir de demostraciones.

## Capacidades

- Generación de acciones de robot de 6 grados de libertad para el brazo `so_follower` (SO-101) a partir de observaciones multimodales.
- Fusión de tres flujos visuales (cámaras `fix`, `grip` y `empty_1`) con el estado articular del robot.
- Generación de cadena de pensamiento textual junto con la acción, en un único flujo autorregresivo (etiquetas think del modelo base G0.5).
- Ejecución de una tarea de manipulación concreta: clasificación de cubos por color.
- Control en bucle cerrado a 30 FPS mediante `lerobot-rollout`.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, multilingüismo ni visión general fuera del contexto robótico.

## Casos de uso

- Clasificación de cubos por color en laboratorio: el modelo ejecuta la tarea "sort cubes based on colors" sobre un SO-101 equipado con las cámaras `fix`, `grip` y `empty_1`, usando `lerobot-rollout` con `--strategy.type=base` y `--task="sort cubes based on colors"`. Es adecuado porque fue entrenado específicamente sobre 100 episodios de esa tarea.
- Banco de pruebas de aprendizaje por imitación: sirve como referencia reproducible para validar el flujo completo de LeRobot 0.7.0 (grabación de datos, entrenamiento con `lerobot-train`, despliegue con `lerobot-rollout`) antes de escalar a tareas propias.
- Punto de partida para fine-tuning adicional: al derivar de `lerobot/g05_so101`, puede reentrenarse con `--policy.path=lerobot/g05_so101` sobre nuevos datasets de manipulación con el mismo robot y configuración de cámaras.
- Investigación en políticas VLA con razonamiento explícito: permite estudiar cómo la cadena de pensamiento textual del backbone Qwen3.5 se correlaciona con la secuencia de acciones generadas en una tarea de sorting.
- Evaluación de robustez visual en manipulación: al depender de tres cámaras de 256x256, es útil para medir el impacto de cambios de iluminación, posiciones de objetos o distractores en la tasa de éxito (aunque el autor no ha publicado todavía resultados de evaluación).
- Docencia y demostraciones de robótica de bajo coste: el SO-101 es un brazo de bajo coste y el checkpoint se ejecuta con la CLI de LeRobot, lo que facilita montar una demo funcional de imitación visual-acción en un entorno académico.
- Integración en pipelines de datos robóticos: el formato de observaciones y acciones (vectores de 6 dimensiones más imágenes 256x256) encaja con los esquemas estándar de LeRobot y con el visualizador de datasets del Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (110,0 GB) no permite inferir el tamaño de los pesos ni la VRAM necesaria, según la advertencia del propio Hub.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot 0.7.0 mediante `lerobot-rollout` (inferencia en robot) y `lerobot-train` (fine-tuning con `--policy.device=cuda`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La única referencia temporal es la tasa de captura del dataset, 30 FPS, y la duración de ejecución configurable con `--duration` en `lerobot-rollout`.
- Requisitos adicionales: puerto serie del robot `so_follower` y cámaras OpenCV configuradas con nombres coincidentes con las claves de observación (`fix`, `grip`, `empty_1`).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mrpero23/g05_sort1 | VLA fine-tuned para sorting de cubos | No disponible | No disponible | Sin evaluación publicada | G0.5 Community License (no comercial) | Hugging Face, 0 descargas, 0 likes |
| lerobot/g05_so101 | VLA base para SO-101 | No disponible | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face (modelo base) |
| OpenGalaxea/G05 | VLA visión-lenguaje-acción sobre Qwen3.5 | No disponible | No disponible | No disponible | G0.5 Community License (no comercial) | Hugging Face |

No se dispone de datos de parámetros, contexto ni benchmarks de los tres modelos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Licencia restrictiva: es una obra derivada de G0.5 y se rige por la G0.5 Community License Agreement, limitada a uso no comercial. Cualquier redistribución debe incluir los ficheros `LICENSE` y `NOTICE` del checkpoint G0.5 original. No está avalado por Galaxea.
- Especialización extrema: entrenado únicamente para "sort cubes based on colors"; no se espera generalización a otras tareas de manipulación sin nuevo fine-tuning.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que no se puede afirmar su fiabilidad en producción ni en condiciones variables.
- Dependencia de la configuración de cámaras: los nombres e índices de cámara deben coincidir exactamente con las claves de observación (`fix`, `grip`, `empty_1`) y con la resolución de entrenamiento (256x256); discrepancias pueden degradar el rendimiento.
- Riesgo de sobreajuste al dataset: con 100 episodios y 26.000 pasos, la política puede ser sensible a cambios de posición de objetos, iluminación o presencia de distractores.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto libre, pero la cadena de pensamiento generada por el backbone puede no reflejar el estado real del entorno.
- Restricciones de contexto e idioma: no disponibles.
- Tamaño del repositorio elevado (110,0 GB), lo que complica su descarga y almacenamiento en entornos con recursos limitados.
- Madurez del proyecto: 0 descargas y 0 likes en el Hub, sin demo ni resultados de evaluación, lo que indica un checkpoint experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrpero23/g05_sort1
- Modelo base: https://huggingface.co/lerobot/g05_so101
- Modelo original G0.5: https://huggingface.co/OpenGalaxea/G05
- Licencia G0.5: https://huggingface.co/OpenGalaxea/G05/blob/main/licenses/LICENSE-G0.5
- Dataset de entrenamiento: https://huggingface.co/datasets/mrpero23/sort1_20261220_122137_no_fix1
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=mrpero23/sort1_20261220_122137_no_fix1
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de LeRobot para g05: https://huggingface.co/docs/lerobot/main/en/g05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
