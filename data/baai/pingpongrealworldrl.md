# BAAI/PingPongRealWorldRL

## Resumen

PingPongRealWorldRL es un paquete de despliegue y aprendizaje por refuerzo en linea para un robot humanoide Unitree H2 que juega al tenis de mesa. Lo desarrolla el equipo de Zhou Shiji (CS-Evol Lab) en colaboracion con BAAI, y combina un generador de movimiento CLoSD congelado, una politica de seguimiento congelada y un aprendiz TD3 opcional que ajusta siete objetivos articulares del brazo derecho a partir de resultados medidos de la pelota.

No es un modelo de lenguaje ni un modelo fundacional de proposito general: es un sistema de control robotico con pesos exportados en ONNX y un bundle de runtime PyTorch. El repositorio ocupa 0,1 GB e incluye la politica base, el generador de movimiento, el actor residual, recursos del robot (MJCF y mallas) y calibracion del modelo de rebote de la pelota.

Su relevancia radica en que documenta un flujo completo de RL residual sobre robot real, con separacion explicita entre simulacion y hardware, y con advertencias claras sobre el alcance de los pesos publicados (el residual ONNX proviene de una ejecucion con 100 bolas de calentamiento y 10 bolas en linea, y su metadato declara `hardware_qualified=false`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema de control por capas: generador de movimiento CLoSD congelado, politica de seguimiento (182 observaciones a 31 acciones) y actor residual TD3 (213 entradas a 7 correcciones normalizadas del brazo derecho) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportacion ONNX; normalizacion embebida en la politica base) |
| Idiomas soportados | no disponible (el tag de idioma del repositorio es `en`, referido a documentacion) |
| Licencia | Apache-2.0 para el codigo original; materiales de terceros sujetos a sus propias licencias |
| Formato de pesos | ONNX (politica base y actor residual) y PyTorch (`.closd-runtime.pt` para CLoSD); metadatos JSON asociados al residual |

## Arquitectura y entrenamiento

El sistema se organiza en un pipeline de control en tiempo real: OptiTrack ROS alimenta un adaptador de mocap que publica por ZMQ hacia un predictor de pelota; el planificador genera un comando que se convierte en referencia CLoSD; el estado del robot (`H2 LowState`) llega por un puente C++ a la interfaz de memoria compartida H2BR; una politica de seguimiento a 50 Hz (182 entradas, 31 salidas) produce objetivos articulares, con una correccion residual opcional (213 entradas, 7 salidas) sobre el brazo derecho; y un puente a 1000 Hz emite `H2 LowCmd`. La puntuacion medida de pelota y raqueta cierra episodios que alimentan a un aprendiz TD3 en GPU.

Durante el aprendizaje en linea, tanto la politica base como el generador CLoSD permanecen congelados; solo se entrena el actor residual con TD3 (actor/critic). La configuracion incluida en el repositorio usa 100 bolas validas de calentamiento y 200 bolas validas en linea, tasa de aprendizaje del actor de 1e-6 y 1500 actualizaciones de calentamiento del critico. El RL esta desactivado salvo que se solicite explicitamente. El residual ONNX publicado es una exportacion de inferencia de una ejecucion con 100 bolas de calentamiento y 10 bolas en linea, y no permite reanudar el entrenamiento: para continuar hay que partir de cero o de un checkpoint completo propio. El preentrenamiento de la politica base, el entrenamiento de CLoSD y las ejecuciones historicas de entrenamiento quedan fuera del paquete.

## Capacidades

- Control de un robot humanoide Unitree H2 para la tarea de tenis de mesa, con politica de seguimiento de cuerpo completo a 50 Hz y puente de comandos a 1000 Hz.
- Generacion de movimiento de referencia mediante CLoSD en CUDA a partir de comandos del planificador.
- Aprendizaje por refuerzo en linea con TD3 sobre siete objetivos articulares del brazo derecho, usando resultados medidos de la pelota como senal de recompensa.
- Prediccion de trayectoria de pelota con calibracion de rebote incluida (`real_ball_hybrid_bounce.json`).
- Validacion offline en simulacion (MuJoCo) mediante `run_sim_shm.py` con la marca `H2-MUJOCO-SIMULATION-ONLY`, sin publicar comandos al robot.
- Ejecucion en hardware real con arranque manual L1 y parada enclavada R1 en los lanzadores.
- Modo de previsualizacion (`--dry-run`) para inspeccionar una sesion de entrenamiento sin ejecutarla.
- No dispone de capacidades de generacion de texto, codigo, vision, audio ni tool calling.

## Casos de uso

- Investigacion en RL residual sobre robot real: el sistema permite entrenar en linea solo las siete articulaciones del brazo derecho mientras el resto del cuerpo sigue una politica congelada, lo que reduce el espacio de busqueda y facilita experimentos reproducibles con 100 bolas de calentamiento y 200 en linea.
- Validacion de politicas de seguimiento antes de tocar hardware: `run_sim_shm.py` ejecuta la pila completa en MuJoCo durante una duracion fijada (por ejemplo 9,0 s) y exige `passed=true` en el informe antes de considerar el despliegue.
- Puesta en marcha de un laboratorio de robotica con Unitree H2: el repositorio aporta MJCF, mallas, postura de arranque (`ready_pose`) y mapeo de articulaciones, lo que sirve como base para comisionar una instalacion nueva con verificacion suspendida de los 31 motores.
- Integracion con infraestructura de captura de movimiento existente: el adaptador de mocap sobre OptiTrack ROS y el transporte ZMQ permiten conectar el sistema a un laboratorio que ya disponga de ese equipamiento.
- Estudio de tecnicas de aprendizaje actor-critic en robotica: la separacion entre actor residual ONNX, metadatos JSON y aprendiz TD3 en GPU facilita analizar el efecto de hiperparametros como la tasa de aprendizaje del actor (1e-6) o las actualizaciones de calentamiento del critico (1500).
- Desarrollo de gemelos digitales de tenis de mesa robotico: el modelo de rebote calibrado y el pipeline de prediccion de pelota permiten simular y ajustar el comportamiento de la pelota antes de trasladarlo a hardware.
- Referencia para diseno de interfaces de baja latencia: el contrato de memoria compartida H2BR entre controlador Python y puente C++ es un ejemplo reutilizable para arquitecturas de control a 1000 Hz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye una suite de regresion en `tests/` que no forma parte de esta copia de publicacion, y el metadato del residual declara `hardware_qualified=false`, por lo que no hay cifras de rendimiento ni de exito verificadas para una instalacion nueva.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El sistema requiere CUDA PyTorch para el generador CLoSD y para el aprendiz TD3 en GPU; el tamano del repositorio (0,1 GB) no permite derivar la VRAM necesaria.
- GPU recomendadas: no disponible. La model card solo indica ejecucion de CLoSD en CUDA y el aprendiz TD3 en GPU, sin modelos concretos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ejecucion nativa en Linux con PyTorch CUDA, ONNX Runtime para la politica base y el actor residual, y un puente C++ con ROS 2 para el contrato de memoria compartida. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de sistema.
- Latencia y throughput: el bucle de control se ejecuta a 50 Hz para la politica de seguimiento y a 1000 Hz para el puente de comandos. No se publican cifras de latencia extremo a extremo ni de throughput de entrenamiento.
- Requisitos adicionales: Linux con dependencias de `docs/SETUP.md`, entorno ROS/mocap (OptiTrack ROS), y para hardware, comisionado especifico del sitio con verificacion suspendida de los 31 motores. La validacion de compilacion y runtime en Linux figura como pendiente.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (RL residual sobre humanoides para tareas de tenis de mesa) en la informacion disponible.

## Limitaciones y advertencias

- El residual ONNX publicado proviene de una ejecucion con 100 bolas de calentamiento y 10 bolas en linea, y su metadato registra `hardware_qualified=false`; no establece rendimiento ni cualificacion de hardware para una instalacion nueva.
- Un residual ONNX no permite reanudar el entrenamiento: hay que entrenar desde cero o reanudar desde un checkpoint completo propio.
- El preentrenamiento de la politica base, el entrenamiento de CLoSD y las ejecuciones historicas de entrenamiento no estan incluidos en el paquete.
- Las rutas historicas `v1`/`v2` se conservan solo como referencia; sus pesos de politica y arboles upstream no forman parte de la publicacion.
- El unico despliegue publico soportado es `--deployment-version original`.
- La suite de regresion completa en `tests/` no esta incluida en esta copia de publicacion; la aceptacion de regresion para comisionar hardware requiere un checkout de desarrollo que coincida con esta release.
- La validacion de compilacion y runtime en Linux permanece pendiente.
- La licencia Apache-2.0 cubre solo el codigo original; los modelos y activos de robot de terceros incluidos mantienen sus propios terminos y no quedan relicenciados.
- Los ajustes de configuracion (100 bolas de calentamiento, 200 en linea, lr del actor 1e-6, 1500 actualizaciones de calentamiento del critico) son ajustes experimentales y no un optimo declarado.
- El RL esta desactivado por defecto salvo peticion explicita.
- No se han publicado sesgos, tasas de alucinacion ni evaluaciones de idioma porque el sistema no es un modelo de lenguaje; no aplican en el sentido habitual.

## Enlaces

- Hugging Face: https://huggingface.co/BAAI/PingPongRealWorldRL
- Politica base Stage-C 10500 (ONNX): https://huggingface.co/BAAI/PingPongRealWorldRL/blob/main/policies/h2/h2_stageC_model_10500.onnx
- Bundle de runtime CLoSD: https://huggingface.co/BAAI/PingPongRealWorldRL/blob/main/closd/H2/model_80000.closd-runtime.pt
- Actor residual (ONNX): https://huggingface.co/BAAI/PingPongRealWorldRL/blob/main/policies/h2/h2_stageC10500_online_ball_000010_residual.onnx
- Metadatos del residual (JSON): https://huggingface.co/BAAI/PingPongRealWorldRL/blob/main/policies/h2/h2_stageC10500_online_ball_000010_residual.json
- MJCF del robot H2: https://huggingface.co/BAAI/PingPongRealWorldRL/blob/main/assets/robot_description/h2/mjcf/h2_pingpong.xml
- Postura de arranque: https://huggingface.co/BAAI/PingPongRealWorldRL/blob/main/ready_pose/H2/frozen_closd_ready_pose_toeout_lowload.npz
- Calibracion de rebote: https://huggingface.co/BAAI/PingPongRealWorldRL/blob/main/models/real_ball_hybrid_bounce.json
- Documentacion de setup: https://huggingface.co/BAAI/PingPongRealWorldRL/blob/main/docs/SETUP.md
- Puente C++ LowCmd: https://huggingface.co/BAAI/PingPongRealWorldRL/blob/main/cpp_lowcmd_bridge/README.md
- Configuracion: https://huggingface.co/BAAI/PingPongRealWorldRL/blob/main/config.yaml
- Licencia: https://huggingface.co/BAAI/PingPongRealWorldRL/blob/main/LICENSE
