# dronefreak/pklot-yolov8n

## Resumen

pklot-yolov8n es un detector de objetos YOLOv8n (variante nano de Ultralytics) ajustado por el usuario dronefreak sobre el conjunto de datos PKLot, un corpus de imagenes de aparcamientos etiquetadas a nivel de plaza. El modelo resuelve una tarea muy concreta: detectar cada plaza marcada en la imagen y clasificarla como `vacant` u `occupied`, lo que permite estimar la ocupacion de un aparcamiento a partir de una camara fija.

Se trata de un modelo de vision por computador con 3.021.638 parametros (3,2 M) y un coste de 19,6 GFLOPs a 960 px, entrenado con la libreria Ultralytics y publicado en formato safetensors/PyTorch (pesos `best.pt`). Su relevancia practica radica en que ofrece una linea base muy ligera y con metricas altas (mAP@50 de 99,42 % y mAP@50-95 de 94,85 % en el split de test) para sistemas de smart parking y vigilancia de infraestructura, aunque esas cifras deben interpretarse con cautela por el sesgo de camaras fijas del dataset.

El modelo forma parte de un zoo comparativo (YOLO11n, YOLO26n, YOLOv8s, RF-DETR Nano, etc.) entrenado con la misma receta de DetectionBench, lo que facilita la comparacion entre familias de detectores bajo condiciones identicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (Ultralytics), detector de objetos de una etapa basado en CNN |
| Parametros totales | 3.021.638 (3,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje; entrada de imagen a 960 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`) |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Modelo base | Ultralytics/YOLOv8 |
| Dataset de entrenamiento | dronefreak/PKLot |
| Coste computacional | 19,6 GFLOPs a 960 px |

## Arquitectura y entrenamiento

El modelo es un YOLOv8n, la variante nano de la familia YOLOv8 de Ultralytics: un detector de objetos de una sola etapa con backbone CNN, cuello de agregacion de caracteristicas y cabeza de deteccion que predice cajas y clases directamente. La tarea se reformula respecto al PKLot original: en lugar de clasificar plazas en ubicaciones fijas conocidas, el adaptador trata cada plaza marcada como una caja a detectar y clasificar en dos clases (`vacant` y `occupied`).

El ajuste fino se realizo con DetectionBench durante 60 epocas, paciencia de 15, batch automatico, resolucion de 960 px, optimizador AdamW con learning rate 0,001 y semilla 0. El dataset PKLot contiene 12.417 fotogramas procedentes de tres camaras estacionarias (PUCPR, UFPR04 y UFPR05), con una densidad media de unas 56 cajas por imagen (mediana 40, hasta 100). Los splits estan agrupados por (aparcamiento, dia de captura), de modo que validacion y test miden generalizacion a dias no vistos en camaras ya vistas, no a nuevos aparcamientos ni a nuevas colocaciones de camara.

## Capacidades

- Deteccion de objetos en imagenes de aparcamientos con dos clases: `vacant` (plaza libre) y `occupied` (plaza ocupada).
- Deteccion densa: maneja escenas con decenas de cajas por imagen (media de 56, hasta 100).
- Clasificacion por plaza individual, no solo deteccion de vehiculos: cada plaza marcada se devuelve como caja con su estado.
- Inferencia a 960 px de resolucion, adecuada para vistas amplias de aparcamientos.
- Integracion directa con la API de Ultralytics (`YOLO(...).predict()`), con umbral de confianza configurable.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni procesamiento de lenguaje; es exclusivamente un modelo de vision.
- No soporta modo thinking, audio ni otras modalidades.

## Casos de uso

- Monitorizacion de ocupacion en aparcamientos fijos: el modelo detecta cada plaza y su estado (`vacant`/`occupied`) en imagenes de camaras estacionarias, permitiendo calcular el porcentaje de ocupacion en tiempo real con un modelo de solo 3,2 M de parametros desplegable en hardware modesto.
- Smart parking en infraestructura urbana: integrado en un pipeline que recibe fotogramas de camaras de aparcamiento publico y publica plazas libres en una API o panel de usuario, aprovechando la alta precision (99,49 %) y recall (98,68 %) declarados en el split de test.
- Analitica de ocupacion historica: procesar grabaciones de camaras fijas para generar series temporales de ocupacion por franja horaria y dia, usando los splits agrupados por dia como referencia de generalizacion a dias no vistos.
- Control de aforo en aparcamientos privados: contar plazas ocupadas en aparcamientos de empresa o residenciales con camaras ya instaladas, sin necesidad de sensores por plaza.
- Prototipado rapido y pruebas de concepto: al ser un modelo nano de 3,2 M de parametros y 19,6 GFLOPs, se puede ejecutar en CPU o en GPUs de gama baja para validar una idea de producto de vision antes de invertir en modelos mayores.
- Comparacion y seleccion de detectores: el zoo de DetectionBench permite usar este modelo como referencia (YOLOv8n) frente a YOLO11n, YOLO26n, YOLOv8s o RF-DETR Nano con la misma receta, facilitando decisiones de arquitectura con metricas homogeneas.
- Investigacion en vision aplicada: linea base reproducible (semilla 0, hiperparametros documentados) para estudiar el efecto de la memorizacion de camaras fijas en detectores de plazas de aparcamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de PKLot a 960 px, con `val` de Ultralytics (conf 0,001, IoU 0,7); precision y recall se calculan en la confianza de mejor F1. Los valores no estan verificados (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 | 99,42 % |
| mAP@50-95 | 94,85 % |
| Precision | 99,49 % |
| Recall | 98,68 % |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| vacant | 99,48 | 96,94 |
| occupied | 99,35 | 92,76 |

Comparativa dentro del zoo PKLot del mismo autor (misma receta DetectionBench, mismo split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 |
| YOLO26n | 99,42 | 94,6 | 99,66 | 99,37 |
| **YOLOv8n** | **99,42** | **94,85** | **99,49** | **98,68** |
| YOLO26m | 99,41 | 94,92 | 99,6 | 99,64 |
| YOLOv8s | 99,33 | 95,33 | 99,5 | 96,18 |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 |
| YOLOv8m | 98,41 | 95,4 | 99,55 | 97,67 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,2 M de parametros y 19,6 GFLOPs a 960 px, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer actual (estimacion orientativa por debajo de 1 GB en FP32, sin dato oficial).
- GPU recomendadas: cualquier GPU NVIDIA consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente; tambien es viable en CPU para lotes pequenos o baja frecuencia de inferencia.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas e incluso en hardware embebido tipo Jetson.
- Opciones de despliegue: Ultralytics (`YOLO(...).predict()`), exportacion a ONNX, TensorRT u otros formatos soportados por Ultralytics; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (PKLot) | mAP@50-95 (PKLot) | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|---|---|
| pklot-yolov8n | 3,2 M | 960 px | 99,42 | 94,85 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLO11n (PKLot) | No disponible | 960 px | 99,42 | 94,99 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench del autor |
| YOLO26n (PKLot) | No disponible | 960 px | 99,42 | 94,6 | No disponible | Zoo DetectionBench del autor |
| YOLOv8s (PKLot) | No disponible | 960 px | 99,33 | 95,33 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench del autor |
| RF-DETR Nano (PKLot) | No disponible | 960 px | 98,93 | 91,63 | No disponible | Zoo DetectionBench del autor |

Todas las variantes comparten receta de entrenamiento y evaluacion; las diferencias de mAP@50 son minimas, mientras que mAP@50-95 discrimina mejor entre modelos (YOLOv8s y YOLOv8m obtienen los mejores valores de mAP@50-95 del zoo, 95,33 y 95,4 respectivamente, a costa de mayor tamano).

## Limitaciones y advertencias

- No es deteccion libre de coches: la tarea de PKLot es clasificacion por plaza en ubicaciones fijas y especificas de camara; el adaptador detecta y clasifica cada plaza marcada, por lo que las metricas reflejan esa tarea mas facil y dependiente de la ubicacion, no deteccion general de vehiculos ni los numeros de la literatura de clasificacion.
- Memorizacion de camaras fijas: todos los fotogramas provienen de 3 camaras estacionarias (PUCPR, UFPR04, UFPR05) y cada plaza ocupa una posicion de pixeles casi identica en los 12.417 fotogramas, de modo que el detector puede memorizar sustancialmente la disposicion de plazas por camara. Los splits se agrupan por (aparcamiento, dia de captura), asi que validacion y test miden generalizacion a dias no vistos en camaras ya vistas, no a nuevos aparcamientos ni a nuevas colocaciones de camara.
- mAP@50 saturado: como consecuencia de lo anterior, es esperable un mAP@50 muy alto y de saturacion rapida; conviene usar mAP@50-95 para discriminar entre modelos.
- Densidad muy alta: unas 56 cajas por imagen de media (mediana 40, hasta 100; el aparcamiento PUCPR tiene mas de 100 plazas marcadas, por lo que cerca de un tercio de las imagenes alcanza ese techo), lo que puede afectar a la deteccion en escenas extremadamente densas.
- Cajas mas laxas en un subconjunto: 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) no tienen poligono de contorno en la publicacion, solo un rectangulo rotado, por lo que su caja alineada a ejes es mas laxa que el resto (IoU medio de ~0,85 frente a las cajas derivadas de contorno donde coexisten).
- Condiciones meteorologicas raras: los dias soleados y nublados dominan el periodo de captura; los fotogramas de lluvia son comparativamente escasos, por lo que el rendimiento bajo lluvia se mide sobre menos ejemplos.
- Licencia AGPL-3.0: impone obligaciones de copyleft en red para uso comercial o servicio; revisar el cumplimiento antes de desplegar en produccion.
- Riesgo de alucinacion y sesgos: no se documentan sesgos especificos del autor; al ser un detector, el riesgo principal es la falsa deteccion en condiciones fuera de distribucion (nuevos aparcamientos, angulos o iluminacion no vistos).
- Metricas no verificadas: los resultados del model-index tienen `verified: false` y proceden del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/pklot-yolov8n
- Dataset PKLot en Hugging Face: https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper de PKLot (de Almeida et al., 2015): https://doi.org/10.1016/j.eswa.2015.02.009
