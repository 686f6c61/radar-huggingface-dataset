# learner1119/gr00t-n1.7-posco-r2s-v6-mp-square-joint27-s44-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-mp-square-joint27-s44-50k` es un ajuste fino (fine-tuning) de la politica robotica GR00T N1.7 de NVIDIA, publicado por el usuario `learner1119` en Hugging Face. El modelo esta especializado en una unica tarea de manipulacion: colocar una pieza cuadrada (saggar) sobre una bandeja (tray) situada a la derecha, empleando el brazo y la mano derechos.

El ajuste se ha realizado sobre el modelo base `nvidia/GR00T-N1.7-3B` (3.000 millones de parametros), con el VLM congelado y entrenando unicamente el modulo de accion. Los datos de entrenamiento provienen de episodios generados mediante planificacion de movimiento en MuJoCo (real2sim) a partir de layouts reales, con 10 layouts reales por tarea reservados para validacion.

El modelo opera sobre un espacio de estado y accion `joint27` (7 articulaciones del brazo derecho mas 20 articulaciones de la mano derecha, con objetivos absolutos de articulacion) y un horizonte de accion de 30 pasos. Es relevante como ejemplo de politica robotica especializada entrenada con datos sinteticos real2sim sobre hardware de ultima generacion (una NVIDIA B200), aunque su publicacion es reciente y carece de documentacion adicional, licencia explicita o metricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo base `nvidia/GR00T-N1.7-3B`), VLM congelado con modulo de accion entrenado |
| Parametros totales | No disponible (modelo base de 3B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `nvidia/GR00T-N1.7-3B`, una politica robotica de NVIDIA que combina un modelo de vision-lenguaje (VLM) con un modulo de generacion de acciones. En este ajuste, el VLM permanece congelado y solo se entrena el cabezal de accion, con horizonte de 30 pasos, tasa de aprendizaje `1e-4` y tamano de lote 32, durante 50.000 pasos con semilla 44 (checkpoints cada 10.000 pasos). El entrenamiento se ejecuto en una unica NVIDIA B200.

Los datos de entrenamiento son episodios generados por planificacion de movimiento en MuJoCo (real2sim) a partir de layouts reales y estados iniciales reales (dataset `posco_square_round_tray_mp_real2sim_mujoco_v6`), con cada mano planificada por su propio brazo. Se emplean dos camaras: la camara de cabeza y la camara de la muneca del brazo activo (renderizadas en MuJoCo). Se reservan 10 layouts reales por tarea como conjunto de validacion. La configuracion de entrenamiento incluye `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y un `modality.json` colocado en `meta/` del dataset.

## Capacidades

- Politica robotica de una sola tarea: colocar una pieza cuadrada (saggar) sobre una bandeja a la derecha con brazo y mano derechos.
- Control de articulaciones en espacio `joint27`: 7 articulaciones del brazo derecho y 20 de la mano derecha, con objetivos absolutos de articulacion.
- Generacion de acciones con horizonte de 30 pasos.
- Entrada multimodal basada en dos camaras (cabeza y muneca del brazo activo) renderizadas en MuJoCo.
- No soporta tool calling, agentes, razonamiento multilingue ni otras capacidades genericas: es una politica de control motor especializada.

## Casos de uso

- Manipulacion robotica de una tarea concreta en simulacion: ejecutar la politica en MuJoCo para colocar el saggar cuadrado en la bandeja derecha, aprovechando que el entrenamiento se realizo sobre el mismo modelo real2sim.
- Transferencia sim-a-real en celdas de manipulacion: el modelo se entrena con layouts reales y estados iniciales reales, por lo que puede servir como punto de partida para despliegues en manipuladores con brazo y mano de 27 articulaciones.
- Evaluacion de politicas real2sim: usar el modelo como referencia para comparar estrategias de planificacion de movimiento (MP) frente a otras variantes (TP, GRP) mencionadas en la model card.
- Investigacion en ajuste fino de GR00T N1.7: replicar el pipeline de entrenamiento (VLM congelado, 50.000 pasos, configuracion `joint27_h30`) como base para nuevas tareas.
- Generacion de datos sinteticos de manipulacion: emplear la politica para producir trayectorias adicionales en MuJoCo a partir de layouts y estados iniciales reales.
- Prototipado de control de mano de 20 articulaciones: el espacio `joint27` permite estudiar politicas que combinan brazo y mano de forma conjunta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (el repositorio ocupa 12,6 GB en safetensors; el modelo base es de 3B).
- GPU recomendadas: no disponible; el entrenamiento se realizo en una NVIDIA B200.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser una politica robotica GR00T, el despliegue tipico seria mediante el runtime de NVIDIA GR00T, no confirmado en la informacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-mp-square-joint27-s44-50k` | No disponible (base 3B) | No disponible | Politica de una tarea (saggar cuadrado en bandeja) | No disponible | Hugging Face, 0 descargas, 0 likes |
| `nvidia/GR00T-N1.7-3B` | 3B | No disponible | Politica robotica generalista (modelo base) | No disponible en la informacion | Hugging Face (referenciado por el autor) |
| Variantes POSCO TP y GRP | No disponible | No disponible | Misma tarea con otras estrategias de planificacion | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulacion fuera de colocar el saggar cuadrado en la bandeja derecha.
- Entrenado exclusivamente en simulacion (MuJoCo real2sim); el rendimiento en el mundo real no esta documentado.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Sin metricas publicadas de exito, precision ni comparativas frente a las variantes TP o GRP.
- Sin informacion sobre idiomas, contexto, cuantizacion ni requisitos de despliegue.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- El espacio de accion `joint27` esta ligado a una configuracion concreta de brazo (7 articulaciones) y mano (20 articulaciones); no es portable a otros robots sin reentrenamiento.
- Riesgo de sobreajuste a los layouts de entrenamiento: solo se reservan 10 layouts reales por tarea para validacion.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-square-joint27-s44-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
