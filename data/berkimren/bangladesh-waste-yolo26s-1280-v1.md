# berkimren/bangladesh-waste-yolo26s-1280-v1

## Resumen

El modelo `bangladesh-waste-yolo26s-1280-v1` es un detector de objetos basado en la arquitectura YOLO26S de Ultralytics, desarrollado por el usuario berkimren. Su objetivo es la deteccion de residuos reciclables en espacios publicos de Bangladesh, concretamente en cuatro clases: papel (Paper), bolsa de plastico (Plastic bag), residuo plastico (Plastic waste) y botella de plastico (Plastic Bottle). El modelo se entrena a partir de pesos preentrenados en COCO y se ajusta a una resolucion de 1280 px durante 200 epocas.

La relevancia de esta ficha radica en que ofrece un caso de uso aplicado de vision por computador para gestion ambiental en paises en desarrollo, con un dataset especifico y currado (2.132 imagenes de entrenamiento, 426 de validacion y 284 de test) procedente de una publicacion cientifica con DOI verificable. El modelo se publica bajo licencia AGPL-3.0, lo que condiciona su uso comercial.

Aunque el modelo no cuenta con descargas ni likes en el momento de la consulta, su interes tecnico reside en la combinacion de una arquitectura YOLO moderna con un dataset regional especifico y un protocolo de evaluacion documentado con metricas por clase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (formato Ultralytics PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una sola etapa (single-stage) de la familia YOLO. Se inicializa desde pesos preentrenados en COCO y se ajusta durante 200 epocas a una resolucion de entrada de 1280 px sobre una unica GPU. No se dispone de informacion detallada sobre el numero total de parametros ni sobre tecnicas especificas de aumento de datos o funciones de perdida empleadas.

El entrenamiento se realiza sobre el dataset "Curated In-Situ Recyclable Waste Dataset (Southeastern Bangladesh)" (CC BY 4.0, DOI 10.5281/zenodo.22043339), con una particion canonica sin fuga de datos de 75/15/10 (2.132 / 426 / 284 imagenes). El modelo se prepara y entrena en la plataforma EVREN. La model card senala que la version a 1280 px mejora el mAP50 en 1,0 punto respecto a la version a 640 px, pero empeora el mAP50-95 en 0,9 puntos, lo que sugiere un compromiso entre velocidad y precision fina de localizacion.

## Capacidades

- Deteccion de objetos en imagenes de espacios publicos con cuatro clases: Paper, Plastic bag, Plastic waste y Plastic Bottle.
- Inferencia a resolucion configurable (el modelo se entrena a 1280 px, pero puede ejecutarse a 640 px para mayor velocidad).
- Integracion con la libreria Ultralytics mediante la API `YOLO` y `model.predict()`.
- Capacidad de visualizacion de resultados con `results[0].show()`.
- No se reportan capacidades de segmentacion, clasificacion, tool calling, agentes, razonamiento multi-paso ni multilingue.

## Casos de uso

- **Monitorizacion ambiental urbana**: el modelo puede desplegarse en camaras fijas o drones para detectar acumulacion de residuos plasticos y papel en espacios publicos, aprovechando su resolucion de 1280 px para identificar objetos pequenos en escenas amplias.
- **Clasificacion automatica en plantas de reciclaje**: con un mAP50 del 66,2% y precision del 67,0%, el modelo puede servir como primera etapa de triaje en cintas transportadoras, separando botellas, bolsas y residuos plasticos antes de una verificacion humana.
- **Auditoria de limpieza municipal**: integrado en aplicaciones moviles o vehiculos de recogida, permite registrar y cuantificar residuos por clase en diferentes zonas de una ciudad, generando datos para politicas de gestion de residuos.
- **Investigacion en vision por computador aplicada**: el modelo y su dataset asociado (DOI 10.5281/zenodo.22043339) sirven como linea base reproducible para comparar detectores modernos en entornos reales de paises en desarrollo.
- **Sistemas de alerta temprana en playas y rios**: la deteccion de bolsas y residuos plasticos en imagenes de zonas costeras o fluviales puede alimentar alertas para equipos de limpieza, con la ventaja de que el modelo se entrena especificamente con imagenes in-situ de Bangladesh.
- **Prototipos de robotica de limpieza**: el modelo puede embeberse en robots o vehiculos autonomos de recogida de residuos, usando la version a 640 px para inferencia en tiempo real en hardware limitado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el dataset "Curated In-Situ Recyclable Waste Dataset (Southeastern Bangladesh)" (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,66197 |
| box mAP@50-95 | 0,52131 |
| Precision | 67,0% |
| Recall | 62,0% |
| F1 | 65,0% |

Resultados por clase (declarados en la model card):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Plastic Bottle | 78,0% | 75,0% | 73,6% |
| Paper | 70,7% | 75,2% | 63,0% |
| Plastic bag | 62,7% | 61,0% | 64,2% |
| Plastic waste | 53,2% | 56,0% | 53,5% |

Comparacion interna declarada: frente a la version a 640 px, el modelo a 1280 px obtiene +1,0 punto en mAP50 y -0,9 puntos en mAP50-95.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un detector YOLO de tamano "s" a 1280 px, se requiere una GPU con al menos 4-8 GB de VRAM, aunque este dato no esta confirmado por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: la model card solo documenta el uso mediante la libreria Ultralytics (`YOLO` + `hf_hub_download`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. La model card menciona una version propia a 640 px del mismo modelo, con la que se compara internamente (mAP50 +1,0 punto y mAP50-95 -0,9 puntos a favor de la version 1280 px). No se han publicado comparaciones con otros detectores como YOLOv8, YOLOv11 o RT-DETR en la informacion disponible.

## Limitaciones y advertencias

- **Licencia AGPL-3.0**: los pesos se producen con Ultralytics YOLO26 (AGPL-3.0), por lo que el uso comercial requiere una licencia Enterprise de Ultralytics. Esto limita su adopcion en productos propietarios.
- **Sesgo geografico**: el modelo se entrena exclusivamente con imagenes de Bangladesh sudoriental, por lo que su rendimiento puede degradarse en otros entornos, condiciones de iluminacion o tipos de residuos distintos.
- **Riesgo de falsos positivos y negativos**: con precision del 67,0% y recall del 62,0%, el modelo comete errores significativos, especialmente en la clase "Plastic waste" (AP@50 del 53,2%), lo que desaconseja su uso sin supervision humana en aplicaciones criticas.
- **Metricas no verificadas**: los resultados de benchmarks declarados por el autor no estan verificados (`verified: false`), por lo que deben tomarse como orientativos.
- **Resolucion de entrada**: el modelo se entrena a 1280 px; ejecutarlo a resoluciones menores puede reducir la precision, aunque la model card sugiere usar 640 px si se prioriza la velocidad.
- **Datos de atribucion**: el uso del modelo requiere citar a los autores del dataset (Mazumder, Hasan y Mohiuddin, 2026) segun la licencia CC BY 4.0.
- **Sin informacion sobre cuantizacion ni despliegue en edge**: no se documentan formatos exportados (ONNX, TensorRT, TFLite) ni requisitos de hardware, lo que dificulta la planificacion de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/bangladesh-waste-yolo26s-1280-v1
- Dataset (DOI): https://doi.org/10.5281/zenodo.22043339
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/bangladesh-waste-yolo26s-1280-v1
- Referencia del dataset: Mazumder, S. H., Hasan, K. N., & Mohiuddin, I. B. (2026). A Systematic Benchmark of Modern Detectors for Real-World Recyclable Waste Detection in Southeastern Bangladesh with Edge Evaluation and Explainability. Waste Management.
