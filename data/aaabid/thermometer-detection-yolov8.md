# AAAbid/thermometer-detection-yolov8

## Resumen

Thermometer-detection-yolov8 es un modelo de deteccion de objetos basado en YOLOv8n (variante Nano) entrenado especificamente para localizar termometros en imagenes. Lo desarrolla el usuario AAAbid y se distribuye con licencia MIT a traves de Hugging Face, usando la libreria Ultralytics como framework de inferencia. El modelo resuelve una tarea de vision por computador muy acotada: la deteccion de una unica clase (termometro) en escenarios de imagen general.

Se trata de un modelo de proposito especifico, no de un modelo de lenguaje ni de un modelo fundacional multimodal. Su relevancia practica esta en servir como componente de deteccion dentro de pipelines de vision (por ejemplo, localizar el termometro antes de aplicar un OCR o un modelo de lectura de temperatura). El entrenamiento se realizo sobre 1498 imagenes procedentes de un dataset publico de Kaggle, con 50 epocas en Google Colab y aumento de datos mediante Roboflow.

La informacion publicada es escasa: no se detallan resultados numericos de mAP, no se especifican los idiomas (no aplica en un detector) ni se aportan curvas de rendimiento mas alla de referencias a ficheros graficos (`training_results.png`, `sample_predictions.png`) que no se incluyen en el texto de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (Nano), detector de objetos de una etapa |
| Parametros totales | no disponible (YOLOv8n ronda los 3,2 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640x640 px) |
| Tipos de cuantizacion | no disponible (formato nativo PyTorch `.pt`; compatible con exportacion a ONNX/TensorRT via Ultralytics, no documentado por el autor) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv8 en su variante Nano, un detector de objetos de una sola etapa con backbone CNN y cabecera de deteccion anclada libre (anchor-free). La entrada es de 640x640 pixeles y la salida es una unica clase: termometro. No se trata de un transformer ni de un modelo generativo; es un detector puro de vision por computador.

El entrenamiento se realizo durante 50 epocas en Google Colab sobre 1498 imagenes de termometros obtenidas del dataset de Kaggle `dataclusterlabs/digital-thermometer-reading-medical-devices`. Se aplico aumento de datos (volteo, brillo y rotacion) mediante Roboflow. No se documenta el numero de tokens (no aplica), la composicion exacta del dataset, ni si hubo validacion cruzada o ajuste fino de hiperparametros. Tampoco se indica si se uso transferencia de pesos preentrenados de YOLOv8 o entrenamiento desde cero.

## Capacidades

- Deteccion de objetos de una unica clase: termometro, en imagenes RGB.
- Localizacion con cajas delimitadoras y puntuacion de confianza por deteccion (salida estandar de YOLO).
- Inferencia sobre imagenes individuales o lotes mediante `model.predict(source=..., conf=...)`.
- Integracion con el ecosistema Ultralytics (exportacion a ONNX, TensorRT, OpenVINO, etc., aunque no documentada por el autor).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Localizacion de termometros en imagenes medicas o de domotica: el modelo devuelve la caja del termometro para que un segundo modelo (OCR o regresion) lea la temperatura mostrada. Es adecuado por su tamano reducido y su especializacion en una sola clase.
- Preprocesado en pipelines de lectura automatica de temperatura: deteccion del termometro como paso previo al recorte y al OCR del display digital.
- Control de calidad en fabricacion o inventario de dispositivos medicos: deteccion de termometros en imagenes de lineas de produccion o estanterias.
- Filtrado y curacion de datasets: uso del detector para etiquetar automaticamente imagenes que contienen termometros y separarlas de las que no.
- Prototipado rapido en vision por computador: al ser YOLOv8n y estar en formato `.pt`, sirve como base para experimentos de deteccion de una clase con pocos recursos.
- Aplicaciones moviles o de borde: el tamano Nano permite despliegue en dispositivos con recursos limitados tras exportacion a ONNX o TensorRT.
- Automatizacion de inventario en entornos sanitarios: conteo y localizacion de termometros en imagenes de armarios o cajones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `training_results.png` para consultar mAP50, curvas precision-recall, matriz de confusion y curvas de perdida, pero no incluye los valores numericos en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; YOLOv8n en FP32 requiere del orden de 1-2 GB, y menos en FP16 o INT8 (estimacion general para YOLOv8n, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada puede ejecutar la inferencia. Para entrenamiento se uso Google Colab (GPU no especificada).
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM; tambien en CPU para inferencia por imagen.
- Opciones de despliegue: Ultralytics (nativo), exportacion a ONNX Runtime, TensorRT, OpenVINO o TFLite mediante la API de Ultralytics (no documentado por el autor). No se menciona soporte de vLLM, llama.cpp ni Ollama (no aplican a un detector).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thermometer-detection-yolov8 (este) | no disponible (YOLOv8n) | 640x640 | 1 (termometro) | MIT | Hugging Face |
| YOLOv8n preentrenado (COCO) | ~3,2 M | 640x640 | 80 | AGPL-3.0 (Ultralytics) | Ultralytics |
| YOLOv8s preentrenado (COCO) | ~11,2 M | 640x640 | 80 | AGPL-3.0 (Ultralytics) | Ultralytics |

La comparativa es limitada: no se dispone de datos de rendimiento (mAP) del modelo publicado, por lo que no es posible contrastar su precision frente a los modelos preentrenados de Ultralytics. La diferencia principal es la especializacion en una unica clase y la licencia MIT, mas permisiva que la AGPL-3.0 del codigo de Ultralytics.

## Limitaciones y advertencias

- No se han publicado metricas de rendimiento (mAP, precision, recall); no es posible evaluar su calidad sin ejecutar el modelo.
- Entrenado solo con 1498 imagenes y 50 epocas; riesgo alto de sobreajuste y de baja generalizacion a dominios distintos del dataset de Kaggle.
- Una unica clase y un unico tipo de objeto (termometro); no detecta otras clases ni variantes no representadas en el entrenamiento.
- Posible sesgo hacia el estilo visual del dataset de origen (termometros digitales medicos); puede fallar con termometros de mercurio, infrarrojos u otras formas.
- Riesgo de falsos positivos y negativos en condiciones de iluminacion, oclusion o angulos no vistos durante el entrenamiento.
- La licencia MIT se aplica al modelo, pero el uso del codigo de Ultralytics puede estar sujeto a su licencia AGPL-3.0; conviene revisar las condiciones de despliegue comercial.
- No se especifica el procedimiento de validacion ni el split train/val/test, lo que dificulta reproducir los resultados.
- Al ser un detector de vision, no tiene capacidades de texto, razonamiento ni multilingues; no debe evaluarse como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/AAAbid/thermometer-detection-yolov8
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/dataclusterlabs/digital-thermometer-reading-medical-devices
- Ultralytics YOLOv8 (documentacion): https://docs.ultralytics.com/
- Roboflow (aumento de datos): https://roboflow.com/
