# learner1119/gr00t-n1.7-posco-r2s-v6-mp-statenoise-square-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-mp-statenoise-square-joint27-50k` es un checkpoint de política robótica de una sola tarea derivado de NVIDIA GR00T N1.7 (modelo base `nvidia/GR00T-N1.7-3B`), publicado por el usuario `learner1119`. La tarea concreta es manipular una pieza cuadrada (saggar) con el brazo y la mano derechos y depositarla sobre la bandeja derecha, en el contexto de un experimento interno de la empresa POSCO (comparativa TP vs MP vs GRP).

El modelo se ha ajustado sobre episodios generados mediante planificación de movimiento en un entorno MuJoCo de real2sim (`posco_square_round_tray_mp_real2sim_mujoco_v6`), complementados con ruido gaussiano (sigma 0,005 rad) en las articulaciones del estado fuera de las fases de agarre y colocación, re-renderizando las imágenes a la pose ruidosa mientras la acción permanece inalterada. El espacio de estado/acción es `joint27` (7 articulaciones del brazo operativo + 20 de la mano), con objetivos absolutos de articulación y un horizonte de acción de 30 pasos.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación de robótica con 0 descargas y 0 likes, publicado en diciembre de 2026, sin model card comercial ni licencia declarada. Resulta útil únicamente como referencia técnica para quienes trabajen en políticas de manipulación bimanual/uni-manual con GR00T N1.7 y quieran reproducir el pipeline de data augmentation con ruido de estado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLM congelado + cabeza de acción; detalles internos no disponibles) |
| Parametros totales | 3B (modelo base `nvidia/GR00T-N1.7-3B`); no se especifica el tamaño del checkpoint ajustado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de política robótica, no orientado a lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,6 GB |
| Espacio de estado/acción | `joint27`: 7 articulaciones del brazo operativo + 20 de la mano, objetivos absolutos |
| Horizonte de acción | 30 pasos |
| Cámaras de entrada | cabeza + muñeca operativa (render MuJoCo) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T N1.7, un modelo de política robótica de 3B parámetros que combina un VLM congelado con una cabeza de predicción de acciones. En este ajuste el VLM permanece congelado y solo se entrena la parte de acción, con configuración `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y un `modality.json` colocado en `meta/` del dataset.

Los datos de entrenamiento provienen de `MP_MuJoCo v6`: episodios planificados por movimiento en un modelo MuJoCo real2sim construido a partir de los mismos layouts reales y estados iniciales reales, con cada mano planificada por su propio brazo. Se aplica ruido gaussiano de sigma 0,005 rad sobre las articulaciones del estado fuera de las fases de agarre y colocación, regenerando las imágenes renderizadas en la pose ruidosa sin modificar la acción objetivo; se incluyen además los episodios cuadrados de los layouts compartidos (`meta/episodes.jsonl`, `real_episode`). Se reservan 10 layouts reales por tarea como conjunto de evaluación. El ajuste se realizó con semilla 42, 50.000 pasos, learning rate 1e-4, batch 32, checkpoint cada 10.000 pasos y una única GPU NVIDIA B200.

## Capacidades

- Predicción de acciones de manipulación robótica en el espacio `joint27` (brazo de 7 articulaciones + mano de 20 articulaciones) con objetivos absolutos de articulación.
- Política de una sola tarea: agarrar la pieza cuadrada (saggar) con brazo y mano derechos y colocarla en la bandeja derecha.
- Entrada multimodal: imágenes de cámara de cabeza y de muñeca operativa (render MuJoCo) más estado articular ruidoso.
- Planificación de horizonte corto: 30 pasos de acción por inferencia.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión general ni modo de pensamiento.

## Casos de uso

- Investigación en manipulación real2sim: usar el checkpoint como línea base para comparar políticas entrenadas con datos planificados en MuJoCo frente a datos reales, aprovechando que el pipeline de generación está descrito con precisión.
- Estudio de robustez al ruido de estado: el entrenamiento con sigma 0,005 rad en las articulaciones permite evaluar cómo degrada la política ante perturbaciones de observación sin cambiar la acción objetivo.
- Reproducción de experimentos POSCO v6: sirve para replicar la comparativa TP vs MP vs GRP en la tarea de la pieza cuadrada, dado que se documentan layouts, semilla y configuración.
- Transferencia a robot físico: el checkpoint puede desplegarse sobre el brazo y la mano reales correspondientes al espacio `joint27` para validar la brecha sim-to-real en la tarea de agarre y colocación.
- Generación de datos sintéticos adicionales: la política entrenada puede ejecutarse en el simulador MuJoCo para producir trayectorias y ampliar el dataset con variaciones de pose.
- Evaluación de currículos de entrenamiento: al existir checkpoints cada 10.000 pasos hasta 50.000, es posible analizar la curva de aprendizaje de la tarea y elegir el punto de corte más adecuado.
- Benchmark interno de políticas robóticas: como referencia de una tarea concreta con 10 layouts reales reservados, útil para medir tasas de éxito de otros modelos en el mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 12,6 GB en safetensors, lo que sugiere pesos en precisión alta (posiblemente bf16/fp16) y un requisito de VRAM del orden de decenas de GB, aunque no se confirma.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia se desconoce el mínimo, pero por el tamaño del checkpoint se espera que requiera GPU de centro de datos (A100, H100, B200) o GPUs de consumo de gama alta con suficiente VRAM.
- Cabe en GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser una política robótica GR00T, el despliegue habitual sería mediante el stack de NVIDIA GR00T, no confirmado aquí).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-mp-statenoise-square-joint27-50k` | 3B (base) | no disponible | no disponible | Hugging Face, 0 descargas | Política de una tarea, ajuste sobre GR00T N1.7 |
| `nvidia/GR00T-N1.7-3B` | 3B | no disponible | no disponible | Hugging Face (modelo base) | Modelo base generalista de política robótica |
| Otras políticas robóticas de manipulación (p. ej. RT-2, OpenVLA) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo objeto/entorno: no generaliza a otras tareas, objetos, brazos ni layouts fuera de los descritos.
- Entrenado exclusivamente con datos simulados (MuJoCo real2sim); el rendimiento en el robot físico no está documentado y puede degradarse por la brecha sim-to-real.
- Sin licencia declarada: no se puede asumir uso comercial; conviene contactar con el autor o con NVIDIA por la licencia del modelo base GR00T N1.7.
- Sin resultados de benchmarks ni métricas de éxito publicadas; no hay evidencia cuantitativa de rendimiento.
- Repositorio con 0 descargas y 0 likes y creado en diciembre de 2026: artefacto de investigación sin validación comunitaria.
- La model card no documenta sesgos, idiomas, contexto ni requisitos de hardware; cualquier uso en producción requiere evaluación propia.
- Depende del espacio de acción `joint27` y de las cámaras de cabeza y muñeca en el formato exacto del pipeline GR00T; una integración distinta exige adaptar `modality.json` y la configuración.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-statenoise-square-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B (referenciado en la model card; no se ha verificado el enlace)
