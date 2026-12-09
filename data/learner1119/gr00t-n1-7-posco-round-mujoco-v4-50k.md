# learner1119/gr00t-n1.7-posco-round-mujoco-v4-50k

## Resumen

gr00t-n1.7-posco-round-mujoco-v4-50k es un ajuste fino (fine-tuning) del modelo fundacional de robotica GR00T N1.7-3B de NVIDIA, publicado por el usuario learner1119 en Hugging Face. El modelo se ha especializado en dos tareas concretas de manipulacion bimanual sobre una mesa de bandejas (trays): la mano derecha coloca un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un saggar redondo (un cuenco pequeno) en la bandeja izquierda. Se trata, por tanto, de un checkpoint de politica visuomotora para control de robot, no de un modelo de lenguaje de proposito general.

El ajuste se ha realizado sobre datos de planificacion de movimiento (MP) generados en simulacion con MuJoCo, concretamente 150 episodios (75 por tarea) con objetos distribuidos sobre una rejilla de 5 x 5, a 10 fps. El entrenamiento duro 50.000 pasos con semilla 42, guardando checkpoints cada 10.000 pasos, sobre una unica GPU NVIDIA B200. La arquitectura subyacente combina un backbone vision-lenguaje (Cosmos-Reason2-2B) con un modulo de accion, siguiendo el diseno de GR00T N1.7.

Es relevante para investigacion en robotica porque demuestra el flujo completo de adaptacion de un modelo fundacional de robot a una tarea industrial concreta (manipulacion de bandejas en un contexto tipo POSCO) usando datos sinteticos de MuJoCo, con configuracion de modalidad y embodiment personalizados. El repositorio ocupa 12,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de robotica (vision-lenguaje-accion) basado en GR00T N1.7-3B, con backbone Cosmos-Reason2-2B |
| Parametros totales | 3B (heredados del modelo base GR00T N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Horizonte de accion | 30 |
| Espacio de estado/accion | 54 articulaciones (ambos brazos y ambas manos, absolutas) |
| Camaras de entrada | cam_head, cam_wrist_left, cam_wrist_right |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7-3B de NVIDIA, un modelo fundacional de robotica que acopla un backbone vision-lenguaje (en este caso Cosmos-Reason2-2B, segun los ficheros `config.json` y `processor_config.json`) con un modulo generador de acciones. En este ajuste fino, el VLM y el codificador visual permanecen congelados; solo se entrena la parte correspondiente a la politica de accion. El modelo recibe tres camaras (cabeza y munecas izquierda y derecha) y produce acciones absolutas de 54 articulaciones para ambos brazos y manos, con un horizonte de accion de 30 pasos.

El entrenamiento se realizo sobre el dataset `learner1119/posco_square_round_tray_mp_mujoco`, compuesto por imagenes renderizadas en MuJoCo de 150 episodios (75 por tarea), con los objetos distribuidos sobre una rejilla de 5 x 5 y capturados a 10 fps. Se usaron 50.000 pasos de entrenamiento, learning rate 1e-4, warmup 0.05, weight decay 1e-5, batch global de 32 y semilla 42, con checkpoints cada 10.000 pasos. El entrenamiento se ejecuto en una unica NVIDIA B200 usando el codigo de la rama `n1.7-doyoung-h100` del repositorio KimDoYoung1997/Isaac-GR00T, con la etiqueta de embodiment NEW_EMBODIMENT. Los checkpoints son solo del modelo (sin estado del optimizador). El fichero `gr00t_ffw_sh5_posco_h30_config.py` define la configuracion de modalidad y `modality.json` debe colocarse en `meta/` del dataset.

## Capacidades

- Manipulacion bimanual de objetos sobre bandejas: colocar un saggar cuadrado con la mano derecha y un cuenco redondo con la mano izquierda.
- Control de 54 articulaciones (ambos brazos y ambas manos) con acciones absolutas y horizonte de 30.
- Percepcion visual multimodal a partir de tres camaras (cabeza y dos munecas).
- Ejecucion de politicas visuomotoras entrenadas sobre datos sinteticos de MuJoCo con planificacion de movimiento.
- Generalizacion limitada a la variabilidad de posicion vista en entrenamiento (rejilla de 5 x 5).
- No se documentan capacidades de generacion de texto, razonamiento simbolico, codigo, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Automatizacion de carga de bandejas en linea de produccion: el modelo puede ejecutar la secuencia de colocar el saggar cuadrado en la bandeja derecha y el redondo en la izquierda, adecuado por su especializacion exacta en esa tarea.
- Evaluacion de politicas bimanuales en simulacion: sirve como referencia para comparar variantes de datos MP frente a otras estrategias de generacion de trayectorias en MuJoCo.
- Transferencia sim-a-real en robotica industrial: el checkpoint puede usarse como punto de partida para ajustes posteriores con datos reales de un robot bimanual de 54 articulaciones.
- Investigacion en modelos fundacionales de robotica: permite estudiar como un backbone VLM congelado (Cosmos-Reason2-2B) se adapta a una tarea de manipulacion concreta con solo entrenar el modulo de accion.
- Generacion de datos y aumento de dataset: el modelo puede emplearse para producir trayectorias sinteticas adicionales sobre la misma tarea y rejilla 5 x 5, ampliando el dataset original de 150 episodios.
- Pruebas de robustez ante variaciones de posicion: al haberse entrenado con objetos dispersos en una rejilla de 5 x 5, permite evaluar la sensibilidad de la politica a cambios de localizacion de los objetos.
- Reproduccion de experimentos: con la configuracion de modalidad y el codigo de la rama indicada, un equipo puede reproducir el ajuste en hardware B200 o similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 12,6 GB en safetensors, lo que da una referencia del orden de magnitud de los pesos.
- GPU recomendadas: el autor entreno en una NVIDIA B200; la model card menciona ejecuciones previas en H100, por lo que H100 y B200 son el entorno de referencia.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano de pesos (12,6 GB) sugiere que podria requerir GPUs de gama alta con suficiente VRAM, pero no se aportan datos de cuantizacion ni de ejecucion en RTX.
- Opciones de despliegue: no se documentan en la model card; el flujo indicado es el del repositorio Isaac-GR00T (rama n1.7-doyoung-h100) con el fichero de configuracion de modalidad `gr00t_ffw_sh5_posco_h30_config.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-round-mujoco-v4-50k | 3B (base) | no disponible | Tareas POSCO de bandejas (MuJoCo) | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Modelo fundacional de robotica general | no disponible en la informacion | Hugging Face (modelo base) |
| Cosmos-Reason2-2B | 2B (backbone VLM) | no disponible | Vision-lenguaje | no disponible en la informacion | Hugging Face (backbone) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre las dos tareas de bandejas descritas; no es un modelo de proposito general.
- Entrenado exclusivamente con datos sinteticos de MuJoCo; el rendimiento en un robot real no esta validado en la informacion disponible.
- La variabilidad de posiciones esta limitada a una rejilla de 5 x 5; fuera de ese rango la politica puede degradarse.
- Los ficheros `config.json` y `processor_config.json` referencian el backbone mediante una ruta de servidor; es necesario sustituirla por `nvidia/Cosmos-Reason2-2B` o una copia local antes de usar el modelo.
- Los checkpoints son solo del modelo (sin estado del optimizador), lo que impide reanudar el entrenamiento exactamente desde el punto guardado.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Sin descargas ni likes registrados: no hay evidencia de validacion por parte de la comunidad.
- Riesgo de sobreajuste a la configuracion de camaras y al embodiment NEW_EMBODIMENT empleados en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-round-mujoco-v4-50k
- Modelo base GR00T N1.7-3B: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone Cosmos-Reason2-2B: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_round_tray_mp_mujoco
- Repositorio de codigo Isaac-GR00T (rama n1.7-doyoung-h100): https://github.com/KimDoYoung1997/Isaac-GR00T
