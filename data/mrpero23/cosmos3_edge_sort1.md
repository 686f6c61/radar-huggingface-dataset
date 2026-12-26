# mrpero23/cosmos3_edge_sort1

## Resumen

`mrpero23/cosmos3_edge_sort1` es un policy de robótica entrenado con LeRobot y publicado por el usuario mrpero23, consistente en un fine-tuning del modelo base `lerobot/Cosmos3-Edge` sobre el dataset propio `mrpero23/sort1_20261220_122137`. La tarea aprendida es la clasificación física de cubos por color ("sort cubes based on colors") sobre un robot de tipo `so_follower` con tres cámaras (`fix`, `fix1` y `grip`). El policy recibe el estado articular (6 dimensiones) y tres imágenes RGB de 480x640 y devuelve un chunk de acción de 6 dimensiones.

Cosmos3-Edge se apoya en los modelos mundo omnimodales Cosmos 3 de NVIDIA: un backbone Mixture-of-Transformers que predice conjuntamente los fotogramas futuros de vídeo y el siguiente chunk de acciones del robot a partir de las observaciones de cámara y una instrucción en lenguaje natural, mediante flow matching sobre los latentes del VAE de Wan2.2 y sobre las acciones. El modelo publicado ocupa 268 GB en el Hub y declara 4.563.688.396 parámetros en los metadatos.

Su relevancia es acotada pero concreta: es un ejemplo reproducible de fine-tuning de un world action model para una tarea de manipulación concreta con hardware de bajo coste (SO-100/SO-101), con receta de entrenamiento completa (26.000 pasos, batch 16, AdamW, lr 5e-05) y comandos de rollout listos para usar. No obstante, no incluye resultados de evaluación en robot real ni métricas de éxito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (world action model de Cosmos 3) con flow matching sobre latentes VAE de Wan2.2 y acciones |
| Parametros totales | 4.563.688.396 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (policy de robótica; no aplica ventana de contexto de texto estándar) |
| Tipos de cuantizacion | no disponible (checkpoints en safetensors de precisión completa según la librería, sin variantes GGUF/4-bit publicadas) |
| Idiomas soportados | no disponible (la entrada de lenguaje es una instrucción de tarea; no se declaran idiomas) |
| Licencia | other |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El backbone es un Mixture-of-Transformers que procesa de forma conjunta las observaciones multimodales (tres vistas de cámara de 480x640 y el vector de estado de 6 dimensiones) y una instrucción en lenguaje natural. El modelo genera dos salidas acopladas: fotogramas futuros de vídeo en el espacio de latentes del VAE de Wan2.2 y el siguiente chunk de acciones del robot (6 dimensiones), ambas mediante flow matching. Este planteamiento de "world action model" permite que la representación visual predictiva actúe como regularizador del control, algo habitual en los modelos Cosmos de NVIDIA aplicados a robótica.

El fine-tuning se realizó con LeRobot 0.7.0 sobre el dataset `mrpero23/sort1_20261220_122137`: 100 episodios, 140.937 fotogramas a 30 FPS, tarea "sort cubes based on colors". La configuración de entrenamiento fue de 26.000 pasos con batch size 16, optimizador AdamW, learning rate 5e-05 y semilla 1000. La model card no detalla número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF/DPO (en un policy de imitación no sería el caso habitual; aquí la receta es supervisada por demostraciones).

## Capacidades

- Generación de chunks de acción (6 dimensiones) para control robótico del robot `so_follower` a partir de observaciones visuales y de estado.
- Fusión de tres cámaras simultáneas (`fix`, `fix1`, `grip`) con resolución 480x640 a 30 FPS.
- Condicionamiento por instrucción en lenguaje natural de la tarea ("sort cubes based on colors").
- Predicción conjunta de vídeo futuro y acciones (world action model), útil para supervisión intermedia y entrenamiento con flow matching.
- Ejecución autónoma mediante `lerobot-rollout` con `--strategy.type=base`.
- Fine-tuning adicional sobre el mismo base model (`lerobot/Cosmos3-Edge`) para otras tareas o datasets.
- No dispone de soporte declarado de tool calling, agentes, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de cubos por color en laboratorio: el policy ejecuta la tarea "sort cubes based on colors" sobre un robot `so_follower` con cámara de garra y dos vistas fijas, replicando las 100 demostraciones del dataset de entrenamiento.
- Benchmark de referencia para fine-tuning de world action models: sirve como punto de partida para comparar recetas de entrenamiento (pasos, lr, batch) sobre Cosmos3-Edge en tareas de manipulación con datasets reducidos.
- Prototipado rápido de pick-and-place en robótica educativa: al estar entrenado con un robot de bajo coste SO-100/SO-101 y tres cámaras, se puede desplegar en montajes de aula o laboratorio con `lerobot-rollout`.
- Generación de vídeo predictivo para depuración: la decodificación del head de vídeo permite visualizar la predicción del modelo y detectar desajustes entre instrucción y comportamiento antes de llevar el policy al robot.
- Recolección de nuevos datos en bucle abierto: usar el policy con `--strategy.type=base` y duración acotada para generar trayectorias iniciales que alimenten datasets ampliados (`sort1_*`).
- Integración en pipelines LeRobot: el formato de entradas/salidas (observaciones tipadas STATE/VISUAL y salida ACTION) encaja con el esquema estándar de LeRobot, facilitando el reentrenamiento y la evaluación con las utilidades del framework.
- Transferencia a tareas análogas: partir de este checkpoint y aplicar un fine-tuning corto sobre nuevas configuraciones de cubos o posiciones, reutilizando la representación visual ya aprendida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "_No evaluation results have been provided for this policy yet._"

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4.563.688.396 parámetros en safetensors de precisión completa (16-bit), el coste teórico de pesos ronda los 9 GB, pero la memoria real depende de los latentes del VAE de Wan2.2, del head de vídeo y del búfer de tres flujos de vídeo 480x640x3 a 30 FPS; no se publican cifras medidas.
- GPU recomendadas: no disponible en la model card. Por el tamaño del modelo y el requisito de inferencia a 30 FPS, se espera GPU de datacenter (A100/H100/L40S) o, en su defecto, GPUs de gama alta de consumo con suficiente VRAM; no es una afirmación del autor.
- Compatibilidad con GPU de consumo: no confirmada. El entrenamiento se lanzó con `--policy.device=cuda`, pero no se especifica el hardware usado.
- Opciones de despliegue: `lerobot-rollout` (inferencia en robot) y `lerobot-train` (fine-tuning); también `lerobot` como librería Python. No se listan integraciones con vLLM, llama.cpp, Ollama ni TGI, y por el tipo de modelo (world action model con salida de acciones y vídeo) no son aplicables de forma estándar.
- Latencia y throughput: no disponibles. El dataset de entrenamiento está a 30 FPS, lo que da una referencia temporal de la dinámica de la tarea, pero no una medida de latencia del policy.
- Espacio en disco: el repositorio ocupa 268 GB; es necesario prever ese almacenamiento en la máquina de despliegue o entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mrpero23/cosmos3_edge_sort1` | 4.563.688.396 | 3 cámaras 480x640 + estado (6,) | Sort cubes by color (SO follower) | other | Hugging Face Hub |
| `lerobot/Cosmos3-Edge` (base) | no disponible | igual (modelo base) | World action model general para robots | no disponible en la info | Hugging Face Hub |
| Otros policies LeRobot para SO follower | no disponible en la info | no disponible | tareas de manipulación diversas | no disponible | Hugging Face Hub |

La única comparativa directa posible con los datos proporcionados es frente a su modelo base `lerobot/Cosmos3-Edge`, del que este checkpoint es un fine-tuning. No se dispone de información sobre parámetros, benchmarks ni licencia del base model más allá de lo indicado.

## Limitaciones y advertencias

- No se han publicado métricas de éxito en robot real; el rendimiento real de la tarea "sort cubes based on colors" no está verificado por el autor.
- La licencia es `other` sin texto de términos en la información proporcionada: hay que consultar el repositorio para conocer las restricciones de uso comercial y redistribución.
- El entrenamiento se limita a 100 episodios y una única tarea: es esperable un rendimiento pobre fuera del dominio (otros objetos, posiciones, iluminación o robots distintos).
- La entrada exige tres cámaras con los nombres `fix`, `fix1` y `grip` a 480x640 y 30 FPS y un estado de 6 dimensiones: cualquier cambio en la configuración de sensores invalida el policy.
- El tamaño del repositorio (268 GB) y la ausencia de cuantizaciones publicadas complican el despliegue en hardware doméstico.
- Riesgo de sobreajuste al entorno de grabación del dataset `sort1_20261220_122137`, no evaluado.
- No se declaran idiomas soportados; la instrucción de tarea aparece en inglés en los ejemplos ("sort cubes based on colors").
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrpero23/cosmos3_edge_sort1
- Modelo base: https://huggingface.co/lerobot/Cosmos3-Edge
- Dataset de entrenamiento: https://huggingface.co/datasets/mrpero23/sort1_20261220_122137
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=mrpero23/sort1_20261220_122137
- Cosmos3 (NVIDIA Research): https://research.nvidia.com/labs/cosmos-lab/cosmos3/
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de cosmos3_edge en LeRobot: https://huggingface.co/docs/lerobot/main/en/cosmos3
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
