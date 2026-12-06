# learner1119/gr00t-n1.7-plate-tp20-h30

## Resumen

gr00t-n1.7-plate-tp20-h30 es un fine-tuning del modelo fundacional de robotica GR00T N1.7-3B de NVIDIA, publicado por el usuario learner1119 en Hugging Face. El modelo esta especializado en una unica tarea de manipulacion: trasladar un plato desde una estanteria de rejilla (rack) hasta una balda (shelf) en el entorno FFW SH5. El ajuste se ha realizado sobre 20 episodios de teleoperacion, todos empleados para entrenamiento, con un horizonte de chunk de acciones de 30 pasos.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigacion derivado de un modelo fundacional de vision-lenguaje-accion (VLA) de 3.000 millones de parametros, no de un modelo de lenguaje general. Su interes practico radica en servir como ejemplo de adaptacion de GR00T N1.7 a una tarea concreta de robotica con un dataset minimo, y en documentar los artefactos necesarios (config de modalidad, modality.json, config de backbone) para reproducir el pipeline.

El repositorio ocupa 27,8 GB y contiene unicamente los pesos del modelo, sin estado del optimizador. No se declara licencia, idiomas ni pipeline en la informacion disponible, y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) derivada de GR00T N1.7; backbone VLM Cosmos-Reason2-2B con cabezas de accion |
| Parametros totales | 3B (segun el modelo base nvidia/GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7-3B, un modelo fundacional de robotica con arquitectura VLA que combina un backbone de vision-lenguaje (en este caso Cosmos-Reason2-2B) con un modulo de generacion de acciones. En este fine-tuning se congelaron tanto el VLM como el codificador de vision, de modo que el entrenamiento solo actualizo las partes del modelo dedicadas a la prediccion de acciones. La representacion de estado y accion corresponde al brazo derecho (7 dimensiones), la mano derecha (20 dimensiones) y la cabeza (2 dimensiones), en posiciones articulares absolutas. Se emplean dos camaras: cam_head y cam_wrist_right.

El entrenamiento se realizo sobre 20 episodios de teleoperacion de la tarea FFW SH5 de traslado de plato, con chunk de acciones de 30, batch de 32, learning rate 1e-4 con warmup del 5 % y scheduler coseno, durante 10.000 pasos. Se utilizo la etiqueta de embodiment NEW_EMBODIMENT. El repositorio incluye un fichero de configuracion de modalidad (gr00t_ffw_sh5_plate_h30_config.py) y un modality.json que debe colocarse en meta/ del dataset. Los checkpoints contienen solo el modelo, sin estado del optimizador. Los ficheros config.json y processor_config.json referencian el backbone mediante una ruta de servidor (/workspace/hf_models/nvidia/Cosmos-Reason2-2B) que debe sustituirse por nvidia/Cosmos-Reason2-2B o por una copia local.

## Capacidades

- Generacion de acciones de manipulacion robotica para la tarea concreta de trasladar un plato desde un rack a una balda.
- Control de brazo derecho de 7 grados de libertad, mano derecha de 20 dimensiones y cabeza de 2 dimensiones en posiciones articulares absolutas.
- Percepcion visual mediante dos camaras (cabeza y muneca derecha).
- Prediccion de chunks de accion de horizonte 30.
- Condicionamiento por instruccion en lenguaje natural a traves del backbone VLM, aunque el alcance practico queda restringido a la tarea entrenada.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Reproduccion de la tarea de traslado de plato: el modelo ejecuta la politica entrenada para mover un plato del rack a la balda en el entorno FFW SH5, adecuado para validar el pipeline de GR00T N1.7 con un dataset minimo de 20 episodios.
- Base para nuevos fine-tunings: sirve como punto de partida para adaptar GR00T N1.7 a otras tareas de manipulacion con pocos episodios de teleoperacion, reutilizando la configuracion de modalidad incluida.
- Evaluacion de estrategias de congelacion: al haberse congelado VLM y codificador de vision, es util para estudiar el efecto de entrenar solo las cabezas de accion en tareas de robotica con datos escasos.
- Pruebas de integracion de GR00T en simulacion: el checkpoint puede cargarse en entornos simulados compatibles con la interfaz de GR00T para comprobar el bucle percepcion-accion con dos camaras.
- Docencia e investigacion en VLA: como ejemplo documentado de artefactos necesarios (modality.json, config de modalidad, ajuste de rutas del backbone) para reproducir un fine-tuning de GR00T.
- Benchmark interno de robustez: permite medir la variabilidad de una politica entrenada con solo 20 episodios frente a perturbaciones de posicion del plato o de iluminacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 27,8 GB en safetensors, lo que sugiere pesos en precision alta (probablemente bf16/fp32) y requiere al menos una GPU con 32-48 GB para carga completa.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs profesionales con memoria suficiente; no se documenta soporte en consumer GPU.
- Cabe en consumer GPU: no disponible; con cuantizacion no documentada no puede confirmarse.
- Opciones de despliegue: no se especifican en la model card; el ecosistema GR00T de NVIDIA suele integrarse con sus propias herramientas de inferencia, pero no se confirma vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-plate-tp20-h30 | 3B | no disponible | Traslado de plato (FFW SH5) | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Modelo fundacional VLA general | no disponible en la informacion | Hugging Face (modelo base) |
| Otros fine-tunings de GR00T N1.7 | 3B | no disponible | Tareas especificas de manipulacion | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado para una unica tarea (traslado de plato en FFW SH5) y no generaliza a otras tareas sin nuevo fine-tuning.
- Dataset de entrenamiento muy reducido (20 episodios de teleoperacion), lo que incrementa el riesgo de sobreajuste y baja robustez ante variaciones del entorno.
- No se declara licencia, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor y con la licencia del modelo base de NVIDIA.
- Los ficheros de configuracion referencian el backbone mediante una ruta de servidor (/workspace/hf_models/...) que debe corregirse antes de cargar el modelo.
- El repositorio contiene solo los pesos, sin estado del optimizador, lo que impide reanudar el entrenamiento tal cual.
- No se documentan sesgos, idiomas ni evaluaciones de alucinacion; al tratarse de un modelo de accion, el riesgo principal es la ejecucion de trayectorias incorrectas en el robot.
- Riesgo de fallo en produccion por falta de validacion publicada y por la ausencia de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-plate-tp20-h30
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales asociados a este checkpoint.
