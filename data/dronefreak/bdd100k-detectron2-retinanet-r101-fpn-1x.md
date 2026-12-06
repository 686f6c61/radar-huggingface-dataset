# dronefreak/bdd100k-detectron2-retinanet-r101-fpn-1x

## Resumen

RetinaNet R101-FPN 1x es un detector de objetos de un solo estadio entrenado sobre el conjunto de datos BDD100K para escenas de conduccion. Lo desarrolla el equipo de BDD100K (Berkeley DeepDrive) como baseline oficial de deteccion publicado en 2020, y esta ficha corresponde a un espejo mantenido por el usuario dronefreak que reconstruye la configuracion y empaqueta los pesos en formato safetensors con un script de inferencia reproducible.

El modelo resuelve la deteccion de 10 clases de trafico (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico) en imagenes y video de conduccion, incluyendo escenas nocturnas y de dia. Su relevancia actual es fundamentalmente historica y de referencia: sirve como punto de comparacion para modelos de deteccion modernos sobre BDD100K y como ejemplo de reproduccion rigurosa de un checkpoint antiguo sin documentacion.

Arquitectura RetinaNet con backbone ResNet-101 y FPN, aproximadamente 55,6 millones de parametros, entrenado con focal loss. El checkpoint original no incluia configuracion, nombres de clase ni versiones; el espejo reconstruye el YAML a partir del model zoo de detectron2 y lo valida contra los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet (ResNet-101 + FPN, focal loss) |
| Parametros totales | 55.614.200 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen con lado corto 800 px y lado largo maximo 1333 px) |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors; el espejo no publica variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision); etiquetas de clase en ingles |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro) |
| Formato de pesos | safetensors (tambien `.pth` original en el repo) |

## Arquitectura y entrenamiento

RetinaNet es un detector de un solo estadio con dos componentes principales: un backbone ResNet-101 con Feature Pyramid Network que extrae mapas de caracteristicas multiescala, y dos subredes acopladas (clasificacion y regresion de cajas) que predicen sobre anclas densas. La innovacion clave de RetinaNet es la focal loss, que reequilibra la contribucion de ejemplos positivos y negativos para mitigar el desbalance extremo del muestreo denso de anclas.

El entrenamiento se realizo sobre las 70.000 imagenes de entrenamiento de BDD100K durante 52.500 iteraciones con SGD (learning rate 0.01, momentum 0.9, weight decay 0.0001), decaimiento en los pasos 36.000 y 48.000 y 1.000 iteraciones de calentamiento, segun el estado del optimizador y del scheduler almacenado en el checkpoint. El tamano de batch no se conserva, pero se estima en 12 epocas con el valor por defecto de detectron2 (16). La inicializacion del backbone no esta registrada; las estadisticas de pixeles almacenadas coinciden con los pesos MSRA ImageNet ResNet-101 de detectron2. La configuracion se reconstruyo a partir de `COCO-Detection/retinanet_R_50_FPN_1x.yaml` del model zoo, adaptada a 10 clases y con profundidad de ResNet 101.

El preprocesado de entrada redimensiona el lado corto a 800 px y limita el lado largo a 1333 px (una imagen de 1280x720 pasa a 1333x750), en orden de canales BGR con media [103.53, 116.28, 123.675] y desviacion estandar [1.0, 1.0, 1.0]. En test se aplica un umbral de puntuacion de 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen.

## Capacidades

- Deteccion de objetos en imagenes individuales, carpetas de imagenes, archivos de video y flujo de webcam.
- Deteccion de 10 clases de trafico: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Salida en formato BDD100K mediante la opcion `--json`, con cajas, puntuaciones y etiquetas.
- Umbral de puntuacion configurable (`--score-thr`, por defecto 0.3).
- Funcionamiento en CPU (1,6 s/imagen con 8 hilos) y en GPU (0,05 s/imagen en RTX 4070 SUPER).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por computador.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la deteccion.

## Casos de uso

- Referencia academica en BDD100K: util como baseline contra el que comparar detectores modernos (YOLO, DETR, RT-DETR) sobre el mismo split de validacion, gracias a sus metricas oficiales publicadas y reproducibles.
- Auditoria de checkpoints antiguos: el espejo documenta el proceso de reconstruccion de configuracion y verificacion de pesos, lo que sirve como plantilla para reproducir otros modelos sin documentacion.
- Prototipado de sistemas ADAS: deteccion rapida de peatones, vehiculos y senales en video de conduccion para pruebas de concepto en investigacion, con 0,05 s/imagen en GPU consumer.
- Analisis de escenas nocturnas: el modelo fue entrenado con la diversidad de BDD100K, que incluye condiciones de dia, noche, lluvia y diferentes horas del dia, lo que permite evaluar su robustez en esos escenarios.
- Extraccion de estadisticas de trafico: procesamiento por lotes de grabaciones para contar vehiculos, peatones y senales mediante la salida JSON en formato BDD100K.
- Docencia en vision por computador: ejemplo completo de pipeline detectron2 con entorno fijado (Python 3.9, torch 1.10, CUDA 11.3), util para ensenar deteccion de objetos con anclas y focal loss.
- Verificacion de pipelines de inferencia: el script `infer.py` y las comprobaciones de coincidencia de cajas (1.935 de 1.992 a IoU >= 0.5) permiten validar implementaciones propias contra una referencia conocida.

## Benchmarks y rendimiento

Resultados declarados por los autores sobre el split de validacion de BDD100K (Box AP en porcentaje):

| Metrica | Valor |
|---|---|
| AP (mAP@50:95) | 29.8 |
| AP50 | 54.4 |
| AP75 | 27.9 |
| APs (objetos pequenos) | 11.5 |
| APm (objetos medianos) | 36.6 |
| APl (objetos grandes) | 52.8 |

AP por clase:

| Clase | AP |
|---|---|
| person | 30.6 |
| rider | 23.9 |
| car | 48.2 |
| bus | 46.4 |
| truck | 43.9 |
| bike | 24.6 |
| motor | 23.0 |
| traffic light | 21.8 |
| traffic sign | 35.4 |
| train | 0.0 |

Nota: la clase train obtiene 0.0 de AP, probablemente por su baja frecuencia en el split de validacion. El autor del espejo senala que las predicciones de test originales usan nombres de clase de mmdetection en orden incorrecto (senales como "train", camiones como "bus"); el script `infer.py` corrige los nombres.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 55,6 millones de parametros y entrada de hasta 1333x750, el consumo es moderado y cabe holgadamente en GPUs consumer con 8 GB o mas.
- GPU recomendadas: RTX 4070 SUPER (0,05 s/imagen medido por el autor), cualquier GPU NVIDIA con soporte CUDA 11.3 hasta la generacion RTX 40; A100 y H100 compatibles pero sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en cualquier GPU NVIDIA con al menos 8 GB de VRAM; el entorno fijado (CUDA 11.3, torch 1.10) limita la compatibilidad a GPUs hasta RTX 40.
- Opciones de despliegue: detectron2 0.6 con el entorno fijado del repo (`env/requirements-cu113.txt` o `env/requirements-cpu.txt`), script `infer.py` para imagen, carpeta, video o webcam. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,05 s/imagen en RTX 4070 SUPER (TF32 desactivado); 1,6 s/imagen en CPU con 8 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mAP BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetinaNet R101-FPN 1x (este) | 55,6 M | imagen, lado corto 800 px | 29.8 (AP) | BDD100K (no comercial) | Hugging Face, espejo |
| RetinaNet R50-FPN 1x (baseline BDD100K) | no disponible en la informacion | imagen | no disponible en la informacion | BDD100K | servidor original de Berkeley (deprecado) |
| Detectores modernos (YOLO, DETR, RT-DETR) sobre BDD100K | no disponible en la informacion | imagen | no disponible en la informacion | variable segun modelo | variable |

No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada; la comparativa con alternativas modernas queda como no disponible.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido sin autorizacion adicional.
- El checkpoint original no incluia configuracion, nombres de clase ni versiones; la reconstruccion es una inferencia del autor del espejo y podria contener discrepancias no detectadas.
- El tamano de batch del entrenamiento no se conserva y la inicializacion del backbone no esta registrada; solo se infiere por coincidencia de estadisticas de pixeles.
- La clase train obtiene AP 0.0 en validacion, por lo que el modelo no es fiable para esa categoria.
- Rendimiento bajo en objetos pequenos (APs 11.5) y en clases minoritarias como motor (23.0) y traffic light (21.8).
- Riesgo de falsos positivos y negativos en condiciones adversas (noche, lluvia, oclusiones), no cuantificado en la informacion disponible.
- El entorno fijado (Python 3.9, torch 1.10, detectron2 0.6) es fragil: detectron2 0.6 se rompe con Pillow 10 o numpy 2, y la build CUDA 11.3 no funciona en GPUs posteriores a RTX 40.
- El autor del espejo detecto que las predicciones de test originales usan nombres de clase incorrectos; cualquier uso de los archivos `original/` debe corregir ese mapeo.
- No se han documentado sesgos especificos del modelo mas alla de los inherentes al conjunto BDD100K (predominio de escenas de conduccion en Estados Unidos y diversidad geografica limitada).
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de detecciones espurias con puntuaciones bajas; se recomienda ajustar el umbral de puntuacion segun el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-detectron2-retinanet-r101-fpn-1x
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-detectron2-retinanet-r101-fpn-1x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Servidor original de Berkeley (checkpoints deprecados): http://128.32.162.150/bdd100k/models/deprecated/detection/
- Repositorio detectron2: https://github.com/facebookresearch/detectron2
- Web oficial de BDD100K: https://bdd-data.berkeley.edu/
- Paper BDD100K: Yu et al., "BDD100K: A Diverse Driving Dataset for Heterogeneous Multitask Learning" (arXiv:1805.04687)
- Paper RetinaNet: Lin et al., "Focal Loss for Dense Object Detection" (arXiv:1708.02002)
