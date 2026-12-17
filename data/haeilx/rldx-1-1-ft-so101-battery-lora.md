# HAEILx/RLDX-1.1-FT-SO101-Battery-LoRA

## Resumen

RLDX-1.1-FT-SO101-Battery-LoRA es un modelo de vision-lenguaje-accion (VLA) para robotica de manipulacion, publicado por el usuario HAEILx. Consiste en un ajuste fino con LoRA del modelo base RLWRLD/RLDX-1.1-PT (arquitectura Qwen3-VL como backbone de vision-lenguaje mas un modelo de accion por flow-matching denominado MSAT), entrenado sobre 50 episodios de teleoperacion con un brazo SO-101 real para la tarea concreta de coger un paquete de pilas y depositarlo en una caja.

El modelo recibe dos vistas RGB (camara cenital y camara de muneca), el estado articular del brazo y una instruccion textual, y devuelve un chunk de 16 pasos de objetivos articulares absolutos a 10 Hz. Es relevante porque demuestra un flujo completo de ajuste fino de un VLA sobre hardware de consumo (una sola RTX 3090, 1 h 47 min de entrenamiento) y despliegue en robot real con un servidor de politica separado del cliente robotico.

El repositorio pesa 13,3 GB y contiene los pesos completos en bf16 con los adaptadores LoRA como tensores separados. No se han publicado resultados cuantitativos de exito en tareas reales (la tabla de resultados aparece comentada en la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone Qwen3-VL (vision-lenguaje) + modelo de accion MSAT por flow-matching |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; LoRA rank 16 / alpha 32) |
| Idiomas soportados | no disponible (instrucciones en ingles en los ejemplos) |
| Licencia | rlwrld-model-license-v2.0 (etiqueta `other`) |
| Formato de pesos | safetensors (bf16, ~13 GB, LoRA como tensores separados) |

## Arquitectura y entrenamiento

El modelo parte de RLDX-1.1-PT, que combina un backbone Qwen3-VL con un modelo de accion MSAT basado en flow-matching. En el ajuste fino se congelan el LLM y el encoder de vision, y solo se entrenan adaptadores LoRA (rank 16, alpha 32) sobre el modelo de accion. El slot de embodiment utilizado es `GENERAL_EMBODIMENT`, con una configuracion de modalidad especifica (`so101_battery_config.py`).

Los datos provienen del dataset HAEILx/so101_battery: 50 episodios teleoperados, 20.977 fotogramas a 30 fps submuestreados a 7.008 fotogramas a 10 Hz. La optimizacion uso batch 8, learning rate 1e-4 con decaimiento coseno, 8.000 pasos (unas 9 epocas) y una unica RTX 3090 con un pico de 18,5 GiB. Como regularizacion se desactivo el state dropout y se mantuvo el color jitter por defecto de RLDX. Las entradas son video `front` (camara cenital) y `wrist` con 4 fotogramas en offsets de paso [-6, -4, -2, 0], estado `single_arm` (5) + `gripper` (1) y una cadena de tarea; las salidas son un chunk de 16 pasos de objetivos articulares absolutos a 10 Hz. El estado y la accion usan unidades LeRobot SO-101: grados para shoulder_pan, shoulder_lift, elbow_flex, wrist_flex y wrist_roll, y 0-100 para el gripper, dependientes de la calibracion del brazo.

## Capacidades

- Generacion de acciones roboticas de manipulacion (objetivos articulares absolutos) condicionada por imagenes y una instruccion textual.
- Percepcion visual multi-camara: dos vistas RGB (cenital y de muneca) con historial de 4 fotogramas a 10 Hz.
- Comprension de instrucciones en lenguaje natural para definir la tarea (por ejemplo, "Pick the battery and put it in the box").
- Salida en chunks de 16 pasos a 10 Hz, pensada para interpolacion a 30 Hz en el bucle de control del robot.
- Politica reactiva: la model card documenta un caso de recuperacion tras un agarre fallido en el que el brazo se eleva, vuelve a ver la pieza y acierta en el segundo intento.
- No es un modelo de proposito general: no se documentan capacidades de chat, codigo, matematicas, tool calling ni agentes multi-paso.

## Casos de uso

- Pick-and-place de laboratorio con SO-101: el modelo ejecuta la tarea de coger un paquete de pilas y dejarlo en una caja a partir de dos camaras y un prompt, listo para integrarse en un banco de pruebas con un brazo SO-101 calibrado.
- Investigacion en ajuste fino de VLA con recursos limitados: sirve como referencia reproducible de un pipeline LoRA sobre RLDX-1.1-PT entrenado en una sola RTX 3090 en menos de dos horas.
- Estudio de atribucion de modalidades en politicas VLA: la model card incluye un analisis de intercambio de imagenes y estado articular entre episodios que puede replicarse para diagnosticar que entrada domina la prediccion en cada fase del movimiento.
- Despliegue cliente-servidor en robot real: el esquema documentado (servidor de politica en un PC con GPU y cliente en un MacBook Air M1 a traves de un tunel SSH, con ticks de politica a 10 Hz interpolados a 30 Hz) es directamente reutilizable para otros montajes con latencia de red.
- Analisis de recuperacion tras fallos de agarre: el modelo y los videos de recuperacion y fallo permiten estudiar estrategias de reenganche y disenar datos de recuperacion o state dropout para mejorar la robustez.
- Prototipado de nuevas tareas de manipulacion: la configuracion de modalidad `so101_battery_config.py` y el formato de observacion (video `front`/`wrist`, estado `single_arm` + `gripper`, cadena de tarea) sirven de plantilla para adaptar el modelo a otras tareas del mismo brazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de resultados en robot real (intentos, agarres al primer intento y exito de tarea) pero aparece comentada y sin valores.

Datos de rendimiento operativo documentados:

| Metrica | Valor |
|---|---|
| Latencia por consulta (PC con RTX 3090, sin red) | ~0,11 s |
| Frecuencia de politica | 10 Hz (interpolada a 30 Hz en el cliente) |
| Chunk de accion | 16 pasos |
| Pico de VRAM en entrenamiento | 18,5 GiB (RTX 3090) |
| Tiempo de entrenamiento | 1 h 47 min |

Analisis de sensibilidad a modalidades (mediana sobre 21 pares de episodios, 0 = sin efecto, 1 = la prediccion sigue por completo la entrada):

| Momento | Imagenes | Estado articular |
|---|---|---|
| Pose inicial | 1,04 | 0,09 |
| 3 s antes del agarre | 0,40 | 0,71 |
| 2 s antes | 0,09 | 0,94 |
| 1,3 s antes | 0,06 | 0,96 |
| 0,8 s antes | 0,04 | 0,96 |
| 0,3 s antes | 0,02 | 0,99 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos ocupan ~13 GB en bf16, por lo que se necesita una GPU con al menos ~14-16 GB para cargarlos sin cuantizar.
- GPU recomendadas: RTX 3090 (usada tanto en entrenamiento como en el servidor de politica documentado); no se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB) con pesos bf16; no hay datos para GPUs de 12 GB o menos.
- Opciones de despliegue: servidor de politica del repositorio RLDX-1 (v1.1.0), `rldx/eval/run_rldx_server.py`, con transporte ZMQ/msgpack y perfil de ejecucion `eager`; el cliente robotico puede ejecutarse en un MacBook Air M1 conectado por tunel SSH.
- Latencia y throughput: ~0,11 s por consulta en el PC con RTX 3090 (red excluida); ticks de politica a 10 Hz con chunks de 16 pasos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el unico modelo relacionado documentado es el base del que deriva:

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLDX-1.1-FT-SO101-Battery-LoRA | Este modelo | no disponible | no disponible | rlwrld-model-license-v2.0 | Hugging Face (HAEILx) |
| RLDX-1.1-PT | Modelo base | no disponible | no disponible | no disponible | Hugging Face (RLWRLD) |

## Limitaciones y advertencias

- Alcance muy restringido: entrenado para una unica tarea (coger un paquete de pilas y ponerlo en una caja) con un unico brazo SO-101; no se espera generalizacion a otras tareas, objetos o robots sin nuevo ajuste fino.
- Dependencia de la calibracion: el estado y la accion usan unidades LeRobot SO-101 (grados y gripper 0-100) que dependen de la calibracion del brazo; un brazo mal calibrado degradara el comportamiento.
- Debilidad documentada en recuperacion: cuando el primer agarre falla y el brazo permanece bajo, la politica sigue abriendo y cerrando el gripper y se aleja aunque la camara cenital siga viendo la pieza; el analisis de atribucion sugiere que cerca de la mesa la prediccion depende casi solo del estado articular.
- Pocos datos de reintento: en 44 de los 50 episodios el primer agarre tiene exito, por lo que hay pocos ejemplos de recuperacion en el entrenamiento.
- La evidencia de recuperacion y fallo se basa en un unico rollout de cada tipo; la propia model card indica que apoya la explicacion pero no la demuestra.
- No hay metricas publicadas de exito de tarea en robot real; la tabla de resultados esta comentada y sin valores.
- Sesgos conocidos y riesgo de alucinacion en el sentido de modelos de lenguaje: no disponible; el modelo no se presenta como generador de texto.
- Licencia: rlwrld-model-license-v2.0 (etiqueta `other`); deben revisarse las restricciones de uso comercial en el archivo LICENSE.md antes de cualquier despliegue productivo.
- Idiomas soportados: no disponible; los ejemplos de instruccion estan en ingles.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HAEILx/RLDX-1.1-FT-SO101-Battery-LoRA
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-PT
- Dataset de entrenamiento: https://huggingface.co/datasets/HAEILx/so101_battery
- Codigo de despliegue RLDX-1 (v1.1.0): https://github.com/RLWRLD/RLDX-1/tree/v1.1.0
- Video de demo: https://huggingface.co/HAEILx/RLDX-1.1-FT-SO101-Battery-LoRA/resolve/main/assets/demo.mp4
- Video de recuperacion: https://huggingface.co/HAEILx/RLDX-1.1-FT-SO101-Battery-LoRA/resolve/main/assets/recovery.mp4
- Video de fallo: https://huggingface.co/HAEILx/RLDX-1.1-FT-SO101-Battery-LoRA/resolve/main/assets/failure.mp4
- Configuracion de modalidad: https://huggingface.co/HAEILx/RLDX-1.1-FT-SO101-Battery-LoRA/blob/main/so101_battery_config.py
- Licencia: https://huggingface.co/HAEILx/RLDX-1.1-FT-SO101-Battery-LoRA/blob/main/LICENSE.md
