# Irzah/agentic-robotics-ex2

## Resumen

Agentic-robotics-ex2 es un conjunto de checkpoints y datasets de aprendizaje por imitacion para un robot movil diferencial Magni, publicado por el usuario Irzah en el marco de una asignatura de robotica (Programming Assignment 2, Group 9). El modelo resuelve una tarea de navegacion dirigida por lenguaje: el robot debe conducir hasta la bandera de color indicada en una instruccion textual usando unicamente su camara frontal RGB, un LiDAR de 360 haces y las velocidades de sus ruedas, sin conocer la posicion del objetivo.

Tecnicamente no es un unico modelo, sino dos politicas entrenadas sobre la libreria LeRobot: un ACT (Action Chunking Transformer) con chunk size K=20 y un SmolVLA afinado desde `lerobot/smolvla_base` en su variante C (camara mas 30 valores de sector LiDAR en el estado). El repositorio incluye ademas 209 episodios de demostracion teleoperados (58.257 frames a 20 Hz) y los artefactos de validacion de cada variante.

Es relevante como ejemplo reproducible de pipeline completo de imitation learning en robotica de bajo coste: grabacion de demos con LeRobotDataset v3, entrenamiento en hardware consumer (Apple M4, sin GPU NVIDIA), evaluacion en bucle cerrado sobre layouts no vistos y comparacion controlada de variantes de entrada sensorial. La licencia MIT y el formato safetensors facilitan su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de imitacion (ACT con action chunking; SmolVLA derivado de `lerobot/smolvla_base`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pt`) |
| Idiomas soportados | no disponible (las instrucciones de tarea son en lenguaje natural; la model card no especifica idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors y `.pt` (checkpoints de entrenamiento) |
| Entradas sensoriales | Camara RGB frontal 160x120 (fovy 90 grados), LiDAR 360 haces, maximo 4 m; velocidades de rueda |
| Frecuencia de control | 20 Hz |
| Tamano del repositorio | 1,3 GB |
| Libreria | LeRobot |

## Arquitectura y entrenamiento

El repositorio contiene dos familias de politicas. La primera es ACT (Action Chunking Transformer), un transformer que predice bloques de acciones de tamano K; el checkpoint final usa K=20 con ensemble temporal en la ejecucion, y se compara con una variante K=1 sin chunking. La segunda es SmolVLA, un modelo vision-language-action afinado desde `lerobot/smolvla_base`, con tres variantes de entrada LiDAR: A solo camara, B camara mas imagen top-down del LiDAR y C camara mas 30 valores de sector LiDAR concatenados al estado. La variante final es C con `n_action_steps = 5`.

Los datos de entrenamiento son 209 episodios exitosos teleoperados (58.257 frames a 20 Hz), organizados en LeRobotDataset v3 con un sidecar `magni_episodes.jsonl` y `splits.json`: 125 episodios en `train` (106 layouts) y 84 en `train_multi` (84 layouts). El ACT se entreno hasta el paso 15.000; el SmolVLA se entreno en una Apple M4 con batch size 8 y 5.000 pasos por variante, aproximadamente 0,8 epocas sobre 50.334 frames de entrenamiento. La model card no documenta uso de RLHF ni DPO; se trata de aprendizaje supervisado por imitacion puro.

## Capacidades

- Navegacion a objetivo dirigida por lenguaje: conducir hasta la bandera de color nombrada en la instruccion, sin recibir la posicion del objetivo.
- Percepcion multimodal: fusion de camara RGB de baja resolucion con LiDAR de 360 haces (variantes B y C de SmolVLA).
- Prediccion de acciones en bloque (action chunking) con K=20 en ACT y ejecucion con horizonte deslizante o ensemble temporal.
- Generalizacion a layouts de validacion no vistos (single-goal y multi-goal).
- Ejecucion en bucle cerrado a 20 Hz sobre el robot fisico.
- No soporta tool calling, function calling, agentes multi-paso ni generacion de texto libre; es una politica robotica, no un LLM conversacional.

## Casos de uso

- Navegacion de robot movil en almacen: el robot recibe la instruccion "ve a la bandera roja" y se desplaza usando camara y LiDAR, adecuado porque el modelo fue entrenado exactamente para esa tarea con 106 layouts distintos.
- Investigacion docente en imitation learning: el repositorio sirve como referencia completa (demos, splits, curvas, evaluaciones) para reproducir un pipeline LeRobot de principio a fin.
- Benchmark de variantes sensoriales: permite comparar el efecto de anadir LiDAR como imagen top-down (variante B) frente a valores de sector en el estado (variante C) con metricas de exito y colision.
- Prototipado en hardware consumer: al haberse entrenado en una Apple M4 sin GPU NVIDIA, es un punto de partida realista para laboratorios con recursos limitados.
- Base para fine-tuning en tareas de seguimiento de color: el checkpoint ACT K=20 puede reutilizarse como inicializacion para objetivos visuales similares.
- Evaluacion de estrategias de ejecucion de chunking: los checkpoints K=20 permiten probar ensemble temporal, horizonte deslizante y bucle abierto con los mismos pesos.

## Benchmarks y rendimiento

Task 3 - ACT (48 episodios, layouts single-goal):

| Modelo / ejecucion | Exito [IC 95 %] | Colision | Timeout | SPL |
|---|---|---|---|---|
| K=20, ensemble temporal (final) | 56,2 % [42,3; 69,3] | 41,7 % | 2,1 % | 0,48 |
| K=20, horizonte deslizante 10 | 54,2 % | 41,7 % | 4,2 % | 0,44 |
| K=20, bucle abierto | 60,4 % | 35,4 % | 4,2 % | 0,54 |
| K=1 (sin chunking) | 0 % | 0 % | 100 % | 0 |

Task 4 - SmolVLA (87 episodios, single y multi-goal):

| Variante (entrada LiDAR) | n_action_steps | Exito [IC 95 %] | Single-goal | Multi-goal | Colision |
|---|---|---|---|---|---|
| A - solo camara | 10 | 43,7 % [33,7; 54,1] | 60,4 % | 23,1 % | 50,6 % |
| B - camara + imagen top-down | 10 | 49,4 % [39,2; 59,7] | 62,5 % | 33,3 % | 46,0 % |
| C - camara + 30 sectores en estado | 10 | 54,0 % [43,6; 64,1] | 64,6 % | 41,0 % | 36,8 % |
| C (final) | 5 | 57,5 % [47,0; 67,3] | 60,4 % | 53,8 % | 33,3 % |
| C | 25 | 50,6 % [40,3; 60,8] | 43,8 % | 59,0 % | 36,8 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 1,3 GB e incluye datasets y multiples checkpoints, por lo que el peso de un checkpoint individual es una fraccion de esa cifra.
- GPU recomendadas: no especificadas en la model card; el entrenamiento se realizo en una Apple M4 sin GPU NVIDIA.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido del checkpoint y la resolucion de entrada (160x120), aunque no se aportan mediciones.
- Opciones de despliegue: scripts de LeRobot (`scripts/eval_policy.py`) con los checkpoints `task3_act/k20/best.pt` y `task4_smolvla/C/checkpoint_005000`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una politica robotica).
- Latencia y throughput: control a 20 Hz; no se publican mediciones de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT K=20 (este repo) | no disponible | no disponible | 56,2 % (ensemble temporal) | MIT | Hugging Face |
| SmolVLA C (este repo) | no disponible | no disponible | 57,5 % (n_action_steps=5) | MIT | Hugging Face |
| `lerobot/smolvla_base` | no disponible | no disponible | no disponible (modelo base sin fine-tuning en esta tarea) | no disponible | Hugging Face |
| ACT K=1 (este repo) | no disponible | no disponible | 0 % | MIT | Hugging Face |

## Limitaciones y advertencias

- Tasa de exito moderada: el mejor resultado en bucle cerrado es 57,5 % en SmolVLA C y 56,2 % en ACT K=20; las colisiones superan el 33 % en todos los casos.
- El ACT sin chunking (K=1) falla sistematicamente (100 % timeout), lo que evidencia dependencia critica del action chunking.
- Entrenamiento corto: SmolVLA se entreno solo 5.000 pasos (aproximadamente 0,8 epocas) por variante, por lo que el modelo esta claramente infraentrenado.
- Rendimiento sensible a `n_action_steps`: la variante C pasa de 43,8 % en single-goal con 25 pasos a 60,4 % con 5 pasos, lo que exige ajuste por tarea.
- Resolucion de camara muy baja (160x120) y alcance LiDAR limitado a 4 m; el modelo no vera objetivos fuera de ese rango.
- Entrenado en un unico tipo de robot (Magni diferencial) y en un entorno concreto; la transferencia a otras plataformas o entornos no esta validada.
- No hay informacion sobre sesgos, idiomas de las instrucciones ni robustez ante iluminacion o texturas distintas.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; los resultados proceden de una asignatura, no de una validacion industrial.
- El repositorio mezcla datasets y checkpoints de comparacion; usar el checkpoint equivocado (por ejemplo `task3_act/k1`) produce fallos totales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Irzah/agentic-robotics-ex2
- Checkpoint ACT: https://huggingface.co/Irzah/agentic-robotics-ex2/tree/main/task3_act/k20
- Checkpoint SmolVLA: https://huggingface.co/Irzah/agentic-robotics-ex2/tree/main/task4_smolvla/C/checkpoint_005000
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Repositorio de codigo del grupo (TIK GitHub, carpeta `ex2_imitation_learning`): no disponible como URL directa en la informacion proporcionada
- Paper de ACT (Action Chunking Transformer): no disponible en la informacion proporcionada
- Paper de SmolVLA: no disponible en la informacion proporcionada
