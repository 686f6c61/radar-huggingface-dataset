# berkimren/taco-yolov8s-seg-640-v1

## Resumen

`taco-yolov8s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLOv8s-seg, entrenado por el usuario `berkimren` para detectar y segmentar basura y residuos en entornos reales ("in the wild") sobre el conjunto de datos TACO (Trash Annotations in Context), con 60 categorias. El modelo parte de pesos preentrenados en COCO y se ha ajustado a resolucion de 640 px durante un maximo de 100 epocas en una unica GPU.

Se trata de un baseline experimental, no de un detector listo para produccion: el propio autor advierte que las metricas son bajas (box mAP@50 del 15,8 %, mask mAP@50 del 15,4 %, con un recall global del 18,8 %). Su relevancia radica en servir como punto de partida reproducible para tareas de vision por computador orientadas a medio ambiente, litter detection y clasificacion de residuos, y en la disponibilidad de un dataset TACO corregido en orientacion EXIF y formato COCO.

El modelo se distribuye bajo licencia AGPL-3.0 (heredada de Ultralytics YOLO) y su uso comercial requiere una licencia Enterprise de Ultralytics. El repositorio tiene un tamano practicamente nulo (0,0 GB) y 17 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s-seg (Ultralytics), detector de una etapa con rama de segmentacion de instancias |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en PyTorch; exportable a ONNX/TensorRT via Ultralytics) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con Ultralytics YOLO |

## Arquitectura y entrenamiento

YOLOv8s-seg es un detector de objetos de una etapa con backbone CSPDarknet y cabeza de segmentacion que predice mascaras por instancia ademas de cajas delimitadoras. La variante "s" (small) es la segunda mas ligera de la familia YOLOv8-seg, pensada para un equilibrio entre precision y coste computacional. El modelo se entrena desde pesos preentrenados en COCO y se ajusta a 640 px durante hasta 100 epocas en una sola GPU.

Los datos de entrenamiento provienen del dataset `berkimren/taco-litter-exif-fixed-coco`, una version corregida del TACO original (1.500 imagenes y 4.784 anotaciones en 60 categorias). El autor horneo la orientacion EXIF en los pixeles para que las imagenes y las anotaciones coincidan en herramientas que ignoran EXIF, y aplanó la estructura de carpetas en una unica carpeta `images`. No se incluye split de validacion en el repositorio del dataset. El entrenamiento se realizo en la plataforma EVREN. No se documenta el uso de tecnicas como RLHF, DPO, decodificacion especulativa o atencion lineal, que no aplican a un detector de vision.

## Capacidades

- Deteccion de objetos y segmentacion de instancias en imagenes de basura y residuos en entornos reales.
- Clasificacion en 60 categorias de residuos (botellas, latas, bolsas, papel, plasticos, vidrio, metal, etc.), con rendimiento muy desigual entre clases.
- Prediccion de cajas delimitadoras y mascaras por instancia mediante la API de Ultralytics (`model.predict`).
- Soporte de resolucion de entrada de 640 px (configurable en la llamada a `predict`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente visual.
- Exportable a formatos de despliegue de Ultralytics (ONNX, TensorRT, OpenVINO, etc.) segun la documentacion de la libreria.

## Casos de uso

- **Monitorizacion de espacios publicos con camaras fijas**: el modelo puede procesar fotogramas a 640 px para localizar residuos en parques, playas o calles, generando alertas de limpieza. Es adecuado como baseline para validar pipelines de captura antes de invertir en un detector afinado.
- **Clasificacion de residuos para reciclaje**: las categorias de TACO (botellas de plastico, latas, carton corrugado, etc.) permiten prototipar sistemas de separacion en plantas o puntos limpios, aunque las clases con AP@50 cercano a 0 (bateria, vidrio roto, metal) requieren reentrenamiento.
- **Analisis de litter en estudios medioambientales**: el modelo puede servir para cuantificar densidad y tipos de residuos en imagenes recogidas en campo, como paso previo a un analisis estadistico con un detector mejor entrenado.
- **Prototipado de aplicaciones moviles de citizen science**: al ser YOLOv8s-seg, es lo bastante ligero para ejecutarse en dispositivos edge o moviles mediante exportacion ONNX/TFLite, permitiendo que ciudadanos fotografien residuos y obtengan una etiqueta aproximada.
- **Generacion de mascaras para anotacion asistida**: las predicciones de segmentacion pueden usarse como preanotaciones en herramientas como CVAT o Label Studio, reduciendo el coste de etiquetado manual en nuevos datasets de residuos.
- **Benchmark interno de referencia**: dado que el autor lo declara explicitamente como baseline, es util como punto de comparacion para medir la mejora de nuevos entrenamientos (mas epocas, data augmentation, modelos mayores como YOLOv8m/l-seg) sobre el mismo dataset TACO.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el dataset `berkimren/taco-litter-exif-fixed-coco` (TACO, 60 clases). No verificados (`verified: false`).

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 15,8 % | 15,4 % |
| mAP@50-95 | 14,0 % | 12,0 % |
| Precision | 37,5 % | 37,2 % |
| Recall | 18,8 % | 18,5 % |

Rendimiento por clase (AP@50, seleccion de las clases con mejor y peor resultado):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Aerosol | 74,5 % | 75,0 % | 50,0 % |
| Food Can | 72,0 % | 36,4 % | 75,0 % |
| Clear plastic bottle | 52,9 % | 42,1 % | 53,7 % |
| Foam food container | 50,5 % | 45,9 % | 50,0 % |
| Plastic glooves | 49,8 % | 38,5 % | 77,0 % |
| Foam cup | 49,6 % | 51,0 % | 50,0 % |
| Glass bottle | 16,6 % | 24,4 % | 34,2 % |
| Cigarette | 8,7 % | 24,2 % | 11,8 % |
| Battery | 0,0 % | 0,0 % | 0,0 % |
| Broken glass | 0,0 % | 0,0 % | 0,0 % |
| Scrap metal | 0,0 % | 0,0 % | 0,0 % |

El autor advierte explicitamente de que las puntuaciones son bajas y que el modelo debe tratarse como un baseline, no como un detector terminado. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la informacion proporcionada. Al tratarse de YOLOv8s-seg a 640 px, es esperable un consumo bajo (tipicamente por debajo de 2 GB en FP32 y menos en FP16/INT8), pero el dato no esta confirmado por el autor.
- **GPU recomendadas**: no disponible. El entrenamiento se realizo en una unica GPU en la plataforma EVREN, sin especificar el modelo.
- **Compatibilidad con GPU de consumo**: no confirmada en la informacion disponible; por el tamano de la variante "s" de YOLOv8-seg, es previsible que quepa en GPU de consumo como RTX 3060 o superiores, pero no hay dato oficial.
- **Opciones de despliegue**: la model card muestra carga mediante `huggingface_hub.hf_hub_download` y `ultralytics.YOLO`, con `model.predict("image.jpg", imgsz=640)`. No se documentan despliegues con vLLM, llama.cpp ni Ollama (no aplican a un modelo de vision). La exportacion a ONNX/TensorRT es posible a traves de Ultralytics, aunque no se documenta en la model card.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, la propia familia Ultralytics YOLOv8-seg ofrece variantes n/s/m/l/x con distinto equilibrio precision-coste, y el dataset TACO original (Proença & Simões, 2020) ha sido utilizado por otros detectores de litter, pero no se dispone de metricas comparativas en la informacion suministrada.

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| taco-yolov8s-seg-640-v1 | no disponible | 640 px | box mAP@50 15,8 % | AGPL-3.0 | Hugging Face |
| Alternativas de la familia YOLOv8-seg (n/m/l/x) | no disponible | configurable | no disponible | AGPL-3.0 | Ultralytics |
| Otros detectores sobre TACO | no disponible | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- **Rendimiento global bajo**: box mAP@50 del 15,8 % y recall del 18,8 %; el autor lo declara baseline y no detector terminado.
- **Clases con AP@50 nulo o casi nulo**: Battery, Broken glass, Scrap metal, Other plastic cup, Carded blister pack y Plastified paper bag obtienen 0,0 %; otras como Squeezable tube (0,8 %), Shoe (0,7 %) o Meal carton (0,6 %) son practicamente inutilizables.
- **Precision baja**: 37,5 % en caja implica una proporcion alta de falsos positivos.
- **Sesgos del dataset**: TACO recoge imagenes de fuentes con licencias abiertas y contextos geograficos y de iluminacion limitados; el modelo puede generalizar mal a dominios no representados (interiores, condiciones nocturnas, residuos industriales).
- **Riesgo de alucinacion**: en vision, el equivalente es la deteccion de objetos inexistentes o la asignacion de clases erroneas, agravado por la precision del 37,5 %.
- **Licencia AGPL-3.0**: los pesos se produjeron con Ultralytics YOLO, por lo que el uso comercial requiere una licencia Enterprise de Ultralytics. Las anotaciones del dataset son CC BY 4.0, pero las fotos individuales provienen de fuentes con licencias abiertas diversas y deben verificarse antes de reutilizarse.
- **Sin split de validacion incluido**: el dataset `berkimren/taco-litter-exif-fixed-coco` no incluye split, lo que dificulta reproducir las metricas declaradas.
- **Tamano de repo 0,0 GB**: el repositorio aparece practicamente vacio en el momento de la consulta; conviene verificar la disponibilidad real de `best.pt` antes de integrarlo en un pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/taco-yolov8s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/taco-litter-exif-fixed-coco
- Paper TACO (DOI): https://doi.org/10.48550/arXiv.2003.06975
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/taco-yolov8s-seg-640-v1
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
