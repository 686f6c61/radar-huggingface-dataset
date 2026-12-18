# berkimren/uavvaste-yolo26s-seg-1280-v1

## Resumen

uavvaste-yolo26s-seg-1280-v1 es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren, especializado en la deteccion y segmentacion de residuos y basura (clase unica "rubbish") en imagenes aereas capturadas por drones a baja altitud. Se entrenó a partir de pesos preentrenados en COCO, con una resolucion de entrada de 1280 px y durante 200 epocas sobre una GPU.

El modelo resuelve la tarea de identificar y delimitar con mascara la basura dispersa en entornos exteriores vistos desde un UAV, un caso de uso relevante para monitorizacion ambiental, limpieza de costas, rios y espacios publicos. Emplea la arquitectura YOLO26S-SEG (familia YOLO de Ultralytics, orientada a deteccion y segmentacion en tiempo real) y se distribuye como un unico archivo de pesos `best.pt` compatible con la libreria `ultralytics`.

Su relevancia radica en que ofrece un baseline afinado especificamente para el dataset UAVVaste, con metricas verificables en la model card (box mAP@50 del 82,8 % y mask mAP@50 del 81,3 %), lo que permite a desarrolladores e investigadores desplegar rapidamente un detector-segmentador de residuos en plataformas de dron sin entrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics, familia YOLO, deteccion + segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 1280 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con `ultralytics.YOLO` |
| Libreria | ultralytics |
| Pipeline | image-segmentation |
| Tarea | Segmentacion de instancias (1 clase: rubbish) |
| Resolucion de entrenamiento | 1280 px |
| Epocas | 200 |
| Dataset | UAVVaste (CC BY 4.0), 772 imagenes, split 540/116/116 |

## Arquitectura y entrenamiento

El modelo se basa en YOLO26S-SEG, un detector-segmentador de la familia YOLO de Ultralytics que devuelve simultaneamente cajas delimitadoras y mascaras de instancia. Se inició el entrenamiento desde pesos preentrenados en COCO y se afinó sobre el dataset UAVVaste durante 200 epocas a 1280 px, todo ello en una unica GPU. No se dispone de informacion sobre el numero exacto de parametros, la composicion detallada de capas ni el uso de tecnicas de aumento de datos especificas.

El dataset UAVVaste consta de 772 imagenes aereas de baja altitud con la orientacion EXIF aplicada a los pixeles, divididas en 540 imagenes de entrenamiento, 116 de validacion y 116 de prueba. La unica clase anotada es "rubbish". El autor indica que el entrenamiento se realizo en la plataforma EVREN. No se reportan innovaciones tecnicas adicionales (como decodificacion especulativa o atencion lineal, que no aplican a este tipo de modelo).

## Capacidades

- Deteccion de objetos (cajas delimitadoras) de residuos y basura en imagenes aereas.
- Segmentacion de instancias (mascaras) de la clase "rubbish".
- Inferencia sobre imagenes individuales o lotes mediante `model.predict(..., imgsz=1280)`.
- Integracion directa con la libreria `ultralytics` y descarga de pesos via `huggingface_hub`.
- Capacidad de ejecucion en tiempo real en funcion del hardware (familia YOLO orientada a inferencia rapida).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).
- No dispone de modo thinking, vision multimodal generativa ni audio.

## Casos de uso

- Monitorizacion ambiental con drones: el modelo se integra en el pipeline de vision de un UAV para detectar y segmentar basura en imagenes aereas de baja altitud, permitiendo generar mapas de acumulacion de residuos por zona.
- Limpieza de costas y rios: procesamiento por lotes de imagenes capturadas por dron para localizar y cuantificar residuos antes de desplegar equipos de recogida.
- Auditoria de espacios publicos: analisis de imagenes de parques, playas o vias para medir la presencia de basura y priorizar rutas de limpieza.
- Investigacion en vision por computador: uso como baseline afinado sobre UAVVaste para comparar arquitecturas de segmentacion o tecnicas de aumento de datos.
- Sistemas de alerta temprana: integracion en plataformas de gestion de residuos que disparen avisos cuando la densidad de "rubbish" supere un umbral en una region monitorizada.
- Clasificacion y conteo de residuos en informes: la salida de mascaras permite calcular area ocupada por basura y numero de instancias para informes ambientales.
- Prototipado rapido en edge: al ser un modelo YOLO de tamano "S" con pesos `.pt`, puede desplegarse en plataformas con GPU integrada o Jetson para inferencia a bordo del dron.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset UAVVaste, validacion):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 82,8 % | 81,3 % |
| mAP@50-95 | 52,3 % | 45,3 % |
| Precision | 87,2 % | 85,9 % |
| Recall | 76,1 % | 74,9 % |

Resultados por clase (box):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| rubbish | 83,0 % | 91,2 % | 74,2 % |

Los valores del model-index coinciden con los de la model card: box mAP@50 = 0,82837 y box mAP@50-95 = 0,52318. No se han publicado resultados de benchmarks adicionales (por ejemplo, frente a otros modelos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo YOLO de tamano "S" a 1280 px, el consumo sera moderado, pero el autor no publica cifras.
- GPU recomendadas: no disponible; el entrenamiento se realizo en 1 GPU sin especificar el modelo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible, aunque la familia YOLO de tamano "S" suele ser ejecutable en GPU consumer (RTX 3060/4060 o superiores) a resoluciones menores; a 1280 px el requisito de memoria aumenta.
- Opciones de despliegue: la model card solo muestra inferencia via `ultralytics` con `best.pt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision YOLO). La exportacion a ONNX/TensorRT no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia de categoria, este modelo compite con otros detectores-segmentadores de la familia YOLO (por ejemplo, variantes YOLOv8-seg o YOLO11-seg de Ultralytics) y con modelos especificos de deteccion de residuos en imagenes aereas, pero no hay cifras de comparacion en la informacion disponible.

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uavvaste-yolo26s-seg-1280-v1 | no disponible | 1280 px | box mAP@50 82,8 % (UAVVaste) | AGPL-3.0 | Hugging Face |
| Alternativas YOLO-seg | no disponible | no disponible | no disponible | AGPL-3.0 | no disponible |
| Otros detectores de residuos aereos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con una unica clase ("rubbish") y un dataset concreto (UAVVaste), por lo que su generalizacion a otros tipos de residuos, entornos o condiciones de iluminacion no esta garantizada.
- Riesgo de alucinacion: como todo detector, puede producir falsos positivos y falsos negativos; el recall de validacion es del 76,1 % (box), lo que implica que aproximadamente una cuarta parte de los residuos podrian no detectarse.
- Limitaciones de contexto o idioma: no aplica idioma; el rendimiento depende de la resolucion de entrada (entrenado a 1280 px, por lo que resoluciones muy distintas pueden degradar la precision).
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 debido al uso de Ultralytics YOLO26; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- Caveats para produccion: el modelo tiene 0 descargas y 1 like en Hugging Face, con fecha de creacion reciente (2026-12-17), por lo que no cuenta con validacion comunitaria amplia; el tamano del repo es 0.0 GB (posiblemente los pesos no estan subidos o el reporte esta incompleto), lo que debe verificarse antes de usar en produccion.
- No se documentan procesos de calibracion, cuantizacion ni pruebas en condiciones adversas (lluvia, baja luz, movimiento del dron).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/uavvaste-yolo26s-seg-1280-v1
- Dataset UAVVaste (DOI): https://doi.org/10.3390/rs13050965
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/uavvaste-yolo26s-seg-1280-v1
- Referencia del dataset: Kraft, M., Piechocki, M., Ptak, B., & Walas, K. (2021). Autonomous, Onboard Vision-Based Trash and Litter Detection in Low Altitude Aerial Images Collected by an Unmanned Aerial Vehicle. Remote Sensing, 13(5), 965.
