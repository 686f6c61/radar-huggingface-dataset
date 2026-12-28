# leeyunjai/easydetect-hub

## Resumen

easydetect hub es una coleccion de 738 modelos de vision por computador en formato ONNX distribuidos como un unico repositorio, desarrollada por el usuario leeyunjai. Cubre cuatro tareas de vision (deteccion de objetos, segmentacion, keypoint detection y clasificacion de imagen) sobre 219 conjuntos de datos publicos, empaquetando cada modelo en un solo archivo `.onnx` con los nombres de clase y los umbrales embebidos.

El nucleo tecnico es `ed-s`, un DETR en tiempo real de aproximadamente 10 millones de parametros y sin NMS que se ejecuta en CPU de portatil, NPU de Intel o Raspberry Pi 4B, con variantes `ed-s` a 320 px y 640 px y `ed-l` a 640 px para GPU. La propuesta es despliegue en edge sin PyTorch ni GPU: 26 ms por imagen a 640 px en CPU Intel, 38 ms en NPU Intel (OpenVINO) y 318 ms en Raspberry Pi 4B a 320 px en 8 bits.

Es relevante porque agrupa 211 detectores, 11 modelos con mascaras, 3 con keypoints y 77 clasificadores en un repositorio de 143,9 GB, con checkpoints listos para fine-tuning y un entorno de entrenamiento en navegador (easydetect lab). La licencia base es Apache-2.0, pero cada modelo hereda los terminos de su dataset de origen, lo que exige revision caso por caso antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR en tiempo real (familia `ed-s` y `ed-l`), sin NMS; exportada a ONNX |
| Parametros totales | Aproximadamente 10 M en `ed-s`; `ed-l` no disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision); resoluciones de entrada 224 px, 320 px y 640 px |
| Tipos de cuantizacion | FP32 e INT8 (8 bits) |
| Idiomas soportados | No disponible (modelo de vision, sin componente linguistico) |
| Licencia | Base Apache-2.0 (`ed-s`); cada modelo sigue los terminos de su dataset (`license: other`, `dataset-terms`) |
| Formato de pesos | ONNX (un unico archivo `.onnx` con clases y umbrales embebidos); checkpoints PyTorch para fine-tuning |
| Tareas cubiertas | object-detection, image-classification, image-segmentation, keypoint-detection |
| Numero de modelos | 738 (211 detectores, 11 con mascaras, 3 con keypoints, 77 clasificadores; conteos por variante: ed-s 320: 225, ed-s 640: 225, ed-l 640: 210, ed-s 224 clasificadores: 77, ed-l 224 clasificadores: 1) |
| Datasets | 219 conjuntos publicos en 13 categorias tematicas |
| Runtime | ONNX Runtime y OpenVINO (`pip install easydetect`); inferencia marcada como `inference: false` en la model card |
| Tamano del repositorio | 143,9 GB |
| Descargas | 1084 |

## Arquitectura y entrenamiento

Los modelos pertenecen a la familia DETR en tiempo real (RT-DETR-like) bajo la denominacion `ed-s` y `ed-l`. La caracteristica principal es la ausencia de NMS: el detector produce conjuntos de cajas directamente, lo que simplifica el postprocesado y reduce la variabilidad de latencia. Las variantes se diferencian por resolucion de entrada (224 px para clasificacion, 320 px y 640 px para deteccion) y por tamano (small y large). `ed-s` ronda los 10 millones de parametros.

Cada modelo se exporta a ONNX con los nombres de clase y los umbrales de confianza embebidos en el propio archivo, de modo que el codigo de inferencia se reduce a una llamada del tipo `Detector("modelo.onnx")("imagen.jpg")`. Se ofrecen pesos en FP32 e INT8; las versiones de 8 bits estan pensadas para Raspberry Pi y dispositivos de baja potencia. Los detalles de entrenamiento (numero de tokens o imagenes, composicion exacta del dataset, uso de tecnicas de ajuste como RLHF o DPO, que no aplican a un modelo de vision) no estan disponibles en la informacion proporcionada.

La evaluacion se realiza sobre las imagenes de validacion de cada dataset de origen con la metodologia de COCO, incluyendo la version INT8 de cada modelo. Los resultados por modelo se publican en las tablas de la model card y en la pagina individual de cada carpeta. El proyecto incluye checkpoints para fine-tuning y una herramienta de entrenamiento en navegador, easydetect lab, que funciona tambien sin conexion.

## Capacidades

- Deteccion de objetos con cajas delimitadoras en 211 modelos, uno por dataset.
- Segmentacion de instancias con mascaras en 11 modelos.
- Deteccion de keypoints (pose) en 3 modelos, incluyendo SwinePose y AP-10K.
- Clasificacion de imagen en 77 modelos `ed-s` a 224 px y 1 modelo `ed-l` a 224 px.
- Ejecucion sin PyTorch ni GPU sobre ONNX Runtime y OpenVINO, con soporte para CPU, NPU Intel y Raspberry Pi.
- Cuantizacion INT8 lista para usar en dispositivos edge.
- Reconocimiento de dibujos a mano alzada: Quick, Draw! 100 (clasificacion y deteccion con multiples objetos en un mismo lienzo) y versiones ampliadas a 345 clases.
- Fine-tuning sobre datos propios a partir de los checkpoints incluidos en cada carpeta.
- Entrenamiento e inferencia en navegador mediante easydetect lab.
- Cobertura tematica en 13 categorias: objetos generales, objetos cotidianos, personas, seguridad y trafico, animales y entorno, agricultura y plantas, submarino, aereo y terrestre, medico y microscopia, documentos y pantallas, industria y electronica, juegos y video, y otros.
- No dispone de generacion de texto, razonamiento linguistico, tool calling ni capacidades multimodales fuera de la vision.

## Casos de uso

- Control de calidad en linea de produccion: un detector `ed-s` a 320 px en INT8 sobre una NPU Intel puede inspeccionar piezas a 38 ms por imagen sin GPU dedicada, integrándose en una linea industrial con CPU o hardware embebido.
- Agricultura de precision en campo: el modelo Global Wheat Head 2021 (`gwhd`) detecta espigas de trigo en imagenes de dron o camara montada, util para estimar densidad de cultivo en parcelas.
- Vigilancia de incendios: el modelo D-Fire detecta llama y humo en imagenes de camaras fijas, desplegable en Raspberry Pi 4B a 320 px en 8 bits con latencia de 318 ms.
- Analisis de fauna y ganaderia: SwinePose permite estimar la postura de cerdos mediante keypoints, aplicable a monitorizacion de bienestar animal con camaras de bajo coste.
- Clasificacion de residuos para reciclaje: los modelos Recode waste (deteccion y clasificacion) permiten separar residuos en cintas transportadoras o en aplicaciones moviles.
- Vision para robotica educativa: Quick, Draw! 100 clasifica y detecta dibujos en tiempo real en el navegador, util para talleres y prototipos de interaccion sin dependencias de GPU.
- Analisis de imagenes medicas y de microscopia: los modelos de la categoria medica permiten precribado en equipos de consultorio con CPU, siempre con validacion clinica adicional.
- Procesado de documentos y pantallas: deteccion de regiones y clasificacion de contenido en capturas y escaneos para pipelines de digitalizacion.
- Inspeccion aerea y terrestre: modelos de las categorias aerea y de seguridad y trafico para conteo de vehiculos o deteccion de elementos en imagenes de satelite y dron.
- Fine-tuning sobre datos propios: partir del checkpoint de un dataset cercano (por ejemplo, poker-cards o chess-pieces de RF100) para adaptar un detector a un caso industrial con pocas imagenes etiquetadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que cada modelo se evalua sobre las imagenes de validacion de su propio dataset con la metodologia de COCO, incluidas las versiones INT8, y que las cifras figuran en las tablas de la model card y en la pagina de cada carpeta, pero no se incluyen valores numericos en la informacion proporcionada.

Datos de latencia publicados en la model card para `ed-s`:

| Escenario | Resolucion | Precision | Latencia |
|---|---|---|---|
| CPU Intel | 640 px | no especificada | 26 ms por imagen |
| NPU Intel (OpenVINO) | 640 px | no especificada | 38 ms por imagen |
| Raspberry Pi 4B | 320 px | 8 bits | 318 ms por imagen |

## Requisitos de hardware

- VRAM estimada: no aplica para las variantes ONNX, que se ejecutan en CPU. Para `ed-s` (aproximadamente 10 M de parametros) el peso en FP32 ronda las decenas de MB; `ed-l` no tiene cifra disponible. El repositorio completo ocupa 143,9 GB en disco.
- GPU recomendadas: `ed-l` a 640 px esta pensado para GPU, segun la model card, sin modelo concreto especificado. Para `ed-s` no es necesaria GPU.
- Consumer GPU: `ed-s` cabe en cualquier CPU moderna; `ed-l` puede ejecutarse en GPU de consumo, aunque no se detallan requisitos minimos.
- Aceleradores edge: NPU Intel via OpenVINO y Raspberry Pi 4B con modelos INT8 a 320 px.
- Opciones de despliegue: paquete `easydetect` sobre ONNX Runtime y OpenVINO; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo. Existe demo en Hugging Face Spaces y inferencia en navegador.
- Latencia y throughput: 26 ms en CPU Intel a 640 px, 38 ms en NPU Intel a 640 px y 318 ms en Raspberry Pi 4B a 320 px en 8 bits para `ed-s`. El throughput no se publica de forma explicita.
- Dependencias: solo ONNX Runtime y OpenVINO para inferencia; PyTorch unicamente para fine-tuning.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| easydetect hub (`ed-s` / `ed-l`) | ~10 M en `ed-s`; `ed-l` no disponible | 224, 320 y 640 px; 738 modelos y 219 datasets | ONNX (FP32 e INT8) | Base Apache-2.0; cada modelo con los terminos de su dataset | Hugging Face, PyPI, GitHub, Space y demo web |
| YOLOv8 / YOLO11 (Ultralytics) | Desde ~2,6 M hasta ~56 M | 320 a 1280 px; clases COCO y datasets propios | PyTorch, ONNX, TensorRT, OpenVINO | AGPL-3.0 o licencia comercial | Ultralytics Hub, GitHub, PyPI |
| RT-DETR (PaddleDetection / Lyuwenyu) | ~20 M (R18) a ~76 M (R101) | 640 px; esencialmente COCO | PyTorch, ONNX, Paddle | Apache-2.0 | GitHub, PaddleDetection |
| DETR original (Facebook) | ~41 M (ResNet-50) | 800 px; COCO | PyTorch | Apache-2.0 | GitHub, Hugging Face |

La diferencia principal de easydetect hub frente a YOLO y RT-DETR es la cobertura: no es un modelo unico sino un catalogo de modelos especializados por dataset, con pesos INT8 listos y ejecucion sin PyTorch. Frente a DETR original, apuesta por variantes compactas de tiempo real sin NMS.

## Limitaciones y advertencias

- Licencia: la base `ed-s` es Apache-2.0, pero cada modelo hereda los terminos del dataset con el que fue entrenado (`license: other`, `dataset-terms`). Es obligatorio revisar la licencia de cada dataset antes de cualquier uso comercial y mantener la atribucion.
- El repositorio tiene 143,9 GB; descargar el conjunto completo es inviable en muchos entornos. Conviene descargar solo las carpetas necesarias mediante descarga selectiva de archivos.
- La model card marca `inference: false` en el YAML del repositorio; la inferencia se realiza con el paquete `easydetect` y runtimes ONNX Runtime u OpenVINO, no con la API estandar de Transformers.
- Cada modelo esta especializado en un dataset concreto y no generaliza fuera de sus clases; no es un detector abierto de proposito general.
- No se publican datos de sesgo, robustez ante imagenes degradadas ni evaluacion en dominios distintos al de entrenamiento.
- Los modelos medicos y de microscopia requieren validacion clinica adicional; no deben usarse como unico criterio diagnostico.
- El rendimiento de las variantes INT8 depende del dataset y del hardware; las cifras de latencia publicadas corresponden a `ed-s` y no se desglosan por cuantizacion y resolucion.
- No hay datos sobre idiomas porque no existe componente linguistico; las etiquetas de clase estan en el archivo ONNX y su idioma no se especifica.
- La informacion de parametros y arquitectura de `ed-l` no esta disponible, lo que dificulta estimar sus requisitos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leeyunjai/easydetect-hub
- Pagina de licencia: https://huggingface.co/leeyunjai/easydetect-hub#licence
- Demo en navegador: https://themakerrobot.github.io/easydetect/
- Space de Hugging Face: https://huggingface.co/spaces/leeyunjai/easydetect
- Paquete PyPI: https://pypi.org/project/easydetect/
- Repositorio GitHub: https://github.com/themakerrobot/easydetect
- Herramienta de entrenamiento (easydetect lab): https://themakerrobot.github.io/easydetect-lab/
- Demo Quick, Draw! clasificacion: https://themakerrobot.github.io/easydetect/try.html#quickdraw-100/ed-s-224-cls
- Demo Quick, Draw! deteccion: https://themakerrobot.github.io/easydetect/try.html#quickdraw-det-100/ed-s-640
- Imagen de ejemplo del widget: https://huggingface.co/datasets/mishig/sample_images/resolve/main/savanna.jpg
