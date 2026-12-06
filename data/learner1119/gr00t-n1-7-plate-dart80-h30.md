# learner1119/gr00t-n1.7-plate-dart80-h30

## Resumen

gr00t-n1.7-plate-dart80-h30 es un ajuste fino (fine-tuning) del modelo fundacional de robotica GR00T N1.7-3B de NVIDIA, publicado por el usuario learner1119 en Hugging Face. El modelo esta especializado en una unica tarea de manipulacion: trasladar un plato desde una estanteria de rejilla (rack) hasta un estante (shelf) en el entorno FFW SH5. Se trata, por tanto, de una politica visuomotora entrenada por imitacion, no de un modelo de lenguaje de proposito general.

El ajuste parte del checkpoint nvidia/GR00T-N1.7-3B y congela tanto el codificador de vision como el VLM del backbone, entrenando unicamente las cabezas de accion con un horizonte de chunk de 30 pasos. El entrenamiento empleo 72 de las 80 episodios disponibles (con ruido DART sobre trayectorias planificadas por movimiento) y se reservaron 8 episodios como conjunto de validacion. La relevancia de este artefacto es acotada: sirve como ejemplo reproducible de como adaptar GR00T a una tarea concreta de robot de dos brazos, pero no constituye un modelo de uso general.

El repositorio ocupa 27,8 GB y contiene unicamente los pesos del modelo (sin estado del optimizador). La model card advierte de que los ficheros de configuracion referencian el backbone mediante una ruta de servidor (`/workspace/hf_models/nvidia/Cosmos-Reason2-2B`), por lo que es necesario reescribirla para poder cargar el modelo fuera del entorno original del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (backbone VLM Cosmos-Reason2-2B + cabezas de accion; transformer visuomotor) |
| Parametros totales | aproximadamente 3B (heredados de GR00T-N1.7-3B; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no orientado a texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 27,8 GB |
| Entrada | estado articular (brazo derecho 7, mano derecha 20, cabeza 2) + camaras cam_head y cam_wrist_right |
| Salida | posiciones articulares absolutas (chunk de 30 acciones) |
| Tag de embodiment | NEW_EMBODIMENT |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7 de NVIDIA: un backbone de vision-lenguaje (Cosmos-Reason2-2B) que procesa las imagenes de las camaras y el estado del robot, acoplado a una cabeza de accion que predice secuencias de posiciones articulares. En este ajuste concreto, el VLM y el codificador de vision permanecen congelados; solo se entrenan las capas de accion, lo que reduce el coste computacional y preserva la representacion visual preentrenada.

El entrenamiento se realizo sobre 72 episodios (de 80 totales) de la tarea FFW SH5 de traslado de plato, generados mediante planificacion de movimiento e incrementados con ruido DART. Se emplearon 10.000 pasos, batch de 32, learning rate de 1e-4 con warmup del 5 % y decaimiento coseno. Los episodios 1, 3, 5, 20, 23, 38, 47 y 62 quedaron reservados como validacion. El espacio de acciones combina brazo derecho (7 grados de libertad), mano derecha (20) y cabeza (2), en posiciones articulares absolutas. No se documenta el uso de RLHF ni de DPO, algo esperable en un modelo de imitacion robotica.

## Capacidades

- Manipulacion robotica de una unica tarea: mover un plato del rack al estante en el entorno FFW SH5.
- Control de brazo derecho de 7 grados de libertad y mano derecha de 20 grados de libertad.
- Percepcion visual mediante dos camaras: cam_head (vista cenital/frontal) y cam_wrist_right (vista de muneca).
- Prediccion de chunks de accion de 30 pasos en posiciones articulares absolutas.
- Ajuste de la cabeza (2 grados de libertad) como parte del espacio de accion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni thinking mode.

## Casos de uso

- Investigacion en imitacion robotica: sirve como referencia reproducible de ajuste fino de GR00T N1.7 sobre una tarea concreta, util para comparar estrategias de congelacion de capas y horizontes de chunk.
- Evaluacion de generalizacion con datos DART: los 8 episodios reservados permiten medir la robustez del modelo frente a variaciones de trayectoria introducidas por ruido.
- Benchmark de politicas visuomotoras: puede emplearse como linea base en comparaciones de exito de tarea frente a otras politicas entrenadas con el mismo dataset.
- Prototipado de pipelines de robot de dos brazos: el modelo ilustra como mapear estado y acciones con multiples cadenas (brazo, mano, cabeza) en un unico espacio de control.
- Docencia y divulgacion: ejemplo didactico de configuracion de modalidades (`modality.json`) y de configuracion de backbone en GR00T.
- Reentrenamiento sobre nueva tarea: la receta (chunk 30, batch 32, lr 1e-4, 10k pasos, backbone congelado) puede reutilizarse como plantilla para adaptar GR00T a otras tareas de manipulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 27,8 GB en safetensors, lo que sugiere pesos en precision alta (probablemente fp32 o bf16 con copias adicionales).
- GPU recomendadas: no disponibles; por el tamano del backbone (Cosmos-Reason2-2B) y el peso del repositorio, se requiere una GPU profesional (A100, H100, L40S) o, como minimo, una consumer de gama alta con suficiente VRAM.
- Cabe en consumer GPU: no confirmado; probablemente no en configuracion completa y si con cuantizacion, aunque no se documentan tipos de cuantizacion.
- Opciones de despliegue: no documentadas; al ser un modelo de robotica, el despliegue tipico seria mediante el stack de GR00T/Isaac, no mediante vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-plate-dart80-h30 | aprox. 3B | no disponible | Traslado de plato FFW SH5 | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B | aprox. 3B | no disponible | Fundacional robotico general | no disponible en la informacion | Hugging Face (modelo base) |
| Otras politicas de imitacion (p. ej. RT-2, OpenVLA) | no disponible | no disponible | Manipulacion general | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de tarea unica: solo se ha entrenado para trasladar un plato del rack al estante en FFW SH5; no generaliza a otras tareas sin reentrenamiento.
- Dependencia de configuracion: `config.json` y `processor_config.json` apuntan a una ruta de servidor (`/workspace/hf_models/nvidia/Cosmos-Reason2-2B`); es obligatorio reescribirla a `nvidia/Cosmos-Reason2-2B` o a una copia local antes de cargar el modelo.
- Requiere ficheros auxiliares: `gr00t_ffw_sh5_plate_h30_config.py` (configuracion de modalidades) y `modality.json` (que debe colocarse en `meta/` del dataset) para reproducir el entorno.
- Sin estado del optimizador: los checkpoints solo contienen el modelo, por lo que no permiten reanudar el entrenamiento tal cual.
- Conjunto de datos pequeno: 72 episodios de entrenamiento y 8 de validacion; riesgo de sobreajuste y baja diversidad de escenarios.
- Licencia no declarada: no se especifican condiciones de uso comercial; debe consultarse al autor o al modelo base antes de cualquier uso en produccion.
- Sin datos de sesgos, alucinacion o rendimiento: al ser un modelo de robotica, los riesgos se centran en fallos de manipulacion (colisiones, agarres fallidos) y no en sesgos linguisticos.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-plate-dart80-h30
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
