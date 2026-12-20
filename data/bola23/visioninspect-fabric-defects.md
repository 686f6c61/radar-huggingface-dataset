# bola23/visioninspect-fabric-defects

## Resumen

VisionInspect es un pipeline de inspeccion visual de defectos textiles publicado por el usuario bola23 en Hugging Face. Combina dos modelos exportados a ONNX: un detector YOLOv8n que analiza cada fotograma de video continuo (800 x 640 en escala de grises, 30 fps) y dibuja cajas alrededor de posibles defectos, y una U-Net con encoder ResNet-34 preentrenado en ImageNet que solo se ejecuta sobre los fotogramas marcados por el detector para segmentar el defecto a nivel de pixel y estimar su severidad por area (baja, media o critica). Un rastreador de eventos convierte las detecciones por fotograma en alarmas cuando se acumulan tres detecciones en diez fotogramas.

El modelo se entrena sobre el conjunto TSFabrics (93.196 fotogramas de 22 secuencias con 19 condiciones de grabacion), con una particion por condicion de grabacion para evitar fugas de fotogramas casi identicos entre entrenamiento y test. La relevancia practica reside en su enfoque de dos etapas: el detector barato filtra todos los fotogramas y la segmentacion cara solo se ejecuta en los marcados, lo que permite alcanzar unos 130 fps en una GPU de portatil GTX 1660 Ti. Esta pensado para investigacion y demostracion, no para control de calidad en produccion sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: YOLOv8n (deteccion) + U-Net con encoder ResNet-34 (segmentacion), ambos en ONNX |
| Parametros totales | No disponible (YOLOv8n es el modelo nano de Ultralytics; el numero exacto de parametros no se indica en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada fija de 1 x 3 x 512 x 640) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos ONNX en precision original) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`yolov8n.onnx`, `unet.onnx`) |

## Arquitectura y entrenamiento

El pipeline consta de tres componentes. Primero, un YOLOv8n inicializado desde pesos COCO de Ultralytics, con entrada estatica de 1 x 3 x 512 x 640 (letterbox rectangular de 800 x 640) y una unica clase "defect". Segundo, una U-Net con encoder ResNet-34 preentrenado en ImageNet que produce un mapa de probabilidad de defecto con la misma entrada de 1 x 3 x 512 x 640. Tercero, un rastreador de eventos que enlaza detecciones separadas hasta 200 px y dispara una alarma tras tres detecciones en diez fotogramas, cerrando el evento tras diez fotogramas sin deteccion. Todos los umbrales estan congelados en `deploy.yaml` y se eligieron unicamente sobre la particion de validacion.

El entrenamiento se realizo en Kaggle con GPU T4 y semilla 42. El detector se entreno 30 epocas (paciencia 8) a 640 px con 12.000 fotogramas (todos los de defecto mas un subconjunto de fondo muestreado con semilla) y se selecciono por mAP50 de cajas en validacion. La U-Net se entreno hasta 25 epocas (paciencia 6, mejor de 9) a 640 x 512 con los mismos 12.000 fotogramas y se selecciono por AUPRO@5% a nivel de pixel en validacion. La particion de TSFabrics es por condicion de grabacion (textura, velocidad, iluminacion): 6 grupos de entrenamiento, 8 de validacion (13.412 fotogramas) y 5 de test (6 secuencias, 13.399 fotogramas). Las etiquetas se limpiaron con una regla documentada que elimina franjas de altura completa anadidas a otras regiones. La exportacion a ONNX coincide con PyTorch: diferencia de puntuacion YOLO inferior a 1e-6 con cajas identicas y diferencia de mapa U-Net de 3e-6.

## Capacidades

- Deteccion de defectos textiles por fotograma con una unica clase generica ("defect") mediante YOLOv8n.
- Segmentacion a nivel de pixel de los defectos detectados mediante U-Net, con mapa de probabilidad.
- Estimacion de severidad por area del defecto en tres niveles: baja, media y critica.
- Seguimiento temporal de eventos: agrupacion de detecciones en alarmas con reglas de distancia (hasta 200 px) y persistencia (3 detecciones en 10 fotogramas).
- Procesamiento de video continuo a 30 fps en entrada de 800 x 640 en escala de grises.
- Inferencia en CPU y GPU mediante ONNX Runtime (incluido onnxruntime-gpu con CUDA 12).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Inspeccion en linea de telares: el pipeline procesa el video de una camara a 30 fps y dispara alarmas cuando un defecto persiste, permitiendo al operario detener la maquina. La etapa YOLOv8n filtra los fotogramas y la U-Net solo se ejecuta en los marcados, lo que mantiene el coste computacional bajo.
- Clasificacion de severidad para priorizacion de retirada: el area segmentada por la U-Net permite etiquetar el defecto como bajo, medio o critico y decidir si la pieza se descarta o se marca para revision posterior.
- Monitorizacion de calidad en tiempo real con registro de eventos: el rastreador convierte detecciones dispersas en eventos con inicio y fin, lo que facilita generar informes por turno o por rollo de tela.
- Prototipado de sistemas de vision industrial: al estar exportado a ONNX y acompanado de `deploy.yaml` con umbrales congelados, sirve como base reproducible para experimentar con nuevas lineas o camaras antes de reentrenar.
- Investigacion academica sobre deteccion de defectos en video: el codigo fuente, los informes de evaluacion y la particion por condicion de grabacion permiten reproducir los resultados y comparar con otros metodos sobre TSFabrics.
- Despliegue en hardware modesto: con 7,0 ms por fotograma de YOLOv8n y 25,3 ms de U-Net en una GTX 1660 Ti de portatil, el pipeline puede ejecutarse en equipos de borde cercanos a la linea de produccion sin servidores dedicados.
- Evaluacion de robustez ante corrupciones: los informes incluyen AUROC bajo corrupcion (por ejemplo, desenfoque de movimiento), util para decidir si el sistema aguanta vibraciones o iluminacion deficiente en planta.

## Benchmarks y rendimiento

Metricas de ranking a nivel de fotograma (sin umbral) en validacion y en el split de test sellado:

| Modelo | Val AUROC | Val AP | Test AUROC [IC 95% por secuencias] | Test AP | Test AUPRO@5% | Peor corrupcion, test AUROC |
|---|---|---|---|---|---|---|
| YOLOv8n | 0,910 | 0,776 | 0,998 [0,996; 0,999] | 0,937 | no disponible | 0,956 (desenfoque de movimiento) |
| U-Net | 0,811 | 0,572 | 0,990 [0,986; 0,996] | 0,951 | 0,960 | 0,740 (desenfoque de movimiento) |

mAP50 de cajas de YOLOv8n en validacion: 0,617.

Pipeline desplegado (nivel de alarma), reproducido fotograma a fotograma en orden:

| Split | Eventos de defecto capturados | Falsas alarmas | Fotogramas marcados |
|---|---|---|---|
| Validacion (ajuste elegido aqui) | 18 de 26 (69%) | 3 (unas 24 por hora) | 89 de 13.412 |
| Test (ajuste congelado, ejecutado una vez) | 12 de 20 (60%) | 5 (unas 40 por hora) | 265 de 13.399 |

Velocidad (ONNX Runtime, por fotograma, YOLO en todos los fotogramas y U-Net solo en los marcados):

| Hardware | YOLOv8n p50 | U-Net p50 |
|---|---|---|
| CPU de 4 nucleos en Kaggle | 102 ms (unos 9,5 fps) | 603 ms |
| CPU de portatil (misma maquina) | 46,9 ms | 254 ms |
| GPU GTX 1660 Ti de portatil (CUDA 12, onnxruntime-gpu 1.22) | 7,0 ms (unos 130 fps) | 25,3 ms |

Prueba de saturacion de 10 minutos a traves de la API en esa GPU a 30 fps: 18.001 peticiones, 0 errores, tiempo de modelo medio de 15,6 ms y p95 de peticion de 41 a 54 ms incluyendo HTTP y decodificacion PNG.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio es de 0,1 GB, por lo que ambos modelos ONNX caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: GTX 1660 Ti de portatil validada con 7,0 ms (YOLOv8n) y 25,3 ms (U-Net) por fotograma; no se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, segun la medicion en GTX 1660 Ti; no se especifica el consumo de VRAM.
- Opciones de despliegue: ONNX Runtime en CPU y onnxruntime-gpu con CUDA 12; el autor expone una API HTTP con decodificacion PNG (p95 de 41 a 54 ms a 30 fps). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision ONNX.
- Latencia y throughput: en CPU de 4 nucleos de Kaggle, unos 9,5 fps solo con YOLOv8n (102 ms p50) y 603 ms p50 para U-Net; en CPU de portatil, 46,9 ms y 254 ms respectivamente; en GTX 1660 Ti, unos 130 fps para YOLOv8n.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VisionInspect (bola23) | No disponible (YOLOv8n + U-Net ResNet-34) | No aplica (entrada fija 512 x 640) | Test AUROC 0,998 (YOLOv8n), 0,990 (U-Net); recall de eventos 60% | CC BY 4.0 | Hugging Face, ONNX + codigo en GitHub |
| YOLOv8n base de Ultralytics | No disponible en la informacion proporcionada | No aplica | No disponible en la informacion proporcionada | AGPL-3.0 / licencia comercial Ultralytics | Ultralytics |
| Otros detectores de defectos textiles sobre TSFabrics | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para comparar con alternativas equivalentes.

## Limitaciones y advertencias

- Puntadas caidas en test: el modelo capturo 12 de 13 eventos de agujero pero 0 de 7 eventos de puntada caida (todos en la secuencia T1_S478_I118_2). Sus mejores puntuaciones YOLO fueron 0,42 a 0,52, por debajo del umbral 0,60 congelado en validacion; el umbral no se modifico tras ver test.
- Tipos de defecto raros no detectados: en validacion se capturan todos los agujeros (10 de 10) y la mayoria de puntadas caidas (8 de 10), pero ningun evento de desviacion de color (0 de 4), mancha de aceite (0 de 1) ni distorsion (0 de 1). El conjunto completo tiene solo de 10 a 28 fotogramas de cada uno de estos tipos; es una limitacion de datos, no de umbral.
- Iluminacion infrarrepresentada: las grabaciones oscuras (nivel de gris 35 a 52) solo aparecen en validacion y test, nunca en entrenamiento.
- Split de test pequeno: 6 secuencias, principalmente agujeros y puntadas caidas; las metricas de test oscilan con una o dos secuencias (AUROC a nivel de fotograma alto, recall de eventos del 60%).
- Una sola camara y un solo conjunto de datos: cabe esperar reajuste de umbrales y reentrenamiento en una linea, camara o tejido nuevos.
- Clase unica "defect": no identifica el tipo de defecto.
- Uso previsto: investigacion y demostracion; no validado para control de calidad en produccion sin reentrenamiento y revalidacion en la linea objetivo.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsas alarmas (5 en test, unas 40 por hora) y de eventos no detectados.
- Licencia CC BY 4.0: permite uso comercial con atribucion; el codigo fuente y los pesos derivados de Ultralytics YOLOv8n pueden estar sujetos a la licencia AGPL-3.0 de Ultralytics, que no se detalla en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bola23/visioninspect-fabric-defects
- Codigo fuente, entrenamiento y evaluacion: https://github.com/bmaged23/industrial-visual-inspection-platform
- Conjunto de datos TSFabrics: https://doi.org/10.6084/m9.figshare.29573381
