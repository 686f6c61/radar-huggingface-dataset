# berkimren/grassland-plants-uav-angofa-yolo11s-seg-640-v1

## Resumen

El modelo `grassland-plants-uav-angofa-yolo11s-seg-640-v1` es un detector y segmentador de instancias basado en YOLO11S-SEG, desarrollado por el usuario de Hugging Face berkimren, destinado a la identificacion de generos de plantas de pradera en imagenes captadas por drones (UAV). Resuelve el problema de la segmentacion automatica de vegetacion herbacea en estudios ecologicos y agricolas, donde la anotacion manual de poligonos sobre imagenes aereas de alta resolucion resulta costosa.

Se trata de un modelo YOLO11S-SEG entrenado a 640 px durante hasta 100 epocas sobre un conjunto de 54 fotografias de dron con 5.296 poligonos anotados en 13 clases, dividido en 43 imagenes de entrenamiento y 11 de validacion segun bloques contiguos por tiempo de captura. Los resultados declarados son muy bajos (box mAP@50 de 0,09809 y box mAP@50-95 de 0,06213), y el propio autor lo describe como una linea base, no como un detector terminado.

Su relevancia actual es limitada pero util como referencia metodologica: documenta un flujo completo de entrenamiento sobre datos UAV reales con licencia AGPL-3.0 para los pesos y CC BY 4.0 para el dataset, y sirve como punto de partida para quien quiera mejorar la deteccion de flora en imagenes de dron en el contexto de Transilvania (Angofa, Rumania).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics), segmentacion de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en PyTorch; no se indica exportacion a otros formatos) |
| Idiomas soportados | no aplica (modelo de vision; metadatos de idioma no disponibles) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics), resuelto via `hf_hub_download` |
| Resolucion de entrada | 640 px |
| Numero de clases | 13 |
| Epocas de entrenamiento | hasta 100 |
| Hardware de entrenamiento | 1 GPU |
| Libreria | ultralytics |
| Tarea (pipeline) | image-segmentation |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S-SEG de Ultralytics, una red convolucional para deteccion y segmentacion de instancias con cabezas de prediccion de cajas y mascaras. El entrenamiento parte de pesos preentrenados en COCO y se ajusta sobre el dataset `berkimren/grassland-plants-uav-angofa-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.25230909), compuesto por 54 fotografias de dron de alta resolucion con 5.296 poligonos anotados en 13 clases de generos de plantas.

El split no procede de la fuente original (que carece de particion), sino que se construyo en bloques contiguos por tiempo de captura: 43 imagenes para entrenamiento y 11 para validacion. El entrenamiento se realizo en la plataforma EVREN. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; al ser un modelo de vision, tales tecnicas no aplican. Tampoco se detallan variantes de aumento de datos, esquema de tasa de aprendizaje ni funcion de perdida empleada.

## Capacidades

- Deteccion y segmentacion de instancias de generos de plantas de pradera en imagenes aereas captadas con dron (UAV).
- Clasificacion en 13 clases: Pimpinella_sp., Pastinaca_sativa, Centaurea_sp., Achillea_sp., Cirsium_sp., Mentha_sp., Equisetum_sp., Lythrum_salicaria, Tanacetum_vulgare, Jacobea_erucifolia, Dipsacus_laciniatus, Solidago_canadensis y Pulicaria_dysenterica.
- Inferencia directa con la libreria `ultralytics` (API `YOLO`), incluyendo visualizacion de resultados con `show()`.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de vision por computadora.
- No dispone de capacidades multilingues ni de generacion de texto.
- El rendimiento por clase es desigual: Pimpinella_sp. alcanza un AP@50 del 40,3 % y Pastinaca_sativa del 15,1 %, mientras que 9 de las 13 clases registran AP@50 del 0,0 %.

## Casos de uso

- Inventario ecologico de praderas: aplicar el modelo sobre imagenes de dron para generar un primer recuento automatico de poligonos de plantas por genero, sirviendo de borrador que un botanico revisa manualmente. Aunque los mAP son bajos, el pipeline completo es reutilizable para reentrenar con mas datos.
- Etiquetado asistido (active learning): usar las predicciones como propuestas iniciales de poligonos que un anotador corrige, reduciendo el coste de anotacion respecto a dibujar desde cero, siempre que las clases de interes sean Pimpinella_sp. o Pastinaca_sativa.
- Linea base de investigacion: emplear el modelo como referencia (baseline) en articulos o tesis que evaluen mejoras arquitectonicas o de datos para segmentacion de flora en UAV; los numeros declarados (box mAP@50 = 0,09809) sirven como punto de partida medible.
- Monitorizacion de vegetacion en pastizales: en el contexto especifico de Angofa (Transilvania), integrar el modelo en un flujo de procesamiento por lotes de imagenes ya capturadas para estudiar cambios estacionales o de gestion, aceptando un recall bajo (25,3 % en cajas).
- Prototipado de pipelines de vision aerea: el codigo de inferencia via `hf_hub_download` + `YOLO` permite montar rapidamente una demo de segmentacion UAV en una aplicacion interna o cuaderno de investigacion.
- Docencia y formacion: ejemplo didactico de entrenamiento Ultralytics YOLO11S-SEG con un dataset real de dron, util para explicar particion por bloques temporales y evaluacion de resultados parciales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el conjunto de validacion del dataset `berkimren/grassland-plants-uav-angofa-yoloseg` (13 clases). No estan verificados (`verified: false`).

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 0,09809 (9,8 %) | 7,3 % |
| mAP@50-95 | 0,06213 (6,2 %) | 3,1 % |
| Precision | 6,0 % | 46,2 % |
| Recall | 25,3 % | 7,4 % |

Resultados por clase (cajas):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Pimpinella_sp. | 40,3 % | 16,6 % | 58,1 % |
| Pastinaca_sativa | 15,1 % | 4,1 % | 53,5 % |
| Centaurea_sp. | 11,7 % | 11,5 % | 18,8 % |
| Achillea_sp. | 8,0 % | 9,7 % | 63,6 % |
| Cirsium_sp. | 3,5 % | 5,8 % | 8,6 % |
| Mentha_sp. | 0,0 % | 0,0 % | 0,0 % |
| Equisetum_sp. | 0,0 % | 0,0 % | 0,0 % |
| Lythrum_salicaria | 0,0 % | 0,0 % | 0,0 % |
| Tanacetum_vulgare | 0,0 % | 0,0 % | 0,0 % |
| Jacobea_erucifolia | 0,0 % | 0,0 % | 0,0 % |
| Dipsacus_laciniatus | 0,0 % | 0,0 % | 0,0 % |
| Solidago_canadensis | 0,0 % | 0,0 % | 0,0 % |
| Pulicaria_dysenterica | 0,0 % | 0,0 % | 0,0 % |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) porque no aplican a un modelo de vision.

## Requisitos de hardware

- VRAM estimada: no disponible. Al tratarse de un YOLO11S-SEG (variante "s" de la familia YOLO11), el consumo de memoria es bajo y cabe con holgura en GPUs de consumo, pero la model card no publica cifras exactas.
- GPU recomendadas: no se indican en la model card. Por categoria de la arquitectura (YOLO11S a 640 px), deberia funcionar en RTX 3060, RTX 4090, A100, H100 y similares; el entrenamiento se realizo en 1 GPU sin especificar modelo.
- Compatibilidad con GPU de consumo: si, previsiblemente en cualquier GPU NVIDIA con 6 GB o mas de VRAM; no disponible el dato exacto.
- Opciones de despliegue: carga directa con `ultralytics` (recomendada, es la libreria oficial); exportacion a otros formatos (ONNX, TensorRT, CoreML) no documentada en la model card, aunque Ultralytics soporta exportacion por defecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han facilitado modelos comparables en la informacion disponible dentro de la misma categoria (segmentacion de flora en UAV). Como referencia estructural, el propio autor senala que los pesos se obtuvieron de YOLO11S-SEG preentrenado en COCO, pero no se publican cifras comparativas.

| Modelo | Parametros | Contexto/Resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grassland-plants-uav-angofa-yolo11s-seg-640-v1 | no disponible | 640 px | box mAP@50 = 0,09809 | AGPL-3.0 | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo: el box mAP@50 es del 9,8 % y el mask mAP@50 del 7,3 %. El autor lo describe explicitamente como una linea base, no como un detector finalizado.
- 9 de las 13 clases tienen AP@50 del 0,0 %, lo que indica una cobertura efectiva de solo 4 clases.
- Posible sobreajuste o desbalance severo de clases y a la particion limitada (11 imagenes de validacion) que reduce la generalizacion.
- Sesgo geografico y de dominio: entrenado exclusivamente con imagenes de un unico sitio (Angofa, Transilvania, Rumania); no se ha validado en otras localizaciones, altitudes, camaras o condiciones de iluminacion.
- Riesgo de falsos positivos y negativos alto, dado el bajo precision (6,0 % en cajas) y recall (25,3 % en cajas).
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere licencia Enterprise de Ultralytics. El dataset de entrenamiento es CC BY 4.0, lo que exige cita a los autores (Martinovici, D. P., 2026, Zenodo DOI 10.5281/zenodo.25230909).
- El repositorio ocupa 0,0 GB segun los metadatos; no se detalla el tamano exacto del fichero `best.pt`.
- No se documenta la cuantizacion ni la exportacion a formatos moviles o embebidos, lo que limita su despliegue en drones con hardware restringido sin trabajo adicional.
- Los datos de benchmark estan marcados como `verified: false`, por lo que conviene reproducirlos antes de tomarlos como referencia en publicaciones.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/berkimren/grassland-plants-uav-angofa-yolo11s-seg-640-v1
- Hugging Face (dataset): https://huggingface.co/datasets/berkimren/grassland-plants-uav-angofa-yoloseg
- Zenodo (dataset original): https://doi.org/10.5281/zenodo.25230909
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/iha-goruntulerinde-cayir-bitki-cinsleri-bolut-yolo11s-seg
