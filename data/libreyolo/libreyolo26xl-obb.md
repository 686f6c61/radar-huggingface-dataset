# LibreYOLO/LibreYOLO26xl-obb

## Resumen

LibreYOLO26xl-obb es un detector de objetos orientados (oriented object detection, OBB) de la familia LibreYOLO26, desarrollado por el proyecto LibreYOLO. Es la variante de mayor tamaño ("xl") del modelo LibreYOLO26, afinada sobre el detector base LibreYOLO/LibreYOLO26xl para localizar las 15 clases del conjunto DOTA-v1.0 con cajas delimitadoras rotadas. Su entrada de imagen es de 1024 x 1024 píxeles.

El modelo resuelve el problema de la detección en imágenes aéreas y de satélite, donde los objetos aparecen con orientaciones arbitrarias y las cajas alineadas a los ejes producen solapamiento y mala localización. Con 55,99 millones de parámetros y 454,3 GFLOPs, alcanza un rotated mAP 50:95 de 43,3 sobre DOTA-v1.0 val, lo que lo convierte en el modelo más preciso de la serie LibreYOLO26-obb.

Su relevancia radica en que combina precisión de detección orientada con un modelo de licencia Apache 2.0 y pesos de fácil acceso (225,3 MB en formato `.pt`), integrándose con la librería `libreyolo` (a partir de la versión 1.10.0). Es una opción open source directa para pipelines de visión por computador en aplicaciones geoespaciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector tipo YOLO basado en backbone HGNetv2 (hereda inicialización de D-FINE); no se detalla la arquitectura interna completa en la información disponible |
| Parametros totales | 55,99 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión por computador); resolución de entrada fija de 1024 x 1024 píxeles |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de detección visual; las etiquetas de clase no son idioma en el sentido de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch), 225,3 MB en el archivo `LibreYOLO26xl-obb.pt`; SHA-256 `fbc179643290ecbe6d4e1ade66c05139389a9737c8da20299e4c47c5a9923607` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia LibreYOLO26, que emplea un backbone HGNetv2 inicializado a partir del checkpoint de D-FINE entrenado en Objects365 (`dfine_x_obj365.pth`), el cual a su vez partió de pesos de PaddleClas entrenados en ImageNet. La arquitectura completa del detector (cabezas, nec) no se detalla en la información disponible, pero el pipeline de entrenamiento en cuatro etapas está documentado: (1) backbone HGNetv2 desde D-FINE/Objects365; (2) entrenamiento del detector completo sobre Objects365 v2, que produce LibreYOLO26xl-obj365; (3) afinado sobre COCO train2017, que produce LibreYOLO26xl; y (4) afinado de ese detector para detección orientada sobre DOTA-v1.0, que produce este modelo.

No se ha informado sobre el número de tokens (en el sentido de imágenes o muestras de entrenamiento), la composición detallada del dataset más allá de las fuentes citadas (Objects365 v2, COCO train2017, DOTA-v1.0), ni sobre técnicas de RLHF/DPO, decodificación especulativa u otras innovaciones técnicas en la información disponible.

## Capacidades

- Detección de objetos orientados con cajas delimitadoras rotadas (oriented bounding boxes) sobre las 15 clases de DOTA-v1.0.
- Procesamiento de imágenes de entrada a resolución fija de 1024 x 1024 píxeles.
- Detección en tiempo real: el modelo se etiqueta como "real-time" y se reporta latencia de 32,73 ms en una GPU NVIDIA T4.
- Soporte de 15 clases de DOTA-v1.0 (la lista concreta de clases no se detalla en la información disponible).
- Inferencia mediante la librería `libreyolo` (`from libreyolo import LibreYOLO; model = LibreYOLO("LibreYOLO26xl-obb.pt")`).
- Guardado de resultados de detección (`save=True`).
- No se reportan capacidades de generación de texto, tool calling, agentes, multilingüismo, modalidad de audio ni visión fuera de la detección de objetos.

## Casos de uso

- **Detección en imagen aérea y de satélite**: el modelo está afinado específicamente sobre DOTA-v1.0, un dataset de imágenes aéreas, y produce cajas rotadas; se usaría para localizar aviones, barcos, vehículos y otras clases DOTA con orientación arbitraria en ortoimágenes.
- **Análisis de puertos y tráfico marítimo**: con las clases de DOTA y cajas rotadas, el modelo puede delimitar barcos en muelles y dársenas donde la orientación es variable, midiendo ocupación y distribución espacial.
- **Monitorización de aparcamientos e infraestructura**: la detección orientada permite alinear los vehículos con la orientación real de las plazas, algo que las cajas alineadas a los ejes no aproximan bien cuando las plazas están inclinadas.
- **Inspección de infraestructuras en dron**: imágenes de 1024 x 1024 capturadas por drones; el modelo puede localizar y orientar objetos con la latencia reportada de 32,73 ms en T4, adecuada para procesamiento casi en tiempo real si el hardware lo permite.
- **Pipeline de geolocalización y sistemas de información geográfica (SIG)**: las cajas rotadas se convierten directamente en polígonos orientados y se superponen a datos georreferenciados; la licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones de copyleft.
- **Fine-tuning para dominios específicos**: al heredar el detector base LibreYOLO26xl entrenado en Objects365 v2 y COCO, puede reentrenarse sobre datasets propios de detección orientada (por ejemplo, fotografía aérea de una organización) partiendo de los pesos publicados.
- **Etiquetado automático en pipelines de anotación**: el modelo puede proporcionar propuestas de cajas rotadas para preanotar datasets y reducir el coste de anotación manual en proyectos de detección orientada.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre DOTA-v1.0 val (métrica rotated mAP 50:95):

| Modelo | Rotated mAP 50:95 | Params (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-obb | 37,2 | 3,50 | 23,6 | 4,14 |
| LibreYOLO26s-obb | 40,1 | 9,49 | 73,8 | 9,20 |
| LibreYOLO26m-obb | 41,2 | 12,74 | 103,4 | 11,29 |
| LibreYOLO26l-obb | 42,0 | 32,13 | 251,7 | 19,86 |
| LibreYOLO26xl-obb (**este modelo**) | 43,3 | 55,99 | 454,3 | 32,73 |

La metodología de evaluación se documenta en el repositorio del paper (github.com/LibreYOLO/libreyolo26#results). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de visión por computador.

## Requisitos de hardware

- **VRAM estimada**: no se proporciona un dato explícito en la información disponible. Con 55,99 millones de parámetros y pesos de 225,3 MB en `.pt`, el modelo es relativamente moderado en memoria; la estimación orientativa de VRAM para inferencia a 1024 x 1024 depende del framework y del tamaño de lote, pero no se ha publicado una cifra concreta.
- **GPU recomendadas**: la única referencia oficial es la latencia en NVIDIA T4 (32,73 ms por imagen). No se reportan latencias en A100, H100, RTX 4090 ni otras.
- **Capacidad en GPU consumer**: no se dispone de datos oficiales; el tamaño de pesos (225,3 MB) es compatible con GPUs consumer típicas, pero no se confirma en la fuente.
- **Opciones de despliegue**: la vía oficial es la librería `libreyolo` (a partir de la versión 1.10.0), con carga del archivo `.pt`. No se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni compatibilidad con vLLM, llama.cpp u Ollama.
- **Latencia y throughput**: 32,73 ms por imagen en T4 según el autor; throughput no informado explícitamente (derivado aproximado de ~30 imágenes por segundo en T4, sin dato oficial).

## Comparativa con modelos similares

| Modelo | Params (M) | Rotated mAP 50:95 | Entrada | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| LibreYOLO26n-obb | 3,50 | 37,2 | 1024 x 1024 | Apache 2.0 | Hugging Face |
| LibreYOLO26s-obb | 9,49 | 40,1 | 1024 x 1024 | Apache 2.0 | Hugging Face |
| LibreYOLO26m-obb | 12,74 | 41,2 | 1024 x 1024 | Apache 2.0 | Hugging Face |
| LibreYOLO26l-obb | 32,13 | 42,0 | 1024 x 1024 | Apache 2.0 | Hugging Face |
| LibreYOLO26xl-obb | 55,99 | 43,3 | 1024 x 1024 | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de datos sobre detectores orientados de otros proyectos (por ejemplo, variantes OBB de YOLO de terceros o modelos no-YOLO) para una comparación numérica rigurosa, por lo que esa comparativa no está disponible.

## Limitaciones y advertencias

- **Dominio de entrenamiento restringido**: solo se afina sobre DOTA-v1.0, con 15 clases y entrada fija de 1024 x 1024 píxeles; su aplicación fuera de esa distribución (imágenes naturales, otras resoluciones) no está evaluada.
- **Riesgo de alucinación**: como detector de objetos, puede producir detecciones falsas en escenas fuera del dominio de entrenamiento; no se han publicado métricas de precisión/recall por clase ni de calibración de confianza.
- **Sesgos**: no se documentan sesgos específicos; sin embargo, DOTA-v1.0 tiene sesgos geográficos y de tipos de imagen que probablemente se trasladen al modelo.
- **Limitaciones de contexto y entrada**: la entrada está fijada a 1024 x 1024 píxeles; no se informa de soporte multi-escala ni de procesamiento de imágenes de mayor resolución sin reescalado.
- **Licencia**: Apache 2.0 permite uso comercial sin restricción de copyleft, pero las atribuciones y créditos a los trabajos previos (HGNetv2, D-FINE, PaddleClas) están en el archivo NOTICE del repositorio y deben respetarse.
- **Restricciones de disponibilidad de datos**: no se detallan términos de uso del dataset DOTA-v1.0 ni de Objects365 v2; conviene revisarlos antes de reentrenar o redistribuir.
- **Producción**: no se reportan latencias en GPUs más allá de la T4, ni optimizaciones de inferencia (TensorRT, ONNX), ni pruebas de robustez o cuantización; para despliegues críticos será necesario validar el modelo con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26xl-obb
- Repositorio GitHub LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Documentación LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rápido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Colección completa LibreYOLO26 en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base LibreYOLO/LibreYOLO26xl: https://huggingface.co/LibreYOLO/LibreYOLO26xl
- Checkpoint D-FINE Objects365 (`dfine_x_obj365.pth`): https://huggingface.co/Peterande/D-FINE/blob/main/dfine_x_obj365.pth
- Otros modelos de la serie OBB: https://huggingface.co/LibreYOLO/LibreYOLO26n-obb (n), https://huggingface.co/LibreYOLO/LibreYOLO26s-obb (s), https://huggingface.co/LibreYOLO/LibreYOLO26m-obb (m), https://huggingface.co/LibreYOLO/LibreYOLO26l-obb (l)
