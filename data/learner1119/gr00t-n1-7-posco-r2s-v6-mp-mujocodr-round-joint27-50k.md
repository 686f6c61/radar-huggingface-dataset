# learner1119/gr00t-n1.7-posco-r2s-v6-mp-mujocodr-round-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-mp-mujocodr-round-joint27-50k` es una politica de robotica de una sola tarea (one-task policy) derivada del modelo fundacional GR00T N1.7 de NVIDIA (referencia `nvidia/GR00T-N1.7-3B`), afinada por el usuario `learner1119`. La tarea consiste en manipular con el brazo y la mano izquierdos un saggar redondo y colocarlo sobre la bandeja izquierda, en el marco de la campana POSCO v6 (comparativa TP frente a MP y GRP).

El modelo trabaja sobre representaciones de estado y accion de tipo `joint27`: 7 articulaciones del brazo operativo mas 20 articulaciones de la mano operativa, con objetivos articulares absolutos. Se ha entrenado con datos de planificacion de movimiento en el simulador MuJoCo real2sim, con re-renderizado de imagenes bajo domain randomization (colores e iluminacion del dataset Isaac DR) y un horizonte de accion de 30 pasos.

Su relevancia es acotada: no es un modelo de proposito general, sino un checkpoint de investigacion para una tarea concreta de manipulacion bimanual/asistida en simulacion, publicado con 0 descargas y 0 likes, sin licencia ni idiomas declarados. El repositorio ocupa 27,8 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (vision-language-action, VLM congelado + cabezal de difusion/flow para acciones); configuracion `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` |
| Parametros totales | ~3B (modelo base `nvidia/GR00T-N1.7-3B`); parametros del checkpoint afinado no disponibles |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 27,8 GB) |
| Espacio de estado/accion | joint27: 7 articulaciones de brazo + 20 de mano, objetivos articulares absolutos |
| Horizonte de accion | 30 pasos |
| Camaras de entrada | head + wrist del brazo operativo (render MuJoCo con DR) |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7 (3B), un modelo vision-language-action que combina un VLM congelado con un cabezal de generacion de acciones. En este afinado el VLM se mantiene congelado y se entrena el cabezal de accion con un horizonte de 30 pasos sobre el espacio `joint27`. La configuracion usada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con un `modality.json` colocado en el directorio `meta/` del dataset.

Los datos de entrenamiento provienen de MP_MuJoCo_DR v6: episodios planificados por movimiento en un modelo MuJoCo real2sim derivado de los mismos layouts y estados iniciales reales, con cada mano planificada por su propio brazo (dataset `posco_square_round_tray_mp_real2sim_mujoco_dr_v6`). Los layouts v6 se identifican con `layout_real_v6.json` (sha256 `961b7a1b...`) y contienen bandejas y el saggar recogido en el marco del brazo. Las imagenes se re-renderizan en MuJoCo con domain randomization (colores e iluminacion del dataset Isaac DR), manteniendo estado y accion identicos a los datos MuJoCo v6. Se incluyen los episodios redondos de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`) y se reservan 10 layouts reales por tarea como holdout.

Hiperparametros: semilla 42, 50.000 pasos, learning rate 1e-4, batch size 32, un checkpoint cada 10.000 pasos, entrenado en una unica NVIDIA B200. No se documenta RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Generacion de acciones de manipulacion robotica en espacio articular (`joint27`) con horizonte de 30 pasos.
- Politica de una sola tarea: recoger el saggar redondo con brazo y mano izquierdos y depositarlo en la bandeja izquierda.
- Entrada multimodal: imagenes de dos camaras (head y wrist del brazo operativo) mas estado articular.
- Salida de objetivos articulares absolutos para 7 articulaciones de brazo y 20 de mano.
- Entrenamiento con domain randomization visual (colores e iluminacion) para mejorar la transferencia sim-a-real.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni multilingue.

## Casos de uso

- Evaluacion de politicas real2sim en MuJoCo: el checkpoint sirve para medir la tasa de exito de la tarea de colocacion del saggar en los 10 layouts reales reservados como holdout, comparando MP frente a TP y GRP.
- Estudio de domain randomization visual: al re-renderizar con los colores e iluminacion del dataset Isaac DR, permite analizar la sensibilidad de la politica a cambios de apariencia manteniendo estado y accion constantes.
- Comparativa de estrategias de planificacion (MP, TP, GRP): el modelo actua como referencia afinada para una de las variantes y se compara frente a los demas checkpoints de la campana POSCO v6.
- Generacion de datos sinteticos de manipulacion: las trayectorias de 30 pasos en `joint27` pueden usarse como demostraciones para entrenar o validar otros controladores.
- Validacion de pipelines de entrenamiento GR00T N1.7: sirve como caso reproducible (semilla 42, 50.000 pasos, B200 unica) para comprobar configuraciones de `modality.json` y del cabezal de accion.
- Pruebas de bimanualidad asistida: aunque la tarea usa brazo y mano izquierdos, el espacio `joint27` y la planificacion por brazo permiten extender el esquema a tareas con ambas manos.
- Benchmark interno de inferencia en simulacion: util para medir latencia y throughput del cabezal de accion con horizonte 30 en MuJoCo antes de desplegar en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de ~3B parametros y el repositorio ocupa 27,8 GB en safetensors, por lo que la carga en precision completa requiere del orden de decenas de GB.
- GPU de entrenamiento documentada: una NVIDIA B200 para 50.000 pasos con batch 32.
- GPU recomendadas para inferencia: no disponibles; por tamano del checkpoint, GPUs de datacenter (A100, H100, B200) son las mas adecuadas.
- Cabe en GPU consumer: no confirmado; el tamano del repo (27,8 GB) sugiere que no cabe en GPUs de 24 GB sin cuantizacion, y no se documentan cuantizaciones.
- Opciones de despliegue: no se documentan; el modelo es un checkpoint GR00T N1.7 para inferencia en MuJoCo/robotica, no un modelo de texto para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-mp-mujocodr-round-joint27-50k | ~3B (base) | no disponible | Politica one-task de manipulacion (saggar redondo a bandeja) | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Modelo fundacional vision-language-action | no disponible en esta ficha | Hugging Face (referencia del autor) |
| Otros checkpoints POSCO v6 (TP, GRP) | no disponible | no disponible | Misma tarea con otras estrategias de planificacion | no disponible | Mencionados en la model card, sin enlaces |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulacion fuera de la colocacion del saggar redondo en la bandeja izquierda.
- Entrenado exclusivamente en simulacion (MuJoCo real2sim); el rendimiento en robot real no esta documentado.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no declarados y sin pipeline asignado; no es un modelo de texto ni de proposito general.
- Repositorio con 0 descargas y 0 likes: sin validacion externa ni resultados publicados.
- Sin benchmarks ni metricas de exito en los 10 layouts de holdout.
- Depende de la configuracion exacta (`gr00t_ffw_sh5_posco_task_joint27_h30_config.py`, `modality.json`) y del formato `joint27`, lo que limita su portabilidad a otros robots o espacios de accion.
- Riesgo de sobreajuste a los layouts v6 y a la distribucion de domain randomization empleada.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-mujocodr-round-joint27-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
