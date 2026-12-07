# limxdynamics/tron2-robot-description

## Resumen

TRON2 robot description es un paquete de descripciones cinematicas y dinamicas del robot humanoide multipropósito TRON 2, desarrollado por LimX Dynamics. No se trata de un modelo de lenguaje ni de un sistema de IA generativa, sino de un conjunto de ficheros URDF, Xacro, MuJoCo MJCF y USD que definen la geometria, la estructura de articulaciones, los parametros inerciales y los activos visuales de las distintas configuraciones del robot. El repositorio alberga dos revisiones de hardware (TRON2A y TRON2B) con nueve configuraciones cada una, sumando 18 conjuntos de modelos en total.

El paquete resuelve el problema de disponer de descripciones de robot consistentes y reutilizables para simulacion, visualizacion y desarrollo de herramientas downstream. Las configuraciones cubren desde brazos duales con pinzas hasta humanoides completos, pasando por disenos de piernas con rueda o tobillo, plataformas centauro y manipuladores moviles sobre chasis con ruedas directrices. Todos los modelos son compatibles con ROS 1/2, MuJoCo e Isaac Sim.

La relevancia actual radica en que el ecosistema TRON2 se publica como codigo abierto bajo licencia Apache 2.0, con politicas de marcha oficiales que pueden probarse directamente en el navegador mediante un Space de Hugging Face. El repositorio, de 2,2 GB, incluye mallas, activos USD opcionales y documentacion en ingles y chino. Es un recurso de infraestructura para investigacion en robotica con patas, humanoides y manipulacion movil, no un modelo entrenado con pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Descripcion de robot (URDF, Xacro, MuJoCo MJCF, USD); no es una red neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | en, zh (documentacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | URDF, Xacro, MJCF (XML MuJoCo), USD, mallas; no hay pesos de red neuronal |

## Arquitectura y entrenamiento

El repositorio contiene descripciones de robot estructuradas en arboles cinematicos. Cada configuracion define eslabones, articulaciones, limites de movimiento, parametros inerciales y mallas de colision y visualizacion. Los formatos incluidos son URDF y Xacro para ROS, MJCF para MuJoCo y USD para Isaac Sim. Las nueve configuraciones de cada revision de hardware se organizan en variantes con distinto numero de grados de libertad actuados: DA (14 DoF, brazos duales con pinzas), DACH (16 DoF, brazos duales con cabeza de 2 DoF), WF (10 DoF, piernas con rueda), SF (10 DoF, piernas con tobillo), WFYG y SFYG (18 DoF, con perifericos de tren superior), DASF (26 DoF, humanoide con piernas SF y tren superior DACH), DASF2 (36 DoF, estilo centauro con dos pares de piernas SF) y DAM (25 DoF, manipulador movil con columna elevadora y chasis de cuatro ruedas directrices).

No se trata de un modelo entrenado, por lo que no hay datos de entrenamiento, tokens, RLHF ni DPO. La innovacion tecnica reside en la modularidad de las descripciones: las variantes DASF y DASF2 combinan descripciones previamente separadas de tren inferior (SF) y tren superior (DACH) en un unico humanoide apilado, con una IMU independiente por segmento corporal. El sufijo YG denota una disposicion mas rica de perifericos de tren superior y mastil, incluyendo brazos, manos y eslabones accesorios. El paquete se distribuye como espejo del repositorio GitHub limxdynamics/tron2-robot-description.

## Capacidades

- Proporciona descripciones cinematicas y dinamicas completas para simulacion y visualizacion de 18 configuraciones de robot (nueve por revision de hardware).
- Soporta ROS 1 y ROS 2 mediante paquetes y ficheros URDF/Xacro.
- Compatible con MuJoCo a traves de modelos MJCF y con Isaac Sim mediante activos USD.
- Incluye mallas y activos visuales para renderizado y colision.
- Integra politicas de marcha oficiales que pueden probarse en el Space TRON 2 Teleop del navegador, con conmutacion entre formas bipeda, con ruedas y de brazos duales.
- Define marcos de IMU por segmento corporal en las variantes apiladas.
- Documentacion disponible en ingles y chino.
- No incluye capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Simulacion de control de marcha en MuJoCo: cargar los modelos MJCF de las variantes SF y WF junto con las politicas oficiales para validar algoritmos de locomocion bipeda o con ruedas antes de desplegar en hardware.
- Desarrollo de paquetes ROS 2: utilizar los ficheros URDF/Xacro como base para nodos de publicacion de estados de articulaciones, TF y visualizacion en RViz, aprovechando la estructura modular por configuracion.
- Entrenamiento de politicas con reinforcement learning en Isaac Sim: importar los activos USD de las variantes DASF o DAM para construir entornos de manipulacion movil con fisica GPU-acelerada.
- Investigacion en manipulacion movil: emplear la variante DAM (25 DoF, columna elevadora y chasis de cuatro ruedas directrices) para estudiar planificacion de alcance y control de base movil en tareas de recogida y colocacion.
- Prototipado de teleoperacion: reutilizar los modelos del Space TRON 2 Teleop como referencia para implementar esquemas de control remoto con teclado o dispositivos externos sobre las descripciones del repositorio.
- Validacion de algoritmos de cinematica inversa: usar las cadenas cinematicas de DA y DACH (14 y 16 DoF) para probar solvers de IK en brazos duales con pinzas y cabeza de 2 DoF antes de integrarlos en el robot real.
- Docencia y divulgacion en robotica: emplear las descripciones y los renders del repositorio para explicar conceptos de grados de libertad, arboles cinematicos y formatos de descripcion de robots en cursos practicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un paquete de descripciones de robot y no de un modelo de aprendizaje automatico, no aplican metricas como MMLU, HumanEval o GSM8K. El rendimiento relevante depende de la simulacion (MuJoCo, Isaac Sim) y de las politicas de marcha oficiales, cuyos resultados no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos de red neuronal que cargar.
- GPU recomendadas: no aplica para el paquete de descripciones. Para simulacion con Isaac Sim se requiere una GPU compatible con NVIDIA Isaac (se recomienda consultar los requisitos oficiales de Isaac Sim, no detallados en la informacion disponible).
- Cabe en GPU consumer: la visualizacion en MuJoCo puede ejecutarse en CPU; el renderizado y la simulacion fisica acelerada dependen de la herramienta empleada.
- Opciones de despliegue: ROS 1/2 (RViz), MuJoCo, Isaac Sim, y el Space de Hugging Face TRON 2 Teleop para prueba en navegador.
- Latencia y throughput estimados: no disponible; dependen de la simulacion y del hardware, y no se proporcionan cifras en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Configuraciones | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRON2 robot description (LimX Dynamics) | Descripcion de robot humanoide multipropósito | 18 (9 por revision de hardware) | URDF, Xacro, MJCF, USD | Apache 2.0 | Hugging Face y GitHub |
| Descripciones de robots humanoides de otros fabricantes | Descripcion de robot | no disponible | URDF, MJCF | variable | no disponible |

No se dispone de datos comparativos detallados de otros paquetes de descripcion de robots humanoides en la informacion proporcionada; la comparativa se limita a la categoria y a los formatos soportados.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no procesa lenguaje natural ni imagenes, y no admite tool calling ni agentes.
- El repositorio pesa 2,2 GB, lo que puede dificultar su clonado y almacenamiento en entornos con recursos limitados.
- Las descripciones corresponden a dos revisiones de hardware (TRON2A y TRON2B); mezclar ficheros de ambas revisiones puede producir inconsistencias en la simulacion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar los avisos de copyright y las atribuciones indicadas en el repositorio.
- La documentacion esta disponible solo en ingles y chino; no hay version en castellano.
- Las politicas de marcha oficiales y su comportamiento en simulacion no se detallan en la informacion disponible; los resultados pueden variar segun la version de MuJoCo o Isaac Sim empleada.
- El repositorio es un espejo del GitHub original; la version mas actualizada y el seguimiento de incidencias pueden residir en GitHub.
- No se proporcionan garantias de soporte ni niveles de servicio; el contacto indicado es opensource@limxdynamics.com.

## Enlaces

- Hugging Face: https://huggingface.co/limxdynamics/tron2-robot-description
- GitHub (repositorio original): https://github.com/limxdynamics/tron2-robot-description
- Space de teleoperacion: https://huggingface.co/spaces/limxdynamics/tron2-teleop
- Guia de inicio rapido TRON2: https://github.com/limxdynamics/limxdynamics/blob/main/doc/quickstart.md#tron2
- Documentacion en chino: https://github.com/limxdynamics/tron2-robot-description/blob/main/README_zh-CN.md
- Organizacion LimX Dynamics en Hugging Face: https://huggingface.co/limxdynamics
- Comunidad WeChat: https://github.com/limxdynamics/limxdynamics/blob/main/doc/wechat_qr.png
- MuJoCo: https://mujoco.org/
- NVIDIA Isaac Sim: https://developer.nvidia.com/isaac/sim
- Paper arXiv 2610.06965: https://arxiv.org/abs/2610.06965
- Paper arXiv 2609.18108: https://arxiv.org/abs/2609.18108
