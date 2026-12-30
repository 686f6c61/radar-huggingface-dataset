# LibreYOLO/LibreYOLO26s

## Resumen

LibreYOLO26s es un detector de objetos en tiempo real de la familia LibreYOLO26, desarrollado por el proyecto LibreYOLO. Es el modelo de tamano "small" de la gama y esta entrenado para localizar y clasificar las 80 clases del dataset COCO con una entrada de 640 x 640 pixeles. Se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones copyleft.

El modelo parte de un backbone HGNetv2 inicializado con el checkpoint de Objects365 v2 de D-FINE (que a su vez proviene de pesos ImageNet de PaddleClas), fue preentrenado en Objects365 v2 como `LibreYOLO26s-obj365` y despues afinado en COCO. Con 9,18 millones de parametros y 27,5 GFLOPs, alcanza 50,7 mAP box 50:95 en COCO val2017 y 3,78 ms por imagen en una GPU T4.

Su relevancia actual radica en que ofrece una alternativa abierta (Apache 2.0) a los detectores YOLO de referencia, con pesos y metodologia publicados en repositorios de GitHub, y con un rendimiento declarado en el benchmark de ajuste fino RF100-VL de 59,7 mAP, superior al de otros YOLO populares del mismo tamano segun el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa con backbone HGNetv2 (familia LibreYOLO26) |
| Parametros totales | 9,18 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); entrada de 640 x 640 pixeles |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (cargado mediante la libreria `libreyolo`) |

Datos adicionales: 27,5 GFLOPs, 80 clases COCO, pipeline `object-detection`, libreria `libreyolo` (disponible desde la version 1.10.0).

## Arquitectura y entrenamiento

LibreYOLO26s es un detector de una etapa basado en un backbone HGNetv2. El entrenamiento se realizo en tres fases segun la model card: (1) el backbone HGNetv2 parte del checkpoint de Objects365 de D-FINE (`dfine_m_obj365.pth`), que a su vez se inicializo con pesos ImageNet de PaddleClas; (2) se entreno el detector completo sobre Objects365 v2, dando lugar al modelo `LibreYOLO26s-obj365`; (3) el modelo final se obtiene por ajuste fino (finetune) de ese checkpoint sobre COCO, que es el modelo publicado aqui. La model card se interrumpe en el tercer paso, por lo que no se detalla el numero de tokens, imagenes, epocas ni si se emplearon tecnicas de RLHF/DPO (no aplicables en deteccion).

No se documentan en la informacion disponible innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal; el metodo completo (entrenamiento, evaluacion y ajuste fino) se remite al repositorio del paper de LibreYOLO26. La familia completa cubre tareas de deteccion, segmentacion, pose, orientacion (OBB) y clasificacion, en cinco tamanos (n, s, m, l, xl).

## Capacidades

- Deteccion de objetos en tiempo real sobre las 80 clases de COCO.
- Localizacion con cajas delimitadoras (box mAP) a resolucion de entrada 640 x 640.
- Inferencia de baja latencia: 3,78 ms por imagen en NVIDIA T4.
- Capacidad de ajuste fino sobre datasets propios (benchmark RF100-VL con 59,7 mAP).
- Modelo ligero (9,18 M de parametros) apto para despliegue en dispositivos con recursos limitados.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling ni agentes: es exclusivamente un modelo de vision por computador para deteccion.
- No se documentan capacidades multilingues ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Vigilancia y analitica de video en tiempo real: el modelo procesa fotogramas a 640 x 640 con 3,78 ms de latencia en T4, lo que permite analizar flujos de video a decenas de FPS por GPU para conteo de personas, vehiculos o deteccion de intrusiones.
- Automatizacion de inventario y comercio minorista: deteccion de productos en estanterias o cintas transportadoras usando las clases COCO (botellas, bolsos, libros, etc.) o tras ajuste fino en un dataset propio.
- Sistemas de asistencia a la conduccion: deteccion de peatones, vehiculos, semaforos y senales de trafico (clases COCO) como modulo de percepcion en prototipos con una GPU de gama media.
- Control de calidad industrial: ajuste fino del modelo sobre imagenes de linea de produccion (el autor reporta 59,7 mAP en RF100-VL) para detectar defectos o piezas mal colocadas.
- Analisis de imagenes aereas o satelitales: con las clases COCO (aviones, barcos, coches) o mediante finetune para deteccion de infraestructuras y cambios en el terreno.
- Robotica y drones: modelo de 9,18 M de parametros y 27,5 GFLOPs adecuado para ejecucion en plataformas embebidas con GPU o aceleradores de borde.
- Modulo de preprocesado para pipelines multimodales: generar cajas y recortes de objetos que alimenten etapas posteriores de descripcion o clasificacion mas pesadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados) en COCO val2017:

| Modelo | Box mAP 50:95 | Parametros (M) | FLOPs (G) | Latencia T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n | 41,8 | 3,38 | 8,7 | 1,80 |
| LibreYOLO26s | 50,69 (50,7) | 9,18 | 27,5 | 3,78 |
| LibreYOLO26m | 52,4 | 12,37 | 38,7 | 4,70 |
| LibreYOLO26l | 56,0 | 31,39 | 95,1 | 8,54 |
| LibreYOLO26xl | 57,7 | 55,18 | 173,8 | 14,00 |

Otros resultados declarados por el autor para LibreYOLO26s en tareas derivadas de la familia:

| Tarea (variante) | Metrica | Valor |
|---|---|---:|
| Segmentacion (`LibreYOLO26s-seg`) | mask mAP | 43,5 |
| Pose (`LibreYOLO26s-pose`) | keypoint mAP | 66,3 |
| Orientacion (`LibreYOLO26s-obb`) | rotated mAP | 40,1 |
| Clasificacion (`LibreYOLO26s-cls`) | top-1 | 75,4 |
| Objects365 (`LibreYOLO26s-obj365`) | mAP | 30,8 |
| Ajuste fino (RF100-VL) | mAP medio | 59,7 |

No se han publicado en la informacion disponible resultados frente a detectores de terceros (por ejemplo, familias YOLOv8/YOLO11 o D-FINE), salvo la afirmacion cualitativa del autor de que el rendimiento en RF100-VL es superior al de otros YOLO populares del mismo tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 9,18 M de parametros en precision FP32 los pesos ocupan aproximadamente 37 MB, por lo que la inferencia en FP32/FP16 consume muy poca memoria (tipicamente menos de 1 GB incluyendo buffers de activacion a 640 x 640).
- GPU recomendadas: T4 (referencia del autor con 3,78 ms por imagen); por tamano y numero de FLOPs, tambien es adecuado en RTX 3060/4060, RTX 4090, A10, A100 o H100, sin cifras de latencia publicadas para estas GPU.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer con al menos 1-2 GB de VRAM libres (restriccion orientativa, no publicada).
- Opciones de despliegue: la model card solo documenta la libreria `libreyolo` (`pip install -U libreyolo`, carga con `LibreYOLO("LibreYOLO26s.pt")`). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI (no disponibles para un modelo de deteccion como este). Existe un notebook de inicio rapido en Google Colab.
- Latencia y throughput: 3,78 ms por imagen en T4 (equivalente teorico de unos 264 FPS sin tener en cuenta el preprocesado); no se publica throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros (M) | FLOPs (G) | Box mAP COCO val2017 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| LibreYOLO26s | 9,18 | 27,5 | 50,7 | Apache 2.0 | Hugging Face (`LibreYOLO/LibreYOLO26s`) |
| LibreYOLO26m | 12,37 | 38,7 | 52,4 | Apache 2.0 | Hugging Face (`LibreYOLO/LibreYOLO26m`) |
| LibreYOLO26n | 3,38 | 8,7 | 41,8 | Apache 2.0 | Hugging Face (`LibreYOLO/LibreYOLO26n`) |
| Detectores YOLO populares del mismo tamano | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |

La model card afirma que LibreYOLO26s obtiene 59,7 mAP en RF100-VL, "superior a otros YOLO populares del mismo tamano", pero no aporta los valores concretos de esos modelos. No hay en la informacion disponible datos numericos de terceros (YOLOv8s, YOLO11s, D-FINE-S, RT-DETR) para una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al entrenarse sobre COCO y Objects365, hereda la distribucion y los sesgos de esas anotaciones.
- Riesgo de alucinacion: en deteccion se manifiesta como falsos positivos o cajas mal localizadas, especialmente en clases poco representadas o escenas con oclusiones. No hay tasas de error publicadas por clase.
- Limitaciones de dominio: el modelo base esta entrenado para 80 clases COCO; para otros objetos es necesario ajuste fino. No se documenta robustez ante condiciones adversas (iluminacion, clima, baja resolucion).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias. Verificar las licencias de los checkpoints ascendentes (D-FINE y PaddleClas) si se redistribuyen derivados.
- Caveats para produccion: los resultados del model-index no estan verificados (`verified: false`); el tamano del repositorio indica 0,0 GB, por lo que los pesos reales se descargan en el primer uso; la model card se corta en la seccion de datos de entrenamiento (falta el tercer paso completo y cualquier detalle de hiperparametros); no se documenta la cuantizacion ni formatos como ONNX o TensorRT, lo que puede afectar al despliegue en produccion; el modelo carece completamente de capacidades linguisticas.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26s
- Modelo base (Objects365): https://huggingface.co/LibreYOLO/LibreYOLO26s-obj365
- Repositorio GitHub principal: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de modelos en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelos relacionados: https://huggingface.co/LibreYOLO/LibreYOLO26n , https://huggingface.co/LibreYOLO/LibreYOLO26m , https://huggingface.co/LibreYOLO/LibreYOLO26l , https://huggingface.co/LibreYOLO/LibreYOLO26xl
- Variantes de tarea para el tamano s: https://huggingface.co/LibreYOLO/LibreYOLO26s-seg , https://huggingface.co/LibreYOLO/LibreYOLO26s-pose , https://huggingface.co/LibreYOLO/LibreYOLO26s-obb , https://huggingface.co/LibreYOLO/LibreYOLO26s-cls
- Checkpoint de D-FINE en Objects365: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
- Benchmark RF100-VL: https://rf100-vl.org
- Dataset COCO: https://huggingface.co/datasets/detection-datasets/coco
