# berkimren/irdd-iraqi-road-damage-obb-yolo26s-obb-640-v1

## Resumen

El modelo `irdd-iraqi-road-damage-obb-yolo26s-obb-640-v1` es un detector de objetos basado en Ultralytics YOLO26S-OBB, entrenado para detectar daños en carreteras iraquíes mediante cajas delimitadoras orientadas (oriented bounding boxes, OBB). Lo publica el usuario de Hugging Face `berkimren` y se distribuye como baseline entrenado desde pesos preentrenados en COCO a una resolución de 640 píxeles durante hasta 100 épocas en una única GPU.

El modelo resuelve la tarea de localizar y clasificar cuatro tipos de daño viario (grietas transversales, longitudinales, piel de cocodrilo y baches) sobre el dataset IRDD v1.1, que contiene 8.444 imágenes y 8.547 objetos anotados. Su relevancia radica en que emplea cajas orientadas en lugar de cajas alineadas a los ejes, lo que permite ajustar mejor la geometría de grietas alargadas y deterioros con orientación arbitraria, algo habitual en inspección de infraestructuras.

La ficha se apoya exclusivamente en la información publicada en la model card y en el model-index del autor; los datos no disponibles se indican explícitamente como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-OBB (detector de objetos con cabecera oriented bounding box) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (best.pt), cargado con la libreria Ultralytics |
| Resolucion de entrenamiento | 640 px |
| Pipeline | object-detection |
| Libreria | ultralytics |
| Tamano del repositorio | 0.0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

Se trata de un detector de la familia YOLO26 en su variante S (small) con cabecera OBB, entrenado desde pesos preentrenados en COCO. La model card indica que el entrenamiento se realizo a 640 píxeles durante hasta 100 épocas en una sola GPU, en la plataforma EVREN. No se detallan hiperparametros, funcion de perdida, aumento de datos ni estrategia de congelacion.

El dataset de entrenamiento es `berkimren/irdd-iraqi-road-damage-obb-yolo` (CC BY 4.0, DOI 10.5281/zenodo.24445093). Contiene 8.444 imágenes y 8.547 objetos con la siguiente distribucion por clase: D00 (grieta longitudinal, 1.781), D10 (grieta transversal, 3.104), D20 (piel de cocodrilo, 1.493) y D40 (bache, 2.169). Ademas, 2.722 imágenes corresponden a fondo sin daño. Las cajas orientadas del origen se conservan como poligonos de cuatro esquinas, es decir, rectangulos rotados y no mascaras por píxel. Se eliminaron 35 imágenes duplicadas byte a byte. La particion agrupada por similitud del origen v1.1 se mantiene en 5.928 / 1.255 / 1.261 (entrenamiento / validacion / prueba), que el autor describe como controlada frente a fuga de datos, no libre de fuga.

## Capacidades

- Deteccion de objetos con cajas delimitadoras orientadas sobre imagenes de carretera.
- Clasificacion en cuatro categorias de daño viario: D00 (grieta longitudinal), D10 (grieta transversal), D20 (piel de cocodrilo) y D40 (bache).
- Inferencia a resolucion de 640 px mediante la API de Ultralytics (`YOLO.predict`).
- Salida con poligonos de cuatro esquinas (rectangulos rotados), util para medir orientacion y dimensiones aproximadas del daño.
- No dispone de soporte de tool calling, razonamiento multi-paso, agentes ni capacidades multilingues; es un modelo puramente de vision por computador.
- No se documentan modos especiales como thinking, vision multimodal ni audio.

## Casos de uso

- Inspeccion automatizada de firmes con vehiculos equipados con camara: el modelo detecta y clasifica daños en tiempo casi real a 640 px, y las cajas orientadas permiten estimar la direccion y extension de grietas alargadas.
- Inventario y priorizacion de mantenimiento vial: procesando lotes de imagenes georreferenciadas se puede generar un mapa de severidad por tramo a partir de las detecciones D00, D10, D20 y D40.
- Integracion en pipelines de vision con Ultralytics: al cargarse como `best.pt` con la libreria `ultralytics`, se puede incorporar en scripts de procesamiento por lotes o en servicios de inferencia existentes sin cambios de arquitectura.
- Analisis de series temporales de deterioro: comparando detecciones entre campanas de inspeccion sobre el mismo tramo se puede seguir la evolucion de grietas y baches.
- Filtrado previo en sistemas de mantenimiento predictivo: usar las detecciones como disparador para revision humana o para enviar equipos de reparacion solo donde el modelo detecta daño con confianza suficiente.
- Prototipado academico y benchmarks de deteccion OBB: sirve como baseline reproducible (pesos COCO, 640 px, 100 epocas, una GPU) para comparar variantes de YOLO26-OBB sobre IRDD v1.1.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`) sobre el conjunto de validacion de IRDD v1.1:

| Metrica | Valor |
|---|---|
| box mAP@50 | 0.56736 (56,7 %) |
| box mAP@50-95 | 0.26675 (26,7 %) |
| Precision | 57,1 % |
| Recall | 54,9 % |

Desglose por clase declarado en la model card:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| D10_transverse_crack | 84,3 % | 78,8 % | 80,3 % |
| D00_longitudinal_crack | 61,4 % | 74,7 % | 46,1 % |
| D20_alligator_crack | 55,6 % | 44,9 % | 62,6 % |
| D40_pothole | 24,5 % | 36,3 % | 23,3 % |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de una variante S de YOLO a 640 px, es previsible que quepa en GPU de consumo, pero el autor no publica cifras.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una sola GPU sin especificar modelo.
- Compatibilidad con GPU de consumo: no confirmada por el autor; no se indica.
- Opciones de despliegue: la model card solo documenta carga mediante `huggingface_hub.hf_hub_download` y la libreria `ultralytics` (`YOLO(...).predict(..., imgsz=640)`). No se mencionan vLLM, llama.cpp, Ollama, TGI ni exportaciones a ONNX/TensorRT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de deteccion OBB ni con otras variantes de YOLO26. Como referencia estructural, el propio autor indica que el modelo parte de pesos preentrenados en COCO y usa la variante S de YOLO26-OBB, pero no se aportan cifras de modelos alternativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| irdd-iraqi-road-damage-obb-yolo26s-obb-640-v1 | no disponible | no aplica | mAP@50 56,7 % / mAP@50-95 26,7 % | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento en la clase D40 (bache) es bajo: AP@50 de 24,5 % y recall de 23,3 %, lo que limita su uso en produccion para esa categoria sin ajuste adicional.
- El recall en D00 (grieta longitudinal) es de 46,1 %, por debajo del 50 %, lo que implica falsos negativos frecuentes en esa clase.
- El modelo se entrena y evalua sobre un unico dataset (IRDD v1.1, carreteras iraquies); no hay evidencia de generalizacion a otras regiones, condiciones de iluminacion, climas o calidades de imagen.
- La particion del dataset se describe como "controlada frente a fuga", no libre de fuga, por lo que las metricas podrian estar ligeramente optimistas.
- Las cajas orientadas son rectangulos rotados (poligonos de cuatro esquinas), no mascaras por píxel; no son adecuadas para tareas que requieran segmentacion precisa.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics, segun indica el autor.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Ali, 2026, Zenodo DOI 10.5281/zenodo.24445093).
- No hay datos publicados sobre sesgos, alucinacion (no aplica a un detector), latencia, requisitos de VRAM ni cuantizaciones disponibles.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo recien publicado y sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/irdd-iraqi-road-damage-obb-yolo26s-obb-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/irdd-iraqi-road-damage-obb-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24445093
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/irak-yol-hasari-tespiti-catlak-ve-cukur-dondu-yolo26s-obb
