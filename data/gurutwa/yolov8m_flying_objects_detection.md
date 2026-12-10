# Gurutwa/yolov8m_flying_objects_detection

## Resumen

`yolov8m_flying_objects_detection` es un modelo de deteccion de objetos basado en la arquitectura YOLOv8 en su variante "m" (medium), publicado por el usuario Gurutwa en Hugging Face. El modelo esta especializado en la deteccion de objetos voladores en imagenes y fotogramas de video: drones (incluyendo modelos DJI Matrice 200, Phantom 2, Phantom 3 y Shahed), aviones (Airbus A220, A380, Boeing 787), helicopteros (Bell 407, Robinson R44) y aves (gaviotas y palomas). La tarea principal es la deteccion en tiempo real en entornos de vigilancia aerea.

El modelo se distribuye como pesos preentrenados de YOLOv8 en formato `.pt` (PyTorch), con un tamano de repositorio de 0,1 GB, lo que es coherente con la variante medium de YOLOv8 (aproximadamente 25,9 millones de parametros en su configuracion estandar). La licencia es MIT, lo que permite uso comercial, modificacion y redistribucion con atribucion.

La relevancia de este modelo radica en su aplicacion a la seguridad del espacio aereo: deteccion de drones no autorizados en zonas restringidas, prevencion de colisiones con aves en aeropuertos (bird strike) y vigilancia militar. Sin embargo, la informacion publicada es limitada: no se documentan detalles sobre el dataset de entrenamiento, el numero de imagenes, las epocas de entrenamiento ni resultados de benchmarks estandarizados mas alla de una matriz de confusion parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (variante medium, "m") |
| Parametros totales | no disponible (la variante estandar YOLOv8m tiene ~25,9 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos `.pt`; no se mencionan ONNX, TensorRT ni cuantizaciones INT8/FP16) |
| Idiomas soportados | no aplica (modelo de vision; las etiquetas de clase estan en ingles) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch); no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es YOLOv8 en su variante medium, una red neuronal convolucional de deteccion de objetos en una sola etapa (single-stage detector) con un backbone CSPDarknet y una cabeza de deteccion desacoplada (decoupled head) que predice simultaneamente cajas delimitadoras, clases y confianza. YOLOv8 emplea anclas libres (anchor-free) y una funcion de perdida compuesta que combina clasificacion, regresion de cajas y distribucion focal. La variante "m" se situa en el punto medio de la familia YOLOv8, ofreciendo un equilibrio entre velocidad y precision.

No se dispone de informacion sobre el dataset de entrenamiento: no se especifica el numero de imagenes, la procedencia de las mismas, el numero de epocas, el tamano de entrada durante el entrenamiento ni si se aplicaron tecnicas de aumento de datos o ajuste fino desde pesos preentrenados en COCO. Tampoco se documenta si hubo validacion cruzada o un conjunto de test independiente. La model card unicamente presenta una matriz de confusion normalizada con tasas de acierto por clase (dron 85%, avion 99%, helicoptero 67%, ave 68%), sin detallar el conjunto de evaluacion empleado.

## Capacidades

- Deteccion de objetos voladores en imagenes y fotogramas de video, con salida de cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.
- Clasificacion en cinco categorias: dron, avion, helicoptero, ave y fondo (background).
- Reconocimiento de subcategorias especificas dentro de cada clase (modelos concretos de dron, avion, helicoptero y especies de ave), aunque la salida del detector es a nivel de clase principal.
- Inferencia en tiempo real gracias a la arquitectura YOLOv8m, adecuada para procesamiento de video en directo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingues ni de modo de razonamiento (thinking mode).
- No incluye vision multimodal ni audio; es exclusivamente un detector de objetos visual.

## Casos de uso

- Vigilancia de espacio aereo en aeropuertos: el modelo puede procesar fotogramas de camaras de vigilancia para detectar drones y aves en las inmediaciones de pistas, contribuyendo a la prevencion de colisiones (bird strike) y a la alerta temprana de intrusiones. Su tasa de acierto del 99% en aviones y del 85% en drones lo hace util como primera capa de filtrado.
- Seguridad militar y de instalaciones restringidas: monitorizacion de espacios aereos prohibidos para detectar drones no autorizados (incluyendo modelos Shahed) y vehiculos aereos no identificados, con integracion en sistemas de alerta existentes.
- Monitorizacion de vida silvestre: identificacion de movimientos de aves (gaviotas, palomas) para estudios ecologicos o para evaluar riesgos en entornos aeroportuarios y parques eolicos.
- Sistemas de contramedidas anti-dron: el detector puede alimentar pipelines de seguimiento y neutralizacion, proporcionando las coordenadas de la caja delimitadora al modulo de seguimiento.
- Analisis forense de video: procesamiento por lotes de grabaciones para inventariar la presencia de objetos voladores en un periodo determinado, con fines de auditoria o investigacion de incidentes.
- Prototipado rapido en investigacion: al estar bajo licencia MIT y en formato PyTorch, sirve como base para fine-tuning en dominios especificos (nuevos modelos de dron, condiciones climaticas adversas) o para experimentos academicos de deteccion aerea.
- Integracion en sistemas de vigilancia con camaras PTZ: el detector puede activar el seguimiento automatico de un objeto detectado, enviando las coordenadas al controlador de la camara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (mAP en COCO, VisDrone, etc.) en la informacion disponible. La model card unicamente incluye una matriz de confusion parcial con las siguientes tasas de acierto por clase:

| Clase | Tasa de acierto (True Positive Rate) | Misclasificaciones comunes |
|---|---|---|
| Dron | 85% | Fondo (background) |
| Avion | 99% | Ninguna |
| Helicoptero | 67% | Ave |
| Ave | 68% | Helicoptero |

No se especifica el conjunto de evaluacion, el numero de imagenes de test, el umbral de confianza utilizado ni la metrica mAP. Estos datos no deben interpretarse como resultados comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Para la variante estandar YOLOv8m en FP32 se estiman en torno a 2-3 GB de VRAM en funcion del tamano de lote y la resolucion de entrada; en FP16 se reduce aproximadamente a la mitad. Estas cifras son estimaciones de la arquitectura, no datos confirmados por el autor.
- GPU recomendadas: no especificadas. Por el tamano del modelo, una GPU consumer como RTX 3060, RTX 4060 o superior deberia ser suficiente para inferencia en tiempo real. Para entrenamiento o fine-tuning se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPU con al menos 4 GB de VRAM, aunque no se confirma en la documentacion.
- Opciones de despliegue: el autor solo documenta inferencia mediante el paquete `yolov8` de Ultralytics con el script `inference.py` y el archivo `yolov8m_fly_obj_detection.pt`. No se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no aplicables aqui).
- Latencia y throughput estimados: no disponibles. La arquitectura YOLOv8m suele alcanzar decenas de FPS en GPU modernas, pero no hay datos publicados para este modelo concreto.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia de categoria, la familia YOLOv8 (Ultralytics) incluye variantes n, s, m, l y x con distintos equilibrios velocidad/precision, y existen otros detectores de una etapa como YOLOv9, YOLOv10 o RT-DETR, pero no se han publicado comparaciones directas con este modelo especifico ni datos de rendimiento que permitan una comparativa rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- Confusion entre clases: la model card reconoce confusion entre helicopteros y aves (67% y 68% de acierto respectivamente), lo que puede generar falsos positivos y negativos en entornos con ambos tipos de objeto.
- Misclasificacion de fondo: areas sin objetos relevantes pueden detectarse erroneamente como objetos, especialmente en el caso de drones (85% de acierto con confusion hacia fondo).
- Ausencia de documentacion del dataset: no se especifica el numero de imagenes, la procedencia, la distribucion de clases ni las condiciones de captura, lo que impide evaluar la robustez del modelo ante dominios distintos (iluminacion nocturna, clima adverso, angulos no vistos).
- Sin benchmarks estandarizados: no hay mAP ni metricas comparables publicadas, por lo que no es posible validar el rendimiento frente a alternativas.
- Riesgo de sesgo: al desconocerse la composicion del dataset, no se puede descartar un sesgo hacia los modelos concretos de dron, avion y helicoptero listados (DJI, Airbus, Boeing, Bell, Robinson), lo que podria reducir la deteccion de otros fabricantes o disenos.
- Restricciones de licencia: la licencia MIT permite uso comercial y modificacion con atribucion, pero el autor cita a "Javvanny" como autor original en el BibTeX, mientras que el repositorio pertenece a Gurutwa; conviene verificar la cadena de autoria antes de un uso en produccion.
- Formato unico: solo se distribuyen pesos `.pt`; no hay versiones ONNX, TensorRT ni cuantizadas, lo que puede limitar el despliegue en hardware no compatible con PyTorch o en entornos de bajos recursos.
- Fecha de creacion futura: el repositorio figura creado el 2026-12-10, lo que resulta anomalo y sugiere posibles errores en los metadatos; conviene contrastar la informacion antes de confiar en el modelo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gurutwa/yolov8m_flying_objects_detection
- Repositorio de Ultralytics YOLOv8 (framework base): https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com/
- Referencia de autoria citada en la model card (Javvanny): https://huggingface.co/Javvanny/yolov8m_flying_objects_detection (enlace incluido en el BibTeX del autor; no verificado)
