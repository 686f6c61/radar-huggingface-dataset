# ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_smolvla_b32

## Resumen

`ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_smolvla_b32` es un modelo vision-lenguaje-accion (VLA) compacto de la familia SmolVLA, desarrollado por el usuario `ethanCSL` mediante ajuste fino sobre el checkpoint base `lerobot/smolvla_base`. SmolVLA es una arquitectura VLA eficiente publicada en el paper arXiv:2506.01844, disenada para ejecutar politicas de manipulacion robotica en hardware de consumo con un coste computacional reducido.

El modelo es una politica de imitacion entrenada con la libreria LeRobot (version 0.6.2) sobre el dataset `ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48`, que contiene 49 episodios y 18.862 fotogramas a 30 FPS de la tarea "coger el cuenco mediano y colocarlo encima de otro cuenco mediano". La politica recibe el estado del robot (vector de 6 dimensiones) y tres vistas de camara RGB de 256x256 píxeles, y produce un vector de accion de 14 dimensiones.

Su relevancia radica en que demuestra el flujo completo de ajuste fino de un VLA compacto (450 millones de parametros) sobre un dataset de robotica concreto, reproducible con las herramientas CLI de LeRobot y desplegable en GPUs de gama consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), no disponible el detalle interno en la informacion proporcionada |
| Parametros totales | 450.046.176 (aproximadamente 450 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales de la politica:

| Aspecto | Valor |
|---|---|
| Tipo de robot | `arm` |
| Camaras | `cam_high` (modelo base); entradas de la politica: `camera1`, `camera2`, `camera3` |
| Entrada estado | `observation.state`, forma `(6,)` |
| Entradas visuales | `observation.images.camera1/2/3`, forma `(3, 256, 256)` |
| Salida | `action`, forma `(14,)` |
| Libreria | lerobot 0.6.2 |
| Tamano del repositorio | 0,9 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-lenguaje-accion de tipo compacto: procesa observaciones visuales y de estado junto con una instruccion de tarea en lenguaje natural y genera acciones continuas para el robot. La informacion disponible no detalla el backbone de vision ni el encoder de lenguaje, ni el mecanismo exacto de fusion multimodal, por lo que esos datos deben consultarse en el paper arXiv:2506.01844.

El ajuste fino se realizo desde `lerobot/smolvla_base` con los siguientes hiperparametros: 20.000 pasos de entrenamiento, batch size 32, optimizador AdamW, learning rate 0,0001 y semilla 1000. El dataset de entrenamiento tiene 49 episodios, 18.862 fotogramas a 30 FPS y una unica tarea de apilado de cuencos. No se indica en la informacion proporcionada si hubo etapas de RLHF, DPO u otra alineacion posterior; en el caso de politicas de imitacion como esta, el entrenamiento es supervisado sobre demostraciones.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de observaciones visuales y de estado.
- Condicionamiento por instruccion de tarea en lenguaje natural ("Pick up the medium-sized bowl for holding food and set the medium-sized bowl for holding food on it.").
- Procesamiento de tres vistas de camara simultaneas a 256x256 píxeles.
- Politica de imitacion de un solo brazo robotico (`arm`) con vector de estado de 6 dimensiones y vector de accion de 14 dimensiones.
- Ejecucion en bucle cerrado de politicas mediante `lerobot-rollout`.
- Capacidad de reentrenamiento y ajuste fino con `lerobot-train` sobre nuevos datasets.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision generalista, audio ni modo de razonamiento explicito.

## Casos de uso

- Apilado de cuencos en laboratorio: ejecutar la tarea exacta para la que fue entrenado, colocando un cuenco mediano sobre otro, como referencia reproducible del flujo SmolVLA.
- Validacion de pipelines de imitacion con LeRobot: usar este checkpoint como ejemplo funcional de referencia para verificar que la instalacion, el grabado de datos y el entrenamiento producen politicas ejecutables.
- Linea base para comparar tecnicas de ajuste fino: servir como punto de partida medible al probar cambios en hiperparametros, aumento de datos o arquitecturas sobre un dataset de tamano controlado (49 episodios).
- Despliegue en hardware de consumo: al tratarse de un SmolVLA de 450 M de parametros, puede ejecutarse en estaciones con GPU de gama consumer para demostraciones de robotica de bajo coste.
- Investigacion en manipulacion con multiples camaras: los tres flujos visuales permiten estudiar el efecto de distintos puntos de vista en tareas de apilado.
- Prototipado de flujos `lerobot-rollout`: validar configuraciones de camaras y puertos antes de lanzar politicas sobre tareas nuevas, ya que la CLI requiere coincidencia exacta de las claves de observacion.
- Generacion de datos sinteticos o aumentados: el nombre del dataset sugiere una variante con datos tipo sfagen; el checkpoint puede emplearse para evaluar la transferencia de politicas entrenadas con datos aumentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion vacia con la advertencia "No evaluation results have been provided for this policy yet." No constan tasas de exito en robot real, ni comparaciones con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 450 millones de parametros en safetensors (aproximadamente 0,9 GB por el repositorio completo), la huella en memoria en precision de 16 bits estaria en torno a 1 GB de pesos; no se documentan cuantizaciones disponibles.
- GPU recomendadas: no disponible en la informacion proporcionada. El paper de SmolVLA describe despliegue en hardware de consumo, segun la model card.
- Cabe en GPU consumer: si, coherente con la descripcion de SmolVLA como modelo desplegable en hardware de consumo; no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion, `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no son formatos tipicos para politicas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_smolvla_b32` | 450 M | no disponible | sin evaluacion publicada | apache-2.0 | Hugging Face |
| `lerobot/smolvla_base` | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| Otros VLA de robotica (p. ej. OpenVLA o RT-2) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

Nota: no se han proporcionado datos verificables de los modelos alternativos en la informacion disponible, por lo que la comparativa se limita a lo indicado. La unica referencia contrastable es el checkpoint base `lerobot/smolvla_base`, del que este modelo es un ajuste fino.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea de apilado de cuencos; no es un VLA generalista.
- Las claves de observacion deben coincidir exactamente con las usadas en el entrenamiento (`observation.state`, `observation.images.camera1/2/3`); un desajuste en nombres de camara o indices provoca fallos de inferencia.
- El dataset de entrenamiento es muy reducido (49 episodios), lo que limita la generalizacion a nuevas posiciones de objetos, iluminacion o distractores.
- No hay evaluacion publicada: se desconoce la tasa de exito real en robot fisico.
- No se han documentado sesgos, riesgos de alucinacion, limitaciones de contexto ni cobertura linguistica; la unica instruccion de tarea documentada esta en ingles.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; no se documentan restricciones adicionales.
- La version de LeRobot usada es 0.6.2; la carga en versiones posteriores puede requerir ajustes de compatibilidad.
- No se indica soporte de cuantizacion, por lo que el despliegue se asume en precision nativa.
- El autor del modelo no publica resultados ni documentacion adicional sobre dominios de validez.

## Enlaces

- Hugging Face: https://huggingface.co/ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_smolvla_b32
- Dataset: https://huggingface.co/datasets/ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visor del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48
