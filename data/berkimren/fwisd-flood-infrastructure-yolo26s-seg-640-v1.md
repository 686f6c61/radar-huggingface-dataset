# berkimren/fwisd-flood-infrastructure-yolo26s-seg-640-v1

## Resumen

El modelo `fwisd-flood-infrastructure-yolo26s-seg-640-v1` es una red de segmentación de instancias basada en Ultralytics YOLO26S-SEG, entrenada a 640 px por el usuario berkimren para detectar infraestructura y daños tras un huracán en imágenes aéreas cenitales. Segmenta 11 clases (agua de inundación, agua natural, carreteras transitables o inundadas, edificios intactos o dañados, estructuras costeras intactas o dañadas, vehículos en tierra o en agua, y árboles) a partir de ortofotografías de la NOAA tomadas tras el huracán Francine (Luisiana, septiembre de 2024).

El modelo parte de pesos preentrenados en COCO y se ha afinado sobre el dataset FWISD de 3.750 teselas de 1.024x1.024 px y 24.880 polígonos etiquetados. Su relevancia radica en ser una línea base reproducible para evaluación de daños post-desastre con hardware modesto, aunque los resultados por clase son muy desiguales entre clases bien representadas y clases minoritarias o visualmente ambiguas como `road_flooded`.

Se distribuye en formato de pesos Ultralytics (`.pt`) bajo licencia AGPL-3.0, con fines de investigación y evaluación de pipelines de respuesta a desastres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (red de segmentación de instancias de una etapa, familia YOLO26, variante S) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada de entrenamiento 640 px) |
| Tipos de cuantizacion | no disponible (formato `.pt` de Ultralytics; no se documentan variantes exportadas) |
| Idiomas soportados | no aplicable (modelo de imagen; los datos de texto, si existieran, no están documentados) |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | `.pt` (pickle de Ultralytics; descargable como `best.pt`) |

## Arquitectura y entrenamiento

Se trata de un modelo YOLO26S-SEG de la librería Ultralytics, entrenado desde pesos preentrenados en COCO y afinado durante hasta 100 épocas en una única GPU, con tamaño de imagen de 640 px. La salida combina cajas delimitadoras y máscaras de instancia sobre 11 clases. No se documenta en la información disponible el número exacto de parámetros, ni detalles de atención, FPN o cabezas de segmentación más allá de corresponder a la familia YOLO26S-SEG.

Los datos de entrenamiento provienen del dataset FWISD (CC BY 4.0, DOI 10.5281/zenodo.17775187), compuesto por 3.750 teselas aéreas cenitales de 1.024x1.024 px capturadas por la NOAA tras el huracán Francine (septiembre de 2024, Luisiana), con 24.880 polígonos repartidos en 11 clases. El split original se mantuvo y el de validación se dividió en validación y test (2.771 / 474 / 505). Las máscaras se convirtieron a polígonos, de modo que objetos que se tocan pueden quedar fusionados. No se documenta si hubo RLHF/DPO afines a un modelo de visión, ni se indica si el entrenamiento usó decodificación especulativa, atención lineal u otras innovaciones.

## Capacidades

- Segmentación de instancias en imágenes aéreas cenitales sobre 11 clases de infraestructura, agua, vegetación y vehículos.
- Distinción de estados intacto/dañado en edificios y estructuras costeras.
- Distinción de estados transitable/inundado en carreteras.
- Distinción de vehículos en tierra y en agua.
- Salida con cajas delimitadoras y máscaras por instancia, exportable a visualización con `results[0].show()`.
- Integración en la librería Ultralytics (`YOLO(...).predict(...)`) para pipelines de inferencia por lotes.
- No se documenta soporte de tool calling, agentes, multi-step reasoning, capacidades multilingües, visión adicional, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación rápida de daños tras huracán en zonas costeras: procesar teselas aéreas antes de generar informes de impacto sobre edificios y estructuras costeras, usando las categorías intacto/dañado disponibles.
- Planificación de rutas de evacuación y logística humanitaria: clasificar carreteras como transitables o inundadas para descartar vías en un SIG operativo.
- Inventario de vehículos varados o arrastrados por el agua: distinguir `vehicle_water` y `vehicle_land` en recuentos por tesela para cuadrillas de rescate.
- Cartografía de extensión de inundación: obtiener máscaras de `floodwater` y `natural_water` para superponer en mapas base y estimar áreas afectadas por sector.
- Monitorización de infraestructura costera: detección de estructuras costeras intactas o dañadas para priorizar inspecciones de campo con drones o inspectores.
- Generación de datasets y datasets activos: usar el modelo para preetiquetar nuevas teselas aéreas y acelerar el etiquetado humano en futuras emergencias, aprovechando el formato compatible con Ultralytics.
- Evaluación de árboles caídos o dañados: detección de la clase `tree` para estimar obstrucciones en viales o zonas urbanas.
- Investigación comparativa en segmentación aérea post-desastre: línea base reproducible (mAP, precisión y recall por clase) para contrastar con otros métodos de segmentación semántica o de instancia.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el dataset FWISD (11 clases). No están verificados por terceros según el `model-index`.

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 59,5 % | 59,9 % |
| mAP@50-95 | 43,5 % | 41,1 % |
| Precision | 65,1 % | 65,9 % |
| Recall | 54,8 % | 55,4 % |

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| vehicle_water | 87,4 % | 82,9 % | 77,3 % |
| natural_water | 85,5 % | 86,8 % | 80,5 % |
| building_intact | 81,5 % | 75,3 % | 78,1 % |
| road_passable | 75,1 % | 78,2 % | 67,5 % |
| vehicle_land | 73,6 % | 82,6 % | 59,6 % |
| floodwater | 61,1 % | 69,4 % | 55,3 % |
| waterfront_structure_intact | 57,6 % | 63,4 % | 51,2 % |
| tree | 55,8 % | 69,6 % | 47,3 % |
| building_damaged | 35,9 % | 23,2 % | 41,2 % |
| waterfront_structure_damaged | 29,2 % | 37,8 % | 32,9 % |
| road_flooded | 10,5 % | 40,5 % | 15,4 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. Al ser una variante S de YOLO26-SEG a 640 px, se espera que la inferencia quepa en GPUs con 4-8 GB de VRAM, pero no hay mediciones publicadas en la información disponible.
- GPU recomendadas: no disponible. El entrenamiento se realizó en 1 GPU sin especificar el modelo; para inferencia es razonable A100, H100, RTX 4090 en entornos de producción, pero el autor no lo documenta.
- GPU de consumo: no disponible explícitamente; por la familia YOLO SEG y resolución de entrada, es plausible su uso en GPUs RTX con 4-8 GB, pero no hay confirmación en la información.
- Opciones de despliegue: Ultralytics (`YOLO(hf_hub_download(...)).predict(...)`) documentado en la model card; otras coherentes con la librería Ultralytics como ONNX, TensorRT o TFLite no están publicadas en este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fwisd-flood-infrastructure-yolo26s-seg-640-v1 | no disponible | 640 px (entrenamiento) | mAP@50 59,5 % (box) / 59,9 % (mask) en FWISD | AGPL-3.0 (pesos) + CC BY 4.0 (datos) | Hugging Face, `.pt` |
| YOLOv8S-SEG (referencia) | no disponible en esta información | 640 px | no disponible | AGPL-3.0 | Ultralytics |
| Otros baselines de segmentación aérea post-desastre | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de comparativas oficiales con modelos de la misma categoría en la información proporcionada; la tabla anterior se limita a señalar el punto de partida (YOLOv8S-SEG como referencia de familia) sin valores cuantitativos publicados para la tarea FWISD.

## Limitaciones y advertencias

- Clases con rendimiento muy bajo: `road_flooded` (AP@50 10,5 %) y `waterfront_structure_damaged` (29,2 %) limitan su uso automático en producción para esas categorías sin revisión humana.
- Precisión baja en `building_damaged` (23,2 %), con riesgo alto de falsos positivos.
- Datos de entrenamiento con desbalance de clases (279 polígonos de `road_flooded` frente al resto) y algunas imágenes muy oscuras.
- Posible fuga entre splits: la fuente no indica qué imagen de vuelo originó cada tesela, de modo que teselas vecinas de una misma zona pueden estar en splits distintos.
- Los polígonos pueden fusionar objetos que se tocan, reduciendo la precisión en instancias solapadas.
- Ligado a un dominio muy concreto: imágenes aéreas cenitales de la NOAA en una región concreta tras el huracán Francine; no se documenta generalización a otras fuentes satelitales, altitudes, resoluciones o tipos de desastre.
- Licencia AGPL-3.0 para los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics. La licencia CC BY 4.0 de los datos exige atribución a Xue y Jin (2025, DOI 10.5281/zenodo.17775187).
- No hay verificación externa de los benchmarks (`verified: false` en el `model-index`).
- Alucinación: en segmentación de instancias el riesgo se traduce en falsas detecciones y máscaras mal alineadas en imágenes oscuras o con clases ambiguas; conviene validar con revisión manual en despliegues reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/fwisd-flood-infrastructure-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/fwisd-flood-infrastructure-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.17775187
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/kasirga-sonrasi-sel-ve-altyapi-hasari-bolutle-yolo26s-seg
- Registro bibliográfico del dataset: Xue, K., & Jin, C. (2025). FWISD: The Flood and Waterfront Infrastructure Segmentation Dataset and model performance evaluations. Zenodo. https://doi.org/10.5281/zenodo.17775187 (CC BY 4.0).
