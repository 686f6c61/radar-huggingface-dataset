# limxdynamics/tron1-rl-locomotion-policies

## Resumen

`limxdynamics/tron1-rl-locomotion-policies` es una coleccion de politicas de locomocion entrenadas con aprendizaje por refuerzo (RL) para el robot bipedo LimX TRON 1, distribuidas en formato ONNX. No es un modelo de lenguaje: es un conjunto de controladores neuronales que convierten observaciones del robot en consignas de articulacion para que el robot camine y se mantenga en equilibrio. Lo publica LimX Dynamics, fabricante del propio robot, y cubre las tres configuraciones fisicas del TRON 1: punto de apoyo puntual (point-foot, `PF_*`), planta de pie (sole-foot, `SF_*`) y rueda-pie (wheel-foot, `WF_*`).

Cada familia incluye politicas entrenadas en dos entornos de simulacion distintos, Isaac Gym e Isaac Lab, y se ejecutan en CPU con ONNX Runtime tanto en simulacion MuJoCo como en el robot real mediante el repositorio de despliegue `tron1-rl-deploy-python`. Ademas, el directorio `arm/` contiene politicas de loco-manipulacion para el TRON 1 equipado con un brazo de 6 grados de libertad, donde una unica red produce simultaneamente objetivos para 8 articulaciones de piernas y 6 del brazo.

Su relevancia practica es que ofrece un pipeline completo y reproducible de sim2real para robotica bipeda: modelos de robot (URDF/MJCF), simulador, codigo de entrenamiento y controladores desplegables, todo bajo licencia Apache 2.0. El bucle de control corre a 500 Hz y la politica se evalua a 50 Hz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica (MLP, inferida por la descripcion de entradas/salidas y el encoder de 405 a 64) para control de locomocion; no disponible el detalle de capas |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de control, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en ONNX (precision no especificada) |
| Idiomas soportados | en, zh (documentacion; no aplica a inferencia) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx` y `encoder.onnx` por modelo) |
| Frecuencia de control | 500 Hz (bucle de control), 50 Hz (politica) |
| Familias incluidas | Point-foot (`PF_TRON1A`, `PF_TRON1B`, `PF_P441A`, `PF_P441B`, `PF_P441C`, `PF_P441C2`), sole-foot (`SF_TRON1A`, `SF_TRON1B`), wheel-foot (`WF_TRON1A`, `WF_TRON1B`) |
| Articulaciones / acciones | 6/6 en point-foot; 8/8 en sole-foot y wheel-foot; 14/14 en variantes con brazo (8 piernas + 6 brazo) |
| Entornos de entrenamiento | Isaac Gym e Isaac Lab (`RL_TYPE` = `isaacgym` o `isaaclab`) |
| Tamano del repositorio | 0.0 GB (reportado por Hugging Face) |

## Arquitectura y entrenamiento

Las politicas se entrenan con aprendizaje por refuerzo en simulacion fisica, en dos pipelines paralelos: Isaac Gym e Isaac Lab. Para cada configuracion del robot (`ROBOT_TYPE`) se publica un par de ficheros ONNX: `policy.onnx` y `encoder.onnx`. En el caso de las politicas con brazo (`arm/SF_TRON1A` y `arm/WF_TRON1A`), el encoder recibe las ultimas 5 observaciones (405 entradas) y las proyecta a 64 dimensiones; la politica combina 81 entradas con esas 64 y produce 14 objetivos articulares. Una sola red controla a la vez el caminar y el movimiento del brazo (articulaciones J1-J6), manteniendo el equilibrio mientras el brazo alcanza posiciones.

El repositorio no detalla el numero de tokens, la composicion de los datos de entrenamiento ni si se emplearon tecnicas como RLHF o DPO, porque no son aplicables a un modelo de control motor. La innovacion principal es el enfoque sim2real con doble simulador de entrenamiento y despliegue unificado: las mismas politicas corren en MuJoCo y en el robot real a traves de `limxsdk`, con un bucle de control a 500 Hz y evaluacion de la politica a 50 Hz. Los ficheros se sincronizan tal cual desde los repositorios de GitHub, que se declaran como fuente de verdad.

## Capacidades

- Locomocion bipeda en tres morfologias: punto de apoyo puntual (PF), planta de pie (SF) y rueda-pie (WF).
- Control de 6 articulaciones en point-foot y 8 en sole-foot y wheel-foot, con salidas de objetivo articular.
- Loco-manipulacion: las politicas de `arm/` generan simultaneamente objetivos para 8 articulaciones de piernas y 6 del brazo de 6 DoF.
- Ejecucion en CPU con ONNX Runtime, sin GPU.
- Compatibilidad con simulacion MuJoCo y con despliegue en el robot real mediante `limxsdk`.
- Doble variante por modelo: politica entrenada en Isaac Gym y politica entrenada en Isaac Lab, seleccionables con `RL_TYPE`.
- Demostracion interactiva en navegador (Hugging Face Spaces) con control por teclado (W A S D) y cambio entre point-foot, sole-foot y wheel-foot.
- Control por joystick en simulacion (`robot-joystick`).
- No incluye generacion de texto, vision, tool calling ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Simulacion y validacion en MuJoCo: clonar `tron1-mujoco-sim` y `tron1-rl-deploy-python`, fijar `ROBOT_TYPE` y `RL_TYPE` y lanzar `simulator.py` y `main.py` para comprobar que el robot se levanta y camina en el puesto antes de tocar hardware. Es el paso obligatorio previo a cualquier despliegue real.
- Despliegue en el robot real TRON 1: pasar la IP del robot a `main.py` (`python main.py <robot-ip>`), esperar el estado de calibracion 0 y arrancar con L1 + Y; el controlador se detiene con L1 + X (rigidez cero, solo amortiguacion). Adecuado para laboratorios con el hardware LimX.
- Investigacion en sim2real: comparar las politicas entrenadas en Isaac Gym frente a las de Isaac Lab sobre el mismo robot y entorno para estudiar transferencia de politica y robustez.
- Loco-manipulacion con brazo de 6 DoF: usar `arm/SF_TRON1A` o `arm/WF_TRON1A` con `tron1-rl-deploy-arm` (ROS Noetic + Gazebo) para que el robot camine y mueva el brazo a la vez, por ejemplo para alcanzar objetos manteniendo el equilibrio.
- Desarrollo de controladores de bajo nivel: integrar los ONNX en un pipeline propio con `limxsdk`, numpy, pyyaml, scipy y onnxruntime, a 500 Hz de control y 50 Hz de politica, para experimentar con nuevas arquitecturas de politica.
- Demostraciones y docencia: el Space `tron1-teleop` permite manejar el robot en el navegador con W A S D y alternar entre las tres morfologias sin instalar nada, util para presentaciones y formacion de operadores.
- Benchmarking de entornos de simulacion: usar el par de politicas por modelo como referencia reproducible para evaluar cambios en el simulador o en el modelo fisico (URDF/MJCF de `tron1-robot-description`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas de rendimiento (velocidad de marcha, consumo, tasa de exito, etc.) ni comparaciones numericas con otras politicas.

## Requisitos de hardware

- Inferencia en CPU: el modelo card indica explicitamente que las politicas corren en CPU con ONNX Runtime; no se requiere GPU.
- GPU recomendadas: no aplica para inferencia; no disponible para entrenamiento (los repositorios de entrenamiento `tron1-rl-isaacgym` y `tron1-rl-isaaclab` no detallan requisitos en la informacion proporcionada).
- VRAM estimada: no disponible; al ejecutarse en CPU con ONNX, el consumo de memoria es minimo y no se especifica.
- Sistemas operativos soportados: Linux x86_64 o aarch64, Python 3.
- Dependencias: `limxsdk` (wheel de `tron1-rl-deploy-python`), numpy, pyyaml, scipy, onnxruntime y mujoco.
- Opciones de despliegue: MuJoCo (simulacion), robot real via `limxsdk`, ROS Noetic + Gazebo para las politicas con brazo (`tron1-rl-deploy-arm`), y Hugging Face Spaces para la demo en navegador.
- Latencia y throughput: no disponibles; se conoce la frecuencia del bucle de control (500 Hz) y de la politica (50 Hz), pero no tiempos de inferencia medidos.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre politicas de locomocion comparables de otros fabricantes o proyectos (por ejemplo, controladores RL para otros bipedos) que permitan una comparativa con parametros, contexto, rendimiento y licencia verificables. Los unicos datos ciertos son los de este repositorio: licencia Apache 2.0, formato ONNX, ejecucion en CPU y soporte para tres morfologias del TRON 1 mas variantes con brazo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `limxdynamics/tron1-rl-locomotion-policies` | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face y ModelScope |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especificidad de hardware: las politicas estan entrenadas para el robot LimX TRON 1 en sus configuraciones concretas (`PF_*`, `SF_*`, `WF_*`); no son transferibles sin reentrenamiento a otros robots o morfologias.
- Riesgo en hardware real: la model card advierte de probar siempre en simulacion antes del despliegue real, contar con un operador formado y mantener el paro de emergencia al alcance. El arranque es con L1 + Y y la parada con L1 + X (rigidez cero, solo amortiguacion).
- Dependencia de calibracion: el controlador espera el estado de calibracion 0 antes de arrancar; una calibracion incorrecta puede provocar comportamientos inseguros.
- Sin metricas publicadas: no hay benchmarks ni datos de robustez, velocidad o consumo que permitan evaluar el rendimiento en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el software se distribuye "tal cual", sin soporte implicito.
- Documentacion bilingue (en, zh): parte de las instrucciones estan en chino; la fuente de verdad son los repositorios de GitHub, no la copia en Hugging Face.
- Ambito limitado: no es un modelo de lenguaje ni multimodal; no ofrece generacion de texto, vision, tool calling ni razonamiento, por lo que no debe evaluarse con los criterios habituales de un LLM.
- Detalles de arquitectura y entrenamiento ausentes: no se especifican capas, numero de parametros, hiperparametros de RL ni composicion de los datos de simulacion.

## Enlaces

- Hugging Face: https://huggingface.co/limxdynamics/tron1-rl-locomotion-policies
- Demo en navegador (TRON 1 Teleop): https://huggingface.co/spaces/limxdynamics/tron1-teleop
- Espejo en ModelScope: https://www.modelscope.cn/models/LimXDynamics/tron1-rl-locomotion-policies
- Repositorio de despliegue: https://github.com/limxdynamics/tron1-rl-deploy-python
- Repositorio de despliegue con brazo: https://github.com/limxdynamics/tron1-rl-deploy-arm
- Simulador MuJoCo: https://github.com/limxdynamics/tron1-mujoco-sim
- Modelos del robot (URDF/MJCF): https://github.com/limxdynamics/tron1-robot-description
- Entrenamiento con Isaac Gym: https://github.com/limxdynamics/tron1-rl-isaacgym
- Entrenamiento con Isaac Lab: https://github.com/limxdynamics/tron1-rl-isaaclab
- Contacto comercial: opensource@limxdynamics.com
