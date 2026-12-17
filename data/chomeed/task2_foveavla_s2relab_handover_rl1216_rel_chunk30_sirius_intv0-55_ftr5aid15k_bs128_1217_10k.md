# chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_10k

## Resumen

`task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_10k` es un checkpoint de politica robotica (VLA, Vision-Language-Action) desarrollado por el usuario `chomeed` sobre la base `lerobot/pi05_base` (pi0.5 de Physical Intelligence) con la extension FoveaVLA. No es un modelo de lenguaje general: es un modelo de control para manipulacion robotica que predice primero una subtarea de alto nivel y, a partir de ella, una secuencia de 30 acciones de 18 dimensiones. Se ha afinado especificamente para la fase de agarre, giro y entrega (hand-over) del cable en el robot Hyundai DUET, dentro de la tarea 2, subtarea 2 (insercion de cable).

El checkpoint corresponde al paso 10.000 de 10.000 actualizaciones del optimizador, con una perdida de entrenamiento de 0,004. Su relevancia es practica: documenta un pipeline completo de entrenamiento robotico que combina demostraciones humanas, DAgger (6 rondas) y rollouts de politica con refuerzo, con un esquema de muestreo por clases (SIRIUS) que sobremuestrea las intervenciones humanas (55%) frente a los frames autonomos (10%). El modelo tiene 4.145.521.424 parametros y un repositorio de 16,6 GB en formato safetensors.

Es importante senalar que este checkpoint solo cubre desde el inicio del episodio hasta que la mano izquierda toma el cable. Las fases de aproximacion e insercion (bring, align) no estan entrenadas en este afinado y no deben invocarse con el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (pi05) con extension FoveaVLA para prediccion de subtarea y recortes (crops) condicionados por subtarea; tipo de politica `pi05_foveavla_subtask` |
| Parametros totales | 4.145.521.424 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de texto; la entrada es observacion multimodal + estado 26-D) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precision de entrenamiento bf16 con master weights fp32) |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria LeRobot 0.6.2) |
| Modelo base | lerobot/pi05_base |
| Entrada | 3 frames completos (d405_left, d405_right, zed_mini) + hasta 2 crops por subtarea + estado de 26 dimensiones |
| Salida | accion de 18 dimensiones, chunk de 30 (n_action_steps 30) |
| Espacio de acciones | relativo al estado actual (`use_relative_actions=true`), salvo right_index_joint2, right_index_joint3, left_index_joint2 y left_index_joint3 que se mantienen absolutos |
| Tamano del repo | 16,6 GB |
| Framework | LeRobot 0.6.2 (`pi05_foveavla_subtask`), rama `subtask2-only-new` de lerobot_foveavla + lerobot_sirius |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y anade FoveaVLA, un mecanismo de atencion focalizada que introduce recortes (crops) de imagenes condicionados por la subtarea previa. La politica predice primero la subtarea actual y despues genera las acciones condicionadas a ella, con una funcion de perdida compuesta: flujo (flow) + 0,1 x entropia cruzada de subtarea + 0,1 x entropia cruzada de caja (box CE). Los recortes de `zed_mini` y `d405_left` los predice el propio modelo (3 valores cada uno: centro x, centro y, lado; 8 frames hacia delante), mientras que el recorte de `d435` es fijo (ventana x 400-1120 sobre 1280x720) y nunca se predice.

El entrenamiento se realizo con batch efectivo de 128 (64 por GPU en 2 B200 con DDP y acumulacion 1), optimizador AdamW con lr pico 1e-05, warmup de 1000 pasos y decaimiento coseno hasta 2,5e-06 en 10.000 pasos, en precision bf16 con master weights fp32 y gradient checkpointing. Los datos son 328 episodios, de los que solo se muestrean los 453.057 frames (4,2 h) etiquetados como grasp, turn y pass: 37 demostraciones, 251 episodios DAgger de rondas 1-6 y 40 episodios de rollouts de politica con takeovers de VR en el 33% de los frames. El muestreo SIRIUS aplica ratios fijos por clase independientemente del tamano de cada clase: 35% demostraciones, 55% frames de intervencion, 0% los 3 s previos a la intervencion y 10% frames autonomos del robot. Los recortes se desplazan hasta un 5% durante el entrenamiento y no hay crop dropout.

## Capacidades

- Generacion de acciones roboticas de 18 dimensiones en chunks de 30 pasos, relativas al estado actual (con cuatro articulaciones de indice en absoluto).
- Prediccion de subtarea de alto nivel antes de generar la accion, con cinco etiquetas posibles: grasp the cable with the right hand, turn the head to the center, pass the cable to the left hand, bring the cable to the port y align and insert the cable into the port.
- Atencion focalizada (FoveaVLA) con recortes condicionales por subtarea sobre las camaras d405_left, d405_right, zed_mini y d435.
- Prediccion autorregresiva de las ventanas de recorte para zed_mini y d405_left (centro x, centro y, lado, 8 frames hacia delante).
- Integracion de estado multimodal de 26 dimensiones: 18 articulaciones, corriente de pulgar izquierdo y derecho (mA), fuerza (N) y par (N m) de la muneca izquierda con compensacion de gravedad.
- Entrada de fuerza/par en el prompt solo en la subtarea de alineacion e insercion.
- No soporta tool calling, agentes de texto, razonamiento simbolico ni capacidades multilingues: es un modelo de control motor, no un LLM.

## Casos de uso

- Control de agarre y giro del cable en el robot Hyundai DUET: el modelo predice la subtarea grasp o turn y emite 30 acciones por chunk, adecuado porque fue afinado exactamente sobre frames etiquetados grasp/turn/pass con 453.057 muestras.
- Entrega del cable a la mano izquierda (hand-over): el modelo activa el recorte fijo de d435 (ventana x 400-1120) durante la subtarea pass, lo que le permite ver la zona de transferencia entre manos sin prediccion de ventana.
- Politica de alto nivel en un pipeline jerarquico de manipulacion: al predecir primero la subtarea y despues las acciones, puede conectarse a un planificador que consulte la subtarea actual para decidir cuando cambiar de fase.
- Entrenamiento por DAgger en bucle cerrado: el checkpoint esta pensado para ejecutarse en el robot con intervenciones humanas (ratio de muestreo 55% en intervenciones), util para seguir mejorando la politica en las fases grasp/turn/pass.
- Evaluacion de estrategias de muestreo SIRIUS: sirve como referencia reproducible para comparar ratios de intervencion (0,55) frente a demostraciones (0,35) y frames autonomos (0,10) en tareas de hand-over.
- Investigacion en atencion focalizada para robotica: al predecir ventanas de recorte sobre zed_mini y d405_left, permite estudiar como la resolucion efectiva de la observacion afecta al exito en tareas de precision.
- Integracion en LeRobot 0.6.2 para despliegue en laboratorio: el checkpoint se carga con `--policy.type=pi05_foveavla_subtask --policy.pretrained_path=lerobot/pi05_base` sobre la rama `subtask2-only-new`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la perdida de entrenamiento en el paso 10.000: 0,004 (flow + 0,1 x subtask CE + 0,1 x box CE). No hay tasas de exito, ni metricas de evaluacion en robot, ni comparaciones numericas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 4.145.521.424 parametros, en bf16 los pesos ocupan aproximadamente 8,3 GB; en fp32, unos 16,6 GB. A esto hay que sumar el estado del modelo, los buffers de atencion y las imagenes de entrada (3 frames completos mas hasta 2 recortes).
- GPU recomendadas: el entrenamiento se realizo en 2 x B200 con 64 de batch por GPU. Para inferencia no se especifican GPU recomendadas; por tamano de pesos, una GPU con 24 GB o mas (RTX 4090, L40S, A100 40GB) deberia ser suficiente en bf16, pero no hay confirmacion en la informacion disponible.
- Cabe en consumer GPU: previsiblemente si en RTX 4090 (24 GB) en bf16, aunque no se documenta; en GPUs de 16 GB o menos requeriria cuantizacion, y no se ofrecen tipos de cuantizacion.
- Opciones de despliegue: LeRobot 0.6.2 con la rama `subtask2-only-new` de lerobot_foveavla y `lerobot_sirius`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de politica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (pi05 + FoveaVLA, subtask hand-over) | 4.145.521.424 | 3 frames + hasta 2 crops + estado 26-D | no disponible | Hugging Face, LeRobot 0.6.2 |
| lerobot/pi05_base | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base) |
| chomeed/task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_15k | no disponible | misma arquitectura y entradas (checkpoint del que parte este afinado) | no disponible | Hugging Face |
| Otros checkpoints de la misma familia `chomeed/task2_foveavla_*` | no disponible | misma arquitectura | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos checkpoints en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura limitada: solo esta entrenado para las subtareas grasp, turn y pass (desde el inicio del episodio hasta que la mano izquierda toma el cable). Las subtareas bring y align no estan incluidas y ningun frame entrenado lleva la etiqueta bring; no debe usarse para escribir "bring the cable to the port" tras el hand-over.
- Las subtareas 1 y 3 de la tarea 2 no estan entrenadas.
- Dependencia de version: requiere LeRobot 0.6.2; el codigo no esta portado a la rama 0.6.1 del robot.
- El recorte de d435 nunca se predice (es fijo) y solo aparece en los frames de pass; los primeros 1 s de bring, que otros checkpoints si veian, no se muestrean aqui.
- Riesgo de alucinacion de subtarea: al predecir la subtarea antes de la accion, una clasificacion erronea condiciona toda la secuencia de 30 acciones.
- Sin datos de licencia: no se puede confirmar el uso comercial; hay que consultar al autor antes de desplegar en produccion.
- Sin datos de sesgos, idiomas ni evaluacion en robot publicados.
- El checkpoint es un paso intermedio (10.000 de 10.000 actualizaciones) de un afinado sobre otro checkpoint; no hay garantia de que sea la mejor version de la familia.
- El estado incluye fuerza y par de la muneca izquierda con compensacion de gravedad y puesta a cero con la media del segundo previo al inicio de la insercion, lo que exige respetar exactamente ese protocolo de normalizacion.
- La perdida de entrenamiento (0,004) no es una metrica de exito en tarea; no sustituye a una evaluacion en robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_handover_rl1216_rel_chunk30_sirius_intv0.55_ftr5aid15k_bs128_1217_10k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset 1: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset 2: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset 3: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6
- Dataset 4: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_rl_handover_261216
- Codigo (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Run de entrenamiento (WandB): https://wandb.ai/meeroro56/hyundai_duet/runs/pqa055jb
- Checkpoint previo: `chomeed/task2_foveavla_s2relab_r5aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1206_15k` (referenciado en la model card, sin URL directa en la informacion disponible)
