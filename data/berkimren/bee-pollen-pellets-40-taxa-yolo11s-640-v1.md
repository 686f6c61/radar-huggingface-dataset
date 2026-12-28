# berkimren/bee-pollen-pellets-40-taxa-yolo11s-640-v1

## Resumen

bee-pollen-pellets-40-taxa-yolo11s-640-v1 es un modelo de deteccion de objetos basado en YOLO11S de Ultralytics, desarrollado por el usuario berkimren, entrenado para localizar y clasificar granulos de polen recolectados por abejas segun el taxon vegetal de origen. El dominio de aplicacion es la apicultura y la agricultura, con un conjunto de 40 taxones de plantas meliferas de Grecia.

El modelo se entrenó desde los pesos preentrenados de YOLO11S en COCO, a una resolucion de entrada de 640 px y durante hasta 100 epocas en una sola GPU. Se trata de una linea base experimental orientada a validar la tarea, no de un detector listo para produccion: sus metricas agregadas son muy bajas (mAP@50 de 10,6% y mAP@50-95 de 6,4%), aunque muestra un comportamiento muy desigual por clase, con resultados altos en pocos taxones.

Su relevancia actual es acotada: publica el pipeline completo (pesos, dataset y procedimiento de entrenamiento) para una tarea de nic she como es la palinologia apicola automatizada, sirviendo como referencia reproducible para futuros refinamientos. El repositorio tiene tamano de 0,0 GB segun los metadatos de Hugging Face y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, detector de objetos de una sola etapa basado en CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada de 640 px) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `best.pt`) |
| Idiomas soportados | no aplica (modelo de vision; sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 (pesos); dataset CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargado mediante Ultralytics `YOLO` |

## Arquitectura y entrenamiento

YOLO11S es un detector de objetos de una etapa de la familia YOLO11 de Ultralytics, con backbone y cuello convolucionales y una cabeza de deteccion anclaje-libre con asignacion dinamica de etiquetas. El modelo es S (small) dentro de la familia YOLO11; el numero exacto de parametros y FLOPs no se indica en la informacion disponible. Se entrena en resolucion de 640 px, con hasta 100 epocas, partiendo de pesos preentrenados en COCO.

Los datos provienen del dataset berkimren/bee-pollen-pellets-40-taxa-yolo (CC BY 4.0), derivado del conjunto original de la Universidad Aristotele de Tesalonica (DOI 10.5281/zenodo.10017447) sobre imagenes de granulos de polen de 40 plantas meliferas de Grecia. El conjunto contiene 151 fotos de telefono movil, 4.974 cajas anotadas y 40 taxones. Los poligonos originales (algunos rectangulos) se convirtieron a cajas, las fotos de mas de 2.048 px se redimensionaron y se elimino una imagen duplicada. Se mantuvo el split original (139 imagenes de entrenamiento y 12 de validacion), con una particularidad importante: las fotos de entrenamiento muestran un solo taxon y las de validacion, mezclas de taxones. El entrenamiento se realizo en la plataforma EVREN (evren.ssyz.org.tr). No se indica en la informacion disponible si hubo RLHF, DPO u otro ajuste fino posterior, ni datos sobre composicion exacta o aumento de datos.

## Capacidades

- Deteccion de objetos con coordenadas de caja delimitadora mediante Ultralytics `YOLO.predict` a 640 px.
- Clasificacion de granulos de polen en 40 taxones de plantas meliferas de Grecia (por ejemplo, Echium, Cistus, Quercus, Vicia, Cephalaria, entre otros).
- Inferencia sobre imagenes individuales de telefonos moviles a traves de la API de Ultralytics, con salida visualizable con `results[0].show()`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision semantica, audio ni capacidades multilingues: es un detector puro.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.
- Capacidad de exportacion a otros formatos de Ultralytics (ONNX, TFLite, TensorRT) inferida por la libreria `ultralytics`, aunque no se proporciona informacion verificada de exportaciones realizadas para este modelo.

## Casos de uso

- Analisis de polen por taxon en explotaciones apicolas: el modelo puede procesar fotografias de granulos de polen recolectados por las abejas e intentar localizar y clasificar cada granulo, aunque la precision actual (mAP@50 de 10,6%) solo permite emplearlo como prototipo o como punto de partida para reentrenar con un dataset mayor.
- Clasificacion de origen floral de una miel: en un flujo de laboratorio, se podria fotografiar la muestra de polen disuelta y pasar cada imagen por el detector para obtener la distribucion de taxones presentes, siempre que se calibre con datos adicionales.
- Investigacion en palinologia apicola: sirve como linea base publicada para comparar futuros modelos entrenados sobre el mismo dataset (split 139/12, 40 taxones), al estar documentados el split y la receta de entrenamiento.
- Validacion de tecnicas de vision aplicada a la agricultura: el modelo puede usarse en estudios academicos de deteccion de clases muy desbalanceadas (varias clases con 0% AP@50) y como caso de analisis de sesgo de clase.
- Monitorizacion estacional de flora melifera en Grecia: si se reentrena o ajusta para generalizar, permitiria inferir la composicion de flora melifera a partir de muestras de polen para guiar la gestion de colmenas.
- Generacion de etiquetas preliminares (pseudoetiquetado) en datasets de polen: por su bajo recall agregado (22,7%) y su precision variable, se usaria solo como asistente de anotacion con revision humana obligatoria, no como fuente de etiquetas autonomica.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false` en el model-index), sobre el dataset Bee pollen pellet detection by plant taxon (40 beekeeping plants, Greece):

| Metrica | Valor |
|---|---|
| box mAP@50 | 10,6% (0,10589) |
| box mAP@50-95 | 6,4% (0,06446) |
| Precision (box) | 8,9% |
| Recall (box) | 22,7% |

Resultados por clase (AP@50 / Precision / Recall), segun la model card del autor:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Echium | 99,1% | 59,5% | 100,0% |
| Cistus | 54,3% | 100,0% | 8,6% |
| Quercus | 37,0% | 7,1% | 82,6% |
| Vicia | 36,3% | 15,3% | 94,1% |
| Cephalaria | 25,6% | 21,5% | 95,2% |
| Sonchus | 21,4% | 11,8% | 16,7% |
| Rubus | 20,8% | 18,2% | 13,8% |
| Papaver | 17,3% | 13,0% | 12,0% |
| Asphodelus | 15,7% | 15,4% | 10,5% |
| Lavandula | 15,0% | 8,7% | 86,4% |
| Tribulus | 14,5% | 3,8% | 100,0% |
| Sinapis | 12,6% | 10,3% | 10,7% |
| Erica | 10,0% | 13,0% | 11,5% |
| Cistus salvifolius | 10,0% | 9,8% | 90,0% |
| Carduus | 8,7% | 16,7% | 3,0% |
| Convolvulus | 6,9% | 6,5% | 8,3% |
| Paliurus | 6,5% | 8,9% | 15,4% |
| Pinus sp | 3,9% | 6,2% | 25,8% |
| Matricaria | 3,8% | 5,6% | 29,4% |
| Castanea sativa | 2,6% | 3,6% | 29,4% |
| Chenopodium | 1,8% | 2,1% | 63,2% |
| Pyrus, Tilia, Tamarix, Anthemis, Cichorium, Hypericum, Ligustrum, Portulaca, Taraxacum, Trifolium, Verbascum, Helianthus, Rosmarinus, Hedera helix, Heliotropium, Daucus carota, Olea europaea, Brassica napus, Polygonum aviculare | 0,0% | 0,0% | 0,0% |

El autor no publica comparativas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; por el tamano de YOLO11S y la resolucion de 640 px, cabe en GPUs de consumo habituales (8 GB o menos), si bien no se ha confirmado con mediciones del autor.
- GPU recomendadas: no se indica ninguna especifica; el entrenamiento se realizo en 1 GPU (modelo no identificado) en la plataforma EVREN.
- GPU de consumo: compatible con tarjetas modernas tipo RTX 30/40 series por el tamano del modelo, no verificado en la informacion disponible.
- Opciones de despliegue: Ultralytics (Python), con exportacion potencial a ONNX, TensorRT, TFLite y formatos equivalentes; en la model card solo se documenta `YOLO.predict` con `best.pt`.
- Latencia y throughput: no disponibles.
- El repositorio ocupa 0,0 GB (metadatos de Hugging Face), coherente con un unico fichero de pesos de modelo S.

## Comparativa con modelos similares

No se dispone de modelos comparables de deteccion de polen por taxon en la informacion proporcionada. A modo de referencia generica de la familia YOLO11 de Ultralytics, el modelo S es la variante small de YOLO11 (junto con n, m, l y x); no se registran resultados comparativos publicados para esta tarea concreta.

| Modelo | Parametros | Contexto / resolucion | Rendimiento en la tarea | Licencia |
|---|---|---|---|---|
| bee-pollen-pellets-40-taxa-yolo11s-640-v1 | no disponible | 640 px | mAP@50 10,6% en dataset de 40 taxones | AGPL-3.0 |
| Otros modelos de la familia YOLO11 (Ultralytics) | no disponible | variable | no evaluados en este dataset | AGPL-3.0 |
| Alternativas de deteccion de polen en literatura | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en agregado: mAP@50 de 10,6%, Precision de 8,9% y Recall de 22,7%; el propio autor indica que es una linea base y no un detector terminado.
- Desbalance extremo por clase: 19 de los 40 taxones obtienen AP@50 de 0,0% en validacion (Pyrus, Tilia, Tamarix, Anthemis, Cichorium, Hypericum, Ligustrum, Portulaca, Taraxacum, Trifolium, Verbascum, Helianthus, Rosmarinus, Hedera helix, Heliotropium, Daucus carota, Olea europaea, Brassica napus y Polygonum aviculare).
- Diferencia de dominio entre entrenamiento y validacion: las fotos de entrenamiento muestran un solo taxon y las de validacion, mezclas de taxones, lo que agrava el fallo del modelo en escenarios reales de mezcla.
- Dataset muy pequeno: 151 imagenes y 4.974 cajas para 40 clases, con solo 12 imagenes de validacion, lo que introduce gran varianza en las metricas.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO: el uso comercial requiere una licencia enterprise de Ultralytics, segun la propia model card. Los datos originales son CC BY 4.0 y exigen citar a sus autores.
- Alucinacion: al ser un detector, no aplica en el sentido generativo; el riesgo equivalente es la deteccion de cajas y clases espurias, acentuado por la baja precision.
- Ambito limitado: taxones griegos y fotografia de telefono movil; no se ha validado en otras geopgrafias, especies ni condiciones de captura.
- Contexto y formato: no es un modelo de lenguaje; no procesa texto ni mantiene contexto conversacional.
- No se han verificado independientemente las metricas (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/bee-pollen-pellets-40-taxa-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/bee-pollen-pellets-40-taxa-yolo
- DOI del dataset original: https://doi.org/10.5281/zenodo.10017447
- Plataforma de entrenamiento EVREN (pagina del modelo): https://evren.ssyz.org.tr/models/u9f8927a84422/ari-poleni-peletinde-bitki-turu-tespiti-40-ar-yolo11s
