# deniskrivitski/GR00T-N1.7-3B-Franka-MuJoCo-PickCube

## Resumen

GR00T-N1.7-3B-Franka-MuJoCo-PickCube es un modelo vision-language-action (VLA) de 3.144 millones de parametros derivado de `nvidia/GR00T-N1.7-3B` mediante fine-tuning. Lo ha publicado el usuario deniskrivitski en Hugging Face y esta especializado en una unica tarea de simulacion: que un robot Franka Panda con pinza Robotiq 2F-85 recoja un cubo rojo entre tres distractores en un escenario MuJoCo.

El modelo recibe como entrada una camara exterior, una camara en la muneca del robot y la instruccion textual "pick up the red cube", y produce como salida objetivos de posicion articular. Se entrena en dos fases: primero post-entrenamiento supervisado con 100 demostraciones generadas por script, y despues aprendizaje por refuerzo con PPO sobre el mismo escenario. La relevancia practica es metodologica: demuestra que el RL sobre un VLA preentrenado mejora la tasa de exito de 35,3% a 51,7% en 300 escenas retenidas, sobre todo porque aprende a reintentar agarres fallidos, una conducta ausente en las demostraciones.

El modelo es exclusivamente de simulacion: nunca se ha ejecutado en un robot fisico y no esta validado para seguridad en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de GR00T N1.7 (finetune de nvidia/GR00T-N1.7-3B); detalles internos de capas no disponibles |
| Parametros totales | 3.144.016.000 (~3,14 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible (instruccion de entrenamiento en ingles: "pick up the red cube") |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un VLA de 3.144 millones de parametros que combina un codificador de vision congelado con un modulo de lenguaje y una cabeza de acciones. Esta version concreta anade dos fases de entrenamiento: post-entrenamiento supervisado sobre 100 demostraciones scriptadas de un Franka Panda + Robotiq 2F-85 en MuJoCo, y despues PPO durante 500 iteraciones sobre el mismo escenario (`rl-500`, la rama `main`). Las demostraciones cubren posiciones del cubo hasta x = 0,19 m; el demostrador scriptado fallo en las 40 disposiciones que sorteo mas alla de 0,20 m y esas episodios se descartaron.

El entrenamiento por RL se realizo sobre disposiciones de todo el rango, incluidas las zonas sin demostraciones. La innovacion observable no es arquitectonica sino de conducta: tras RL el modelo aprende a reabrir la pinza y reintentar cuando falla un agarre, algo que ninguna demostracion mostraba. La perdida de entrenamiento cae de 0,011 a 0,006 entre los pasos 6000 y 10000 sin mejora de tasa de exito, lo que indica que el limite no es capacidad de ajuste sino precision de alcance.

## Capacidades

- Generacion de acciones de robot: produce objetivos de posicion articular para un Franka Panda con pinza Robotiq 2F-85.
- Percepcion multimodal: toma dos vistas (camara exterior y camara de muneca) y una instruccion textual.
- Ejecucion de una unica tarea: recoger un cubo rojo distinguido de tres distractores.
- Conducta de reintento: tras RL, reabre la pinza y vuelve a intentar el agarre despues de un fallo.
- Razonamiento multi-paso limitado: la politica ejecuta 20 inferencias por episodio, con hasta 28 pasos (1,9 s) entre replanificaciones.
- Tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.
- Modos especiales (thinking, vision general, audio): no disponibles; solo vision robologica en el escenario descrito.

## Casos de uso

- Investigacion en aprendizaje por refuerzo sobre VLA: usar el checkpoint `rl-500` como referencia reproducible para comparar PPO frente a post-entrenamiento supervisado en una tarea de manipulacion aislada, con 300 escenas y tasas de exito con intervalos de confianza ya documentadas.
- Linea base de manipulacion pick-and-place: servir como punto de partida (35-52% de exito) antes de escalar a escenarios con mas variabilidad, ya que tiene una unica tarea y un unico entorno bien caracterizados.
- Estudio de recuperacion de errores en robotica: analizar los 61 exitos de segundo intento y los ciclos de apertura y cierre en vacio para disenar politicas de recuperacion mas eficientes.
- Formacion de equipos en MuJoCo + LeRobot: el modelo usa el pipeline de `lerobot` y un dataset ya publicado (`deniskrivitski/franka-mujoco-pick-red-cube`), lo que facilita reproducir el flujo completo de entrenamiento y evaluacion.
- Analisis de fallos por distancia: el desglose por rango de x (de 0-0,05 m a 0,20-0,25 m) sirve para estudiar como la cobertura de las demostraciones condiciona la generalizacion.
- Cuantificacion del valor de la recompensa en sim: comparar `checkpoint-10000` con `rl-500` permite estimar cuantas iteraciones de PPO hacen falta para recuperar agarres fallidos en un dominio concreto.

## Benchmarks y rendimiento

Evaluacion en 300 escenas retenidas (tasa de exito al levantar el cubo, intervalos de confianza de Clopper-Pearson):

| Modelo | Levantados | IC 95% | Sin contacto | Contacto sin agarre | Agarrado sin levantar |
|---|---|---|---|---|---|
| zero-shot nvidia/GR00T-N1.7-3B | 8/300 (2,7%) | 1,2-5,2% | 89 | 164 | 39 |
| checkpoint-6000 | 113/300 (37,7%) | 32,2-43,4% | 82 | 93 | 12 |
| checkpoint-8000 | 107/300 (35,7%) | 30,2-41,4% | 86 | 88 | 19 |
| checkpoint-10000 | 106/300 (35,3%) | 29,9-41,0% | 82 | 95 | 17 |
| rl-500 (main) | 155/300 (51,7%) | 45,9-57,4% | 49 | 78 | 18 |

Desglose por distancia del cubo (levantados / total):

| Cube x | Episodios de entrenamiento | zero-shot | 6000 | 8000 | 10000 | rl-500 |
|---|---|---|---|---|---|---|
| 0-0,05 m | 29 | 0/49 | 17/49 | 18/49 | 18/49 | 35/49 |
| 0,05-0,10 m | 28 | 0/80 | 45/80 | 42/80 | 38/80 | 54/80 |
| 0,10-0,15 m | 28 | 1/59 | 39/59 | 37/59 | 37/59 | 38/59 |
| 0,15-0,20 m | 15 | 2/49 | 9/49 | 10/49 | 13/49 | 20/49 |
| 0,20-0,25 m | 0 | 5/63 | 3/63 | 0/63 | 0/63 | 8/63 |

Diferencia apareada `rl-500` vs `checkpoint-10000`: +16,3 puntos (IC 95% +11,0 a +21,4; McNemar p = 3e-9). Los tres checkpoints post-entrenados no difieren entre si (McNemar p >= 0,36).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 3.144 millones de parametros en safetensors, la huella en precision nativa es de aproximadamente 6,3 GB en fp16 y 12,6 GB en fp32, pero el repo ocupa 49,9 GB (incluye assets y checkpoints adicionales).
- GPU recomendadas: no disponibles. Un modelo de 3B en fp16 cabe teoricamente en GPUs consumer de 8 GB o mas, pero el codificador de vision congelado y el overhead de `lerobot` pueden aumentar el consumo.
- Cabida en GPU consumer: probable en tarjetas de 12-16 GB o mas segun la estimacion anterior, si bien la informacion disponible no lo confirma.
- Opciones de despliegue: integracion con `lerobot` (libreria declarada por el modelo); no se mencionan vLLM, llama.cpp, Ollama ni TGI y probablemente no apliquen a un VLA de accion continua.
- Latencia y throughput: un exito tipico de `rl-500` tarda 9,1 s de tiempo real; los episodios completos pueden durar hasta 30 s cuando la politica falla. La politica ejecuta 20 inferencias por episodio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deniskrivitski/GR00T-N1.7-3B-Franka-MuJoCo-PickCube | ~3,14B | no disponible | 51,7% con RL, 35,3% post-entrenamiento | nvidia-open-model-license | Hugging Face, ~10 descargas |
| nvidia/GR00T-N1.7-3B (base) | ~3,14B | no disponible | 2,7% en la misma tarea (zero-shot) | nvidia-open-model-license | Hugging Face |
| Otros VLA de NVIDIA o Robotic Diffusion | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros modelos VLA en la informacion proporcionada.

## Limitaciones y advertencias

- Solo simulacion: nunca se ha ejecutado en un robot fisico ni esta validado para seguridad real. No usar en produccion con hardware.
- Un unico entorno y una unica tarea: solo recoge un cubo rojo con Franka Panda + Robotiq 2F-85 en MuJoCo.
- Errores sistematicos, no aleatorios: 83 escenas son levantadas por todos los checkpoints post-entrenados y 168 por ninguno.
- Sin demostraciones mas alla de x = 0,19 m: en la franja 0,20-0,25 m la tasa de exito es practicamente nula (0/63 en checkpoints 8000 y 10000).
- Error de alcance de 2-3 cm: sobrepasa cubos cercanos y se queda corto en lejanos; los agarres exitosos terminan dentro de 1,5 cm.
- Reintentos lentos o "a ciegas": la politica llega a mantener la pinza cerrada hasta 30 s durante los ciclos de reintento.
- El primer intento no mejora tras RL (94 exitos frente a 106 antes); toda la ganancia viene de segundos intentos.
- Licencia nvidia-open-model-license: es necesario revisar sus terminos antes de cualquier uso comercial o redistribucion.
- No informacion sobre sesgos linguisticos o etnicos, al no manejar lenguaje general.

## Enlaces

- Hugging Face: https://huggingface.co/deniskrivitski/GR00T-N1.7-3B-Franka-MuJoCo-PickCube
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Dataset asociado: deniskrivitski/franka-mujoco-pick-red-cube (en Hugging Face)
