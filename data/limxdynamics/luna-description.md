# limxdynamics/luna-description

## Resumen

Luna-description es el paquete de descripcion robotica del humanoide LimX Luna (modelo HU_L04), desarrollado por LimX Dynamics. No se trata de un modelo de lenguaje ni de un modelo de IA generativa, sino de un conjunto de ficheros de descripcion fisica (URDF, MuJoCo MJCF y USD) con sus mallas asociadas, listos para simulacion y control en ROS, MuJoCo e Isaac Sim / Isaac Lab. El repositorio esta etiquetado como `pipeline: robotics` y su libreria es `limx-dynamics`.

El robot es un bipedo de cuerpo completo con 27 articulaciones actuadas: 6 por pierna, 3 en la cintura (yaw, roll, pitch), 2 en la cabeza (yaw, pitch) y 5 por brazo (shoulder pitch/roll/yaw, elbow y wrist yaw). Una de las caracteristicas tecnicas mas relevantes es la modelizacion fiel de los mecanismos de transmision paralela en tobillos y cintura: el MJCF los representa mediante restricciones de igualdad y el USD paralelo los modela como bucles cinematicos cerrados reales para Isaac Lab.

El paquete es relevante ahora porque unifica la misma geometria en los tres formatos de simulacion mas usados en robotica humanoide, e incluye variantes especificas para pipelines de aprendizaje por refuerzo (actuadores y sensores en el MJCF) y para retargeting de movimiento (variante solo cinematica). El repositorio ocupa 0,3 GB y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (descripcion robotica: URDF, MuJoCo MJCF, USD) |
| Parametros totales | No aplica (27 articulaciones actuadas) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | en, zh (documentacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | URDF, SRDF, MJCF (XML), USD y mallas asociadas |

| Parametro adicional | Valor |
|---|---|
| Modelo de robot | LimX Luna, HU_L04 |
| Grados de libertad | 27 articulaciones actuadas |
| Distribucion de juntas | 6 x 2 piernas, 3 cintura, 2 cabeza, 5 x 2 brazos |
| Mecanismos paralelos | Tobillos y cintura (6 restricciones `<connect>` en `<equality>` del MJCF) |
| Sensores en MJCF | Posicion y velocidad articular (27), IMU base (orientacion, giroscopio, acelerometro) |
| Tamano del repositorio | 0,3 GB |
| Libreria | limx-dynamics |
| Pipeline | robotics |

## Arquitectura y entrenamiento

No es un modelo entrenado, por lo que no hay dataset, tokens ni proceso de RLHF/DPO. La "arquitectura" es la descripcion cinematica y dinamica del robot: un arbol de cuerpos rigidos con 27 juntas actuadas, mas los mecanismos de transmision paralela de tobillos y cintura. El URDF y el SRDF incluyen por junta los parametros `rotor_mass` y `gear_ratio`, necesarios para modelar la inercia reflejada del rotor y la reduccion del actuador en simulacion.

La innovacion tecnica principal es la fidelidad de la representacion de los bucles cerrados. URDF no puede representar bucles cinematicos cerrados, de modo que el URDF y el USD estandar usan una aproximacion serie en la que las juntas de tobillo y cintura se accionan directamente. El MJCF, en cambio, modela los mecanismos con seis restricciones `<connect>` dentro de `<equality>` (dos por tobillo y dos para la cintura), y el directorio `usd_parallel/` ofrece una variante USD con bucles cerrados reales para Isaac Lab. El MJCF incluye ademas actuadores y sensores de posicion y velocidad articular e IMU, mientras que la variante `HU_L04_01_vis.xml` es solo cinematica y esta pensada para retargeting de movimiento.

## Capacidades

- Descripcion completa de un humanoide bipedo de 27 articulaciones para simulacion fisica en MuJoCo, Isaac Sim / Isaac Lab y ROS 1 / ROS 2.
- Modelizacion de mecanismos paralelos de tobillo y cintura mediante restricciones de igualdad (MJCF) y bucles cerrados (USD paralelo).
- Simulacion con actuadores y sensores listos para pipelines de aprendizaje por refuerzo: 27 actuadores, sensores de posicion y velocidad articular, e IMU base con orientacion, giroscopio y acelerometro.
- Variante solo cinematica (`HU_L04_01_vis.xml`) para retargeting de movimiento sin dinamica.
- Parametros de actuador por junta (`rotor_mass`, `gear_ratio`) en el SRDF para una simulacion mas realista de la inercia y la reduccion.
- Visualizacion interactiva en navegador mediante el Space Luna Viewer, que carga el modelo MuJoCo `HU_L04_01`, reproduce una coreografia de las reference motions de luna-beyondmimic y permite posar cada junta.
- No dispone de capacidades de generacion de texto, vision, audio, tool calling ni razonamiento: no es un modelo de IA.

## Casos de uso

- Simulacion de control de cuerpo completo en MuJoCo: cargar `HU_L04_01.xml` con `python -m mujoco.viewer` permite validar controladores articulares con los 27 actuadores y leer los sensores de posicion, velocidad e IMU sin necesidad de ROS.
- Entrenamiento de politicas de locomotion con aprendizaje por refuerzo en Isaac Lab: la variante `usd_parallel/` reproduce los bucles cerrados de tobillo y cintura, lo que evita discrepancias entre el modelo de entrenamiento y la dinamica real del robot.
- Retargeting de movimiento humano a robot: la variante solo cinematica `HU_L04_01_vis.xml` permite mapear trayectorias de captura de movimiento a la cadena cinematica del Luna sin arrastrar la dinamica completa.
- Integracion en ROS 1 / ROS 2: el URDF y el SRDF con `rotor_mass` y `gear_ratio` permiten publicar el estado de las juntas, usar robot_state_publisher y visualizar el robot en RViz dentro de una pila ROS existente.
- Validacion de cinematica inversa y planificacion de trayectorias: la cadena de 5 DoF por brazo y 3 DoF de cintura permite probar algoritmos de IK y planificadores de movimiento sobre una geometria realista antes de desplegar en hardware.
- Docencia y prototipado de robotica humanoide: el paquete ofrece un bipedo completo con mecanismos paralelos en formatos abiertos y con licencia Apache 2.0, util para cursos y laboratorios que no disponen del hardware fisico.
- Demostraciones y comunicacion tecnica: el Space Luna Viewer permite mostrar el robot y su rango articular en el navegador sin instalar nada, util para presentaciones y documentacion de producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU para visualizacion basica: MuJoCo puede ejecutarse en CPU y el modelo se visualiza en el navegador mediante el Space Luna Viewer.
- Para Isaac Sim / Isaac Lab se recomienda una GPU NVIDIA con soporte RTX; el fabricante de Isaac Sim recomienda habitualmente RTX 4090 o superiores para entrenamiento, y A100/H100 para cargas multientorno, aunque la informacion proporcionada no especifica requisitos concretos para este paquete.
- VRAM estimada: no disponible en la informacion proporcionada; depende del simulador y del numero de entornos paralelos, no del modelo en si.
- Cabe en GPU de consumo para visualizacion y simulacion de un unico robot; el entrenamiento masivo con RL requiere GPUs de gama alta o multiples instancias.
- Opciones de despliegue: MuJoCo (`mujoco.viewer`), Isaac Sim / Isaac Lab (USD), ROS 1 / ROS 2 (URDF + SRDF), y el Space de Hugging Face para visualizacion.
- Latencia y throughput: no disponibles; dependen del simulador, del paso de integracion y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Articulaciones | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LimX Luna (HU_L04) | Humanoide bipedo | 27 | URDF, SRDF, MJCF, USD | Apache 2.0 | Hugging Face y GitHub |
| Alternativas de otros fabricantes humanoides | Humanoide bipedo | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos verificables sobre modelos de descripcion comparables de otros fabricantes (por ejemplo, parametros de juntas, formatos o licencias), por lo que la comparativa cuantitativa se limita al modelo Luna.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no procesa vision ni audio, y no admite tool calling ni uso como agente.
- El URDF y el USD estandar usan una aproximacion serie de tobillos y cintura porque URDF no soporta bucles cinematicos cerrados; para simulacion fiel de los mecanismos paralelos hay que usar el MJCF o `usd_parallel/`.
- La variante `HU_L04_01_vis.xml` es solo cinematica: no incluye actuadores ni sensores, por lo que no sirve para simulacion dinamica ni para entrenamiento de politicas.
- La informacion disponible no documenta limites de par, velocidades maximas, rangos articulares ni masas e inercias de los eslabones; estos datos deben extraerse de los propios ficheros URDF/MJCF.
- El repositorio tiene solo 17 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es limitada.
- La documentacion esta en ingles y chino; no hay version en castellano.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la informacion no detalla condiciones de soporte, garantia ni compatibilidad con hardware concreto; para integraciones de produccion se indica el contacto opensource@limxdynamics.com.
- El paquete se distribuye como espejo del repositorio de GitHub; posibles incidencias deben contrastarse con la fuente original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/limxdynamics/luna-description
- Repositorio GitHub: https://github.com/limxdynamics/luna-description
- Space Luna Viewer: https://huggingface.co/spaces/limxdynamics/luna-viewer
- Guia de inicio rapido de Luna: https://github.com/limxdynamics/limxdynamics/blob/main/doc/quickstart.md#luna
- Organizacion en Hugging Face: https://huggingface.co/limxdynamics
- Comunidad WeChat: https://github.com/limxdynamics/limxdynamics/blob/main/doc/wechat_qr.png
- Contacto: opensource@limxdynamics.com
- Papers referenciados en los tags (arXiv:2605.23733, arXiv:2609.30761, arXiv:2609.18193): no se dispone de sus URLs verificadas en la informacion proporcionada.
