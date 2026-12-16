# limxdynamics/tron2-rl-locomotion-policies

## Resumen

`limxdynamics/tron2-rl-locomotion-policies` es un conjunto de políticas de locomoción entrenadas mediante aprendizaje por refuerzo (RL) para el robot humanoide LimX TRON 2, distribuidas en formato ONNX por LimX Dynamics. El repositorio agrupa tres variantes morfológicas: `SF_TRON2A` (bípedo con pies de suela, 10 articulaciones), `WF_TRON2A` (bípedo con pies de rueda, 10 articulaciones) y `DASF_TRON2A` (bípedo con dos brazos, 26 articulaciones y 20 acciones de política, controlado mediante el SDK Centaur).

Cada variante incluye una red de política (`policy.onnx`), un codificador de historial (`encoder.onnx`) y un fichero `params.yaml` con el orden de articulaciones, la frecuencia de bucle, las ganancias PD, el escalado de acciones y los límites de comando. Las políticas se ejecutan en CPU con ONNX Runtime, tanto en simulación MuJoCo como en el robot real a través del repositorio `tron2_rl_deploy_python`.

Su relevancia radica en que publica bajo licencia Apache 2.0 pesos de control entrenados con RL para un humanoide comercial, algo poco habitual en el sector, y facilita la reproducibilidad mediante una demo en el navegador (Space `tron2-teleop`) y código de despliegue abierto. No es un modelo de lenguaje: es un controlador de locomoción, por lo que las métricas de NLP no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de política + codificador de historial para control de locomoción RL (detalles internos de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; el codificador de historial procesa observaciones pasadas) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX, ejecución en CPU con ONNX Runtime) |
| Idiomas soportados | en, zh (documentación y etiquetas del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`, `encoder.onnx`) + `params.yaml` |
| Variantes incluidas | `SF_TRON2A` (10 articulaciones / 10 acciones), `WF_TRON2A` (10 / 10), `DASF_TRON2A` (26 / 20) |
| Libreria | limx-dynamics |
| Pipeline | robotics |
| Tamano del repo | 0.0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El repositorio contiene políticas de locomoción obtenidas mediante aprendizaje por refuerzo para el robot TRON 2 de LimX Dynamics. Cada política se acompaña de un codificador de historial, un componente habitual en control RL de robots con patas que comprime observaciones pasadas para dar al controlador memoria a corto plazo sobre el estado del robot y las acciones previas. La salida de la política se interpreta como comandos de articulación escalados según `params.yaml`, que también define las ganancias PD, la frecuencia de bucle y los límites de comando.

No se dispone de información sobre el número de parámetros de las redes, la composición del dataset de entrenamiento, el número de pasos de simulación, ni si se emplearon técnicas como domain randomization o currículos de entrenamiento. Tampoco se detalla el algoritmo RL concreto (PPO, SAC, etc.). Las etiquetas del repositorio mencionan `mujoco` y `sim2real`, lo que indica que el entrenamiento se realizó en simulación y se transfirió al robot físico, pero no se aportan más detalles técnicos.

## Capacidades

- Locomoción bípeda con pies de suela (`SF_TRON2A`): control de 10 articulaciones para caminar, mantenerse de pie y girar.
- Locomoción con pies de rueda (`WF_TRON2A`): control de 10 articulaciones para desplazamiento sobre ruedas.
- Control de bípedo con dos brazos (`DASF_TRON2A`): 26 articulaciones con 20 acciones de política, gestionado mediante el SDK Centaur.
- Ejecución en CPU con ONNX Runtime, sin necesidad de GPU.
- Despliegue tanto en simulación MuJoCo como en el robot real mediante `tron2_rl_deploy_python`.
- Control por mando: L1 + B para ponerse de pie, L1 + Y para caminar, joystick izquierdo para desplazamiento y derecho para giro.
- Modo `--dry-run` para imprimir comandos de articulación sin enviarlos al robot.
- Demo interactiva en el navegador mediante el Space `limxdynamics/tron2-teleop` (control con W A S D, sin instalación).
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un controlador de locomoción.

## Casos de uso

- Investigación en locomoción RL: usar las políticas como línea base reproducible para comparar algoritmos de RL o técnicas de sim2real en un humanoide comercial con pesos abiertos bajo Apache 2.0.
- Desarrollo de controladores propios: partir de `policy.onnx` y `encoder.onnx` como referencia de arquitectura de observaciones, acciones y parámetros PD antes de entrenar políticas personalizadas.
- Simulación y validación en MuJoCo: ejecutar `tron2_mujoco_sim` con `ROBOT_TYPE=SF_TRON2A` para probar trayectorias, comandos de velocidad y límites de comando sin riesgo físico.
- Teleoperación remota: controlar el robot TRON 2 con un mando (L1 + B para estar de pie, L1 + Y para caminar, sticks para movimiento y giro) en tareas de inspección o demostración.
- Integración en pipelines de robótica: cargar las políticas en Python con ONNX Runtime y el SDK `limxsdk` para incorporarlas a sistemas de control de nivel bajo en el robot real.
- Educación y divulgación: la demo en navegador (`tron2-teleop`) permite mostrar locomoción RL en tres morfologías sin instalación, útil en talleres y presentaciones.
- Prototipado de robots con brazos: la variante `DASF_TRON2A` con 26 articulaciones y SDK Centaur sirve para experimentar con control de bípedo y brazos en un único pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de recompensa, tasas de éxito, velocidades alcanzadas ni comparativas con otras políticas.

## Requisitos de hardware

- Inferencia en CPU: las políticas están diseñadas para ejecutarse en CPU con ONNX Runtime, sin requisito de GPU.
- VRAM estimada: no aplica (ejecución en CPU).
- GPU recomendadas: no aplica; no se requieren GPU para la inferencia.
- Ejecución en consumer: sí, cualquier CPU moderna es suficiente según la documentación del autor.
- Opciones de despliegue: ONNX Runtime en Python (con `numpy`, `scipy`, `pyyaml`, `onnxruntime`, `pygame` y `limxsdk`), simulación MuJoCo mediante `tron2_mujoco_sim`, y despliegue en robot real con `tron2_rl_deploy_python`.
- Latencia y throughput: no disponibles; la frecuencia de bucle se define en `params.yaml`, pero no se publica el valor concreto.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| `limxdynamics/tron2-rl-locomotion-policies` | Políticas RL de locomoción para TRON 2 (3 variantes) | ONNX | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| Políticas RL de otros humanoides comerciales (p. ej. Unitree) | Controladores de locomoción | No disponible en abierto en la información proporcionada | No disponible | No disponible |
| Políticas RL de investigación (p. ej. legged_gym / Isaac Gym) | Controladores de locomoción para cuadrúpedos y humanoides simulados | Principalmente PyTorch / JIT | Varía según proyecto | Repositorios de investigación |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas. La principal diferencia de este repositorio es la publicación de pesos de control bajo Apache 2.0 para un humanoide comercial con tres morfologías y código de despliegue abierto.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades de visión, audio ni tool calling.
- Los detalles de arquitectura, número de parámetros y entrenamiento no están publicados, lo que limita la reproducibilidad completa del entrenamiento.
- El despliegue en robot real requiere probar primero en simulación, mantener el robot suspendido durante la puesta en marcha inicial, contar con un operador formado y tener el paro de emergencia al alcance.
- Las políticas están entrenadas específicamente para el hardware TRON 2 de LimX Dynamics; no son transferibles a otros robots sin reentrenamiento.
- No se han publicado métricas de rendimiento (velocidades, tasas de éxito, robustez ante perturbaciones), por lo que no es posible evaluar su calidad objetiva a partir de la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el uso en robot real conlleva riesgos físicos que deben gestionarse con procedimientos de seguridad.
- El repositorio en Hugging Face es un espejo del repositorio de GitHub `tron2_rl_deploy_python`, que se indica como fuente de verdad; pueden existir desincronizaciones.
- El tamaño del repositorio figura como 0.0 GB en los metadatos, lo que probablemente refleja un redondeo y no el tamaño real de los ficheros ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/limxdynamics/tron2-rl-locomotion-policies
- Demo en navegador (Space): https://huggingface.co/spaces/limxdynamics/tron2-teleop
- Repositorio de despliegue: https://github.com/limxdynamics/tron2_rl_deploy_python
- Simulador MuJoCo: https://github.com/limxdynamics/tron2_mujoco_sim
- ModelScope (espejo): https://www.modelscope.cn/models/LimXDynamics/tron2-rl-locomotion-policies
- Galería Awesome LimX: https://limxdynamics.github.io/awesome-limx/#robot=TRON2
- Galería Awesome LimX (chino): https://limxdynamics.github.io/awesome-limx/#robot=TRON2&lang=cn
- Perfil de Hugging Face del autor: https://huggingface.co/limxdynamics
- GitHub del autor: https://github.com/limxdynamics
- Web de LimX Dynamics: https://www.limxdynamics.com/en
- Contacto: opensource@limxdynamics.com
