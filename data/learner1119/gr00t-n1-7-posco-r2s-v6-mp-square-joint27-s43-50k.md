# learner1119/gr00t-n1.7-posco-r2s-v6-mp-square-joint27-s43-50k

## Resumen

gr00t-n1.7-posco-r2s-v6-mp-square-joint27-s43-50k es un checkpoint de politica robotica de una sola tarea derivado de GR00T N1.7 (nvidia/GR00T-N1.7-3B), el modelo fundacional de vision-lenguaje-accion (VLA) de NVIDIA. Lo publica el usuario learner1119 en Hugging Face y esta especializado en una tarea concreta de manipulacion: depositar con el brazo y la mano derechos una saggar cuadrada sobre la bandeja derecha, en el contexto del proyecto POSCO v6 (comparativa TP vs MP vs GRP).

El modelo parte de la base de 3.000 millones de parametros de GR00T N1.7, pero el VLM se mantiene congelado durante el ajuste fino y solo se entrena la cabeza de accion, con un horizonte de accion de 30 pasos y objetivos articulares absolutos sobre 27 articulaciones (7 del brazo de trabajo mas 20 de la mano de trabajo). El entrenamiento se realizo durante 50.000 pasos con semilla 43 sobre una unica NVIDIA B200, generando checkpoints cada 10.000 pasos.

Su relevancia es acotada pero clara para quien trabaja en sim2real: documenta una receta reproducible de ajuste fino de GR00T N1.7 sobre episodios planificados por movimiento en MuJoCo (real2sim), con layouts reales v6 y camaras de cabeza y muneca. Es un artefacto de investigacion, no un modelo de proposito general, y no dispone de model card con licencia, idiomas ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en GR00T N1.7 (transformer vision-lenguaje-accion); VLM congelado, cabeza de accion entrenada |
| Parametros totales | 3B (modelo base nvidia/GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de estado/accion | joint27: 7 articulaciones del brazo de trabajo + 20 de la mano de trabajo, objetivos articulares absolutos |
| Horizonte de accion | 30 pasos |
| Tamano del repositorio | 20,2 GB |
| Camaras de entrada | cabeza + muneca de trabajo (render MuJoCo) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre GR00T N1.7, un modelo fundacional de vision-lenguaje-accion de NVIDIA que combina un backbone VLM con un modulo generador de acciones. En este ajuste fino el VLM permanece congelado y el entrenamiento se concentra en la politica de accion, configurada mediante el fichero `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y un `modality.json` colocado en el directorio `meta/` del dataset. La salida son objetivos articulares absolutos de 27 dimensiones con horizonte de 30 pasos.

Los datos proceden de MP_MuJoCo v6: episodios planificados por movimiento en un modelo MuJoCo real2sim, generados a partir de los mismos layouts y estados iniciales reales. Cada mano se planifica con su propio brazo (dataset `posco_square_round_tray_mp_real2sim_mujoco_v6`), se usan los layouts v6 (`layout_real_v6.json`, sha256 961b7a1b...) con bandejas y la saggar recogida en el marco del brazo, y se incorporan los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl` real_episode). Se reservan 10 layouts reales por tarea como conjunto de validacion. El entrenamiento uso learning rate 1e-4, batch de 32, semilla 43 y 50.000 pasos con checkpoint cada 10.000, sobre una NVIDIA B200.

## Capacidades

- Ejecucion de una unica tarea de manipulacion: colocar la saggar cuadrada en la bandeja derecha con el brazo y la mano derechos.
- Generacion de acciones en el espacio articular (27 articulaciones, objetivos absolutos) con horizonte de 30 pasos.
- Percepcion visual multimodal a partir de dos camaras: cabeza y muneca de trabajo (render MuJoCo).
- Control coordinado brazo-mano: la politica emite simultaneamente las 7 articulaciones del brazo y las 20 de la mano.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingues ni modo de razonamiento extendido.
- No se documentan capacidades de vision general, audio ni generacion de texto fuera del bucle VLA.

## Casos de uso

- Investigacion en sim2real de manipulacion: el checkpoint sirve como referencia reproducible para evaluar politicas entrenadas en MuJoCo real2sim y medir la brecha frente a los 10 layouts reales reservados.
- Comparativa de metodos de generacion de trayectorias (TP vs MP vs GRP): al estar etiquetado como parte del proyecto POSCO v6, permite contrastar el rendimiento de la planificacion por movimiento frente a alternativas sobre la misma tarea.
- Ajuste fino de GR00T N1.7 como plantilla: la configuracion `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y el `modality.json` documentan como adaptar el modelo base a una tarea de 27 articulaciones con horizonte 30.
- Recogida y colocacion en linea de produccion simulada: la politica puede integrarse en un bucle de control MuJoCo para validar secuencias de pick-and-place de saggares antes de trasladarlas a un robot real.
- Control de manos antropomorficas de 20 articulaciones: el espacio de accion conjunto brazo-mano es util para estudiar agarres finos en tareas de deposito sobre bandeja.
- Benchmark interno de checkpoints: los cinco checkpoints intermedios (cada 10.000 pasos) permiten analizar la curva de aprendizaje y el sobreajuste en una tarea unica.
- Docencia y experimentacion con VLA: un repositorio de 20,2 GB en safetensors facilita reproducir el pipeline de entrenamiento con una sola GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 3B parametros, lo que en precision de 16 bits requiere del orden de 6-8 GB solo para pesos, mas el estado del VLM y los buffers de accion.
- GPU de entrenamiento documentada: una NVIDIA B200 para 50.000 pasos con batch 32.
- GPU recomendadas: B200 (entrenamiento segun la model card); para inferencia se puede considerar A100 o H100, aunque no se documenta.
- Cabe en GPU de consumo: no confirmado; por tamano del modelo base (3B) seria plausible en RTX 4090 con cuantizacion, pero no hay datos publicados ni formatos GGUF en el repositorio.
- Opciones de despliegue: no documentadas; el repositorio solo contiene safetensors, sin integracion declarada con vLLM, llama.cpp, Ollama o TGI, que ademas no son adecuados para un VLA de control robotico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-mp-square-joint27-s43-50k | 3B (base) | no disponible | Politica de una tarea (saggar cuadrada) | no disponible | Hugging Face, safetensors |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | VLA fundacional general | no disponible en esta ficha | Hugging Face (modelo base) |
| posco_square_round_tray_mp_real2sim_mujoco_v6 | no disponible | no disponible | Dataset de episodios MP en MuJoCo | no disponible | Referenciado en la model card |

No se dispone de datos de rendimiento comparables entre estos artefactos en la informacion proporcionada.

## Limitaciones y advertencias

- Es una politica de una sola tarea: no generaliza a otras tareas, objetos ni configuraciones de bandeja fuera de la saggar cuadrada y la bandeja derecha.
- Entrenado principalmente sobre episodios simulados (MuJoCo real2sim); el salto a hardware real no esta cuantificado en la informacion disponible.
- La licencia no esta declarada, por lo que no se puede asumir uso comercial; conviene verificar la licencia del modelo base nvidia/GR00T-N1.7-3B antes de cualquier despliegue.
- No hay benchmarks, metricas de exito ni tasas de exito publicadas, lo que impide evaluar su calidad frente a alternativas.
- El VLM esta congelado: el modelo hereda los sesgos y limitaciones del backbone sin correccion especifica durante este ajuste.
- Riesgo de sobreajuste a los layouts de entrenamiento; solo 10 layouts reales por tarea quedan reservados para validacion.
- El repositorio pesa 20,2 GB y no incluye formatos cuantizados, lo que limita su uso en entornos con VRAM reducida.
- No se documentan idiomas, contexto ni soporte de instrucciones en lenguaje natural mas alla de la tarea fijada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-square-joint27-s43-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset referenciado (segun model card): posco_square_round_tray_mp_real2sim_mujoco_v6
