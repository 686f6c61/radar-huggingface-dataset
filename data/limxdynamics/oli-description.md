# limxdynamics/oli-description

## Resumen

`limxdynamics/oli-description` no es un modelo de lenguaje ni una red neuronal entrenada: es un paquete de descripcion robotica del humanoide LimX Oli (referencia HU_D04), publicado por LimX Dynamics bajo licencia Apache 2.0. Contiene los ficheros URDF, MJCF (MuJoCo) y USD (Isaac Sim) junto con las mallas 3D, los parametros de actuadores y la definicion de sensores necesarios para simular y controlar el robot en entornos estandar de robotica. El repositorio, de unos 0,2 GB, se distribuye como espejo del proyecto GitHub `limxdynamics/humanoid-description` y se etiqueta con `pipeline_tag: robotics` y la libreria propia `limx-dynamics`.

El interes practico esta en que ofrece un gemelo digital coherente en tres formatos para el mismo hardware: se puede entrenar con RL en Isaac Lab (USD), validar el controlador en MuJoCo (MJCF) y desplegar en ROS 1 o ROS 2 (URDF) sin reconstruir el modelo. Incluye detalles poco habituales en descripciones abiertas, como la cinematica real de los tobillos y la cintura mediante varillaje paralelo A/B cerrado con restricciones de igualdad, y datos de actuadores (inercia de rotor y relacion de engranajes) por articulacion.

La version base `HU_D04_01` tiene 31 grados de libertad (piernas, cintura de 3 DoF, brazos de 7 DoF y cabeza de 2 DoF), con variantes de pinza (39 articulaciones, 35 independientes) y mano diestra de 11 articulaciones (53 articulaciones, 43 independientes). El MJCF base incluye 31 actuadores de par, una IMU (orientacion, giroscopio, acelerometro) y 65 sensores, listo para ejecutar en MuJoCo en menos de un minuto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (descripcion robotica: URDF, MJCF, USD con mallas y parametros fisicos) |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | en, zh (documentacion y README) |
| Licencia | Apache 2.0 |
| Formato de pesos | URDF, MJCF (XML MuJoCo), USD, mallas 3D, SRDF |
| Articulaciones (HU_D04_01) | 31 (piernas, cintura 3 DoF, brazos 7 DoF, cabeza 2 DoF) |
| Articulaciones (con pinza) | 39 (35 independientes) |
| Articulaciones (con mano diestra) | 53 (43 independientes) |
| Actuadores en MJCF | 31 actuadores de par |
| Sensores en MJCF | 65 (incluye IMU: orientacion, giroscopio, acelerometro) |
| Tamano del repositorio | 0,2 GB |
| Libreria | limx-dynamics |
| Pipeline | robotics |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una descripcion cinematica y dinamica del robot. El MJCF modela los tobillos y la cintura mediante su varillaje paralelo real (esquema A/B con barras de empuje), cerrado con restricciones de igualdad de MuJoCo en lugar de una aproximacion serie idealizada. El SRDF incluye inercia de rotor y relacion de engranajes de cada articulacion, informacion critica para una transferencia sim-to-real precisa. El USD esta estructurado en capas (base, fisica, sensores) para su uso en Isaac Sim e Isaac Lab.

El repositorio incluye ademas politicas oficiales de marcha y saludo utilizadas en la demo web `oli-teleop`, que carga el modelo MuJoCo `HU_D04_01` desde este mismo repositorio. No se documentan en la informacion disponible los datos de entrenamiento de dichas politicas (algoritmo, numero de pasos, composicion del dataset).

## Capacidades

- Simulacion fisica completa del humanoide en MuJoCo mediante `HU_D04_01.xml` (actuadores, sensores y articulaciones cerradas) y version ligera de visualizacion `HU_D04_01_vis.xml`.
- Integracion con ROS 1 (catkin) y ROS 2 (colcon): cada carpeta `HU_D0x_description` es un paquete ROS con URDF y visualizacion en RViz.
- Importacion en NVIDIA Isaac Sim e Isaac Lab mediante USD por capas.
- Modelado realista de actuadores: 31 actuadores de par y datos de rotor/engranajes por articulacion.
- Sensado simulado: IMU con orientacion, giroscopio y acelerometro, y 65 sensores en total.
- Variantes morfologicas: base, con pinza y con mano diestra de 11 articulaciones.
- Control remoto en navegador mediante el Space `oli-teleop`, con politicas de marcha y saludo.
- Documentacion bilingue en ingles y chino.

## Casos de uso

- Entrenamiento de politicas de locomotion con RL: importar el USD en Isaac Lab, entrenar politicas de marcha o equilibrio sobre el modelo `HU_D04_01` y validarlas despues en MuJoCo sin cambiar de descripcion.
- Validacion de controladores en MuJoCo: cargar `HU_D04_01.xml` desde Python (`mujoco.MjModel.from_xml_path`) y probar controladores de par a nivel de articulacion con la dinamica real de tobillos y cintura.
- Desarrollo de stacks ROS: usar los paquetes `HU_D04_description` en catkin o colcon para planificacion de movimiento, TF y visualizacion en RViz con el URDF oficial.
- Sim-to-real de manipulacion: emplear las variantes con pinza (39 articulaciones) o mano diestra (53 articulaciones) para entrenar agarre y manipulacion con la cinematica real del robot.
- Docencia e investigacion en robotica humanoide: disponer de un modelo completo, abierto y con parametros reales para experimentos de control, identificacion de parametros o estudio de mecanismos paralelos.
- Gemelo digital para pruebas de seguridad: simular caidas, saturaciones de par o limites articulares antes de ejecutar movimientos en el hardware fisico.
- Demos interactivas: replicar la teleoperacion del Space `oli-teleop` en local para presentaciones o pruebas de usuario sin instalar nada en el navegador del cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de una descripcion robotica y no de un modelo de aprendizaje, no aplican metricas como MMLU, HumanEval o GSM8K. La unica referencia de rendimiento cualitativa es la demo `oli-teleop`, que ejecuta las politicas oficiales de marcha y saludo directamente en el navegador.

## Requisitos de hardware

- VRAM: no aplica para el modelo en si; el consumo depende del simulador. MuJoCo con el MJCF base puede ejecutarse en CPU.
- GPU recomendadas: NVIDIA RTX 4090, A100 o H100 para Isaac Sim e Isaac Lab; para MuJoCo basta CPU moderna, con GPU opcional para renderizado.
- Cabe en GPU de consumo: si, el visor de MuJoCo y el modelo base funcionan en equipos de gama media; Isaac Sim requiere GPU NVIDIA con soporte RTX.
- Despliegue: MuJoCo (`python -m mujoco.viewer --mjcf=HU_D04_description/xml/HU_D04_01.xml`), Isaac Sim / Isaac Lab (USD), ROS 1 (catkin) y ROS 2 (colcon), y el Space de Hugging Face para teleoperacion en navegador.
- Latencia y throughput: no disponibles; dependen del simulador, del paso de integracion y del hardware.
- Almacenamiento: repositorio de 0,2 GB; se recomienda clonar con `--depth 1` por el tamano de mallas y USD.

## Comparativa con modelos similares

| Modelo | Tipo | Articulaciones | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LimX Oli HU_D04_01 (este repo) | Descripcion de humanoide | 31 (hasta 53 con mano) | URDF, MJCF, USD | Apache 2.0 | Hugging Face y GitHub |
| LimX Oli HU_D03_03 | Descripcion de humanoide (descatalogado) | 31 | URDF, MJCF, USD | Apache 2.0 | Incluido en el mismo repo, sin mantenimiento |
| Otros humanoides open source (p. ej. Unitree G1, Booster T1) | Descripcion de humanoide | No disponible en la informacion proporcionada | URDF, MJCF, USD | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos verificables de terceros para una comparacion cuantitativa; la comparativa se limita a lo documentado en este repositorio.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, codigo ni realiza razonamiento; cualquier expectativa de uso como LLM es incorrecta.
- El MJCF solo esta disponible para la version base `HU_D04_01`; las variantes con pinza y con mano diestra solo se distribuyen en URDF y USD.
- HU_D03 esta descatalogado y sin mantenimiento; se recomienda HU_D04 para proyectos nuevos.
- El repositorio es un espejo del GitHub `limxdynamics/humanoid-description`; los cambios pueden llegar con retraso respecto al repositorio original.
- La precision sim-to-real depende de que los parametros de actuadores y las restricciones de igualdad se respeten en el controlador; simplificar el varillaje paralelo puede degradar la transferencia.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los avisos de atribucion y las marcas de LimX Dynamics.
- La documentacion solo esta en ingles y chino; no hay version en castellano.
- Para soporte o colaboracion, el contacto indicado es opensource@limxdynamics.com.

## Enlaces

- Hugging Face: https://huggingface.co/limxdynamics/oli-description
- Repositorio GitHub original: https://github.com/limxdynamics/humanoid-description
- Space de teleoperacion: https://huggingface.co/spaces/limxdynamics/oli-teleop
- Organizacion en Hugging Face: https://huggingface.co/limxdynamics
- Guia de inicio rapido de Oli: https://github.com/limxdynamics/limxdynamics/blob/main/doc/quickstart.md#oli
- Comunidad WeChat: https://github.com/limxdynamics/limxdynamics/blob/main/doc/wechat_qr.png
- Contacto: opensource@limxdynamics.com
