# Ephrem-dev01/pulsegraph-road-surface-v2

## Resumen

PulseGraph Road Observer es el componente de vision por computador del proyecto abierto PulseGraph, orientado a la movilidad en Abiyan (Costa de Marfil). Se distribuye como un repositorio de Hugging Face que agrupa dos checkpoints de deteccion de objetos YOLO11: un detector de dano en la calzada afinado (`road_surface_v2.pt`, YOLO11s con una clase personalizada `pothole_damage`) y un detector generico COCO (`yolo11n.pt`) para trafico (persona, bicicleta, coche, moto, autobus y camion).

El modelo no pretende estimar riesgo de colision ni trayectorias: devuelve evidencia para revision humana (cajas, etiquetas, confianzas, recuentos y una imagen anotada) y una heuristica OpenCV de color HSV para candidatos a agua en la parte inferior del fotograma. La deteccion de baches se apoya en un fine-tuning de solo 40 epocas sobre 200 imagenes de entrenamiento y 100 de validacion, por lo que se trata de una pieza experimental y de ambito reducido, no de un sistema de seguridad vial listo para produccion.

Su relevancia actual reside en dos aspectos: es un ejemplo de pipeline de vision ligero (inferencia por defecto en CPU, dos checkpoints YOLO11) y su licencia AGPL-3.0 impone obligaciones copyleft que cualquier integracion comercial debe evaluar con atencion. El repositorio tiene 0 descargas y 1 like en el momento de la consulta y ocupa 0.0 GB segun los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics): YOLO11s afinado para dano en calzada y YOLO11n COCO para objetos de trafico |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, deteccion sobre imagen; entrenamiento a `imgsz=640`) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt` sin cuantizacion publicada) |
| Idiomas soportados | no disponible (tarea visual; etiquetas en ingles: `pothole_damage`, `person`, `bicycle`, `car`, `motorcycle`, `bus`, `truck`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (`road_surface_v2.pt`, `yolo11n.pt`) |

## Arquitectura y entrenamiento

La parte de deteccion se basa en la familia YOLO11 de Ultralytics. El checkpoint principal, `road_surface_v2.pt`, parte de YOLO11s y se afina durante 40 epocas con `imgsz=640`, remapeando las etiquetas de origen a una unica clase `pothole_damage`. El script de entrenamiento emplea mosaic, mixup, aumento de valor HSV y parada temprana por paciencia; el checkpoint seleccionado corresponde a la epoca 35. El conjunto de datos es `Ryukijano/Pothole-detection-Yolov8`, con 200 imagenes de entrenamiento y 100 de validacion; el export de origen atribuye los datos al proyecto de Roboflow Universe `project-ssayl/potholes-detection-d4rma` bajo CC BY 4.0, y el repositorio del dataset en Hugging Face incluye metadatos `openrail`.

El segundo checkpoint, `yolo11n.pt`, es un YOLO11n COCO generico que no se ha afinado para Abiyan: identifica clases genericas y no estima prioridad de paso, trayectoria, distancia ni riesgo de colision. La heuristica de agua es una mascara de color HSV de OpenCV sobre la zona inferior del fotograma, con umbral minimo del 25% de esa region, sin confianza aprendida. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Deteccion de baches y dano superficial en calzada con la clase `pothole_damage` y valores de confianza por caja.
- Deteccion de objetos de trafico de seis clases COCO: `person`, `bicycle`, `car`, `motorcycle`, `bus` y `truck`.
- Generacion de candidatos a agua mediante mascara HSV en la zona inferior del fotograma (sin confianza aprendida).
- Recuento por clase y calculo de la confianza maxima de bache (`pothole_max_confidence`).
- Salida de evidencia estructurada: lista de detecciones con caja, etiqueta, confianza y cadena de evidencia.
- Imagen anotada en RGB (`annotated_rgb`) para revision visual.
- Indicador `review_required` cuando hay bache o candidato a agua que requiere inspeccion.
- Aceptacion de imagenes en ruta de fichero o arrays NumPy en orden de canales BGR.
- Inferencia en CPU por defecto y opcion CUDA mediante `PULSEGRAPH_VISION_DEVICE=0`.
- No soporta tool calling, agentes, razonamiento multi-paso, audio ni vision generativa: es un pipeline de deteccion, no un modelo de lenguaje multimodal.

## Casos de uso

- Inventario de baches en inspeccion de carreteras: procesar lotes de fotografias tomadas desde vehiculo y obtener cajas con confianza para priorizar reparaciones; la salida `review_required` permite derivar solo las imagenes dudosas a un operario.
- Cuadrillas municipales de mantenimiento: el recuento por clase y la imagen anotada sirven como prueba visual adjunta a una orden de trabajo, sin necesidad de GPU gracias a la inferencia por defecto en CPU.
- Analisis de trafico peatonal y vehicular en cruces: el YOLO11n COCO cuenta peatones, bicicletas, coches, motos, autobuses y camiones para estudios de aforo con resolucion moderada.
- Deteccion preliminar de encharcamientos: la mascara HSV marca como candidatas las regiones inferiores con color compatible con agua (minimo 25% de la zona), util como senal de triaje, nunca como confirmacion automatica de inundacion.
- Integracion en un panel o servicio web: el observer devuelve un diccionario con claves estables (`detections`, `counts`, `pothole_max_confidence`, `annotated_rgb`) que se puede serializar directamente a una API o a una interfaz Streamlit.
- Prototipado de investigacion en vision para movilidad urbana: los 200 ejemplos de entrenamiento y la configuracion abierta permiten reproducir el fine-tuning y medir la transferencia a otras regiones con datasets propios.
- Asociacion de observaciones a aristas de un grafo vial: la funcion `match_observation_to_edge(...)` del proyecto de origen vincula coordenadas externas de GPS a una arista, aunque no deriva coordenadas a partir de pixeles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision (mAP, recall, IoU) del checkpoint afinado ni del detector COCO.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de YOLO11s y YOLO11n a `imgsz=640`, la inferencia cabe holgadamente en memorias de gama media, pero no hay cifras publicadas en la ficha.
- GPU recomendadas: no disponible; la ejecucion por defecto es en CPU.
- GPU de consumo: compatible con CUDA activando `PULSEGRAPH_VISION_DEVICE=0` en un entorno con PyTorch CUDA; no se enumeran modelos concretos.
- Opciones de despliegue: el observer de Python del repositorio `ephremkadja01-coder/PulseGraph`, con dependencias instaladas mediante `requirements-full.txt` y pesos descargados con `huggingface_hub.snapshot_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. Se recomienda reutilizar la instancia de `PulseRoadObserver` entre fotogramas porque los checkpoints se cargan en la inicializacion.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Clases | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| PulseGraph Road Observer (`pulsegraph-road-surface-v2`) | Deteccion de baches y trafico | YOLO11s afinado + YOLO11n COCO | 1 + 6 COCO | AGPL-3.0 | Hugging Face, 0 descargas, 1 like | no disponible |
| YOLO11 (Ultralytics, checkpoints oficiales) | Deteccion general de objetos | YOLO11 | 80 COCO | AGPL-3.0 / licencia comercial Ultralytics | Publico via Ultralytics | Metricas COCO publicadas por Ultralytics |
| `Ryukijano/Pothole-detection-Yolov8` (dataset de origen) | Deteccion de baches | YOLOv8 | Etiquetas de origen remapeadas | CC BY 4.0 segun el export de Roboflow | Hugging Face Datasets | no disponible |

No hay datos publicados que permitan comparar precision numerica entre el checkpoint afinado y alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos y dominio: el detector de baches se entrena con 200 imagenes de un unico dataset de Roboflow y el detector COCO no esta afinado para Abiyan; cabe esperar degradacion fuera de esas condiciones de captura, iluminacion y tipo de firme.
- Alucinacion y falsos positivos: la heuristica de agua no tiene confianza aprendida y puede activarse por colores o reflejos ajenos al agua; las detecciones de trafico no implican riesgo real de colision.
- Alcance funcional: el resultado fija `route_change_allowed` en `False`; una bache o un candidato a agua no crea automaticamente un peligro ni modifica una ruta. No se estiman trayectorias, distancias ni prioridad de paso.
- Contexto e idioma: no aplica ventana de contexto; las etiquetas y la documentacion estan en ingles. La documentacion de la ficha disponible esta en ingles.
- Licencia: AGPL-3.0 impone obligaciones de distribucion del codigo fuente derivado y puede resultar incompatible con productos propietarios; los datos de origen son CC BY 4.0 y exigen mantener la atribucion a Roboflow `project-ssayl/potholes-detection-d4rma` al redistribuir el modelo afinado.
- Caveats de produccion: la carga de checkpoints se hace al inicializar el observer, el modulo de vision depende del repositorio de origen (no del checkpoint), y no hay metricas publicadas que respalden un uso en seguridad vial real; el uso debe limitarse a revision asistida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ephrem-dev01/pulsegraph-road-surface-v2
- Repositorio de codigo fuente: https://github.com/ephremkadja01-coder/PulseGraph
- Dataset de entrenamiento: https://huggingface.co/datasets/Ryukijano/Pothole-detection-Yolov8
- Metadatos del dataset: https://huggingface.co/datasets/Ryukijano/Pothole-detection-Yolov8/blob/main/data.yaml
- README del dataset: https://huggingface.co/datasets/Ryukijano/Pothole-detection-Yolov8/blob/main/README.dataset.txt
- Proyecto de origen de los datos (Roboflow Universe): https://universe.roboflow.com/project-ssayl/potholes-detection-d4rma
- Ultralytics (arquitectura YOLO11): https://www.ultralytics.com/
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
