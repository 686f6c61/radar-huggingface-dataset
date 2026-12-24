# learner1119/act-posco-r2s-v7-mixtp45d0ngtn22d42-m45-square-joint27-80k

## Resumen

`learner1119/act-posco-r2s-v7-mixtp45d0ngtn22d42-m45-square-joint27-80k` es un checkpoint de politica de robotica basada en ACT (Action Chunking Transformer) entrenado con LeRobot 0.4.4. Lo publica el usuario `learner1119` en Hugging Face y resuelve una unica tarea de manipulacion: colocar una saggar cuadrada (recipiente refractario de 400 g) sobre la bandeja derecha con el brazo y la mano derechos, en un entorno simulado de MuJoCo (modelo real2sim de POSCO v7 con la pantalla derecha como muro de colision).

El modelo no es un LLM: es una politica visomotora de imitacion que consume imagenes de dos camaras (cabeza y muneca derecha, renderizadas en MuJoCo a 192 x 336) y estado articular, y predice objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho + 20 de la mano derecha) en *chunks* de 30 pasos. Se entrena con 45 episodios de teleoperacion humana (TP replay) y 22 episodios de MP + GRP (D0NGTN), todos sobre los mismos 45 layouts reales.

Su relevancia es acotada: es un artefacto experimental de investigacion en aprendizaje por imitacion para manipulacion robotica, con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y con el repositorio ocupando 1,4 GB (probablemente por los multiples checkpoints cada 10 000 pasos hasta 80 000).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4; chunk de 30 pasos, normalizacion mean/std |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica visomotora; ventana de observacion definida por el chunk de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robotica, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch, checkpoint-<step>/model.pt con pesos y estadisticas de normalizacion) |

## Arquitectura y entrenamiento

ACT es una arquitectura de aprendizaje por imitacion basada en transformer que predice secuencias de acciones (*action chunks*) en lugar de acciones individuales, lo que reduce el error de composicion y suaviza el control. En esta instancia, la entrada son imagenes renderizadas de MuJoCo a 192 x 336 desde dos camaras (cabeza y muneca derecha) mas el estado articular, y la salida son objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha).

El entrenamiento usa 80 000 pasos con AdamW a learning rate 5e-5, batch 32, semilla 42 y un checkpoint cada 10 000 pasos, ejecutado sobre una unica NVIDIA B200. El conjunto de datos combina 45 episodios de teleoperacion humana replayed en el modelo MuJoCo v7 (`posco_r2s_v7_tp_m45_square_joint27`) con 22 episodios generados por MP + GRP (`posco_r2s_v7_d0ngtn_m45_square_joint27`: D0N mas una trayectoria aleatoria gaussiana, con tiempos de fase escalados por layout y excursiones con etiqueta de retorno). La seleccion de los 22 episodios sigue la regla `numpy default_rng(42).permutation(45)[:22]`, documentada en `meta/subset.json` del dataset. El escenario simula una saggar de 400 g y una pantalla derecha modelada como muro de colision.

## Capacidades

- Manipulacion robotica de una unica tarea: trasladar una saggar cuadrada con el brazo y la mano derechos hasta la bandeja derecha.
- Control continuo de brazo de 7 grados de libertad y mano de 20 articulaciones mediante objetivos articulares absolutos.
- Prediccion de *action chunks* de 30 pasos a partir de observaciones visuales de dos camaras (cabeza y muneca derecha) y estado articular.
- Operacion en simulacion MuJoCo (modelo real2sim v7 de POSCO).
- No soporta generacion de texto, razonamiento linguistico, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de pensamiento, audio ni otras modalidades distintas de imagen y estado articular.

## Casos de uso

- Validacion de politicas de imitacion en simulacion: ejecutar el checkpoint en el modelo MuJoCo v7 con los 45 layouts reales para medir tasa de exito en la colocacion de la saggar sobre la bandeja derecha antes de transferir a hardware.
- Estudio de mezcla de datos teleoperados y sinteticos: comparar el rendimiento de politicas entrenadas con teleoperacion pura frente a mezclas TP + D0NGTN (MP + GRP) sobre el mismo conjunto de layouts, usando la semilla 42 y el subconjunto documentado en `meta/subset.json`.
- Analisis de la curva de entrenamiento: los checkpoints cada 10 000 pasos hasta 80 000 permiten trazar la evolucion de la tasa de exito y el sobreajuste por numero de pasos en una tarea unica.
- Reproducibilidad de experimentos: al fijar semilla 42, hiperparametros (AdamW 5e-5, batch 32) y script (`posco_act_task_train.py`), el checkpoint sirve como referencia para replicar resultados en LeRobot 0.4.4.
- Investigacion sobre chunking de acciones: permite evaluar el efecto del tamano de chunk (30) en la estabilidad del control articular de 27 dimensiones en tareas de recogida y colocacion.
- Benchmark interno de manipulacion de objetos con peso: la saggar de 400 g y el muro de colision de la pantalla derecha ofrecen un escenario controlado para medir robustez frente a contactos y variaciones de layout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,4 GB y contiene multiples checkpoints de `model.pt`, por lo que un unico checkpoint es sustancialmente menor que ese total.
- GPU de entrenamiento: una NVIDIA B200 (80 000 pasos, batch 32, imagenes 192 x 336).
- GPU recomendadas para inferencia: no disponibles; por el formato y el uso típico de ACT en LeRobot, cabe esperar que un checkpoint individual quepa en GPUs consumer, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: LeRobot 0.4.4 (script `posco_act_task_train.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables identificados en la informacion disponible. Se trata de un checkpoint experimental de una unica tarea de manipulacion, sin metricas publicadas ni alternativas citadas en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-...-80k | no disponible | no aplica | no publicado | no disponible | Hugging Face, 0 descargas |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de tarea unica: solo cubre la colocacion de la saggar cuadrada en la bandeja derecha con el brazo y la mano derechos; no generaliza a otras tareas ni a otras configuraciones del entorno.
- Entrenado sobre un conjunto reducido (45 episodios de teleoperacion + 22 sinteticos, todos sobre los mismos 45 layouts), con riesgo alto de sobreajuste y baja generalizacion fuera de esos layouts.
- Se ejecuta sobre un modelo real2sim de MuJoCo (con la pantalla derecha como muro de colision y saggar de 400 g); no hay evidencia publicada de transferencia al robot real.
- Sin licencia declarada: no se puede asumir permiso de uso comercial ni redistribucion.
- Sin datos de benchmarks ni de tasa de exito: no es posible evaluar su rendimiento comparado con otras politicas.
- Riesgo de alucinacion en el sentido de acciones erroneas o inestables ante observaciones fuera de distribucion (por ejemplo, iluminacion, camaras o layouts distintos a los de entrenamiento).
- No es un modelo linguistico: no tiene capacidades de texto, idioma, tool calling ni agentes.
- El repositorio contiene multiples checkpoints (cada 10 000 pasos hasta 80 000) en 1,4 GB; conviene seleccionar el paso deseado y verificar las estadisticas de normalizacion incluidas en `model.pt`.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp45d0ngtn22d42-m45-square-joint27-80k
- Model card original: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp45d0ngtn22d42-m45-square-joint27-80k/blob/main/README.md
- LeRobot 0.4.4 (framework utilizado): no disponible en la informacion proporcionada
- Script de entrenamiento `posco_act_task_train.py`: no disponible enlace publico en la informacion proporcionada
- Dataset `posco_r2s_v7_mixtp45d0ngtn22d42_m45_square_joint27`: no disponible enlace publico en la informacion proporcionada
