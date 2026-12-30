# berkimren/small-persons-aerial-uav-yolo26s-640-v1

## Resumen

`small-persons-aerial-uav-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para la deteccion de personas de muy pequeno tamano en imagenes aereas captadas por drones (UAV). El modelo se ha entrenado a partir de pesos preentrenados en COCO, con resolucion de entrada de 640 px y un maximo de 100 epocas sobre una unica GPU, empleando el dataset publico `berkimren/small-persons-aerial-uav-yolo`.

Su proposito es servir como linea base (baseline) para tareas de busqueda y rescate, defensa civil y vigilancia aerea, donde las personas ocupan apenas unos pocos pixeles de la imagen. El propio autor advierte de que las metricas obtenidas son bajas y que el modelo no debe considerarse un detector terminado.

El modelo es relevante como punto de partida reproducible y abierto para investigacion en deteccion de objetos pequenos (small object detection) en escenarios aereos, un dominio con alta dificultad tecnica por la escala reducida de los objetivos y la variabilidad de alturas de vuelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de una etapa tipo CNN, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo `.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de deteccion de imagenes) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (PyTorch nativo de Ultralytics) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa perteneciente a la familia YOLO26 en su variante S (small), implementado con la libreria Ultralytics. El entrenamiento parte de pesos preentrenados en COCO y se realiza con imagenes redimensionadas a 640 px durante un maximo de 100 epocas sobre una sola GPU. No se documentan innovaciones tecnicas adicionales, funciones de perdida especificas ni tecnicas de aumento de datos en la informacion disponible.

El dataset de entrenamiento es `berkimren/small-persons-aerial-uav-yolo`, con 3.136 imagenes (mayoritariamente de 1920x1080 px) y 61.708 cajas etiquetadas, de una unica clase (`person`). El split original mezclaba fotogramas de video proximos entre si, por lo que el autor genero un nuevo split manteniendo juntos los fotogramas cercanos, con 2.243 imagenes de entrenamiento, 424 de validacion y 469 de test. Las imagenes de mas de 1.920 px se reescalaron y los archivos grandes se recomprimieron. El autor senala que hay pocas ubicaciones geograficas distintas, por lo que escenas similares pueden aparecer en splits diferentes.

## Capacidades

- Deteccion de objetos de una unica clase: personas (`person`) en imagenes aereas captadas por UAV.
- Especializacion en objetos pequenos, adecuada a escenarios con personas de pocos pixeles.
- Inferencia sobre imagenes de hasta 640 px mediante el pipeline `model.predict(..., imgsz=640)` de Ultralytics.
- Integracion nativa con la libreria Ultralytics para entrenamiento, validacion, exportacion y despliegue.
- No soporta generacion de texto, razonamiento, tool calling, agentes, capacidades multilingues ni modos de vision/audio adicionales.

## Casos de uso

- Linea base para investigacion en deteccion de personas pequenas: sirve como punto de partida reproducible para comparar tecnicas de mejora (resolucion, aumentos de datos, arquitecturas) en el dominio UAV.
- Busqueda y rescate asistida por drone: el modelo puede integrarse en el pipeline de procesamiento de imagen de un UAV para filtrar fotogramas y priorizar zonas con posibles personas, aunque el bajo recall (25,4%) exige combinar con revision humana.
- Defensa civil y simulacros: los datos provienen de ejercicios de defensa civil, por lo que el modelo encaja en entornos de conteo o localizacion aproximada de personas en escenarios de emergencia.
- Prototipado de sistemas de vigilancia aerea: permite construir rapidamente pipelines de deteccion sobre imagenes 1920x1080 reescaladas a 640 px.
- Evaluacion comparativa de datos y splits: el modelo documenta su plantilla de validacion, lo que facilita comparar resultados frente a nuevos experimentos sobre el mismo dataset.
- Filtro previo (pre-screening) en pipelines con deteccion posterior: util como primera etapa para descartar imagenes sin posibles personas, aunque con precaucion por los falsos negativos.
- Referencia de despliegue en Ultralytics: ejemplo practico de carga desde Hugging Face con `hf_hub_download` y `YOLO(...)`.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion del dataset `berkimren/small-persons-aerial-uav-yolo`:

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 0,30834 (30,8 %) |
| mAP@50-95 (box) | 0,10293 (10,3 %) |
| Precision | 58,1 % |
| Recall | 25,4 % |
| AP@50 clase `person` | 27,5 % |
| Precision clase `person` | 55,2 % |
| Recall clase `person` | 22,9 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Las metricas del model-index estan marcadas como no verificadas (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de la variante S y resolucion 640 px, es de esperar un consumo bajo (unos pocos GB en FP32/FP16), pero este dato no figura en la informacion proporcionada.
- GPU recomendadas: no se especifican; el modelo se ha entrenado con una unica GPU (modelo no identificado).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por la variante S y la resolucion 640 px, es probable que quepa en GPUs de consumo, aunque no se aportan datos verificados.
- Opciones de despliegue: libreria Ultralytics (PyTorch); no se documentan exportaciones a ONNX, TensorRT, openvino ni otros.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la informacion proporcionada. El modelo pertenece a la familia YOLO26 (variante S) de Ultralytics, pero no se aportan resultados de otras variantes (n, m, l, x) ni de otros detectores sobre el mismo dataset, por lo que no se elabora comparativa numerica.

## Limitaciones y advertencias

- Las propias metricas son bajas: mAP@50 de 30,8 % y recall de 25,4 %, por lo que el modelo tiene alta tasa de falsos negativos y no debe usarse como detector final sin mejoras.
- El autor advierte explicitamente que se trata de un baseline, no de un detector terminado.
- Pocas ubicaciones geograficas en el dataset, con posible solapamiento de escenas entre splits (riesgo de sobreestimacion).
- Especializado en una unica clase (`person`); no detecta vehículos, animales u otros objetos.
- Las etiquetas y la resolucion de entrenamiento (640 px) pueden limitar la deteccion cuando las personas son extremadamente pequenas; el autor recomienda entrenamiento a mayor resolucion.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- La licencia del dataset es CC BY 4.0, que exige atribucion a los autores (Makrigiorgis, Kyrkou y Kolios, 2023, Zenodo DOI 10.5281/zenodo.7740081).
- No se documentan sesgos especificos, pero la naturaleza del dataset (ejercicios de defensa civil, pocas localizaciones) puede introducir sesgos de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/small-persons-aerial-uav-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/small-persons-aerial-uav-yolo
- DOI del dataset original (Zenodo): https://doi.org/10.5281/zenodo.7740081
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-goruntulerinde-kucuk-kisi-tespiti-sivil-s-yolo26s
