# learner1119/gr00t-n1.7-posco-round-mujoco-dense300-v4-50k

## Resumen

El modelo `learner1119/gr00t-n1.7-posco-round-mujoco-dense300-v4-50k` es un fine-tune de GR00T N1.7 (base `nvidia/GR00T-N1.7-3B`), un modelo de vision-lenguaje-accion (VLA) de NVIDIA orientado al control de robots manipuladores. El autor del ajuste es el usuario de Hugging Face `learner1119`, y lo entrena sobre tareas industriales de bandejas de POSCO: la mano derecha coloca el saggar cuadrado en la bandeja derecha y la mano izquierda coloca el saggar redondo (bol pequeno) en la bandeja izquierda. Se trata, por tanto, de un modelo de politica robotica especializado, no de un LLM de proposito general.

El entrenamiento usa datos de planificacion de movimiento (MP) generados en MuJoCo con 300 disposiciones distintas (6 por celda de una rejilla de 5 x 5, 300 episodios en total, 150 por tarea), a 10 fps. El modelo toma imagenes de tres camaras (cabeza y dos munecas) y el estado de 54 articulaciones (ambos brazos y manos, posiciones absolutas) para predecir acciones con un horizonte de 30 pasos.

Es relevante porque ejemplifica el flujo de trabajo de adaptacion de un VLA fundacional de 3B a una tarea industrial concreta mediante fine-tuning con congelacion del backbone VLM y del codificador visual, un patron habitual en robotica de manipulacion. El repositorio ocupa 42,9 GB y contiene checkpoints cada 10.000 pasos hasta 50.000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en GR00T N1.7 (backbone VLM Cosmos-Reason2-2B) |
| Parametros totales | 3B (modelo base `nvidia/GR00T-N1.7-3B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entradas | 3 camaras: cam_head, cam_wrist_left, cam_wrist_right |
| Estado / accion | 54 articulaciones (ambos brazos y manos, absolutas) |
| Horizonte de accion | 30 pasos |
| Frecuencia de datos | 10 fps |
| Pasos de entrenamiento | 50.000 (checkpoints cada 10.000) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GR00T N1.7 de NVIDIA: un VLA que combina un backbone de vision-lenguaje (Cosmos-Reason2-2B, segun la model card) con un cabezal de accion que produce trayectorias de articulaciones. En este fine-tune se congela tanto el VLM como el codificador visual, de modo que solo se ajusta la parte de accion; se usa la etiqueta de embodiment `NEW_EMBODIMENT` para el robot objetivo.

El entrenamiento se realizo con 50.000 pasos, learning rate 1e-4, warmup 0.05, weight decay 1e-5 y batch global de 32, con semilla 42, sobre una unica GPU NVIDIA B200. Los datos son episodios de planificacion de movimiento generados en MuJoCo (dataset `learner1119/posco_square_round_tray_mp_mujoco_dense300`): 300 episodios, 150 por tarea, con objetos distribuidos sobre una rejilla de 5 x 5. Los checkpoints son solo del modelo (sin estado del optimizador). No se documenta uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de acciones de robot para manipulacion bimanual: predice 54 articulaciones absolutas con horizonte de 30 pasos.
- Percepcion visual multi-camara: integra imagenes de cabeza y de ambas munecas.
- Ejecucion de dos tareas concretas de colocacion: saggar cuadrado en bandeja derecha (mano derecha) y saggar redondo en bandeja izquierda (mano izquierda).
- Generalizacion a 300 disposiciones de objetos dentro de una rejilla de 5 x 5 (segun los datos de entrenamiento).
- Condicionamiento por instruccion en lenguaje natural a traves del backbone VLM (GR00T N1.7 soporta instrucciones; el fine-tune mantiene el VLM congelado).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades de audio.
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de carga de bandejas en linea industrial: el modelo coloca piezas (saggar cuadrado y redondo) en bandejas designadas con ambas manos, adecuado para celdas de manipulacion bimanual repetitivas.
- Prototipado de politicas VLA en simulacion MuJoCo: sirve como politica de referencia entrenada sobre 300 layouts para evaluar robustez ante variaciones de posicion de objetos.
- Generacion de datos sinteticos y evaluacion de pipelines: al estar entrenado con datos de planificacion de movimiento, permite comparar politicas aprendidas frente a planificadores clasicos en las mismas disposiciones.
- Investigacion en fine-tuning de VLAs: el checkpoint (con VLM y encoder congelados) es un punto de partida reproducible para estudiar el efecto del numero de pasos y del dataset en tareas de colocacion.
- Despliegue en robot real tras validacion en simulacion: dado el formato de estado/accion absoluto de 54 articulaciones, se puede integrar en un stack de control que reciba observaciones de tres camaras a 10 fps.
- Benchmark interno de manipulacion bimanual: util para medir tasas de exito en tareas de pick-and-place con dos brazos y objetos de geometria distinta.
- Docencia y demostraciones de VLA: ejemplo completo de configuracion de modalidades (`modality.json`, config de horizonte 30) para ensenar el flujo de GR00T.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 3B parametros y el repositorio ocupa 42,9 GB (incluye multiples checkpoints), por lo que un unico checkpoint en precision completa rondaria varias decenas de GB.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA B200; la model card menciona ejecuciones previas en H100. Para inferencia se espera que quepan en A100/H100; no se confirma soporte en GPUs de consumo.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el codigo de referencia es `KimDoYoung1997/Isaac-GR00T` (rama `n1.7-doyoung-h100`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no de VLA).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-round-mujoco-dense300-v4-50k | 3B (base) | no disponible | VLA bimanual, tareas POSCO | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | VLA fundacional general | no disponible | Hugging Face (modelo base) |
| Otros fine-tunes de GR00T N1.7 | 3B (base) | no disponible | VLA especificos | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: solo se ha entrenado para dos tareas de colocacion sobre una rejilla de 5 x 5; no se espera generalizacion fuera de ese dominio.
- Entrenado con datos de planificacion de movimiento en MuJoCo, no con demostraciones humanas reales; puede existir una brecha de sim-to-real no cuantificada.
- Licencia no especificada: no se puede confirmar el uso comercial; hay que verificar la licencia del modelo base `nvidia/GR00T-N1.7-3B` y del dataset.
- La model card advierte que `config.json` y `processor_config.json` referencian el backbone por una ruta de servidor; es necesario cambiarla a `nvidia/Cosmos-Reason2-2B` o a una copia local antes de usar el modelo.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible para un VLA; en robotica el riesgo equivalente es la prediccion de acciones invalidas fuera de la distribucion de entrenamiento.
- Sin resultados de benchmarks publicados; el rendimiento real en tarea no esta validado en la informacion disponible.
- Repositorio de 42,9 GB con multiples checkpoints; requiere espacio de almacenamiento y seleccion manual del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-round-mujoco-dense300-v4-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_round_tray_mp_mujoco_dense300
- Codigo de referencia: https://github.com/KimDoYoung1997/Isaac-GR00T (rama `n1.7-doyoung-h100`)
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
