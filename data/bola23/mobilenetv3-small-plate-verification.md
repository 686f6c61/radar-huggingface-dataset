# bola23/mobilenetv3-small-plate-verification

## Resumen

MobileNetV3-Small — Plate Verification es un clasificador binario de imagenes desarrollado por el usuario bola23 que determina si un recorte RGB ajustado corresponde a una matricula de vehiculo ("plate") o a un elemento que se le parece ("nonplate"). Forma parte de una cadena de procesamiento de trafico por vision artificial compuesta por un detector de vehiculos (trafficvision-vehicle-rfdetr-medium), un detector de matriculas (yolo26n-plate-detection), este verificador y un OCR de matriculas (trafficvision-plate-ocr-cct-s). Su funcion es filtrar falsos positivos como rejillas, huecos vacios o soportes de matricula antes de invocar el OCR.

El modelo reutiliza el backbone MobileNetV3-Small de torchvision con pesos preentrenados en ImageNet congelados y sustituye la cabeza clasificadora por una capa lineal de dos clases entrenada sobre caracteristicas extraidas. El checkpoint distribuido es `plate-verifier-v5.pt` y se carga con la API estandar de PyTorch y torchvision, sin dependencias adicionales de inferencia como ONNX o TensorRT. El repositorio no publica licencia, idiomas ni detalle del dataset de entrenamiento, y el modelo tiene un uso muy acotado: unicamente clasificacion binaria de recortes de matricula, no deteccion, no OCR ni analisis de imagenes completas.

Es relevante porque propone un patron de bajo coste para etapas de filtrado en pipelines de vision: un clasificador pequeno de 2,5 millones de parametros que puede ejecutarse en CPU o en GPU de gama baja para reducir la carga sobre el modelo de OCR, con un umbral de decision bajo (0,138) calibrado para priorizar la exhaustividad o recall.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (torchvision) con cabeza lineal de 2 clases |
| Parametros totales | 2,5 millones aproximadamente (MobileNetV3-Small: 2,54 M en clasificacion ImageNet; no disponible el recuento especifico tras sustituir la cabeza, que es ligeramente inferior) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible; no aplica (modelo de vision con entrada fija de 96x160 pixeles RGB) |
| Tipos de cuantizacion | No disponible (el checkpoint es FP32 de PyTorch; no se declaran versiones cuantizadas) |
| Idiomas soportados | No disponibles (modelo de clasificacion de imagen; el contenido textual de la matricula no se procesa) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch (`.pt`) con clave `state_dict`; SHA-256 `7f2715c40036ed44dfc48f6fd718ef15eba7b555e8eb0a957691a83f1e0c0840` |

## Arquitectura y entrenamiento

La red es una MobileNetV3-Small estandar de torchvision, una CNN eficiente basada en bloques invertidos con convoluciones separables en profundidad, activacion hard-swish y modulos de atencion squeeze-and-excitation. El backbone se mantiene congelado con pesos preentrenados en ImageNet y solo se entrena una nueva capa lineal de dos salidas (`model.classifier = torch.nn.Linear(model.classifier[0].in_features, 2)`) sobre las caracteristicas de la imagen. El preprocesamiento es el habitual de torchvision: redimensionado a 96x160 pixeles, conversion a tensor y normalizacion con medias `[0.485, 0.456, 0.406]` y desviaciones `[0.229, 0.224, 0.225]`, con correccion EXIF de orientacion previa.

La model card no especifica el numero de imagenes de entrenamiento, la composicion del dataset, el balance de clases ni si se aplicaron tecnicas de aumento de datos o desequilibrio de clases. Tampoco indica si se uso validacion cruzada ni las epoch o hiperparametros. La evaluacion reportada (version V5) se realizo sobre una particion agrupada por identidad de matricula, es decir, evitando que la misma matricula aparezca en train y test. Con el umbral 0,13802316784858704 se retuvieron 142 de 152 recortes positivos (93,4 % de recall); diez matriculas reales fueron rechazadas. El autor advierte que esa metrica mide solo recall de positivos y que para estimar falsos positivos hacen falta ejemplos negativos que no se proporcionan.

## Capacidades

- Clasificacion binaria de imagen: devuelve una puntuacion softmax de "plate" frente a "nonplate" para un recorte ajustado de matricula.
- Filtrado de falsos positivos en pipelines de deteccion: distingue matriculas reales de rejillas, soportes vacios u otras texturas similares.
- Alta eficiencia computacional: backbone MobileNetV3-Small con entrada de 96x160 pixeles, adecuado para inferencia en CPU, dispositivos edge o GPU modestas.
- Integracion directa con PyTorch y torchvision, sin necesidad de librerias adicionales en produccion.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general ni multilingue.
- No realiza deteccion de objetos, OCR de caracteres ni lectura del contenido alfanumerico de la matricula.
- Verificacion de integridad del checkpoint mediante SHA-256 documentado.

## Casos de uso

- Filtrado previo antes de OCR en lectores de matricula: el modelo descarta recortes que no corresponden a una matricula con un coste de ~2,5 M de parametros, evitando invocar el modelo de OCR sobre falsos positivos y reduciendo latencia y compute.
- Sistemas de control de acceso en parkings: tras detectar vehiculo y matricula, el verificador confirma que la region extraida es una matricula antes de lanzar el reconocimiento y la comparacion con listas blancas o negras.
- Telepeaje y peajes automaticos: como etapa intermedia entre el detector de matricula y el OCR para incrementar la precision del pipeline en escenas con muchos falsos positivos (rejillas, faros, huecos).
- Analisis de trafico urbano en camaras de bajo coste: el modelo puede ejecutarse en CPU o en SoC embebidos (Raspberry Pi, Jetson Nano) dentro de dispositivos de borde donde no cabe un modelo mayor.
- Auditoria y depuracion de datasets de vision: clasificar rapidamente miles de recortes etiquetados como matricula para detectar etiquetas erroneas o ejemplos atipicos antes de entrenar modelos de deteccion u OCR.
- Priorizacion en estaciones de inspeccion o acceso a zonas restringidas: confirmar que un recorte candidato es una matricula real para activar la captura de mayor resolucion o el almacenamiento en disco.
- Etapa de bajo umbral para maximizar cobertura: con el umbral 0,138 se prioriza recall (93,4 %); sirve cuando el coste de un falso positivo posterior es bajo y el de un falso negativo es alto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la del conjunto de evaluacion interno descrito en la model card:

| Metrica | Valor | Notas |
|---|---|---|
| Recall de positivos (umbral 0,13802316784858704) | 142 / 152 = 93,4 % | Split agrupado por identidad de matricula |
| Falsos negativos | 10 recortes de matricula real rechazados | Mismo split |
| Tasa de falsos positivos | No disponible | Requiere ejemplos negativos no publicados |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 para el modelo; el consumo efectivo depende del tamano de lote y del framework. Con lotes pequenos cabe en cualquier GPU consumer (incluso iGPU) y funciona en CPU.
- GPU recomendadas: cualquier GPU NVIDIA Volta o posterior; por tamano no requiere A100 ni H100. Para despliegues a escala, GPUs de gama media (T4, L4, RTX 3060, RTX 4090) son mas que suficientes; tambien es viable en CPU por lotes o en dispositivos embebidos ARM con PyTorch.
- Cabe en GPU consumer: si, en todas las consumer actuales y en hardware embebido tipo Raspberry Pi 4/5 o Jetson Nano por su bajo numero de parametros y entrada pequena (96x160).
- Opciones de despliegue: PyTorch nativo (ejemplo oficial), exportacion a TorchScript u ONNX no documentada pero compatible con la arquitectura; TensorRT, ONNX Runtime, OpenVINO o TFLite requeririan conversion manual no incluida en el repositorio. No se ofrece GGUF ni versiones para vLLM, llama.cpp, Ollama ni TGI (no aplica a modelo de vision).
- Latencia y throughput: no disponibles. El coste por imagen es bajo (MobileNetV3-Small, entrada 96x160), pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileNetV3-Small Plate Verification (bola23) | ~2,5 M | Imagen 96x160 RGB | Clasificacion binaria plate/nonplate | No disponible | Hugging Face (checkpoint .pt) |
| MobileNetV3-Small (torchvision ImageNet) | 2,54 M | Imagen 224x224 RGB | Clasificacion 1000 clases (ImageNet) | BSD-3-Clause (torchvision) | Pesos oficiales torchvision |
| YOLO26n Plate Detection (bola23) | No disponible | No disponible | Deteccion de cajas de matricula | No disponible | Hugging Face (etapa previa del pipeline) |
| TrafficVision Plate OCR CCT-S (bola23) | No disponible | Recorte de matricula | OCR de caracteres de matricula | No disponible | Hugging Face (etapa posterior del pipeline) |

Comparado con el MobileNetV3-Small de torchvision, este modelo sustituye la cabeza de 1000 clases por una de 2 clases y reduce la entrada a 96x160, lo que lo especializa y abarata. Frente a las otras dos etapas del pipeline (YOLO de deteccion y OCR CCT-S), no las reemplaza: opera como filtro intermedio. No se dispone de modelos comparables publicados con la misma tarea de verificacion binaria de matriculas para establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Evalua solo recall de positivos; no publica tasa de falsos positivos ni curvas ROC/PR completas, por lo que no se puede conocer el compromiso precisión-recall real.
- Umbral muy bajo (0,138) calibrado para favorecer recall; en camaras con condiciones distintas al dataset de entrenamiento puede disparar falsos positivos. El autor recomienda validarlo en la camara objetivo antes de desplegar.
- Sensibilidad a condiciones adversas: brillos, desenfoque por movimiento y oclusiones parciales cambian la puntuacion del modelo.
- El modelo requiere un recorte ajustado de la matricula, no una imagen completa del vehiculo; fuera de ese supuesto la salida no es fiable.
- No realiza recuperacion temporal entre fotogramas ni OCR; el ejemplo de uso es autonomo y el autor indica que omite ambas etapas.
- Licencia no disponible: no se puede confirmar permiso para uso comercial ni redistribucion; hay que contactar al autor antes de un despliegue en produccion.
- El autor senala que no se otorgan derechos sobre los datos de entrenamiento subyacentes y que deben usarse imagenes autorizadas y proteger la informacion identificable (RGPD si se opera en la Union Europea).
- El repositorio muestra 0 descargas y 0 likes, con creacion y actualizacion el mismo dia (2026-12-29); es un modelo nuevo y sin validacion externa de la comunidad.
- Tamano del repo reportado como 0.0 GB y sin idiomas declarados; la informacion publica es minima y no se documenta el dataset de entrenamiento.
- Verificar el SHA-256 del checkpoint antes de cargarlo; el autor lo indica expresamente.

## Enlaces

- Hugging Face: https://huggingface.co/bola23/mobilenetv3-small-plate-verification
- Detector de vehiculos (etapa previa): https://huggingface.co/bola23/trafficvision-vehicle-rfdetr-medium
- Detector de matriculas (etapa previa): https://huggingface.co/bola23/yolo26n-plate-detection
- OCR de matriculas (etapa posterior): https://huggingface.co/bola23/trafficvision-plate-ocr-cct-s
