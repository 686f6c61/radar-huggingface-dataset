# learner1119/gr00t-n1.7-square-initial-200-end-s103

## Resumen

`gr00t-n1.7-square-initial-200-end-s103` es un ajuste fino (fine-tuning) de NVIDIA GR00T N1.7, un modelo de vision-lenguaje-accion (VLA) de 3.000 millones de parametros orientado a la robotica, publicado por el usuario `learner1119` en Hugging Face. El modelo base es `nvidia/GR00T-N1.7-3B`; el checkpoint resultante esta especializado en la tarea Square del benchmark robomimic, una tarea de manipulacion en simulacion con un solo brazo.

El ajuste se realizo sobre 200 demostraciones generadas con codigo de recoleccion (scripted demonstrations), empleando como entrada cada paso de la demostracion y repitiendo la ultima accion a partir del final de la secuencia, ya que el cargador publico omite los ultimos 15 pasos. Se alimentan dos camaras (vista exterior y vista de muneca), junto con la pose de la mano y el grado de apertura de los dedos como estado, y una etiqueta de encarnacion `LIBERO_PANDA`.

Es relevante como ejemplo de un flujo de trabajo reproducible de especializacion de un VLA generalista mediante ajuste fino ligero (200 episodios, batch 64, learning rate 1e-4, 16 acciones a 20 Hz) para una tarea concreta de robotica sim-mira-a-real. La ficha se emite con informacion muy escasa: el modelo tiene 0 descargas, 0 likes y no dispone de licencia, idiomas ni pipeline declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en el modelo base NVIDIA GR00T N1.7 (detalles internos de capas no disponibles) |
| Parametros totales | ~3.000 millones (modelo base `nvidia/GR00T-N1.7-3B`; checkpoint ajustado sobre esa base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; ventana de acciones de 16 pasos a 20 Hz por inferencia |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada multimodal con instruccion textual en el modelo base; no especificado en esta ficha) |
| Licencia | no disponible |
| Formato de pesos | no disponible |

Parametros de entrenamiento del ajuste fino (extraidos de la model card):

| Parametro | Valor |
|---|---|
| Dataset | robomimic Square (single arm, simulacion) |
| Numero de demostraciones | 200 (scripted) |
| Entradas | Dos camaras (outside, wrist), pose de mano y apertura de dedos como estado |
| Etiqueta de encarnacion | LIBERO_PANDA |
| Ventana de accion | 16 acciones a 20 Hz |
| Batch size | 64 |
| Learning rate | 1e-4 |
| Tratamiento del final de secuencia | Repeticion de la ultima accion (el cargador publico omite los ultimos 15 pasos) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base NVIDIA GR00T N1.7, una familia de modelos vision-lenguaje-accion disenada para controlar robots a partir de observaciones visuales, estado propioceptivo e instrucciones en lenguaje natural. En este ajuste, el modelo recibe dos flujos visuales (camara exterior y camara de muneca) junto con el estado de la mano (pose y apertura de dedos) y emite secuencias de 16 acciones de control a 20 Hz para un brazo robotico Panda en simulacion.

El entrenamiento se realizo solo con 200 demostraciones generadas por script sobre la tarea Square de robomimic, lo que situa el proceso en la categoria de fine-tuning ligero sobre un modelo preentrenado con amplia experiencia en tareas de manipulacion. La model card detalla los hiperparametros (batch 64, lr 1e-4, 16 acciones a 20 Hz, etiqueta LIBERO_PANDA) pero no menciona el numero total de tokens/pasos de entrenamiento, composicion del dataset, ni si hubo RLHF/DPO (en el caso de un VLA no es habitual; no se indica). No se describen innovaciones tecnicas especificas del checkpoint, mas alla del esquema de repeticion de la ultima accion al final de la secuencia.

## Capacidades

- Generacion de secuencias de accion para control roboticos (16 acciones a 20 Hz) condicionada por observaciones visuales de dos camaras y estado de la mano.
- Percepcion visual multi-camara (exterior y muneca) integrada en la politica.
- Tarea especifica: manipulacion en simulacion de la tarea Square de robomimic con un brazo Panda.
- No hay evidencia en la informacion disponible de soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, generacion de texto general ni modo de pensamiento (etiquetas think).
- No hay datos sobre capacidad de generalizacion a otras tareas, objetos, encarnaciones o entornos reales mas alla del entrenamiento descrito.

## Casos de uso

- Investigacion en manipulacion robotica en simulacion: usar el checkpoint como politica entrenada para la tarea Square de robomimic, evaluando tasas de exito frente al modelo base sin ajustar y a politicas entrenadas desde cero.
- Reentrenamiento y transferencia a otras tareas: partir de este checkpoint (ya adaptado al entorno robomimic) como punto de partida para ajustes finos en tareas cercanas, reduciendo el numero de demostraciones necesarias.
- Prototipado rapido de politicas VLA: sirve como referencia reproducible en pipelines de investigacion que quieran comparar variantes de recuperacion de datos, ventanas de accion o hiperparametros.
- Evaluacion de estrategias de tratamiento de final de secuencia: el checkpoint documenta explicitamente la repeticion de la ultima accion cuando el cargador omite los ultimos 15 pasos, lo que permite estudiar el impacto de esa decision en la tarea Square.
- Docencia y formacion: ejemplo real de fine-tuning de un VLA de ~3B con un conjunto reducido de 200 demostraciones, util para cursos sobre aprendizaje por imitacion y modelos de accion.
- Simulacion de politicas para robomimic: integrable en entornos robomimic con un brazo Panda, ya que la etiqueta de encarnacion (LIBERO_PANDA) esta alineada con esa configuracion.
- No consta su uso en produccion ni en robots reales; cualquier aplicacion fuera de simulacion requiere validacion propia y no esta respaldada por la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por el tamano del modelo base (~3B parametros), una carga en fp16/bf16 requeriria del orden de 6-8 GB de memoria solo para los pesos, mas el coste de las dos camaras y las activaciones; en fp32 seria aproximadamente el doble. Estas cifras no estan confirmadas por la model card.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Aptitud para GPU de consumo: no disponible; no hay confirmacion de que se haya probado en RTX 4090, 3090 u otras tarjetas consumer.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI u otros): no disponible; no consta que este checkpoint sea compatible con estos frameworks.
- Latencia y throughput: no disponible; el modelo emite 16 acciones a 20 Hz por inferencia, pero no se han publicado tiempos medidos.
- Formato de pesos y cuantizaciones: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana de accion | Licencia | Rendimiento en Square | Disponibilidad |
|---|---|---|---|---|---|
| `gr00t-n1.7-square-initial-200-end-s103` | ~3B (base GR00T N1.7) | 16 acciones a 20 Hz | no disponible | no publicado | Hugging Face (0 descargas, 0 likes) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | ~3B | no disponible | no disponible | no disponible | Hugging Face (referencia en model card) |

No se dispone de informacion suficiente para incluir otras alternativas comparables (por ejemplo, otros VLA ajustados a robomimic Square) ni datos de rendimiento; por tanto la comparativa se limita a este checkpoint frente al modelo base del que deriva.

## Limitaciones y advertencias

- Entrenado exclusivamente con 200 demostraciones generadas por script en la tarea Square en simulacion; es esperable una capacidad de generalizacion muy limitada fuera de esa tarea, objeto y encarnacion, aunque no se ha publicado evidencia experimental aqui.
- La repeticion de la ultima accion al final de la secuencia (porque el cargador publico omite los ultimos 15 pasos) puede introducir un sesgo sistematico en los ultimos pasos de control si el entorno de evaluacion no reproduce exactamente esa convencion.
- No hay licencia declarada; la aptitud para uso comercial o redistribucion no puede determinarse a partir de la informacion disponible y depende en ultimo termino de la licencia del modelo base NVIDIA GR00T N1.7.
- No se han publicado benchmarks ni tasas de exito, por lo que no es posible cuantificar su rendimiento frente a politicas base o alternativas.
- No consta soporte para texto general, tool calling, agentes, vision mas alla de las dos camaras descritas ni capacidades multilingues.
- Riesgo de alucinacion en el sentido de acciones fuera de distribucion: no hay validacion publicada de comportamiento seguro en escenarios reales; no usar en robotica fisica sin evaluacion previa.
- Cero descargas y cero likes en el momento de la consulta; no existe evidencia de uso comunitario ni mantenimiento.
- No disponible en la informacion proporcionada: idiomas, cuantizaciones, formato de pesos, longitud de contexto y requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-square-initial-200-end-s103
- Modelo base mencionado en la model card: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la busqueda web realizada.
