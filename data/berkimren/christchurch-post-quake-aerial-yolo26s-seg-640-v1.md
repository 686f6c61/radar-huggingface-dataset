# berkimren/christchurch-post-quake-aerial-yolo26s-seg-640-v1

## Resumen
christchurch-post-quake-aerial-yolo26s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren, para detectar y segmentar edificios y vehículos en fotografías aéreas tomadas tras el terremoto de Christchurch de febrero de 2011. Se entrenó desde pesos preentrenados en COCO a una resolución de 640 px durante un máximo de 100 épocas en una sola GPU.

El modelo resuelve una tarea concreta de respuesta ante desastres: la identificación rápida de infraestructura y vehículos en imágenes aéreas de zonas afectadas. Con solo dos clases, ofrece una precisión declarada de 87,8 % de mAP@50 en cajas y 87,7 % en máscaras, junto con 61,9 % de mAP@50-95 en cajas y 56,8 % en máscaras.

Es relevante porque demuestra cómo un modelo YOLO26 de tamaño pequeño puede especializarse en un dominio crítico con un conjunto de datos reducido (202 teselas a 10 cm/píxel) y proporcionar una línea base reproducible para tareas de análisis de daños estructurales en imágenes aéreas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), red de segmentación de instancias de una etapa |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`) |
| Resolución de entrada | 640 px |
| Clases | 2 (building, vehicle) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura YOLO26S-SEG de Ultralytics, una red de segmentación de instancias de una sola etapa que predice simultáneamente cajas delimitadoras y máscaras por instancia. Se inicializó desde pesos preentrenados en COCO y se ajustó finamente con una resolución de entrada de 640 px durante hasta 100 épocas en una sola GPU.

El conjunto de datos de entrenamiento es `berkimren/christchurch-post-quake-aerial-yoloseg` (CC BY 4.0), compuesto por 202 teselas de 600x600 px a 10 cm por píxel de fotografías aéreas tomadas dos días después del terremoto de Christchurch. Contiene 3.329 polígonos: 1.100 de edificios y 2.229 de vehículos, con los camiones incluidos en la clase vehicle y sin etiquetas de vegetación. La partición es por área (130/24/48), con el split de test en una imagen separada y el de validación en una franja adyacente a las teselas de entrenamiento. El entrenamiento se realizó en la plataforma EVREN.

## Capacidades
- Segmentación de instancias de edificios y vehículos en imágenes aéreas a 10 cm/píxel.
- Detección y segmentación con una sola pasada de inferencia (YOLO, una etapa).
- Clases exclusivas: `building` y `vehicle` (incluye camiones).
- Inferencia a 640 px de resolución, compatible con la API de Ultralytics.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de modalidades distintas de la imagen.

## Casos de uso
- Evaluación rápida de daños tras un terremoto: el modelo segmenta edificios y vehículos en ortofotos aéreas para estimar áreas afectadas y localizar vehículos atrapados o desplazados.
- Cartografía de emergencia: generación automática de capas vectoriales de edificios y vehículos a partir de imágenes aéreas para su integración en sistemas GIS de respuesta a desastres.
- Planificación de rutas de rescate: la detección de vehículos permite identificar obstrucciones y zonas con presencia de vehículos en vías afectadas.
- Seguimiento y monitorización post-desastre: comparación de segmentaciones entre distintas fechas para detectar cambios en la ocupación de edificios y vehículos.
- Apoyo a seguros y evaluación de siniestros: cuantificación de la superficie de edificios expuestos y de vehículos siniestrados en zonas delimitadas.
- Investigación en visión por computador para respuesta ante desastres: línea base reproducible para entrenar y comparar modelos de segmentación en imágenes aéreas.
- Análisis de ocupación del suelo a escala urbana: extracción de máscaras de edificios y vehículos para estudios de densidad y movilidad.

## Benchmarks y rendimiento

Resultados de validación declarados por el autor:

| Métrica | Box | Mask |
|---|---|---|
| mAP@50 | 87,8 % | 87,7 % |
| mAP@50-95 | 61,9 % | 56,8 % |
| Precision | 81,7 % | 81,9 % |
| Recall | 82,2 % | 82,3 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| vehicle | 91,0 % | 82,5 % | 89,7 % |
| building | 84,6 % | 80,9 % | 74,6 % |

Estos valores no están verificados (`verified: false` en el model-index) y corresponden al conjunto de validación del propio dataset.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita en la información proporcionada; al tratarse de un modelo YOLO26S-SEG a 640 px, su tamaño es reducido, pero no se indica el consumo de memoria.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una sola GPU sin especificarse el modelo.
- Compatibilidad con GPU de consumo: no disponible explícitamente; por el tamaño S del modelo es previsible que sea viable, pero no se confirma en la información.
- Opciones de despliegue: librería Ultralytics (API `YOLO`), con inferencia mediante `model.predict("image.jpg", imgsz=640)`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Clases | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| christchurch-post-quake-aerial-yolo26s-seg-640-v1 | Segmentación de instancias en imágenes aéreas | building, vehicle | 87,8 % (box) / 87,7 % (mask) | AGPL-3.0 | Hugging Face |
| YOLO26S-SEG preentrenado en COCO | Segmentación de instancias general | 80 clases COCO | no disponible en la información | AGPL-3.0 | Ultralytics |
| Otros modelos de segmentación de imágenes aéreas | Segmentación | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- El modelo solo detecta dos clases (`building` y `vehicle`) y no incluye vegetación ni otras categorías.
- Los edificios colapsados y algunas estructuras pequeñas no están etiquetados en el conjunto de datos; no existen grados de daño.
- El split de validación es una franja adyacente a las teselas de entrenamiento, y el de test es una imagen separada; la generalización a otras zonas no está verificada.
- La métrica mAP@50 declarada no está verificada (`verified: false`).
- La licencia AGPL-3.0 de los pesos, derivada de Ultralytics YOLO, exige una licencia empresarial de Ultralytics para uso comercial.
- Los datos de entrenamiento son CC BY 4.0 y requieren cita a los autores del dataset.
- Las imágenes proceden de Land Information New Zealand (Crown Copyright Reserved), lo que puede condicionar la redistribución de datos derivados.
- Riesgo de alucinación o falsos positivos en escenas con edificios muy dañados, vegetación o vehículos parcialmente ocultos, dado que estas categorías no se etiquetaron.
- No hay información sobre sesgos, idiomas ni capacidad de generalización fuera de Christchurch tras el terremoto de 2011.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/berkimren/christchurch-post-quake-aerial-yolo26s-seg-640-v1
- Conjunto de datos: https://huggingface.co/datasets/berkimren/christchurch-post-quake-aerial-yoloseg
- Dataset original en Zenodo (DOI): https://doi.org/10.5281/zenodo.3566005
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/deprem-sonrasi-hava-fotografinda-bina-ve-arac-yolo26s-seg
