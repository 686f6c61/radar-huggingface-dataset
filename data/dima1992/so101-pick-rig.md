# dima1992/so101-pick-rig

## Resumen

SO-101 pick rig es un repositorio de codigo para operar un brazo robotico fisico SO-101 (seguidor) en una tarea de picking y clasificacion de ladrillos Duplo. No se trata de un modelo de lenguaje ni de un modelo neuronal entrenado publicado en Hugging Face, sino de un paquete de software que incluye calibracion de camaras, cinematica directa e inversa, planificacion de trayectorias, vision por computador con RF-DETR y grabacion de datasets en formato LeRobot v3.0. El autor es dima1992 y el repositorio se distribuye bajo la libreria lerobot.

El sistema resuelve el problema de automatizar una celula robotica de pick-and-place con inspeccion intermedia: una camara cenital detecta ladrillos, el brazo los recoge, los presenta en una pose de inspeccion ensenada y los deposita en platos de colores segun su color. Ademas, permite grabar episodios de estas maniobras a 30 fps para entrenar politicas de imitacion con LeRobot.

Su relevancia actual radica en que es un ejemplo completo y reproducible de pipeline robotico extremo a extremo (percepcion, IK, trayectorias con limites de velocidad y aceleracion, ejecucion en bus Feetech STS3215 y exportacion a LeRobot), lo que lo convierte en material util para investigadores que quieran replicar o adaptar una celula SO-101. No hay datos publicados sobre parametros, contexto o arquitectura neuronal del modelo, ya que no es un modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de codigo robotico; usa RF-DETR para segmentacion y cinematica analitica para IK/FK) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el URDF incluido se declara bajo Apache-2.0 de SO-ARM100) |
| Formato de pesos | no disponible (checkpoint RF-DETR externo en formato .pth, no incluido) |

## Arquitectura y entrenamiento

El repositorio no define una red neuronal propia. La percepcion se delega en un checkpoint de segmentacion RF-DETR (no incluido; se referencia mediante la variable de entorno `PICK_CHECKPOINT`, por defecto `~/lego-rfdetr-2xl/results/checkpoint_best_total.pth`). La estimacion de pose del ladrillo se realiza mediante ajuste de silueta a partir de la caja delimitadora detectada. El control del brazo combina cinematica directa e inversa en el marco de la base (`pick/rig.py`), planificacion de agarre y deposito en un pool de procesos (`pick/planner.py`) y trayectorias articulares PCHIP mezcladas con limites de velocidad y aceleracion (`pick/traj.py`).

El sistema incluye calibracion ChArUco de la camara cenital (intrinsecos y extrinsecos al tablero), registro camara-base tocando las esquinas del tablero con la punta de la garra fija, y un modelo del brazo con URDF, cinematica directa y mapeo articular ajustado. La recogida de datos escribe datasets LeRobot v3.0 a 30 fps con `observation.state` (6 valores float32 de lecturas articulares), `action` (6 valores de consigna que adelantan al estado por el retardo del servo, aproximadamente 80-160 ms), dos flujos de imagen RGB de 480x640 (camara cenital RealSense D415 y camara de muneca Innomaker U20CAM) y una descripcion textual de la tarea. No se documenta entrenamiento de ningun modelo neuronal en la informacion disponible.

## Capacidades

- Deteccion y segmentacion de ladrillos Duplo mediante RF-DETR sobre imagen cenital.
- Estimacion de pose del ladrillo por ajuste de silueta a la caja delimitadora.
- Deteccion de platos y de la zona de origen.
- Pick-and-place manual y clasificacion automatica por color hacia platos naranja, morado o verde.
- Presentacion de cada pieza en una pose de inspeccion ensenada antes de depositarla.
- Planificacion de agarre y deposito mediante IK en el marco de la base, ejecutada en un pool de procesos.
- Generacion de trayectorias articulares suaves (PCHIP mezclado) con limites de velocidad y aceleracion.
- Control del bus Feetech STS3215 a traves de `feetech-servo-sdk`.
- Grabacion de episodios y exportacion a datasets LeRobot v3.0 a 30 fps.
- Inferencia de politicas entrenadas con `pick/inference_io.py`, reproduciendo el mismo preprocesado que en grabacion.
- Registro continuo de ejecucion (`trajlog.py`): eventos mas muestras de consigna, posicion y carga a 50 Hz.
- Vision de un dataset grabado en Rerun (`review_dataset_rerun.py`).
- Interfaz web local en `http://localhost:8090` para operacion manual, clasificacion automatica y recogida de datos.

## Casos de uso

- Replicacion de una celula SO-101 de pick-and-place: el repositorio sirve como plantilla completa para montar un brazo seguidor con camara cenital, calibracion ChArUco y registro camara-base por toque de esquinas, reduciendo el trabajo de integracion inicial.
- Generacion de datasets de imitacion para LeRobot: la grabacion a 30 fps con pares `observation.state`/`action` y dos vistas RGB permite crear corpora para entrenar politicas de imitacion con el mismo esquema de normalizacion del seguidor SO-101.
- Clasificacion automatica de piezas por color: el pipeline de vision detecta platos y ladrillos y enruta cada pieza a su plato segun `pick/config.json`, util para demostraciones de logistica o docencia en robotica.
- Inspeccion intermedia de piezas: la presentacion en una pose de inspeccion ensenada permite capturar imagenes consistentes de cada pieza antes de su deposito, aprovechable en control de calidad o etiquetado automatico.
- Investigacion en planificacion de trayectorias: `traj.py` y `planner.py` ofrecen un banco de pruebas para trayectorias PCHIP con limites de velocidad y aceleracion y para IK en un brazo de 6 grados de libertad con garra.
- Depuracion y auditoria de ejecuciones roboticas: el log continuo a 50 Hz de consignas, posiciones y carga, junto con la visualizacion en Rerun, facilita el analisis post-mortem de fallos de agarre o de seguimiento.
- Prototipado de politicas de inferencia: `inference_io.py` expone una API sencilla (`RigIO().observation(task)` y `send_action(action)`) para probar politicas entrenadas sobre el robot real con el mismo preprocesado que en grabacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Brazo fisico SO-101 seguidor con servos Feetech STS3215 en bus serie.
- Camara cenital RealSense D415 (flujo de color 480x640) y camara de muneca Innomaker U20CAM; seleccion por serial USB (`--top`, `--wrist`, `--inspect`).
- Checkpoint RF-DETR de segmentacion externo (no incluido), referenciado por `PICK_CHECKPOINT`.
- Dependencias de Python: numpy, scipy, opencv-python, torch, rfdetr y feetech-servo-sdk; `rig.py` tambien busca en `pick/.deps`.
- Entorno separado para importar datasets con `lerobot[dataset]==0.6.1` en `pick/.venv-lerobot`.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible (el checkpoint RF-DETR puede ejecutarse en GPU o CPU, pero no se especifica).
- Despliegue: ejecucion local con `python pick/pick_server.py [--port ...] [--http 8090]`; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; la unica cifra temporal documentada es el envio de acciones a 30 Hz y un retardo de servo de aproximadamente 80-160 ms.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada repositorios comparables de la misma categoria (celulas SO-101 con grabacion LeRobot) ni se dispone de datos de parametros, contexto o rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El checkpoint de segmentacion RF-DETR no se incluye; sin el, el pipeline de vision no funciona.
- Los archivos de calibracion en `top/` y la calibracion de servos son especificos de este rig; reutilizarlos en otro brazo o camara requiere recalibrar.
- Las camaras se seleccionan por serial USB con valores por defecto propios de este montaje; hay que ajustarlos en otro hardware.
- Las trayectorias de grabacion se comprimieron en MJPG (calidad 92) y luego en AV1, mientras que en inferencia la politica ve fotogramas sin comprimir; esta diferencia de dominio puede afectar al rendimiento de politicas entrenadas.
- La licencia del repositorio no esta disponible, lo que impide confirmar condiciones de uso comercial; solo el URDF se declara bajo Apache-2.0 de SO-ARM100.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto o idioma porque no es un modelo de lenguaje.
- El sistema depende de hardware fisico y de un entorno Python con versiones concretas (`lerobot[dataset]==0.6.1`), lo que limita su portabilidad.
- No se documentan metricas de exito de agarre, precision de clasificacion ni robustez ante cambios de iluminacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dima1992/so101-pick-rig
- LeRobot (libreria y formato de datasets): https://github.com/huggingface/lerobot
- SO-ARM100 (origen del URDF, Apache-2.0): https://github.com/TheRobotStudio/SO-ARM100
- RF-DETR (segmentacion): https://github.com/roboflow/rf-detr
- Rerun (visualizacion de datasets): https://rerun.io
- Feetech servo SDK: https://github.com/feetech-servo-sdk
