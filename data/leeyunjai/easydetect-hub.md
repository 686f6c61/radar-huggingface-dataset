# leeyunjai/easydetect-hub

## Resumen

easydetect hub es un repositorio agregado de modelos de visión artificial listos para ejecutar, publicado por el autor leeyunjai (organización themakerrobot). No es un modelo único, sino una colección de 548 modelos ONNX entrenados sobre 218 conjuntos de datos públicos, que cubren cuatro tareas: detección de objetos (210 modelos), segmentación de instancias (11), detección de puntos clave (3) y clasificación de imagen (77). El propósito es ofrecer inferencia de visión en hardware modesto —CPU de portátil, NPU Intel o Raspberry Pi— sin necesidad de PyTorch ni GPU, con un único fichero `.onnx` que incluye los nombres de clase y el umbral dentro.

La familia de detectores se denomina ed-s y ed-l. El modelo base ed-s es un DETR en tiempo real de aproximadamente 10 millones de parámetros, sin NMS que ajustar, disponible a 320 y 640 píxeles de resolución de entrada; ed-l 640 es una variante mayor orientada a GPU con mayor precisión. La colección incluye también clasificadores ed-s 224. Los modelos se exportan a ONNX y se cuantizan a int8 para despliegue en dispositivos de borde.

El interés actual del repositorio radica en su enfoque de despliegue: un único fichero por modelo, ejecución en CPU con OpenVINO o ONNX Runtime, y métricas publicadas sobre las propias imágenes de validación de cada dataset evaluadas al estilo COCO, incluida la versión de 8 bits. La licencia es mixta: el modelo base ed-s es Apache-2.0, pero cada modelo concreto hereda los términos de su dataset de entrenamiento, por lo que debe revisarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR en tiempo real (ed-s, ed-l); sin NMS; exportación ONNX |
| Parametros totales | ~10 M (ed-s); ed-l no disponible con cifra exacta |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | int8 (8 bits); pesos ONNX flotantes e int8 |
| Idiomas soportados | no aplica (visión); etiquetas de clase en inglés |
| Licencia | mixta: base ed-s Apache-2.0; cada modelo según los términos de su dataset (dataset-terms) |
| Formato de pesos | ONNX (`.onnx`, un fichero por modelo con clases y umbral embebidos) |

## Arquitectura y entrenamiento

La arquitectura es un DETR (Detection Transformer) en tiempo real, denominado ed-s, con aproximadamente 10 millones de parámetros y sin supresión no máxima (NMS), lo que simplifica el postprocesado. Se ofrece en dos resoluciones de entrada, 320 y 640 píxeles, y existe una variante mayor ed-l 640 para GPU. Los clasificadores ed-s 224 operan a 224 píxeles. Todos los modelos se exportan a ONNX y se cuantizan a int8 para su ejecución en CPU, NPU Intel (vía OpenVINO) y Raspberry Pi.

El entrenamiento se realiza por separado sobre cada uno de los 218 conjuntos de datos públicos (COCO 2017, AP-10K, Oxford-IIIT Pet, Quick Draw!, subconjuntos de RF100, Global Wheat Head 2021, D-Fire, SwinePose, entre otros). Cada modelo se evalúa sobre las imágenes de validación de su propio dataset con la métrica de COCO, incluida la versión de 8 bits. El repositorio incluye los checkpoints para reentrenar y la herramienta easydetect lab para entrenar con datos propios en el navegador, incluso sin conexión. No se detalla en la información disponible el número de tokens ni la composición exacta de los datasets más allá de su procedencia pública.

## Capacidades

- Detección de objetos con cajas delimitadoras en 210 modelos sobre 218 datasets.
- Segmentación de instancias con máscaras en 11 modelos (por ejemplo, COCO 2017 y Oxford-IIIT Pet).
- Detección de puntos clave en 3 modelos (pose), incluyendo COCO y AP-10K.
- Clasificación de imagen en 77 modelos ed-s 224 (por ejemplo, Quick, Draw! 100).
- Detección sobre dibujos a mano alzada: el modelo Quick, Draw! 100 identifica trazos en tiempo real y el detector Quick, Draw! localiza y nombra varios objetos dibujados en un mismo lienzo.
- Inferencia en CPU, NPU Intel y Raspberry Pi sin PyTorch ni GPU.
- Ejecución con un único fichero ONNX que embebe nombres de clase y umbral.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o texto.

## Casos de uso

- Detección de objetos en dispositivos de borde: desplegar ed-s 320 en una Raspberry Pi 4B (318 ms por imagen en int8) para contar o localizar objetos en tiempo real en entornos sin GPU.
- Inspección agrícola: usar los modelos entrenados sobre Global Wheat Head 2021 para detectar espigas de trigo en imágenes de campo y estimar densidad de cultivo.
- Seguridad y detección de incendios: emplear el modelo D-Fire para localizar humo y llama en imágenes de vigilancia, con inferencia en CPU de bajo consumo.
- Reconocimiento de residuos y reciclaje: aplicar el modelo Recode waste (RF100) para clasificar y localizar residuos en flujos de separación automatizada.
- Monitorización de ganado: utilizar SwinePose para detección de pose de cerdos en granjas, con puntos clave que permiten analizar posturas y comportamiento animal.
- Educación y demostraciones interactivas: el clasificador Quick, Draw! 100 permite reconocer dibujos infantiles en el navegador a medida que se trazan, útil en aulas o aplicaciones didácticas.
- Análisis de documentos y pantallas: los modelos de la categoría documentos y pantallas permiten detectar y clasificar elementos de interfaz o regiones de documentos en pipelines de digitalización.
- Segmentación en imágenes médicas o de microscopía: los modelos de la categoría correspondiente permiten obtener máscaras de instancias en imágenes de laboratorio con hardware modesto.

## Benchmarks y rendimiento

| Modelo / tarea | Métrica | Resultado |
|---|---|---|
| ed-s 640, Intel CPU | Latencia por imagen a 640 px | 26 ms |
| ed-s 640, Intel NPU (OpenVINO) | Latencia por imagen a 640 px | 38 ms |
| ed-s 320, Raspberry Pi 4B (int8) | Latencia por imagen a 320 px | 318 ms |
| Precisión por dataset (COCO-style) | Publicada por modelo, incluida versión int8 | en las tablas del repositorio, no reproducidas aquí |

No se han publicado en la información disponible resultados numéricos de benchmarks como MMLU, HumanEval o GSM8K, que no aplican a un modelo de visión. Las cifras de precisión por dataset están en las tablas del repositorio y en la página de cada modelo.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; para ed-s (~10 M parámetros) el modelo int8 ocupa del orden de decenas de MB, por lo que cabe en memoria de sistemas embebidos.
- GPU recomendadas: no requiere GPU; ed-l 640 está pensado para GPU cuando se busca mayor precisión.
- Cabe en GPU de consumo: sí, cualquier GPU moderna puede ejecutar los modelos ONNX; también en CPU de portátil, NPU Intel y Raspberry Pi 4B.
- Opciones de despliegue: ONNX Runtime y OpenVINO (incluidos con `pip install easydetect`); ejecución en navegador; entrenamiento con easydetect lab.
- Latencia y throughput: 26 ms/imagen en CPU Intel a 640 px; 38 ms en NPU Intel; 318 ms en Raspberry Pi 4B a 320 px en int8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| easydetect ed-s | ~10 M | 320/640 px | Apache-2.0 (base); por dataset en cada modelo | Hugging Face, PyPI, GitHub |
| DETR estándar | ~41 M (ResNet-50) | 800 px | Apache-2.0 | Hugging Face, torchvision |
| YOLO (familia) | variable, desde ~2 M | 320-1280 px | GPL/AGPL según versión | Ultralytics, ONNX |
| RT-DETR | ~20-32 M | 640 px | Apache-2.0 | Hugging Face, PaddlePaddle |

La comparación con DETR, YOLO y RT-DETR se ofrece como referencia de categoría; no se dispone en la información proporcionada de métricas comunes que permitan una comparación numérica directa.

## Limitaciones y advertencias

- Cada modelo está entrenado sobre un dataset concreto; su precisión fuera de la distribución de ese dataset puede degradarse notablemente.
- La licencia es mixta: el modelo base ed-s es Apache-2.0, pero cada modelo concreto sigue los términos de su dataset de origen; es obligatorio revisarlos antes de un uso comercial.
- Al ser modelos de visión, no procesan texto ni mantienen conversaciones; las etiquetas de clase están en inglés.
- Riesgo de falsos positivos y negativos inherente a la detección de objetos, especialmente en imágenes con oclusiones, baja resolución o condiciones de iluminación adversas.
- La cuantización int8 reduce la precisión respecto a los pesos flotantes; debe validarse en el caso de uso concreto.
- No se documentan sesgos específicos por dataset en la información disponible; conviene auditar cada modelo según su dominio de aplicación.
- El repositorio ocupa 73,9 GB; descargar la colección completa requiere espacio de almacenamiento considerable.

## Enlaces

- Hugging Face: https://huggingface.co/leeyunjai/easydetect-hub
- Demo en el navegador: https://themakerrobot.github.io/easydetect/
- Space: https://huggingface.co/spaces/leeyunjai/easydetect
- PyPI: https://pypi.org/project/easydetect/
- GitHub: https://github.com/themakerrobot/easydetect
- easydetect lab (entrenamiento): https://themakerrobot.github.io/easydetect-lab/
- Probar Quick, Draw! 100: https://themakerrobot.github.io/easydetect/try.html#quickdraw-100/ed-s-224-cls
- Probar Quick, Draw! detector: https://themakerrobot.github.io/easydetect/try.html#quickdraw-det/ed-s-640
- Términos de licencia: https://huggingface.co/leeyunjai/easydetect-hub#licence
