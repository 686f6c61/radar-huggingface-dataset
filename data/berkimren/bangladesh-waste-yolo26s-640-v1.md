# berkimren/bangladesh-waste-yolo26s-640-v1

## Resumen

`bangladesh-waste-yolo26s-640-v1` es un modelo de deteccion de objetos basado en la arquitectura YOLO26S de Ultralytics, entrenado por el usuario berkimren para identificar residuos reciclables (botellas de plastico, papel, bolsas de plastico y otros residuos plasticos) en espacios publicos al aire libre de Bangladesh. Se trata de un fine-tuning desde pesos preentrenados en COCO, a resolucion de 640 px y durante 100 epocas sobre una unica GPU.

El modelo resuelve un problema concreto de vision por computador aplicada a la gestion de residuos: la deteccion automatica de materiales reciclables en condiciones reales de exterior, con iluminacion variable y objetos deformados o parcialmente ocluidos. Es relevante para proyectos de economia circular, monitorizacion ambiental y sistemas de reciclaje automatizado en paises de renta baja y media, donde los datasets especificos de residuos locales son escasos.

El modelo se distribuye en formato de pesos de Ultralytics (`best.pt`) y se integra directamente con la libreria `ultralytics`. Su rendimiento declarado es de 65,2 % de mAP@50 y 53,1 % de mAP@50-95 sobre el conjunto de validacion del dataset de residuos reciclables de Bangladesh.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO26, detector de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Resolucion de entrada | 640 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`, formato Ultralytics) |
| Clases detectadas | 4: Plastic Bottle, Paper, Plastic bag, Plastic waste |
| Libreria | ultralytics |
| Tarea | object-detection |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una etapa (single-stage) con backbone, neck y cabeza de deteccion. Se partio de pesos preentrenados en COCO y se realizo un fine-tuning completo sobre el dataset de residuos reciclables de Bangladesh durante 100 epocas, a 640 px de resolucion y en una sola GPU. No se ha documentado en la informacion disponible si se aplicaron tecnicas especificas de aumento de datos, funciones de perdida modificadas o estrategias de congelacion de capas.

El dataset de entrenamiento es el "Curated In-Situ Recyclable Waste Dataset (Southeastern Bangladesh)" (CC BY 4.0, DOI 10.5281/zenodo.22043339), con una particion canonica sin fugas de datos de 75/15/10 (2.132 imagenes de entrenamiento, 426 de validacion y 284 de test). El entrenamiento se realizo en la plataforma EVREN. No se dispone de informacion sobre el numero total de imagenes del dataset completo ni sobre la composicion detallada por clase en cada split.

## Capacidades

- Deteccion de objetos en imagenes de exterior con cuatro clases de residuos reciclables: botellas de plastico, papel, bolsas de plastico y residuos plasticos genericos.
- Localizacion precisa mediante cajas delimitadoras (bounding boxes) con puntuaciones de confianza.
- Inferencia sobre imagenes individuales a traves de la API de Ultralytics (`model.predict`).
- Capacidad de procesamiento por lotes y en video, heredada de la libreria Ultralytics.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje, al ser un modelo puramente de vision.
- No dispone de modo thinking ni capacidades multimodales de texto.

## Casos de uso

- Monitorizacion de contenedores y puntos de reciclaje: el modelo puede procesarse sobre imagenes capturadas por camaras fijas en estaciones de reciclaje para estimar la presencia y tipo de residuos acumulados, gracias a su deteccion de cuatro clases especificas y su resolucion de 640 px.
- Clasificacion automatica en plantas de separacion: integrado en cintas transportadoras con camaras industriales, permite identificar botellas, papel y bolsas de plastico para activar mecanismos de separacion neumatica o mecanica.
- Limpieza de espacios publicos con drones o robots: al ser un modelo YOLO ligero (variante S), puede desplegarse en plataformas embebidas con GPU integrada para detectar residuos en parques, playas y calles.
- Aplicaciones ciudadanas de reporte de residuos: una aplicacion movil puede usar el modelo para etiquetar automaticamente fotos enviadas por usuarios y clasificar el tipo de residuo antes de enviarlo a un sistema de gestion.
- Auditoria ambiental y estudios de contaminacion: investigadores pueden procesar grandes volumenes de imagenes de campo para cuantificar la distribucion de residuos por tipo en zonas geograficas concretas.
- Sistemas de recompensa por reciclaje: en estaciones inteligentes de reciclaje, el modelo puede validar que el objeto depositado corresponde a la categoria esperada antes de emitir una recompensa al usuario.
- Control de calidad en lineas de reciclaje: verificacion de que los materiales separados cumplen las especificaciones (por ejemplo, detectar bolsas de plastico contaminando un lote de papel).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validacion del "Curated In-Situ Recyclable Waste Dataset (Southeastern Bangladesh)":

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 65,2 % |
| mAP@50-95 (box) | 53,1 % |
| Precision | 66,6 % |
| Recall | 62,5 % |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Plastic Bottle | 78,6 % | 78,9 % | 71,0 % |
| Paper | 68,1 % | 76,6 % | 54,4 % |
| Plastic bag | 62,5 % | 65,6 % | 56,6 % |
| Plastic waste | 48,1 % | 59,1 % | 47,2 % |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros detectores sobre el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo YOLO de la variante S a 640 px, la inferencia suele requerir menos de 1 GB de VRAM en precision FP32, pero este dato no esta confirmado por el autor.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizo en una unica GPU, sin detallar el modelo.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido de la variante S, pero no confirmado en la informacion disponible.
- Opciones de despliegue: la libreria `ultralytics` (PyTorch) es la via documentada en la model card. No se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada frente a otros detectores (por ejemplo, variantes YOLOv8, YOLO11, RT-DETR o Faster R-CNN) sobre el mismo dataset. La model card no incluye tabla comparativa con alternativas.

## Limitaciones y advertencias

- El rendimiento en la clase "Plastic waste" es notablemente inferior al resto (AP@50 de 48,1 % y recall de 47,2 %), lo que indica dificultades para detectar residuos plasticos genericos.
- El recall en la clase "Paper" es bajo (54,4 %), lo que implica una tasa significativa de falsos negativos en ese material.
- El modelo esta entrenado especificamente con datos de Bangladesh; su generalizacion a otras regiones, condiciones climaticas o tipos de residuos no esta validada.
- La licencia AGPL-3.0 de los pesos (heredada de Ultralytics YOLO26) implica que el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0, por lo que cualquier uso debe citar a los autores del dataset.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.
- No se ha publicado informacion sobre sesgos, robustez ante condiciones adversas (lluvia, poca luz, oclusion) ni evaluacion en el conjunto de test.
- No se documentan tecnicas de cuantizacion ni formatos de exportacion alternativos, lo que limita el despliegue en hardware no compatible con PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/bangladesh-waste-yolo26s-640-v1
- Dataset (DOI): https://doi.org/10.5281/zenodo.22043339
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/bangladesh-waste-yolo26s-640-v1
- Cita del dataset: Mazumder, S. H., Hasan, K. N., & Mohiuddin, I. B. (2026). A Systematic Benchmark of Modern Detectors for Real-World Recyclable Waste Detection in Southeastern Bangladesh with Edge Evaluation and Explainability. Waste Management.
