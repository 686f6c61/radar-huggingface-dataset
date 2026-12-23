# dronefreak/kitti-yolov8n

## Resumen

`dronefreak/kitti-yolov8n` es un modelo de deteccion de objetos basado en YOLOv8n (la variante nano de Ultralytics) afinado sobre el conjunto de datos KITTI, orientado a escenas de conduccion autonoma y sistemas ADAS. Lo publica el usuario `dronefreak` en Hugging Face como parte de un zoo de modelos KITTI entrenados con una receta comun denominada DetectionBench, lo que permite comparar familias YOLO bajo la misma configuracion de evaluacion.

El modelo tiene 3.022.808 parametros y detecta 8 clases de KITTI (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van) sobre imagenes de carretera con resolucion nativa aproximada de 1242x375. Su relevancia practica radica en que ofrece un detector muy ligero (3,2 M de parametros, 34,8 GFLOPs a 1280 px) con metricas publicadas y reproducibles en el split de validacion, lo que facilita su uso como linea base en prototipos de deteccion en vehiculos y en comparaciones academicas.

No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento. Es exclusivamente un detector de objetos de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de una etapa, familia Ultralytics YOLOv8) |
| Parametros totales | 3.022.808 (3,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; las clases son etiquetas de KITTI) |
| Licencia | AGPL-3.0 (modelo); KITTI es CC BY-NC-SA 3.0, restriccion que se hereda |
| Formato de pesos | safetensors (metadatos del Hub) y `best.pt` (PyTorch) para inferencia con Ultralytics |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Resolucion de entrenamiento/evaluacion | 1280 px |
| FLOPs | 34,8 GFLOPs a 1280 px |
| Dataset | `dronefreak/KITTI` (3.712 imagenes de train, 3.769 de validacion) |
| Modelo base | Ultralytics/YOLOv8 |

## Arquitectura y entrenamiento

El modelo es un YOLOv8n, detector de objetos de una etapa de la familia Ultralytics YOLOv8, con backbone y cabeza de deteccion densa. Se ha afinado desde los pesos base de Ultralytics/YOLOv8 sobre el conjunto KITTI en su version de `dronefreak/KITTI`, siguiendo la receta DetectionBench: 100 epocas con parada temprana en la epoca 64, paciencia 20, batch automatico, resolucion de entrada de 1280 px, optimizador AdamW con learning rate 0,001 y semilla 0.

El conjunto KITTI utilizado sigue el split estandar de la literatura (Chen et al. 2015, 3DOP) con 3.712 imagenes de entrenamiento y 3.769 de validacion; no existe conjunto de test etiquetado publicamente, por lo que todas las metricas se calculan sobre validacion. Las imagenes tienen una relacion de aspecto inusual de aproximadamente 3,3:1 (1242x375), lo que penaliza el relleno cuadrado habitual en el preprocesado y motiva el uso de 1280 px para compensar la perdida de resolucion efectiva. No se documenta uso de tecnicas como decodificacion especulativa, atencion lineal ni aumento de datos especifico mas alla de lo que aplica Ultralytics por defecto.

## Capacidades

- Deteccion de objetos en imagenes de escenas de carretera con 8 clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Inferencia en imagen individual o en video mediante la API de Ultralytics (`model.predict`).
- Salida con cajas delimitadoras, etiquetas de clase y puntuaciones de confianza; umbral de confianza configurable (ejemplo de la model card con `conf=0.25`).
- Evaluacion integrada con `val` de Ultralytics (conf 0,001, IoU 0,7) para reproducir las metricas publicadas.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, modo thinking, vision conversacional, audio ni capacidades multilingues.

## Casos de uso

- Prototipado de ADAS en vehiculo: el modelo cabe en hardware embebido gracias a sus 3,2 M de parametros y 34,8 GFLOPs a 1280 px, y detecta coches, peatones, ciclistas y camiones en imagenes de camara frontal, lo que permite validar pipelines de percepcion antes de pasar a modelos mayores.
- Linea base academica en deteccion KITTI: al compartir receta y evaluacion con el resto del zoo de DetectionBench, sirve como referencia para medir mejoras de arquitecturas o tecnicas de aumento de datos sobre el mismo split de validacion.
- Analisis de trafico y conteo de vehiculos en video: la API de Ultralytics permite procesar secuencias cuadro a cuadro y aplicar seguimiento posterior (por ejemplo, ByteTrack) para contar coches y camiones en grabaciones de carretera.
- Sistemas de alerta de peatones y ciclistas: aunque las metricas de esas clases son modestas, el modelo puede integrarse en un pipeline de alerta temprana con umbrales de confianza conservadores y revision humana.
- Investigacion en conduccion autonoma simulada: util para generar pseudoetiquetas o comparar detectores en entornos de simulacion con imagenes de estilo KITTI antes de entrenar modelos mas grandes.
- Educacion y demostraciones de vision por computador: su tamano reducido y su instalacion sencilla (`pip install ultralytics`) lo hacen adecuado para talleres y ejemplos docentes de deteccion de objetos en escenas reales.
- Deteccion en plataformas con recursos limitados (drones, Raspberry Pi con acelerador, Jetson Nano): el coste computacional bajo permite inferencia en tiempo real a resoluciones moderadas, siempre que se respete la restriccion de licencia no comercial derivada de KITTI.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de KITTI a 1280 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1). No verificados por el Hub.

| Metrica | Valor |
|---|---:|
| mAP@50 | 40,11 % |
| mAP@50-95 | 24,75 % |
| Precision | 46,05 % |
| Recall | 41,85 % |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | 89,95 | 67,33 |
| Cyclist | 44,36 | 26,29 |
| Misc | 15,51 | 9,32 |
| Pedestrian | 59,14 | 28,22 |
| Person_sitting | 19,23 | 6,59 |
| Tram | 20,14 | 11,25 |
| Truck | 37,68 | 25,19 |
| Van | 34,89 | 23,79 |

Comparativa dentro del zoo KITTI del mismo autor (misma receta y split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 |
| YOLO11s | 42,0 | 25,1 | 47,27 | 43,71 |
| YOLOv8s | 41,99 | 25,2 | 49,02 | 43,66 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 |
| **YOLOv8n (este modelo)** | **40,11** | **24,75** | **46,05** | **41,85** |
| YOLO11x | 39,18 | 23,6 | 46,28 | 41,69 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del modelo (3,2 M de parametros, decenas de MB en pesos) la inferencia cabe holgadamente en cualquier GPU consumer actual, incluso en resolucion 1280 px.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (RTX 3060, RTX 4090, A100, H100) o incluso CPU para inferencia por lotes pequenos; tambien aceleradores embebidos (Jetson) por el bajo coste computacional.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas y en muchas integradas.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO o CoreML mediante las utilidades de Ultralytics; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un detector).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (KITTI, val) | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLOv8n (este modelo) | 3,2 M | 40,11 | 24,75 | AGPL-3.0 + CC BY-NC-SA 3.0 (KITTI) | Hugging Face |
| YOLOv8s (zoo KITTI) | no disponible | 41,99 | 25,2 | AGPL-3.0 + CC BY-NC-SA 3.0 (KITTI) | Hugging Face |
| YOLO11n (zoo KITTI) | no disponible | 38,77 | 23,97 | AGPL-3.0 + CC BY-NC-SA 3.0 (KITTI) | Hugging Face |
| YOLO26n (zoo KITTI) | no disponible | 42,54 | 25,43 | AGPL-3.0 + CC BY-NC-SA 3.0 (KITTI) | Hugging Face |

Dentro del mismo zoo, YOLOv8n queda por debajo de YOLOv8s y YOLO26n en mAP, pero por encima de YOLO11n; su ventaja frente a los modelos s y m es el menor coste computacional. No se dispone de comparativas con detectores externos al zoo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0 en el modelo y restriccion CC BY-NC-SA 3.0 heredada de KITTI: el uso comercial no esta permitido sin autorizacion expresa, y cualquier obra derivada debe compartirse con la misma licencia.
- Fuerte desequilibrio de clases: Car representa el 70,8 % de las cajas, mientras que Person_sitting solo tiene 222 instancias (0,5 %) en 7.481 imagenes; las metricas de clases minoritarias (Misc 15,51 mAP@50, Person_sitting 19,23) son poco fiables por escasez de ejemplos.
- Dataset pequeno para la dificultad de la tarea (3.712 imagenes de entrenamiento), lo que explica puntuaciones absolutas moderadas y riesgo de sobreajuste a escenas de estilo KITTI.
- Relacion de aspecto nativa inusual (1242x375, ~3,3:1): el relleno cuadrado desperdicia resolucion y puede degradar la deteccion si no se ajusta el preprocesado.
- No existe conjunto de test etiquetado publicamente en KITTI; todas las metricas son sobre validacion y el autor advierte que no estan verificadas por el Hub.
- Riesgo de falsos positivos y negativos en clases minoritarias y en condiciones de iluminacion o clima distintas de las del dataset; no se documentan evaluaciones de robustez.
- El video de demostracion usa secuencias de tracking sin etiquetas y muestra predicciones sin verificar contra ground truth.
- No es un modelo de lenguaje: no debe esperarse generacion de texto, razonamiento ni soporte conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolov8n
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Articulo del benchmark KITTI (Geiger et al., 2012): https://doi.org/10.1109/CVPR.2012.6248074
