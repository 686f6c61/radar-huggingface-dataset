# 16Flavio/Reinforcement-Learning-For-DOFBOT-Pro

## Resumen

Repositorio de pesos de politicas de aprendizaje por refuerzo (PPO y SAC) para el brazo robotico DOFBOT-Pro, desarrollado por Marie Canfyn y Flavio Drogo en el marco del curso *Advanced Machine Learning* de la Universidad de Mons (UMONS) y publicado por el usuario 16Flavio. Resuelve tres tareas de control continuo: alcanzar un punto con la pinza (reach), pick and place con posicion exacta del cubo y pick and place a partir de observaciones de camara y servos.

Las politicas se entrenan en MuJoCo con redes actor-critico de dos capas ocultas ReLU de 256 neuronas (64 en el caso de PPO para reach). Los pesos se publican en PyTorch y se acompañan del codigo de entornos y entrenamiento en un repositorio GitHub externo. La relevancia es experimental y academica: sirve como referencia reproducible de un pipeline sim-to-real para un brazo de bajo coste, con tasas de exito en simulacion superiores al 90 % en las tres tareas.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, ocupa 0.0 GB y se actualizo el 2026-12-26. No es un modelo de lenguaje: es un conjunto de checkpoints de politica para control robotico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales fully connected (actor-critico) con dos capas ocultas ReLU de 256 neuronas (64 en PPO para reach) |
| Parametros totales | No disponible (no se indica el computo exacto; el tamano del repo es 0.0 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de control, no de lenguaje); dimensiones de entrada por tarea: 10, 22 y 31 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Frances (etiqueta `fr` del repositorio); las politicas no procesan lenguaje |
| Licencia | No disponible |
| Formato de pesos | PyTorch: `ppo_actor.pth`, `ppo_critic.pth`, `ppo_log_std.pth` y `sac.pt` |
| Algoritmos | PPO y SAC |
| Entorno de simulacion | MuJoCo |
| Dimensiones de accion | 4 (reach) y 6 (pick and place) |

## Arquitectura y entrenamiento

Cada politica es una red fully connected con dos capas ocultas ReLU de 256 neuronas, salvo las de PPO para la tarea de reach, que usan 64 neuronas. Se entrenan con dos algoritmos de RL: PPO (on-policy, con actor y critico separados y parametro `log_std` para la desviacion de la politica gaussiana) y SAC (off-policy, con actor, criticos gemelos y temperatura de entropia empaquetados en un unico fichero `sac.pt`). El entorno de simulacion es MuJoCo, con un modelo ajustado al ejemplar fisico del robot del equipo.

Las tareas cubren tres niveles de observacion: reach con 10 entradas y 4 acciones; pick and place con posicion exacta del cubo con 22 entradas y 6 acciones; y pick and place con las mediciones del robot real (camara y servos) con 31 entradas y 6 acciones. Este ultimo escenario usa un cubo de 30 mm y 10 g con marcadores ArUco. Se realizo un unico entrenamiento por politica; no se indica el numero de pasos, la composicion de datos ni el uso de tecnicas adicionales como domain randomization o RLHF (no aplicable).

## Capacidades

- Control continuo del brazo DOFBOT-Pro: alcance de puntos objetivo con la pinza en 3D (tarea reach).
- Manipulacion pick and place: agarre, elevacion, transporte y deposito de un cubo.
- Politica con observaciones de camara y estado de servos, orientada al despliegue sobre el robot fisico.
- Politicas entrenadas con dos algoritmos independientes (PPO y SAC) para la misma tarea.
- Uso en simulacion MuJoCo mediante los entornos y scripts del proyecto GitHub.
- Cambio a modo test sin ruido de exploracion para evaluacion determinista.
- No incluye capacidades de lenguaje, vision general, tool calling ni razonamiento multi-paso.

## Casos de uso

- Validacion academica de algoritmos on-policy y off-policy: comparar PPO frente a SAC sobre las mismas tareas y semillas de evaluacion en MuJoCo.
- Punto de partida para entrenamiento propio: reanudar el entrenamiento con `ppo_critic.pth` y `ppo_log_std.pth` (PPO) o con `sac.pt` (SAC) en lugar de partir de cero.
- Evaluacion de policies sin ruido de exploracion: usar el modo test de `src/PPO/main_pick_place.py` para medir tasas de exito deterministas sobre 1.000 episodios.
- Base para un pipeline sim-to-real con el DOFBOT-Pro: las politicas de `pick_place_camera/` usan las mismas entradas que el robot fisico (camara y servos) y el proyecto incluye `robot/pickplace_robot.py` con limites de esfuerzo de pinza y de presion sobre la mesa.
- Docencia y experimentacion con observaciones parciales: comparar `pick_place_exact/` (posicion conocida, 22 entradas) con `pick_place_camera/` (31 entradas) para estudiar el efecto de la estimacion basada en vision con marcadores ArUco.
- Integracion en un laboratorio de robotica educativa: desplegar la politica reach de bajo coste computacional (redes de 64 neuronas) como ejemplo minimo de control continuo.
- Benchmark interno de manipulacion: linea base reproducible para nuevas politicas sobre el mismo entorno y la misma configuracion de cubo (30 mm, 10 g).

## Benchmarks y rendimiento

Resultados en simulacion sobre 1.000 episodios, identicos para ambos algoritmos y sin ruido de exploracion:

| Tarea | PPO | SAC |
|---|---|---|
| Reach (a menos de 1 cm de la diana) | 91,8 % | 96,4 % |
| Pick and place, posicion exacta (a menos de 2 cm) | 100 % | 98,9 % |
| Pick and place, camara (a menos de 2 cm) | 99,3 % | 93,6 % |

No se han publicado resultados de benchmarks adicionales ni mediciones sobre el robot fisico en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: reducida; las redes son de dos capas de 256 neuronas (64 en reach), por lo que la inferencia es de milisegundos y puede ejecutarse en CPU.
- GPU recomendada: no disponible en la documentacion; no se publican requisitos de GPU ni de VRAM.
- GPU de consumo: cabe con gran margen en cualquier GPU de consumo (RTX 3090, RTX 4090, incluso GPUs integradas), dado el tamano de las redes.
- Despliegue: inferencia con PyTorch; la evaluacion se realiza con los scripts del proyecto GitHub (`src/PPO/main_pick_place.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a politicas de control).
- Descarga de pesos: `uvx --from huggingface_hub hf download COMPTE/DEPOT --local-dir weights` (el identificador del autor y repositorio en el comando debe sustituirse por el correcto, `16Flavio/Reinforcement-Learning-For-DOFBOT-Pro`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada; no se pueden comparar parametros, contexto, rendimiento ni licencia con alternativas. Como referencia dentro del mismo proyecto, las tres tareas incluyen politicas PPO y SAC, lo que permite la comparacion interna de la tabla de rendimiento anterior.

## Limitaciones y advertencias

- Los resultados provienen exclusivamente de la simulacion y con un unico entrenamiento por politica; no se han medido en el brazo fisico.
- El modelo de simulacion esta ajustado al ejemplar concreto del robot del equipo, por lo que puede no transferirse directamente a otras unidades.
- Las tareas de pick and place dependen de un cubo de 30 mm y 10 g con marcadores ArUco; cambios en el objeto pueden degradar el rendimiento.
- En el despliegue fisico debe utilizarse `robot/pickplace_robot.py`, que limita el esfuerzo de la pinza y la presion sobre la mesa; no se documenta el uso alternativo.
- La licencia no esta declarada: se debe contactar con los autores antes de cualquier uso comercial o redistribucion.
- Los autores se identifican como estudiantes en un curso academico; no hay versionado de releases ni mantenimiento garantizado (repo creado y actualizado el mismo dia).
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion externa de la comunidad.
- No hay cuantizaciones publicadas ni documentacion de requisitos hardware; no aplica el uso como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/16Flavio/Reinforcement-Learning-For-DOFBOT-Pro
- Repositorio GitHub del proyecto: https://github.com/16Flavio/Reinforcement-Learning-For-DOFBOT-Pro
- No se han publicado papers, blogs ni demos adicionales en la informacion disponible.
