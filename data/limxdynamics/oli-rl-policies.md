# limxdynamics/oli-rl-policies

## Resumen

`limxdynamics/oli-rl-policies` es un paquete de politicas de aprendizaje por refuerzo en formato ONNX para el robot humanoide de cuerpo completo LimX Oli (`HU_D04_01`, 31 articulaciones), desarrollado por LimX Dynamics. Incluye cuatro controladores: marcha (walk), imitacion de movimiento (mimic, con un gesto de saludo), postura estatica (stand) y amortiguacion (damping), listos para ejecutarse en simulacion MuJoCo o en el robot real mediante el repositorio `humanoid-rl-deploy-python`.

El modelo no es un modelo de lenguaje: es un conjunto de redes neuronales de politica entrenadas con refuerzo para control de locomocion y seguimiento de movimiento en un bipedo de 31 grados de libertad. Su relevancia radica en que permite reproducir y desplegar politicas de control sim2real de forma abierta, con licencia Apache 2.0, y probarlas directamente en el navegador a traves del Space `oli-teleop`.

La arquitectura concreta de cada red no se detalla en la informacion disponible; los ficheros se publican como artefactos ONNX acompanados de ficheros YAML de parametros (`walk_param.yaml`, `mimic_param.yaml`, `joint_params.yaml`). El repositorio tiene un tamano de 0,0 GB y 25 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica de aprendizaje por refuerzo exportada a ONNX (detalle de capas no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (artefactos ONNX sin cuantizacion documentada) |
| Idiomas soportados | en, zh (documentacion y etiquetas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`, `lin_encoder.onnx`, `priv_encoder.onnx`) y YAML de parametros |

## Arquitectura y entrenamiento

El paquete contiene politicas entrenadas con aprendizaje por refuerzo para el humanoide LimX Oli (`HU_D04_01`, 31 articulaciones). El controlador de imitacion incluye tres redes ONNX: `policy.onnx`, `lin_encoder.onnx` y `priv_encoder.onnx`, lo que sugiere una arquitectura con codificadores separados para informacion lineal y privilegiada, tipica de esquemas de aprendizaje por refuerzo asimetrico con observaciones privilegiadas en entrenamiento. El controlador de marcha usa un unico `policy.onnx` junto con `walk_param.yaml`.

No se dispone de informacion sobre el numero de tokens, episodios o pasos de entrenamiento, la composicion de los datos, ni si se emplearon tecnicas de ajuste fino como RLHF o DPO (no aplicables en este dominio). Los controladores de postura y amortiguacion no son redes neuronales: se definen mediante `joint_params.yaml`. Los ficheros se sincronizan tal cual desde el repositorio GitHub `humanoid-rl-deploy-python`, que se indica como fuente de verdad.

## Capacidades

- Locomocion bipeda: controlador de marcha (`walk_controller`) activable con R1 + X en el mando.
- Imitacion de movimiento: controlador `mimic_controller` con gesto de saludo, activable con L1 + B.
- Postura estatica: controlador `stand_controller`, activable con L1 + Y.
- Modo de amortiguacion: controlador `damping_controller`, activable con L1 + A.
- Ejecucion en simulacion MuJoCo (`humanoid-mujoco-sim`) y en el robot real mediante `humanoid-rl-deploy-python`.
- Despliegue alternativo en ROS 1, ROS 2 y C++ mediante los repositorios `humanoid-rl-deploy-ros`, `humanoid-rl-deploy-ros2` y `humanoid-rl-deploy-cpp`.
- Demostracion interactiva en navegador mediante el Space `oli-teleop`, con control por teclado (W A S D para desplazarse, G para saludar).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Investigacion en locomocion bipeda: el paquete permite reproducir en MuJoCo las politicas de marcha y saludo del humanoide Oli y sustituir `walk_controller/policy/default/policy.onnx` por politicas propias para comparar rendimiento.
- Desarrollo de controladores sim2real: el flujo de trabajo con `humanoid-mujoco-sim` y `humanoid-rl-deploy-python` permite validar una politica en simulacion antes de desplegarla en el robot fisico, reduciendo el riesgo de fallos mecanicos.
- Integracion en sistemas ROS 1 o ROS 2: los repositorios `humanoid-rl-deploy-ros` y `humanoid-rl-deploy-ros2` permiten incorporar los controladores a pilas de robotica estandar y combinarlos con percepcion o planificacion.
- Demostraciones y divulgacion: el Space `oli-teleop` ejecuta las politicas de marcha y saludo en el navegador sin instalacion, util para presentar el robot en ferias, aulas o documentacion tecnica.
- Evaluacion de tecnicas de imitacion de movimiento: el controlador `mimic_controller` con codificadores `lin_encoder.onnx` y `priv_encoder.onnx` sirve como referencia para estudiar esquemas de observaciones privilegiadas en aprendizaje por refuerzo.
- Prototipado de control de bajo nivel en C++: el repositorio `humanoid-rl-deploy-cpp` permite integrar las politicas en sistemas embebidos o de tiempo real con requisitos de latencia estrictos.
- Formacion de operadores: los modos stand y damping permiten practicar secuencias seguras de arranque y parada del robot antes de habilitar la marcha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de redes ONNX de politica para control en tiempo real, el requisito de GPU es bajo o inexistente, pero no se documenta.
- GPU recomendadas: no disponible.
- Ejecucion en GPU consumer: no disponible; el flujo de simulacion documentado se ejecuta en Linux x86_64 con MuJoCo y no especifica GPU.
- Opciones de despliegue: `humanoid-rl-deploy-python` (Python), `humanoid-rl-deploy-ros`, `humanoid-rl-deploy-ros2`, `humanoid-rl-deploy-cpp` y simulacion con `humanoid-mujoco-sim`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.
- Dependencias del flujo de simulacion: `limxsdk-lowlevel` (wheel para Linux x86_64 amd64), `click`, variable de entorno `ROBOT_TYPE=HU_D04_01` y tres procesos (`simulator.py`, `main.py`, `robot-joystick`).

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El paquete es especifico del hardware LimX Oli (`HU_D04_01`, 31 articulaciones) y no se citan alternativas de otros fabricantes ni de otros humanoides.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| limxdynamics/oli-rl-policies | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, ModelScope y GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las politicas estan disenadas especificamente para el humanoide LimX Oli `HU_D04_01` de 31 articulaciones; no son transferibles a otros robots sin reentrenamiento.
- No se documenta la arquitectura interna ni el proceso de entrenamiento, lo que dificulta la reproducibilidad y el analisis tecnico.
- El paquete incluye solo cuatro controladores (marcha, saludo, postura y amortiguacion); no cubre tareas de manipulacion, percepcion ni navegacion autonoma.
- Los controladores de postura y amortiguacion son parametros YAML, no redes neuronales, por lo que su comportamiento depende del ajuste manual de `joint_params.yaml`.
- Riesgo de seguridad en robot fisico: la model card advierte explicitamente de probar primero en simulacion, contar con un operador formado y mantener el paro de emergencia al alcance.
- La licencia Apache 2.0 permite uso comercial, pero el software de bajo nivel `limxsdk-lowlevel` y el simulador tienen sus propias condiciones, no detalladas en la informacion disponible.
- El repositorio de Hugging Face es un espejo del repositorio GitHub `humanoid-rl-deploy-python`, que se declara como fuente de verdad; pueden existir desincronizaciones.
- No se han publicado benchmarks ni metricas de rendimiento (tasa de exito, velocidad de marcha, estabilidad), por lo que no es posible evaluar cuantitativamente su calidad.
- El numero de descargas (25) y de likes (0) indica una adopcion muy baja en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/limxdynamics/oli-rl-policies
- Space de demostracion: https://huggingface.co/spaces/limxdynamics/oli-teleop
- ModelScope: https://www.modelscope.cn/models/LimXDynamics/oli-rl-policies
- Repositorio de despliegue en Python: https://github.com/limxdynamics/humanoid-rl-deploy-python
- Repositorio del simulador MuJoCo: https://github.com/limxdynamics/humanoid-mujoco-sim
- Modelos del robot (URDF / MJCF / USD): https://github.com/limxdynamics/humanoid-description
- Despliegue ROS 1: https://github.com/limxdynamics/humanoid-rl-deploy-ros
- Despliegue ROS 2: https://github.com/limxdynamics/humanoid-rl-deploy-ros2
- Despliegue C++: https://github.com/limxdynamics/humanoid-rl-deploy-cpp
- Galeria de la comunidad: https://limxdynamics.github.io/awesome-limx/#robot=Oli
- Perfil de Hugging Face de LimX Dynamics: https://huggingface.co/limxdynamics
- Organizacion en GitHub: https://github.com/limxdynamics
- Sitio web: https://www.limxdynamics.com/en
