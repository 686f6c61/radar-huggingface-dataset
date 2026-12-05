# limxdynamics/tron2-rl-locomotion-policies

## Resumen

TRON 2 RL Locomotion Policies es una coleccion de politicas de locomocion entrenadas con aprendizaje por refuerzo (RL) para el robot humanoide TRON 2 de LimX Dynamics. El repositorio contiene tres variantes en formato ONNX que cubren tres morfologias del mismo robot: pie de suela (`SF_TRON2A`), pie con rueda (`WF_TRON2A`) y bipedo con dos brazos (`DASF_TRON2A`). No se trata de un modelo de lenguaje, sino de controladores de movimiento que se ejecutan sobre el hardware del robot o en simulacion MuJoCo.

Cada variante incluye una red de politica (`policy.onnx`), un codificador de historial (`encoder.onnx`) y un fichero `params.yaml` con el orden de articulaciones, la frecuencia de control, las ganancias PD, el escalado de acciones y los limites de comandos. La inferencia se realiza en CPU mediante ONNX Runtime, lo que permite desplegar las politicas tanto en el simulador como en el robot real a traves del SDK `limxsdk`.

La relevancia de este lanzamiento reside en que LimX Dynamics publica bajo Apache 2.0 los pesos de sus politicas de locomocion junto con el codigo de despliegue, algo poco habitual en robotica humanoide comercial. Esto permite a investigadores reproducir el pipeline sim2real, auditar el comportamiento y reutilizar el esquema de control en sus propias plataformas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de politica y codificador de historial entrenadas con RL (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en, zh (documentacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`, `encoder.onnx`) + `params.yaml` |

Variantes incluidas:

| Modelo | Descripcion | Articulaciones / acciones de politica |
|---|---|---|
| `SF_TRON2A` | Bipedo con pies de suela | 10 / 10 |
| `WF_TRON2A` | Bipedo con pies de rueda | 10 / 10 |
| `DASF_TRON2A` | Bipedo de suela con dos brazos (Centaur SDK) | 26 / 20 |

## Arquitectura y entrenamiento

Las politicas se entrenan con aprendizaje por refuerzo en simulacion y se transfieren al robot real mediante un pipeline sim2real. La arquitectura concreta (numero de capas, dimensiones ocultas, tipo de observaciones) no se detalla en la informacion disponible. El diseno separa explicitamente una red de politica y un codificador de historial, un esquema habitual en controladores de locomocion que estiman propiedades no observables directamente (contactos, friccion, estado del terreno) a partir de una ventana de observaciones pasadas.

El fichero `params.yaml` de cada variante define los parametros de despliegue: orden de articulaciones, frecuencia del bucle de control, ganancias PD, escalado de acciones y limites de comandos. La inferencia se ejecuta en CPU con ONNX Runtime, lo que reduce los requisitos de hardware frente a soluciones basadas en GPU. No se especifican en la informacion disponible el numero de pasos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Locomocion bipeda con pies de suela (`SF_TRON2A`): marcha y giro controlados por joystick.
- Locomocion con pies de rueda (`WF_TRON2A`): desplazamiento sobre ruedas con la misma interfaz de comandos.
- Control bimanual combinado con locomocion (`DASF_TRON2A`): 26 articulaciones gestionadas por una politica de 20 acciones a traves del Centaur SDK.
- Ejecucion en simulacion MuJoCo y en robot real mediante `tron2_rl_deploy_python` y `limxsdk`.
- Inferencia en CPU con ONNX Runtime, sin dependencia de GPU.
- Interfaz de control por gamepad (L1 + B para ponerse de pie, L1 + Y para caminar, stick izquierdo para desplazamiento, stick derecho para giro).
- Modo `--dry-run` para imprimir comandos de articulaciones sin enviarlos al robot.
- Demo interactiva en navegador mediante el Space `tron2-teleop`, que ejecuta las tres politicas en MuJoCo.
- No incluye capacidades de lenguaje, vision, audio ni tool calling; no es un modelo generativo.

## Casos de uso

- Investigacion en locomocion sim2real: el pipeline permite entrenar y validar politicas en MuJoCo antes de transferirlas al TRON 2 real, con el codigo de despliegue y los pesos publicados.
- Desarrollo de controladores para humanoides bipedos: `SF_TRON2A` sirve como linea base reproducible para comparar nuevas politicas de marcha con 10 articulaciones.
- Robots con pies de rueda: `WF_TRON2A` permite estudiar estrategias hibridas de desplazamiento rodado y estabilizacion bipeda sobre la misma plataforma.
- Manipulacion con locomocion: `DASF_TRON2A` integra 26 articulaciones (incluidos dos brazos) y es adecuado para experimentos donde el robot debe desplazarse y operar con las extremidades superiores.
- Docencia y demostraciones: el Space `tron2-teleop` ejecuta las politicas en el navegador con control por teclado WASD, sin instalacion, lo que facilita talleres y presentaciones.
- Pruebas de integracion de SDK: el modo `--dry-run` permite validar el envio de comandos de articulaciones y la configuracion de `params.yaml` antes de conectar con hardware real.
- Benchmarking de control en CPU: al ejecutarse con ONNX Runtime en CPU, sirve para medir latencia y throughput del bucle de control en hardware de bajas prestaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: no se requiere GPU para el despliegue descrito.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: ONNX Runtime en CPU, simulador MuJoCo (`tron2_mujoco_sim`) y robot real mediante `limxsdk` y `tron2_rl_deploy_python`.
- Dependencias de software: numpy, scipy, pyyaml, onnxruntime, pygame y el wheel de `limxsdk` para la variante de bajo nivel.
- Latencia y throughput estimados: no disponibles; dependen de la frecuencia del bucle de control definida en `params.yaml`, cuyo valor concreto no se detalla en la informacion proporcionada.
- Tamano del repositorio: 0.0 GB segun los metadatos de Hugging Face, consistente con pesos ONNX de redes de politica de pequeno tamano.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros repositorios de politicas de locomocion comparables con parametros, contexto o rendimiento verificables.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para el robot LimX TRON 2; no es portable a otras plataformas sin reentrenamiento o adaptacion del esquema de articulaciones.
- No es un modelo de lenguaje ni un modelo generativo: no admite prompts de texto, tool calling ni razonamiento multietapa.
- No se publican detalles de arquitectura, numero de parametros ni metricas de rendimiento, lo que limita la evaluacion independiente.
- Los ficheros se sincronizan tal cual desde el repositorio de GitHub, que el autor declara como fuente de verdad; pueden existir desfases entre ambas copias.
- Riesgo en despliegue real: el autor recomienda probar primero en simulacion, colgar el robot durante la puesta en marcha inicial, contar con un operador entrenado y mantener el paro de emergencia al alcance.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican garantias ni soporte para entornos de produccion.
- La documentacion esta en ingles y chino; no hay version en castellano.
- El repositorio registra 227 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion aun limitada.

## Enlaces

- Hugging Face: https://huggingface.co/limxdynamics/tron2-rl-locomotion-policies
- Space de demostracion (TRON 2 Teleop): https://huggingface.co/spaces/limxdynamics/tron2-teleop
- Codigo de despliegue: https://github.com/limxdynamics/tron2_rl_deploy_python
- Simulador MuJoCo: https://github.com/limxdynamics/tron2_mujoco_sim
- Espejo en ModelScope: https://www.modelscope.cn/models/LimXDynamics/tron2-rl-locomotion-policies
- Perfil de LimX Dynamics en Hugging Face: https://huggingface.co/limxdynamics
- Organizacion en GitHub: https://github.com/limxdynamics
- Sitio web: https://www.limxdynamics.com/en
- Contacto: opensource@limxdynamics.com
