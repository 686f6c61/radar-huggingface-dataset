# leeyunjai/easydetect-hub

## Resumen

easydetect hub es una colección de 546 modelos de visión por computador listos para ejecutar, distribuidos como archivos ONNX individuales y entrenados sobre 217 conjuntos de datos públicos. El autor es leeyunjai y la librería de referencia es easydetect, disponible en PyPI. El objetivo del proyecto es eliminar la fricción del despliegue: cada modelo es un único archivo `.onnx` que lleva incorporados los nombres de clase y el umbral de confianza, de modo que basta con instalar la librería (que arrastra ONNX Runtime y OpenVINO) para hacer inferencia sin PyTorch ni GPU.

La familia se organiza en tres tamaños de detector y una rama de clasificadores: ed-s en 320 px y 640 px (223 modelos cada uno), ed-l en 640 px (23 modelos) y ed-s 224 para clasificación de imagen (77 modelos). Los detectores ed-s son DETR en tiempo real de unos 10 millones de parámetros, sin NMS que ajustar, con latencias declaradas de 26 ms por imagen a 640 px en CPU Intel, 38 ms en NPU Intel vía OpenVINO y 318 ms en Raspberry Pi 4B a 320 px en 8 bits.

El interés actual del hub es su enfoque en el borde: cuantización INT8, soporte de OpenVINO y Raspberry Pi, cuatro tareas cubiertas (detección de cajas, segmentación con máscaras, keypoints y clasificación) y métricas publicadas por modelo sobre el conjunto de validación de su propio dataset. La base ed-s es Apache-2.0, mientras que cada modelo derivado hereda los términos de su dataset de origen, lo que exige revisión caso por caso antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR (detection transformer) en tiempo real, sin NMS; familia ed-s / ed-l; clasificadores ed-s 224 |
| Parametros totales | ed-s: ~10 M; ed-l: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | FP32 y INT8 (8 bits); archivos INT8 orientados a CPU, NPU y Raspberry Pi |
| Idiomas soportados | no disponible (modelo de visión, sin interfaz de texto) |
| Licencia | base ed-s Apache-2.0; cada modelo hereda los términos de su dataset (license: other, dataset-terms) |
| Formato de pesos | ONNX (un único archivo por modelo, con nombres de clase y umbral embebidos); checkpoints para fine-tuning en cada carpeta |
| Resolución de entrada | 320 px (ed-s), 640 px (ed-s y ed-l), 224 px (clasificadores) |
| Tareas | detección de objetos (209), segmentación con máscaras (11), keypoints (3), clasificación (77) |
| Número de modelos | 546 en total (223 ed-s 320, 223 ed-s 640, 23 ed-l 640, 77 clasificadores) |
| Datasets de origen | 217 conjuntos públicos en 13 categorías temáticas |
| Tamaño del repo | 73,4 GB |
| Runtime | ONNX Runtime y OpenVINO (instalados por `pip install easydetect`); PyTorch solo para fine-tuning |

## Arquitectura y entrenamiento

La familia se basa en DETR en tiempo real, un transformer de detección que predice conjuntos de cajas directamente sin supresión no máxima, lo que simplifica el postprocesado y el ajuste de umbrales en producción. Los modelos ed-s rondan los 10 millones de parámetros y se ofrecen en dos resoluciones, 320 px para dispositivos pequeños y 640 px para mayor precisión; ed-l opera a 640 px y está pensado para GPU, donde obtiene puntuaciones superiores a ed-s. Los clasificadores ed-s 224 completan la oferta para etiquetado de imagen completa.

El entrenamiento se realiza por dataset: cada carpeta del hub contiene un modelo especializado en un conjunto público concreto (COCO 2017, AP-10K, Oxford-IIIT Pet, subconjuntos de RF100, Global Wheat Head 2021, D-Fire, SwinePose, EverWatch, Recode waste, entre otros) y un checkpoint desde el que hacer fine-tuning. Cada modelo se evalúa sobre las imágenes de validación de su propio dataset siguiendo la metodología de COCO, incluida la versión de 8 bits, y las puntuaciones se publican en las tablas de cada página. La herramienta easydetect lab permite reentrenar sobre imágenes propias en el navegador, incluso sin conexión.

## Capacidades

- Detección de objetos con cajas delimitadoras en 209 modelos, cubriendo objetos generales, personas, seguridad y tráfico, animales, agricultura, ámbito submarino, aéreo, médico, documentos, industria y videojuegos.
- Segmentación de instancias con máscaras en 11 modelos (por ejemplo, COCO 2017 y Oxford-IIIT Pet).
- Estimación de keypoints en 3 modelos (COCO 2017, AP-10K y SwinePose).
- Clasificación de imagen completa en 77 modelos a 224 px.
- Inferencia sin PyTorch ni GPU: un solo archivo ONNX con nombres de clase y umbral incorporados.
- Ejecución en CPU, NPU Intel (OpenVINO) y Raspberry Pi, incluyendo variantes INT8.
- Procesamiento por lotes de imágenes, carpetas y vídeo desde la interfaz de línea de comandos de la librería.
- Salida estructurada con nombre, confianza y caja por detección, además de métodos para mostrar o guardar el resultado anotado.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de lenguaje: es exclusivamente un modelo de visión.

## Casos de uso

- Inspección agrícola en campo: los modelos entrenados sobre Global Wheat Head 2021 detectan espigas en imágenes de cultivo, y la variante INT8 a 320 px puede ejecutarse en una Raspberry Pi 4B alimentada por batería para conteos periódicos sin conectividad.
- Seguridad y detección de incendios: el modelo D-Fire identifica humo y llama en fotogramas de cámara; su latencia de decenas de milisegundos en CPU permite procesar vídeo en tiempo casi real en un equipo de vigilancia convencional.
- Control de calidad industrial: los modelos de la categoría de industria y electrónica localizan defectos o componentes en la línea de producción, y el formato ONNX único simplifica el despliegue en PCs industriales con OpenVINO.
- Análisis de imágenes médicas y microscopía: los detectores especializados de esa categoría permiten preetiquetar muestras y reducir el trabajo manual de anotación antes de una revisión por especialistas.
- Procesamiento de documentos y pantallas: detección de regiones de interés (tablas, bloques de texto, elementos de interfaz) como paso previo a un pipeline de OCR o de extracción de información.
- Monitorización de fauna y ganado: AP-10K y SwinePose aportan detección y keypoints de animales, útiles para estudios de comportamiento o para el seguimiento del estado del ganado en explotaciones.
- Clasificación rápida de residuos: los modelos de Recode waste etiquetan imágenes completas a 224 px para separar flujos de reciclaje en estaciones con hardware modesto.
- Prototipado y docencia: al no requerir GPU ni PyTorch, el hub sirve para demostrar visión por computador en portátiles y aulas, y easydetect lab permite pasar después a entrenar con datos propios.

## Benchmarks y rendimiento

La model card no publica tablas de benchmarks en la información disponible; indica que las puntuaciones de cada modelo, calculadas al estilo COCO sobre la validación de su dataset e incluyendo la versión de 8 bits, figuran en las tablas de cada página del hub, pero esos valores no se han proporcionado.

| Métrica | Valor |
|---|---|
| MMLU, HumanEval, GSM8K | no aplica (modelo de visión) |
| mAP por dataset | publicado en la página de cada modelo; no disponible en esta información |
| Latencia ed-s 640 px, CPU Intel | 26 ms por imagen |
| Latencia ed-s 640 px, NPU Intel (OpenVINO) | 38 ms por imagen |
| Latencia ed-s 320 px INT8, Raspberry Pi 4B | 318 ms por imagen |

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU o NPU; para ed-l en GPU no se especifica consumo de VRAM en la información disponible.
- CPU: cualquier procesador x86 moderno; ed-s a 640 px rinde a 26 ms por imagen en CPU Intel.
- NPU: Intel NPU vía OpenVINO, con 38 ms por imagen en ed-s a 640 px.
- Dispositivos de borde: Raspberry Pi 4B con ed-s a 320 px en INT8, a 318 ms por imagen.
- GPU: ed-l a 640 px está pensado para GPU, pero no se detallan modelos concretos ni cifras de VRAM.
- Despliegue: ONNX Runtime y OpenVINO a través de `pip install easydetect`; también es posible usar el archivo `.onnx` con otras herramientas compatibles con ONNX. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput: no disponible más allá de las latencias por imagen indicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Tareas | Licencia | Enfoque |
|---|---|---|---|---|---|
| easydetect hub (ed-s / ed-l) | ~10 M (ed-s); ed-l no disponible | 320 / 640 / 224 px | Detección, segmentación, keypoints, clasificación | Apache-2.0 la base; por dataset el resto | 546 modelos ONNX especializados, sin NMS, CPU y borde |
| YOLO (familia Ultralytics) | desde ~2 M hasta decenas de M según variante | 320-1280 px | Detección, segmentación, pose, clasificación | AGPL-3.0 o licencia comercial | Modelos generalistas con NMS; ecosistema amplio |
| RT-DETR | decenas de M según variante | 640 px | Detección | Apache-2.0 | Detector transformer en tiempo real sin NMS |
| DETR original | ~40 M | variable | Detección | Apache-2.0 | Transformer de detección con postprocesado simple |

La comparación cuantitativa de precisión con estas alternativas no está disponible en la información proporcionada; las cifras por dataset del hub se publican en cada página de modelo.

## Limitaciones y advertencias

- Cada modelo está especializado en un único dataset: no son detectores generalistas y su rendimiento fuera de la distribución de entrenamiento puede degradarse notablemente.
- No se han publicado datos de sesgo en la información disponible; al entrenar sobre datasets públicos concretos, los modelos heredan sus desequilibrios de clase, geografía y condiciones de captura.
- Riesgo de falsos positivos y negativos en imágenes con iluminación, oclusión o escalas distintas a las del dataset de origen; el umbral viene embebido en el archivo y debe revisarse por caso de uso.
- La licencia no es uniforme: la base ed-s es Apache-2.0, pero cada modelo sigue los términos de su dataset, por lo que es obligatorio comprobar la licencia concreta antes de un uso comercial y mantener la atribución.
- El repositorio ocupa 73,4 GB; conviene descargar solo las carpetas necesarias con el filtro `--include` de `hf download`.
- No hay soporte de texto ni de idiomas: no es un modelo multimodal ni de lenguaje, pese a compartir el término "modelo".
- El fine-tuning requiere PyTorch, aunque la inferencia no; easydetect lab cubre el reentrenamiento en el navegador.
- Las latencias publicadas corresponden a hardware concreto (CPU Intel, NPU Intel, Raspberry Pi 4B) y no deben extrapolarse sin medir en el equipo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/leeyunjai/easydetect-hub
- Demostración en navegador: https://themakerrobot.github.io/easydetect/
- PyPI: https://pypi.org/project/easydetect/
- GitHub: https://github.com/themakerrobot/easydetect
- easydetect lab (entrenamiento con datos propios): https://themakerrobot.github.io/easydetect-lab/
- Repositorio de easydetect lab: https://github.com/themakerrobot/easydetect-lab
- Licencia: https://huggingface.co/leeyunjai/easydetect-hub#licence
