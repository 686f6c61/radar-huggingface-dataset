# abdullahg7/cardd-yolov8s

## Resumen

El repositorio `abdullahg7/cardd-yolov8s` (también conocido como AUTOPS YOLO Models) agrupa varios checkpoints de detección y segmentación de instancias basados en la familia YOLO de Ultralytics, ajustados sobre el conjunto de datos CarDD para identificar y segmentar seis tipos de daños en carrocerías de vehículos. El autor, abdullahg7, publica cuatro versiones numeradas según el esquema `V<versión del modelo>.<versión de Ultralytics>`, siendo la recomendada la V3.0.8.4.226 basada en YOLO26s-seg.

El modelo resuelve un problema concreto del sector asegurador y de la inspección de vehículos: la evaluación automática de daños a partir de fotografías. Con 10,4 millones de parámetros y 34,3 GFLOPs, la versión recomendada obtiene 62,7 de box AP y 57,9 de mask AP (COCO AP, IoU 0,50-0,95) sobre el conjunto de test oficial de CarDD, superando al mejor modelo del artículo original (DCN+ con ResNet-101) en box AP y mask AP.

Su relevancia radica en que demuestra que modelos ligeros de la familia YOLO, entrenables en una GPU de portátil de 4 GB, pueden igualar o superar a arquitecturas de segmentación de dos etapas mucho más pesadas en una tarea vertical específica. El repositorio ocupa 0,1 GB e incluye pesos en formato `.pt` de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (Ultralytics): YOLOv8s, YOLO11s-seg y YOLO26s-seg según versión |
| Parametros totales | 11,8 M (V2.8.0.196), 10,1 M (V2.8.4.226), 10,4 M (V3.0.8.4.226) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos `.pt` de Ultralytics; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (etiqueta `en` en la model card; las clases son nombres en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (checkpoints de Ultralytics) |

## Arquitectura y entrenamiento

Los modelos son detectores/segmentadores de instancias de una etapa de la familia YOLO de Ultralytics. La versión V1.8.0.196 es solo de detección (YOLOv8s); las versiones V2.8.0.196, V2.8.4.226 y V3.0.8.4.226 son de segmentación (YOLOv8s-seg, YOLO11s-seg y YOLO26s-seg respectivamente). El modelo base declarado es `ultralytics/ultralytics`. La cabeza de segmentación produce máscaras por instancia además de las cajas delimitadoras, lo que permite cuantificar el área dañada y no solo localizarla.

El ajuste fino se realizó sobre el conjunto CarDD (Car Damage Detection), con seis clases: `dent`, `scratch`, `crack`, `glass_shatter`, `lamp_broken` y `tire_flat`. Los tamaños de entrenamiento fueron 1024 px para las versiones V1 y V2.8.0.196, y 736 px para V2.8.4.226 y V3.0.8.4.226. La versión recomendada se entrenó durante 50 épocas a 736 px; según las curvas de validación, la mAP sube hasta aproximadamente la época 40 y luego se estabiliza sin caída, lo que sugiere ausencia de sobreajuste. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión.

Como innovación destacable, la model card reporta que V3.0.8.4.226 (YOLO26s-seg) supera al mejor modelo del artículo de CarDD (DCN+ ResNet-101) en box AP (62,7 frente a 60,6) y mask AP (57,9 frente a 57,0), con 10,4 M de parámetros y entrenamiento en una GPU de portátil de 4 GB. También se advierte de que la versión V2.8.0.196 aparece marcada como "unsafe" en Hugging Face por un `getattr` en la cabeza de segmentación de Ultralytics 8.0.x, no por contenido malicioso.

## Capacidades

- Detección de objetos en imágenes de vehículos con seis clases de daño: abolladura (`dent`), rayón (`scratch`), grieta (`crack`), rotura de cristal (`glass_shatter`), faro roto (`lamp_broken`) y neumático pinchado (`tire_flat`).
- Segmentación de instancias: genera máscaras por píxel para cada daño detectado, además de las cajas delimitadoras.
- Salida en formato COCO (cajas y máscaras) evaluable con `pycocotools`.
- Funciona con el pipeline `object-detection` de Hugging Face y con la librería Ultralytics.
- Capacidades multilingües: no aplica; el modelo no procesa texto, solo imágenes, y las etiquetas de clase están en inglés.
- No dispone de tool calling, razonamiento multi-paso, modo thinking, visión-lenguaje ni audio: es un modelo puramente de visión por computador.

## Casos de uso

- **Peritaje automático en seguros de automóvil**: el modelo segmenta cada daño y permite estimar el área afectada (máscara) y su localización (caja) a partir de fotos del vehículo, lo que acelera la valoración inicial de siniestros y reduce la intervención manual del perito.
- **Aplicación móvil de autoevaluación de daños**: la app AUTOPS (repositorio del autor) usa estos pesos para que el usuario fotografíe su coche y obtenga un inventario de daños; el tamaño de 23,3 MB y los 14,2 ms de inferencia en una RTX 3050 Laptop lo hacen viable en equipos modestos y en despliegue edge.
- **Triaje de siniestros en aseguradoras**: clasificar automáticamente las fotos recibidas según el tipo y gravedad del daño para enrutar los casos a peritaje presencial o a liquidación exprés, usando las clases `glass_shatter`, `lamp_broken` o `tire_flat` como indicadores de gravedad.
- **Inspección de flotas y alquiler de vehículos**: comparar el estado del vehículo antes y después del alquiler mediante detección y segmentación de daños, generando evidencia objetiva para cobrar o eximir fianzas.
- **Control de calidad en talleres y concesionarios**: documentar el estado de entrada y salida de vehículos con máscaras de daño superpuestas, integrable en un flujo de recepción con captura de imágenes.
- **Generación de datasets y anotación asistida**: usar las predicciones del modelo como preanotaciones (cajas y máscaras) para acelerar el etiquetado de nuevas imágenes de daños en carrocería, reduciendo el coste de anotación manual.
- **Análisis de siniestralidad a escala**: procesar lotes de imágenes de siniestros para extraer estadísticas por tipo de daño y tamaño de objeto (los buckets AP_S, AP_M y AP_L permiten priorizar la revisión de daños pequeños, donde el modelo es más débil).

## Benchmarks y rendimiento

Resultados en el conjunto de test oficial de CarDD (374 imágenes, 785 instancias), COCO AP con IoU 0,50-0,95, calculados con `pycocotools`.

### Box AP

| Version | AP | AP50 | AP75 | AP_S | AP_M | AP_L |
|---|---|---|---|---|---|---|
| V2.8.0.196 | 58,3 | 75,2 | 62,4 | 39,1 | 46,4 | 60,2 |
| V2.8.4.226 | 59,8 | 75,5 | 63,6 | 36,7 | 53,2 | 64,2 |
| V3.0.8.4.226 | 62,7 | 79,5 | 65,6 | 38,9 | 57,2 | 69,5 |

### Mask AP

| Version | AP | AP50 | AP75 | AP_S | AP_M | AP_L |
|---|---|---|---|---|---|---|
| V2.8.0.196 | 55,5 | 74,9 | 55,7 | 34,2 | 44,3 | 58,7 |
| V2.8.4.226 | 54,6 | 73,7 | 54,8 | 31,9 | 48,3 | 59,1 |
| V3.0.8.4.226 | 57,9 | 76,7 | 58,2 | 36,0 | 51,1 | 65,8 |

### Mask AP por clase (V3.0.8.4.226)

| Clase | V2.8.0.196 | V2.8.4.226 | V3.0.8.4.226 |
|---|---|---|---|
| dent | 34,9 | 33,5 | 38,5 |
| scratch | 30,0 | 30,1 | 31,1 |
| crack | 20,5 | 14,4 | 19,3 |
| glass_shatter | 87,9 | 90,6 | 93,6 |
| lamp_broken | 73,0 | 72,0 | 77,2 |
| tire_flat | 86,8 | 87,2 | 88,0 |

### Comparación con el artículo de CarDD (Mask AP)

| Método | Box AP50 | Box AP | Mask AP50 | Mask AP |
|---|---|---|---|---|
| Mask R-CNN | 67,7 | 51,1 | 66,0 | 49,4 |
| Cascade Mask R-CNN | 65,4 | 52,0 | 63,9 | 49,2 |
| GCNet | 69,3 | 52,6 | 67,6 | 50,9 |
| HTC | 68,4 | 53,4 | 65,8 | 50,9 |
| DCN | 69,8 | 54,3 | 68,7 | 52,5 |
| DCN+ (mejor del artículo) | 78,8 | 60,6 | 77,7 | 57,0 |
| V2.8.0.196 | 75,2 | 58,3 | 74,9 | 55,5 |
| V3.0.8.4.226 | 79,5 | 62,7 | 76,7 | 57,9 |

### Tamaño y velocidad

| Version | Params | GFLOPs | Tamaño de archivo | Inferencia (RTX 3050 Laptop) |
|---|---|---|---|---|
| V2.8.0.196 | 11,8 M | 39,9 | 23,9 MB | 21,9 ms a 1024 px |
| V2.8.4.226 | 10,1 M | 32,9 | 20,5 MB | 13,6 ms a 736 px |
| V3.0.8.4.226 | 10,4 M | 34,3 | 23,3 MB | 14,2 ms a 736 px |

## Requisitos de hardware

- **VRAM estimada para inferencia**: no se publica una cifra explícita de VRAM; con 10,4 M de parámetros y 23,3 MB de pesos, la huella de memoria es muy reducida y cabe holgadamente en GPUs de consumo. El autor indica que el entrenamiento se realizó en una GPU de portátil de 4 GB.
- **GPU recomendadas**: el modelo se entrenó y evaluó en una RTX 3050 Laptop; por su tamaño cabe en cualquier GPU consumer moderna (RTX 3060, 4060, 4090) y en GPUs de datacenter como A100 o H100, aunque estas últimas son sobredimensionadas para un modelo de este tamaño.
- **Cabe en GPU consumer**: sí, en cualquier GPU consumer con al menos unos pocos GB de VRAM, y probablemente también en CPU con latencia mayor (no se documenta la latencia en CPU).
- **Opciones de despliegue**: librería Ultralytics (requiere 8.4.226 o superior para V3.0.8.4.226; 8.0.196 para V1 y V2.8.0.196), pipeline `object-detection` de Hugging Face. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni formatos GGUF.
- **Latencia y throughput**: 14,2 ms por imagen a 736 px en RTX 3050 Laptop para V3.0.8.4.226 (aproximadamente 70 imágenes por segundo en esa GPU); 13,6 ms para V2.8.4.226 y 21,9 ms a 1024 px para V2.8.0.196. No se documenta throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Mask AP (CarDD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V3.0.8.4.226 (YOLO26s-seg) | 10,4 M | No aplica | 57,9 | AGPL-3.0 | Hugging Face (este repo) |
| V2.8.0.196 (YOLOv8s-seg) | 11,8 M | No aplica | 55,5 | AGPL-3.0 | Hugging Face (este repo) |
| DCN+ ResNet-101 (artículo CarDD) | No disponible en la información | No aplica | 57,0 | No disponible | No disponible como pesos públicos en la información proporcionada |
| Mask R-CNN (ResNet-101) | No disponible en la información | No aplica | 49,4 | No disponible | Implementaciones públicas (no específicas de CarDD) |

La comparativa se limita a los modelos reportados en la model card. Frente a DCN+ ResNet-101, V3.0.8.4.226 gana en box AP (62,7 frente a 60,6) y mask AP (57,9 frente a 57,0), y es mejor en objetos pequeños y medianos (AP_S 36,0 frente a 34,6; AP_M 51,1 frente a 44,0), mientras que DCN+ mantiene ventaja en objetos grandes (AP_L 71,6 frente a 65,8). Por clase, V3.0.8.4.226 es superior en `crack` (+2,7), `glass_shatter` (+4,0) y `lamp_broken` (+6,4), y queda por detrás en `dent` (−2,0), `scratch` (−3,2) y `tire_flat` (−2,0).

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos demográficos ni geográficos; el modelo se entrenó exclusivamente con el dataset CarDD, por lo que su rendimiento puede degradarse con imágenes de vehículos, iluminación o ángulos distintos a los del conjunto de entrenamiento.
- **Riesgo de alucinación**: como detector, puede producir falsos positivos (daños inexistentes) y falsos negativos, especialmente en las clases más difíciles: `crack` (mask AP 19,3) y `scratch` (31,1) son las de peor rendimiento, y los objetos pequeños tienen AP_S de 36,0 en máscara.
- **Limitaciones de contexto o idioma**: no procesa texto ni tiene ventana de contexto; las etiquetas de clase están en inglés. No se documenta soporte para daños fuera de las seis clases de CarDD.
- **Restricciones de licencia**: AGPL-3.0. Es una licencia copyleft que obliga a liberar el código fuente de las obras derivadas que se distribuyan o se ofrezcan como servicio en red; para uso comercial propietario conviene revisar con asesoría legal o contactar con el autor para una licencia alternativa. Además, los modelos base de Ultralytics tienen sus propias condiciones de licencia que deben respetarse.
- **Caveats para producción**: la versión V2.8.0.196 está marcada como "unsafe" por Hugging Face debido a un `getattr` en la cabeza de segmentación de Ultralytics 8.0.x; como con cualquier archivo pickle, solo deben cargarse pesos de fuentes de confianza. La versión recomendada V3.0.8.4.226 requiere Ultralytics 8.4.226 o superior. La compatibilidad de pesos entre versiones de Ultralytics no está garantizada.
- **Alcance limitado**: el modelo está especializado en daños de carrocería de vehículos; no es un detector de objetos genérico ni un modelo de visión-lenguaje, y no debe usarse para tareas fuera de su dominio de entrenamiento sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullahg7/cardd-yolov8s
- Repositorio de la aplicación AUTOPS: https://github.com/AbdullahG7/AUTOPS
- Sitio del dataset CarDD: https://cardd-ustc.github.io
- Repositorio base de Ultralytics: https://github.com/ultralytics/ultralytics
