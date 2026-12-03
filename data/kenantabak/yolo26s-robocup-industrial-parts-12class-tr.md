# kenantabak/yolo26s-robocup-industrial-parts-12class-tr

## Resumen

YOLO26s-robocup-industrial-parts-12class-tr es un modelo de deteccion de objetos entrenado por el desarrollador kenantabak sobre la arquitectura YOLO26s de Ultralytics. Su proposito concreto es localizar y clasificar doce tipos de piezas industriales empleadas en la competicion RoboCup@Work, un entorno de robotica movil donde un manipulador debe reconocer y recoger componentes estandarizados como ejes, engranajes, perfiles y elementos de fijacion. El modelo se distribuye con pesos en formato PyTorch (best.pt) y ONNX (best.onnx), con licencia MIT.

El entrenamiento se realizo en la plataforma EVREN con una GPU NVIDIA H200, y el autor reporta una validacion con mAP@50 de 99,49 % y mAP@50-95 de 91,46 % sobre el conjunto de validacion propio. Se trata por tanto de un modelo de vision altamente especializado en un dominio cerrado, no de un detector de proposito general. El repositorio ocupa unos 0,1 GB y la inferencia se ha verificado en CPU mediante ONNX Runtime sobre 15 imagenes reales.

Su relevancia practica radica en que ofrece un detector ligero, desplegable en CPU, para tareas de manipulacion robotica con piezas conocidas, lo que lo hace adecuado para prototipos de automatizacion industrial y competiciones de robotica. No dispone de datos publicados sobre composicion del dataset de entrenamiento ni sobre el numero de imagenes empleadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics), deteccion de objetos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se publican pesos FP32 en .pt y .onnx) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT (el runtime de Ultralytics YOLO se rige por su propia licencia) |
| Formato de pesos | PyTorch (best.pt, 18,46 MB) y ONNX (best.onnx, 36,31 MB) |
| Resolucion de entrada | 640 x 640 |
| Numero de clases | 12 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26s de Ultralytics, una red de deteccion de objetos de una sola etapa basada en CNN con cabeza de prediccion densa. La entrada es de 640 x 640 pixeles y la salida son cajas delimitadoras con clase y confianza para las doce categorias definidas. No se han publicado detalles sobre la composicion exacta de la arquitectura interna (numero de capas, canales o bloques de atencion) en la informacion disponible.

El entrenamiento se ejecuto en la plataforma EVREN sobre una NVIDIA H200. El autor indica que el modelo supero una puerta de calidad etiquetada como PRODUCTION y una verificacion de inferencia en CPU con ONNX Runtime sobre 15 imagenes reales, con 736 detecciones y una mediana de 101,4 ms por imagen. No se especifica el numero de imagenes de entrenamiento, la composicion del dataset, el uso de aumento de datos ni si hubo ajuste fino adicional. El conjunto de datos asociado esta publicado en Hugging Face con el nombre evren-robocup-work-industrial-parts-12class-tr.

Las doce clases son: DECOY, M20_H, M20_V, M30_H, M30_V, R20_H, R20_V, F20_20_H, F20_20_V, S40_40_H, S40_40_V y M20_100_H. La nomenclatura corresponde a piezas estandarizadas de RoboCup@Work, con sufijos _H y _V que probablemente distinguen orientaciones horizontal y vertical de la misma pieza.

## Capacidades

- Deteccion de objetos en imagenes RGB con doce clases de piezas industriales de RoboCup@Work.
- Localizacion con cajas delimitadoras y puntuacion de confianza por clase.
- Inferencia en CPU mediante ONNX Runtime, verificada sobre imagenes reales.
- Inferencia en GPU mediante el runtime de Ultralytics.
- Entrada de imagen fija de 640 x 640 pixeles.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de procesamiento de texto.
- No dispone de modo de razonamiento (thinking), vision-lenguaje ni audio.

## Casos de uso

- Manipulacion robotica en RoboCup@Work: el modelo permite a un brazo robotico localizar las piezas estandarizadas de la competicion y calcular su pose aproximada a partir de la caja delimitadora antes de la recogida.
- Clasificacion de piezas en cinta transportadora: con una camara fija y el modelo ONNX en CPU, se puede etiquetar cada componente que pasa por la linea para separacion automatizada, sin necesidad de GPU dedicada.
- Control de calidad en ensamblaje: detectar la presencia y orientacion (sufijos _H y _V) de componentes concretos para verificar que el montaje se ha realizado correctamente.
- Prototipado rapido de vision industrial: al ser un modelo ligero de 18,46 MB en PyTorch y 36,31 MB en ONNX, se integra facilmente en entornos de laboratorio y pruebas de concepto con hardware modesto.
- Automatizacion de inventario de componentes: contar y clasificar piezas en bandejas o contenedores mediante inferencia por lotes sobre imagenes capturadas periodicamente.
- Docencia e investigacion en robotica: sirve como base para experimentos de deteccion y agarre en entornos academicos gracias a su licencia MIT y a la disponibilidad del dataset asociado.
- Sistemas embebidos de bajo consumo: la verificacion en CPU con mediana de 101,4 ms por imagen permite desplegarlo en equipos sin GPU para tareas de inspeccion no critica en tiempo real.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP@50 | 99,49 % |
| mAP@50-95 | 91,46 % |
| Precision | 99,44 % |
| Recall | 99,30 % |
| F1 | 99,36 % |
| Verificacion ONNX Runtime CPU | 15/15 imagenes, 736 detecciones, mediana 101,4 ms |

Los resultados corresponden al conjunto de validacion del propio autor; no se dispone de comparacion con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible; por el tamano del modelo (18,46 MB en .pt), el consumo es reducido y cabe en cualquier GPU consumer con al menos 2 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA moderna (RTX 3060, RTX 4090, A100, H100) es suficiente; el entrenamiento se realizo en una H200.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual.
- Despliegue en CPU: verificado con ONNX Runtime, con mediana de 101,4 ms por imagen en las pruebas del autor.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, y potencialmente TensorRT u OpenVINO previa conversion (no documentado).
- Latencia y throughput: mediana de 101,4 ms por imagen en CPU segun la verificacion publicada; no se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26s-robocup-industrial-parts-12class-tr | no disponible | 640 x 640 | mAP@50 99,49 % (validacion propia) | MIT | Hugging Face |
| YOLOv8s (COCO, proposito general) | no disponible en la informacion | 640 x 640 | no comparable (dominio distinto) | AGPL-3.0 en Ultralytics | Hugging Face / Ultralytics |
| YOLO11s (COCO, proposito general) | no disponible en la informacion | 640 x 640 | no comparable (dominio distinto) | AGPL-3.0 en Ultralytics | Hugging Face / Ultralytics |

No se dispone de datos de benchmarks comparables en la informacion proporcionada; la comparacion con detectores de proposito general no es directa porque el modelo esta especializado en un dominio cerrado de doce clases.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en las doce clases de piezas de RoboCup@Work; no detecta objetos fuera de ese conjunto.
- Los resultados de mAP publicados proceden del conjunto de validacion del propio autor y no han sido verificados de forma independiente.
- No se han publicado datos sobre el numero de imagenes de entrenamiento ni sobre la diversidad de condiciones de iluminacion, fondo o camara, lo que limita la evaluacion de su robustez en entornos reales.
- Riesgo de falsos positivos ante objetos visualmente similares a las piezas entrenadas, especialmente con la clase DECOY.
- La distincion entre orientaciones _H y _V puede degradarse con cambios de perspectiva o rotaciones no contempladas en el entrenamiento.
- La licencia del modelo es MIT, pero el runtime de Ultralytics YOLO se rige por su propia licencia (AGPL-3.0 en sus versiones abiertas), lo que puede afectar al uso comercial del pipeline completo.
- No se han publicado metricas de rendimiento en GPU ni de throughput, solo la verificacion en CPU.
- El modelo no procesa texto ni dispone de capacidades multimodales mas alla de la imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/yolo26s-robocup-industrial-parts-12class-tr
- Dataset asociado: https://huggingface.co/datasets/kenantabak/evren-robocup-work-industrial-parts-12class-tr
- Pagina del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/endustriyel-robotik-robocupwork-parca-tespiti
- GitHub del autor: https://github.com/kenantabak
