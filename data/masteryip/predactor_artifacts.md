# MasterYip/PredActor_Artifacts

## Resumen

PredActor Artifacts es el conjunto de checkpoints oficiales de PredActor, un controlador de locomocion para el robot humanoide Unitree G1 basado en difusion de acciones con prediccion de estados futuros. Lo desarrolla MasterYip junto con investigadores de la Harbin Institute of Technology, Shanghai Innovation Institute, RoboParty Lab, Tsinghua University, Shanghai Jiao Tong University, HexLab y SFTR. El problema que resuelve es el control text-condicionado y dirigible ("steerable") de un humanoide de 29 grados de libertad en tiempo de ejecucion, prediciendo de forma conjunta estados y acciones futuras en lugar de limitarse a imitar trayectorias.

El repositorio no contiene un modelo de lenguaje, sino artefactos de robotica: una politica PDP051 de difusion condicionada por texto, un encoder MotionCLIP afinado para G1 que produce el condicionamiento semantico de 512 dimensiones, un teacher RLTracker usado para recolectar el dataset de 152 movimientos y un bundle de despliegue exportado para MuJoCo y uso onboard. La relevancia actual reside en que la prediccion de estados internos actua como objetivo diferenciable para classifier guidance, lo que permite guiar la accion sin un modelo de recompensa externo.

El repositorio ocupa 0,8 GB y la politica principal pesa apenas 49,2 MB, lo que la hace ligera para inferencia en el propio robot. La licencia es MIT y la libreria es PyTorch, con evaluacion local mediante MuJoCo a traves de una interfaz web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de difusion de acciones (diffusion policy) con prediccion conjunta de estados y acciones; encoder MotionCLIP para condicionamiento semantico |
| Parametros totales | no disponible (la politica PDP051 pesa 49.212.894 bytes; el encoder MotionCLIP 542.749.069 bytes; el RLTracker 87.408.687 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (usa historial de observaciones propioceptivas; longitud no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun la model card) |
| Licencia | MIT |
| Formato de pesos | .ckpt (PyTorch), .pth.tar (PyTorch), .pt (PyTorch), bundle de despliegue exportado |
| Robot objetivo | Unitree G1 con 29 grados de libertad actuados |
| Entrada | historial de observaciones propioceptivas, condicion semantica de 512 dimensiones, comandos opcionales de guiado de cuerpo completo |
| Salida | trayectoria de accion desruidificada; se selecciona la accion de la articulacion actual para ejecucion directa |
| Runtime publico | evaluacion local en MuJoCo via PredActor Web UI (http://127.0.0.1:8765/) |
| Inferencia | false segun la model card (no es un modelo de inferencia de texto) |

## Arquitectura y entrenamiento

PredActor emplea una politica de difusion que modela conjuntamente estados futuros y acciones: durante el proceso de difusion predice la trayectoria de estado interna y la utiliza como guia, de modo que los estados futuros permanecen internos a la politica y sirven como objetivo diferenciable para classifier guidance. La accion final se obtiene desruidificando una trayectoria de la que se selecciona el paso actual para ejecucion directa en el G1. El condicionamiento semantico proviene de un encoder MotionCLIP afinado especificamente para el G1 (checkpoint_0100.pth.tar), que transforma instrucciones de texto en un vector de 512 dimensiones.

El entrenamiento se apoya en un teacher RLTracker (model_75000.pt) usado para recolectar un dataset de 152 movimientos retargeteados al G1, publicados como 152 ficheros motion.npz (87 MB) bajo motions/g1_152fk/. El flujo publico cubre recoleccion, "dyeing" con MotionCLIP y entrenamiento estilo PDP051 (behavior cloning sobre las trayectorias recolectadas). No se especifican en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si hubo RLHF o DPO (no aplica a este dominio). El bundle de despliegue mas reciente es pdp067_standard2_full_jp5_ddim2 (13 MB), exportado para MuJoCo, cableado y uso onboard.

## Capacidades

- Control de locomocion text-condicionado para el Unitree G1 con 29 DoF.
- Prediccion conjunta de estados futuros y acciones, con guiado interno por trayectoria de estado.
- Condicionamiento semantico mediante encoder MotionCLIP afinado (vectores de 512 dimensiones).
- Comandos opcionales de guiado de cuerpo completo ("whole-body guidance").
- Ejecucion directa de la accion seleccionada a partir de la trayectoria desruidificada.
- Evaluacion en simulacion MuJoCo con interfaz web local y fallback a CPU si no hay CUDA.
- Recoleccion de datos y entrenamiento BC reproducibles a partir de los 152 movimientos publicados.
- Despliegue exportado para simulacion, conexion cableada y uso onboard en el robot.
- No incluye capacidades de generacion de texto, vision, audio ni tool calling.

## Casos de uso

- Evaluacion local en simulacion: ejecutar `predactor-eval` sobre el checkpoint PDP051 en MuJoCo para reproducir los resultados publicos del paper antes de desplegar en hardware.
- Investigacion en diffusion policies para humanoides: usar la politica y el teacher RLTracker como linea base para comparar variantes de prediccion de estados frente a imitacion pura.
- Recoleccion de nuevos datasets de movimiento: partir de los 152 ficheros motion.npz y del RLTracker para generar trayectorias adicionales retargeteadas al G1 y ampliar el corpus de entrenamiento.
- Entrenamiento de controladores text-condicionados: reutilizar el encoder MotionCLIP afinado para etiquetar datasets y producir condiciones semanticas de 512 dimensiones en pipelines de BC.
- Guiado de cuerpo completo en el G1: emplear los comandos opcionales de whole-body guidance para dirigir la locomocion en tareas de manipulacion o navegacion donde se requiere control fino de la postura.
- Despliegue onboard: exportar el bundle pdp067_standard2_full_jp5_ddim2 y ejecutarlo en el robot para validar latencia y estabilidad del controlador en hardware real.
- Docencia y prototipado en robotica: al ser ligero (49 MB la politica) y con licencia MIT, sirve para cursos y laboratorios que necesiten un controlador de difusion funcional sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la politica PDP051 pesa 49,2 MB y el encoder MotionCLIP 542,7 MB, por lo que el conjunto es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con CUDA; el evaluador usa CUDA cuando esta disponible y cae a CPU en caso contrario. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU moderna por el tamano de los checkpoints, aunque no se detalla el consumo exacto.
- Opciones de despliegue: evaluador web local del repositorio PredActor (MuJoCo), bundle de despliegue exportado para MuJoCo, conexion cableada y uso onboard en el Unitree G1.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de control de humanoides con difusion y condicionamiento de texto.

## Limitaciones y advertencias

- La model card marca `inference: false`: no es un modelo de inferencia de texto y no debe usarse fuera del dominio de control robotic.
- Los artefactos solo cubren evaluacion en simulacion y reproduccion del dataset publico de 152 movimientos; no incluyen datasets de entrenamiento completos ni checkpoints adicionales.
- El idioma declarado es unicamente ingles (`en`); el condicionamiento textual en otros idiomas no esta soportado segun la informacion disponible.
- No se documentan sesgos, tasas de alucinacion ni limites de contexto; al ser un controlador fisico, el riesgo principal es la inestabilidad o el fallo de locomocion en hardware real.
- El despliegue onboard requiere validacion previa en MuJoCo; no se aportan metricas de seguridad ni de robustez ante perturbaciones.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar los SHA-256 publicados antes de usar los checkpoints.
- El repositorio no incluye el codigo fuente ni los assets del robot, que se mantienen en el repositorio publico PredActor de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/MasterYip/PredActor_Artifacts
- Paper arXiv: https://arxiv.org/abs/2609.24840
- Web del proyecto: https://masteryip.github.io/predactor.github.io/
- Repositorio de codigo de evaluacion: https://github.com/MasterYip/PredActor
- Licencia: https://github.com/MasterYip/PredActor/blob/master/LICENSE
