# learner1119/act-posco-r2s-v7-mixtp45d0ngtn11d44-m45-square-joint27-s44-80k

## Resumen

El repositorio `learner1119/act-posco-r2s-v7-mixtp45d0ngtn11d44-m45-square-joint27-s44-80k` contiene un checkpoint de una politica de imitacion basada en ACT (Action Chunking with Transformers, framework LeRobot 0.4.4) entrenada para una unica tarea de manipulacion robotica: coger una saggar (batea refractaria) cuadrada con el brazo y la mano derechos y colocarla sobre la bandeja derecha. El autor es el usuario de Hugging Face `learner1119`, sin informacion adicional sobre la organizacion.

El checkpoint corresponde al paso 80.000 de un entrenamiento de 80.000 pasos (con checkpoints cada 10.000) ejecutado sobre una GPU NVIDIA B200, con semilla 44. Los datos de entrenamiento combinan 45 episodios de teleoperacion humana (reproducidos en el modelo MuJoCo real2sim v7) y 11 episodios generados mediante muestreo de movimiento (MP + GRP, subconjunto `d0ngtn`), todos sobre los mismos 45 layouts reales. Es relevante como ejemplo de politica de robot entrenada en simulacion con un pipeline reproducible y como referencia de una tarea concreta de manipulacion bimanual/mano articulada, aunque no es un modelo de lenguaje generalista.

El repositorio ocupa 1,0 GB y no declara pipeline, idiomas, licencia ni etiquetas de tarea; la informacion disponible es unicamente la model card del autor y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4; politica de manipulacion robotica |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk de accion = 30 pasos) |
| Tipos de cuantizacion | no disponible; solo se publican pesos en `model.pt` con estadisticas de normalizacion |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`) |

Especificaciones adicionales de la model card:

- Entrada visual: dos camaras (cabeza y muneca derecha), imagenes de 192 x 336 renderizadas en MuJoCo.
- Estado y accion: `joint27` = 7 articulaciones del brazo derecho + 20 de la mano derecha, como objetivos absolutos de articulacion.
- Normalizacion: media/desviacion tipica.
- Hiperparametros: AdamW con learning rate 5e-5, batch 32, 80.000 pasos, semilla 44.
- Modelo de simulacion: MuJoCo real2sim con la pantalla derecha como muro de colision y saggar de 400 g.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT de LeRobot (0.4.4): un transformer que predice un chunk de 30 acciones a partir de observaciones de imagen y del estado articular `joint27`, con normalizacion mean/std de entradas y salidas. La model card no detalla el numero de capas, dimension de embedding ni cabezas de atencion, por lo que estos parametros quedan como no disponibles.

El entrenamiento se realizo sobre el conjunto `posco_r2s_v7_mixtp45d0ngtn11d44_m45_square_joint27`, compuesto por 45 episodios de teleoperacion humana (TP replay de los 45 layouts reales en el modelo MuJoCo v7) y 11 episodios generados por MP + GRP (D0NGTN: D0N mas una trayectoria gaussiana aleatoria, tiempos de fase escalados por layout y excursiones con etiqueta de retorno). La seleccion de los 11 episodios usa `numpy.default_rng(44).permutation(45)` con prefijo 11, y la lista queda en `meta/subset.json` del dataset. No se menciona RLHF, DPO ni etapas de refuerzo; es aprendizaje por imitacion supervisado. El script de entrenamiento citado es `posco_act_task_train.py`.

## Capacidades

- Generacion de trayectorias de accion para una tarea unica: recoger una saggar cuadrada de 400 g con brazo y mano derechos y dejarla sobre la bandeja derecha.
- Prediccion en chunks de 30 pasos de accion (action chunking), con control a nivel articular absoluto (`joint27`).
- Procesamiento de dos vistas visuales simultaneas (camara de cabeza y muneca derecha, 192 x 336).
- Uso de estado articular como entrada y salida (7 + 20 articulaciones).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, vision general, audio ni modos de pensamiento.
- No es un modelo de proposito general: no se han documentado habilidades fuera de la tarea entrenada.

## Casos de uso

- Evaluacion de politicas de imitacion en simulacion: el checkpoint permite reproducir la tarea en el MuJoCo real2sim v7 con los mismos 45 layouts y comparar el efecto del dataset mixto (teleop + MP/GRP) frente a teleop puro.
- Benchmarking de ACT en manipulacion con mano articulada de 20 grados de libertad: el modelo sirve como punto de partida para medir tasa de exito y precision de colocacion.
- Generacion de datos sinteticos de entrenamiento: los episodios `d0ngtn` (MP + GRP) pueden usarse como plantilla para escalar datos mas alla de la teleoperacion humana, y este checkpoint valida el resultado.
- Investigacion en real2sim y transferencia sim-a-real: el modelo se entrena sobre renders de MuJoCo con colisiones modeladas (pantalla derecha, saggar de 400 g), lo que permite estudiar la brecha de dominio antes de pasar al robot fisico.
- Reproduccion de experimentos academicos: semilla 44, hiperparametros y particion de episodios estan documentados, lo que permite replicar el entrenamiento con LeRobot 0.4.4.
- Desarrollo de pipelines de manipulacion de objetos refractarios en entornos industriales simulados: la tarea de saggar cuadrada a bandeja reproduce un escenario tipico de carga y descarga en celdas robotizadas.
- Comparacion de arquitecturas de chunking (chunk 30) frente a politicas paso a paso en tareas de colocacion precisa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito, metricas de error de posicion, curvas de perdida ni comparaciones con otras politicas.

## Requisitos de hardware

- Entrenamiento: ejecutado en una NVIDIA B200 durante 80.000 pasos (no se indica tiempo total).
- VRAM para inferencia: no disponible. El repo ocupa 1,0 GB, lo que da una cota superior del espacio en disco; el peso real de pesos y estadisticas no se detalla.
- GPU recomendadas: no disponibles. Por el formato `model.pt` y las imagenes de 192 x 336, es previsible que quepa en GPUs de consumo (RTX 3060/4070/4090) para inferencia, pero no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El modelo es una politica de robot que se carga mediante LeRobot 0.4.4 y el script `posco_act_task_train.py`; requiere ademas el entorno MuJoCo real2sim v7 para evaluacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no cita politicas alternativas comparables ni ofrece metricas que permitan contrastar con otros modelos de manipulacion.

## Limitaciones y advertencias

- Alcance limitado a una unica tarea y a los 45 layouts de entrenamiento; no hay evidencia de generalizacion a otras posiciones, objetos o brazos.
- Sin licencia declarada: no se especifica si el uso comercial esta permitido; debe consultarse al autor antes de cualquier despliegue productivo.
- El entrenamiento se realizo integramente en simulacion (MuJoCo real2sim), sin verificacion publicada en robot fisico; existira brecha sim-a-real no cuantificada.
- No se indica pipeline de Hugging Face, idiomas ni etiquetas; el repositorio no es directamente usable desde inferencia estandar de transformers.
- Riesgo de sobreajuste a la particion concreta (semilla 44, `permutation(45)[:11]`); cambiar la particion invalida la comparacion.
- No se reportan metricas de rendimiento, por lo que no se puede evaluar la calidad del checkpoint frente a otros pasos del mismo entrenamiento.
- Formato de pesos `model.pt` en un directorio `checkpoint-<step>`; se requiere conocer la ruta exacta del checkpoint de 80.000 pasos.
- No es un modelo de lenguaje ni un modelo multimodal general: no debe usarse como base para tareas de texto, codigo o vision fuera del dominio robotic.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp45d0ngtn11d44-m45-square-joint27-s44-80k
- Dataset citado en la model card: `posco_r2s_v7_mixtp45d0ngtn11d44_m45_square_joint27` (no se proporciona URL; la model card menciona `meta/subset.json`)
- Framework: LeRobot 0.4.4 (no se proporciona URL en la informacion disponible)
- Script de entrenamiento citado: `posco_act_task_train.py` (no se proporciona URL)
- No se han encontrado en la busqueda web enlaces adicionales a papers, blogs, repositorios o demos.
