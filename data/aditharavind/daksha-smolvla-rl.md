# Aditharavind/daksha-smolvla-rl

## Resumen

Daksha-smolvla-rl es un paquete de control roboticopara un brazo dual Daksha (2 brazos de 7 grados de libertad mas 2 pinzas, estado y accion de 16 dimensiones, 3 camaras, 30 Hz) construido sobre SmolVLA, el modelo vision-language-action de LeRobot. Lo desarrolla el usuario Aditharavind y resuelve una tarea concreta de manipulacion: el brazo izquierdo recoge un paquete de una cinta transportadora, se lo pasa al brazo derecho y este lo deposita en una caja.

El repositorio no contiene un unico modelo, sino una pila de tres capas: el SmolVLA base afinado, una capa de despliegue (deploy layer) sin entrenamiento que suaviza y limita los comandos, y una politica de refuerzo PPO (MLP, sin entrada de imagen) que emite un residuo sobre los 16 comandos y la velocidad de reproduccion del plan. La variante seleccionada es `base+F_sim_speed`, elegida automaticamente por el script `compare_all.py` el 7 de diciembre de 2026.

Es relevante porque documenta de forma cuantitativa el efecto de combinar un VLA con una capa de control determinista y con RL de ajuste fino: reduce el jerk un 90 % frente al modelo crudo y acorta el ciclo un 9 % frente al VLA solo, con un aumento de solo el 8 % en jerk respecto a este ultimo. El repo ocupa 0,9 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) + politica PPO (MLP, sin vision) + capa de despliegue |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a la tarea; ventana de imagenes del VLA no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica; no se declaran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `model/` de LeRobot 0.7.1) y `rl_policy.pt` (PyTorch) |
| Grados de libertad | 2 brazos x 7 DOF + 2 pinzas (16-dim estado/accion) |
| Frecuencia de control | 30 Hz |
| Camaras | 3 (global, pinza izquierda, pinza derecha), redimensionadas a 640x480 |
| Pasos de denoising | 6 |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El componente principal es SmolVLA de LeRobot 0.7.1, un modelo vision-language-action que genera planes de accion a partir de imagenes y estado del robot. Sobre el se anade una politica de refuerzo entrenada con PPO: una MLP sin entrada de imagen que produce un residuo pequeno sobre los 16 comandos y sobre la velocidad de reproduccion del plan. Esta politica se entreno sobre los planes generados por el modelo base.

El entrenamiento se hizo en tres fases. Primero, una capa de despliegue sin entrenamiento con 6 pasos de denoising, chunking en tiempo real, suavizado gaussiano del plan, crossfade en los cambios de plan, filtro de seguridad, guarda de motor (limites de velocidad y aceleracion con frenado) y gobernador de velocidad. Segundo, un co-fine-tuning estilo Piper sobre el dataset real mas las mismas demos re-renderizadas en una escena MuJoCo de la celula, usando el mapa de articulaciones calibrado y una camara de pecho ajustada a la vista real. Tercero, el RL con PPO entrenado en un "replay world" construido a partir de 268 demos reales, con la respuesta de brazos y pinzas identificada en el robot real; en las variantes de simulacion se anade una escena MuJoCo cinematica que aporta el resultado fisico. Se reservaron 27 episodios de validacion (0, 10, ..., 260) que no se usaron en entrenamiento.

## Capacidades

- Manipulacion bimanual: recogida de un objeto de una cinta, transferencia entre brazos y deposito en una caja.
- Generacion de planes de accion a partir de imagenes de tres camaras y del estado de 16 dimensiones del robot.
- Control a 30 Hz con chunking en tiempo real y crossfade entre planes.
- Ajuste fino por RL: la politica PPO modula los comandos del VLA y la velocidad de reproduccion del plan.
- Capa de seguridad integrada: filtro de seguridad, limites de velocidad y aceleracion con frenado y gobernador de velocidad.
- Modos de ejecucion: `replay` (reproduccion), `fake` (simulado) y `robot` (ROS 2 real).
- No soporta tool calling, agentes multi-paso, vision general ni audio; es un modelo especifico de robotica.

## Casos de uso

- Automatizacion de lineas de envasado: el modelo ejecuta el ciclo completo de recogida de paquete en cinta, transferencia y deposito en caja, con una tasa de exito en simulacion del 43,5 % y una tasa de recogida del 87 %.
- Prototipado rapido de politicas bimanuales: el paquete incluye la capa de despliegue y los scripts de inferencia, de modo que un equipo puede desplegar y evaluar una politica VLA+RL sobre un Daksha sin entrenar desde cero.
- Reduccion de vibraciones en robots de produccion: la capa de despliegue baja el jerk de 0,485° a 0,054° (−89 %) y la aceleracion maxima de 211 a 26,7 rad/s², lo que resulta util en celdas donde el desgaste mecanico es critico.
- Aceleracion de ciclos con garantia de seguridad: la variante seleccionada reduce el ciclo de 17,1 s a 15,6 s manteniendo el jerk dentro del 1,15x del VLA solo, adecuado para lineas con restricciones de tiempo de ciclo.
- Investigacion en RL aplicado a robotica: el repo documenta el "replay world" construido con 268 demos y la identificacion de la respuesta del robot, lo que sirve como referencia metodologica para entrenar politicas residuales sin acceso continuo al hardware.
- Evaluacion comparativa de variantes: los scripts `compare_all.py` y las tablas en `results/` permiten reproducir la comparacion entre base, D_speed, F_sim_speed y C_strict con las mismas metricas.
- Integracion en ROS 2 Humble: la interfaz de topics (`/joint_states`, topicos de camara, controladores de brazo y pinza) permite insertar el modelo en una pila ROS 2 existente.

## Benchmarks y rendimiento

Resultados sobre 27 episodios reservados (la simulacion usa los 23 que contienen el ciclo completo):

| Candidato | En caja (sim) | Recogido | Transferido | Depositado | Aceleracion | Ciclo s (demo) | Jerk ° | Jerk vs VLA | Exito de evento | Elegible |
|---|---|---|---|---|---|---|---|---|---|---|
| base | 34,8 % | 96 % | 57 % | 57 % | 1,00x | 17,1 (17,1) | 0,0444 | 1,00x | 70,0 % | si |
| base+D_speed | 39,1 % | 96 % | 61 % | 52 % | 1,13x | 15,1 (17,1) | 0,0496 | 1,12x | 67,3 % | si |
| base+F_sim_speed (seleccionado) | 43,5 % | 87 % | 61 % | 39 % | 1,09x | 15,6 (17,1) | 0,0479 | 1,08x | 65,9 % | si |
| base+C_strict | 43,5 % | 96 % | 52 % | 52 % | 1,01x | 16,9 (17,1) | 0,0442 | 0,99x | 69,5 % | si |

Precision de imitacion en bucle abierto sobre los episodios reservados (6 pasos de denoising):

| Modelo | MAE de brazo | Concordancia de pinza | Jerk del plan |
|---|---|---|---|
| Modelo base | 1,18° | 97,3 % | 0,472° |
| Demos humanas | no disponible | no disponible | 0,078° |

Efecto de la capa de despliegue sobre 5 episodios grabados en bucle abierto: jerk de 0,485° a 0,054° (−89 %), aceleracion maxima de 211 a 26,7 rad/s², latencia del VLA de 399 ms a 249 ms (−38 %). El autor advierte que la escena MuJoCo es cinematica y que incluso las demos humanas solo alcanzan un 65 % en ella, por lo que los porcentajes deben compararse entre filas y no como tasas absolutas.

## Requisitos de hardware

- GPU CUDA obligatoria para la inferencia del VLA; el repo no especifica modelo minimo de GPU.
- Python 3.10 y ROS 2 Humble (`rclpy`, `sensor_msgs`, `trajectory_msgs`, `std_msgs`) para el modo robot.
- `lerobot==0.7.1` como dependencia de inferencia.
- Tamano del repositorio de 0,9 GB, lo que sugiere que cabe en GPUs de consumo, aunque no se publican cifras de VRAM ni de throughput.
- Latencia del VLA medida: 249 ms con la capa de despliegue (frente a 399 ms sin ella).
- Opciones de despliegue: scripts propios `infer_daksha.py` en modos `replay`, `fake` y `robot`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- La politica RL (`rl_policy.pt`) es una MLP ligera que se ejecuta junto al VLA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| daksha-smolvla-rl | no disponible | no disponible | Manipulacion bimanual Daksha | Apache 2.0 | Hugging Face |
| SmolVLA base (LeRobot) | no disponible | no disponible | Vision-language-action general | no disponible | LeRobot |
| aiengineer56/conveyor_207_deksha (modelo base) | no disponible | no disponible | Tarea de cinta transportadora | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a licencia, disponibilidad y tarea.

## Limitaciones y advertencias

- El RL se entreno contra episodios grabados (replay world) y una escena MuJoCo cinematica, no sobre el robot fisico; la aceleracion asume que el brazo sigue los comandos como en las demos (latencia de 6 a 11 ticks).
- La tasa de exito en simulacion es baja en terminos absolutos (43,5 % en caja) y la escena no reproduce fielmente la fisica; el propio autor pide comparar filas entre si.
- El valor de la pinza es cierre en metros: |g| < 10 mm abierta, unos 40 mm cerrada sin objeto, 27-33 mm sujetando el paquete; el valor de la pinza izquierda va negado.
- Riesgo de alucinacion de planes ante escenas o estados no vistos; no se documentan sesgos conocidos.
- No se declaran idiomas soportados ni capacidades de texto general.
- Uso comercial permitido por Apache 2.0, pero el modelo depende de SmolVLA y LeRobot, cuyas condiciones deben verificarse por separado.
- Se recomienda tener el boton de parada de emergencia a mano en las primeras ejecuciones.
- No se publican cifras de VRAM, throughput ni parametros totales, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aditharavind/daksha-smolvla-rl
- Modelo base: https://huggingface.co/aiengineer56/conveyor_207_deksha
- Dataset: https://huggingface.co/datasets/aiengineer56/daksha_conveyor_dataset
- LeRobot: https://github.com/huggingface/lerobot
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
