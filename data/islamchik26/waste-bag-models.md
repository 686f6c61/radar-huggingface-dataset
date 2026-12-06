# Islamchik26/waste-bag-models

## Resumen

Waste-bag-models es una coleccion de pesos entrenados para detectar y clasificar bolsas de residuos en fotografias de calle. El repositorio, publicado por el usuario Islamchik26, agrupa trece checkpoints que cubren dos tareas complementarias: segmentacion de instancias (localizar cada bolsa y generar su mascara) y clasificacion (asignar a cada bolsa una de tres categorias: `food_waste`, `general_waste` o `recyclable_waste`, en ese orden). Los pesos provienen del proyecto de codigo abierto waste-bag-segmentation, alojado en GitHub, y estan pensados para usarse a traves de la libreria `wastebags` del propio autor.

La propuesta tecnica combina modelos de dos familias: checkpoints de Ultralytics YOLO11 (variantes n, s y m) para segmentacion de instancias en tiempo real, y arquitecturas de torchvision (Mask R-CNN con backbone ResNet-50-FPN, ResNet-50, EfficientNet-B0 y ConvNeXt-Tiny) tanto para segmentacion como para clasificacion. Ademas de los modelos de una sola etapa, el repositorio incluye clasificadores por bolsa que operan sobre recortes, lo que permite construir un pipeline en dos etapas (deteccion con YOLO11s-seg y clasificacion del recorte con ConvNeXt-Tiny) que alcanza la mejor precision global reportada.

El interes del repositorio es acotado pero claro: ofrece una linea base reproducible y con metricas publicadas para un problema de vision artificial aplicado a la gestion de residuos urbanos, con licencia AGPL-3.0 y un conjunto de datos de entrenamiento de 400 fotos y 1.554 poligonos anotados. No es un modelo de lenguaje ni un modelo fundacional: es una coleccion de pesos de vision entrenados desde cero sobre un dataset pequeno, y debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11-seg (n/s/m), Mask R-CNN R50-FPN, ResNet-50, EfficientNet-B0, ConvNeXt-Tiny |
| Parametros totales | no disponible (depende del checkpoint; YOLO11n-seg ~2,6 M, YOLO11s-seg ~9,4 M, YOLO11m-seg ~20 M, Mask R-CNN R50-FPN ~44 M, ResNet-50 ~25 M, EfficientNet-B0 ~5,3 M, ConvNeXt-Tiny ~28 M, cifras de referencia de las arquitecturas base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (no se documentan en la model card; los checkpoints YOLO admiten exportacion a ONNX/TensorRT via Ultralytics, no verificado en este repo) |
| Idiomas soportados | no disponible (no aplica; el modelo no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (checkpoints Ultralytics para YOLO; `state_dict` de PyTorch para torchvision) |

## Arquitectura y entrenamiento

El repositorio no contiene un unico modelo, sino trece checkpoints independientes. Los de segmentacion de instancias son YOLO11n-seg, YOLO11s-seg y YOLO11m-seg, ajustados desde los pesos preentrenados de Ultralytics, y Mask R-CNN con backbone ResNet-50-FPN de torchvision, ajustado desde los pesos COCO. Los de clasificacion son ResNet-50, EfficientNet-B0 y ConvNeXt-Tiny, ajustados desde pesos ImageNet, en dos variantes: clasificacion de foto completa (una etiqueta por imagen) y clasificacion por bolsa (un recorte por bolsa, con un margen del 10 % sobre la caja). El pipeline en dos etapas encadena un detector YOLO11s-seg con un clasificador por recorte.

Los datos de entrenamiento son 400 fotografias de calle (4 personas x 100 fotos) con 1.554 poligonos de bolsa anotados, recogidos para un proyecto de curso universitario; las fotos no son publicas. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni menciona RLHF/DPO (no aplica a vision). Tampoco se documentan tecnicas de aumento de datos, programacion del learning rate ni recetas de ajuste fino mas alla de la indicacion de que algunas variantes estan "tuned" (ajustadas) y otras entrenadas durante 100 o 30 epocas. La innovacion tecnica destacable es la combinacion de deteccion y clasificacion en dos etapas con clasificadores especificos por bolsa, que mejora la precision fotografica respecto a la clasificacion de foto completa.

## Capacidades

- Segmentacion de instancias: localiza cada bolsa de residuos en la imagen y genera su mascara poligonal.
- Clasificacion de bolsas en tres clases: `food_waste`, `general_waste` y `recyclable_waste` (orden: comida, general, reciclable).
- Clasificacion de foto completa: asigna una unica etiqueta por imagen (una bolsa dominante por foto).
- Clasificacion por recorte: clasifica una bolsa individual a partir de su caja con margen del 10 %.
- Pipeline en dos etapas: deteccion con YOLO11s-seg y clasificacion del recorte con ConvNeXt-Tiny, con recuento agregado por clase (`counts()`).
- Inferencia sobre imagenes RGB de calle; no soporta video de forma nativa en la documentacion, aunque los checkpoints YOLO de Ultralytics pueden procesar secuencias.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Auditoria de residuos en fotos de calle: dado un lote de imagenes tomadas por inspectores, el pipeline en dos etapas detecta cada bolsa y devuelve el recuento por categoria, lo que permite priorizar zonas con mayor presencia de residuos mal separados.
- Clasificacion automatica en puntos limpios o contenedores inteligentes: el clasificador por recorte (ConvNeXt-Tiny, 0,912 de precision fotografica con YOLO11s-seg) puede etiquetar la bolsa depositada y registrar la categoria para estadisticas de reciclaje.
- Generacion de datasets etiquetados: las mascaras de YOLO11m-seg (mask AP 0,660) permiten preanotar nuevas imagenes y reducir el coste de etiquetado manual en proyectos de vision.
- Monitorizacion de campañas de limpieza urbana: comparar recuentos por categoria antes y despues de una intervencion para medir su efecto, usando el recuento agregado `counts()` del predictor.
- Investigacion en segmentacion de instancias con datasets pequenos: los trece checkpoints y sus metricas publicadas sirven como linea base reproducible para comparar arquitecturas (YOLO frente a Mask R-CNN, clasificacion de foto completa frente a por recorte) en un dominio concreto.
- Prototipado de aplicaciones moviles o edge: YOLO11n-seg (mask AP 0,627, mask AP50 0,767) es la variante mas ligera y puede ejecutarse en dispositivos con recursos limitados, aunque no se documentan latencias.
- Educacion y demos: el repositorio incluye instrucciones de uso con `hf_hub_download` y la libreria `wastebags`, lo que facilita montar una demo funcional en pocas lineas de Python.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test (57 fotos, 233 bolsas anotadas; el autor advierte que diferencias inferiores a 0,03 pueden ser ruido):

| Checkpoint | Tarea | Mask AP | Mask AP50 | Precision fotografica | Bag accuracy | Macro-F1 |
|---|---|---|---|---|---|---|
| yolo11n-seg | Segmentacion | 0,627 | 0,767 | - | - | - |
| yolo11s-seg | Segmentacion | 0,635 | 0,780 | - | - | - |
| maskrcnn_r50fpn | Segmentacion | 0,650 | 0,797 | - | - | - |
| yolo11s_100ep | Segmentacion (100 epocas) | 0,617 | 0,783 | - | - | - |
| yolo11s_1024px | Segmentacion (1024 px) | 0,653 | 0,795 | - | - | - |
| yolo11m_640px | Segmentacion (ajustado) | 0,660 | 0,793 | - | - | - |
| maskrcnn_30ep | Segmentacion (30 epocas) | 0,703 | 0,859 | - | - | - |
| resnet50 | Clasificacion foto completa | - | - | 0,772 | - | 0,658 |
| efficientnet_b0 | Clasificacion foto completa | - | - | 0,719 | - | 0,652 |
| convnext_tiny | Clasificacion foto completa | - | - | 0,772 | - | 0,839 |
| crop_resnet50 | Clasificacion por bolsa | - | - | 0,877 | 0,914 | - |
| crop_efficientnet_b0 | Clasificacion por bolsa | - | - | 0,877 | 0,914 | - |
| crop_convnext_tiny | Clasificacion por bolsa | - | - | 0,912 | 0,923 | - |

Notas: en los clasificadores por bolsa, la "bag accuracy" se mide sobre recortes hechos con las cajas anotadas (cota superior); la "precision fotografica" con YOLO11s-seg detectando las bolsas es la metrica realista. No se han publicado resultados de benchmarks estandar (COCO, ImageNet) para estos checkpoints ajustados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia de las arquitecturas base, YOLO11n-seg y EfficientNet-B0 caben en menos de 2 GB; YOLO11s-seg y ConvNeXt-Tiny en torno a 2-4 GB; Mask R-CNN R50-FPN requiere aproximadamente 4-6 GB a resolucion estandar.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las variantes ligeras; para Mask R-CNN o lotes grandes, una RTX 3060/4090 o una A100/H100 segun el throughput requerido.
- Cabe en GPU de consumo: si, las variantes YOLO11n-seg, YOLO11s-seg y los clasificadores por recorte caben en GPUs de consumo (GTX 1650, RTX 3050 en adelante). Mask R-CNN R50-FPN tambien cabe en una RTX 3060 de 12 GB.
- Opciones de despliegue: Ultralytics para los checkpoints YOLO (permite exportacion a ONNX, TensorRT y OpenVINO); la libreria `wastebags` del autor para todos los checkpoints; PyTorch/torchvision para los `state_dict`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a vision).
- Latencia y throughput estimados: no disponibles; la model card no publica tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Waste-bag-models (este repo) | no disponible (ver tabla de specs) | Segmentacion y clasificacion de bolsas de residuos | no aplica | AGPL-3.0 | Hugging Face, 0 descargas |
| YOLO11-seg (Ultralytics, pesos base) | ~2,6 M (n) a ~20 M (m) | Segmentacion de instancias generica (COCO) | no aplica | AGPL-3.0 | Ultralytics, ampliamente usado |
| Mask R-CNN R50-FPN (torchvision, pesos base) | ~44 M | Segmentacion de instancias generica (COCO) | no aplica | BSD-3-Clause (torchvision) | torchvision |
| ConvNeXt-Tiny (torchvision, pesos base) | ~28 M | Clasificacion de imagenes (ImageNet) | no aplica | BSD-3-Clause (torchvision) | torchvision |

La comparativa relevante es frente a los pesos base de los que derivan: este repositorio aporta el ajuste fino al dominio de bolsas de residuos, con metricas especificas del dominio, pero no supera a los modelos genericos en tareas generales. No se dispone de comparativas con otros modelos especializados en clasificacion de residuos en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeno (400 fotos, 1.554 poligonos) y recogido por cuatro personas; el rendimiento caera en escenas visualmente distintas (otras ciudades, iluminacion, tipos de bolsa).
- El split de test es de solo 57 fotos y 233 bolsas; el propio autor advierte que diferencias inferiores a 0,03 en las metricas pueden ser ruido estadistico.
- Las fotos de entrenamiento no son publicas, lo que dificulta la reproducibilidad y la auditoria del dataset.
- Riesgo de falsos positivos y negativos en escenas con oclusiones, bolsas amontonadas o residuos sueltos que no estan dentro de una bolsa.
- La clasificacion por recorte depende de la calidad de la deteccion previa; la "bag accuracy" reportada (0,914-0,923) es una cota superior medida con cajas anotadas, no con detecciones reales.
- Licencia AGPL-3.0: el uso comercial en un servicio en red obliga a liberar el codigo fuente derivado; los pesos YOLO heredan la licencia AGPL-3.0 de Ultralytics. Revisar implicaciones antes de integrar en productos propietarios.
- No hay soporte documentado de cuantizacion ni de exportacion a formatos distintos de `.pt` en este repositorio; cualquier optimizacion para produccion requiere trabajo adicional.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.
- No se documentan sesgos especificos, pero al ser un dataset de cuatro recolectores y un entorno geografico concreto, es probable un sesgo hacia ese contexto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Islamchik26/waste-bag-models
- Proyecto en GitHub: https://github.com/Islamchik26/waste-bag-segmentation
- Documentacion del metodo de evaluacion: https://github.com/Islamchik26/waste-bag-segmentation/blob/main/docs/method.md
- Ultralytics YOLO11 (pesos base): https://github.com/ultralytics/ultralytics
- torchvision (Mask R-CNN, ResNet, EfficientNet, ConvNeXt): https://github.com/pytorch/vision
