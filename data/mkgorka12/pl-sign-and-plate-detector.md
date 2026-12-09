# mkgorka12/pl-sign-and-plate-detector

## Resumen

pl-sign-and-plate-detector es un modelo de deteccion de objetos basado en Ultralytics YOLO26, afinado por el usuario mkgorka12 para detectar senales de trafico polacas y matriculas de vehiculos europeas. El modelo parte de los pesos yolo26m.pt y se ha entrenado sobre cuatro conjuntos de datos publicos que combinan matriculas europeas con senales de trafico de Polonia, lo que lo convierte en una pieza util para pipelines de vision artificial orientados a la automocion o la videovigilancia de trafico en Europa del Este.

La relevancia practica del modelo esta en su formato: tras el entrenamiento se ha cuantizado a w8a16 y se ha exportado a TensorFlow Lite, lo que permite ejecutarlo en dispositivos moviles o sistemas embebidos con recursos limitados. El autor lo valida sobre video en directo con un Google Pixel 7 y lo presenta explicitamente como un punto de partida para posteriores mejoras y afinados, no como un modelo de produccion cerrado.

Detecta 13 clases concretas (doce tipos de senal mas la clase license_plate) y reporta un mAP@50 global de 0,712. La licencia CC BY 4.0 facilita su reutilizacion con atribucion, aunque el rendimiento desigual entre clases y el desequilibrio del dataset aconsejan una evaluacion propia antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26 (detector de objetos de una etapa), afinado desde yolo26m.pt |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | w8a16 (pesos int8, activaciones int16) |
| Idiomas soportados | no aplica (modelo de vision; clases en ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | TensorFlow Lite (.tflite); pesos originales de Ultralytics no publicados en el repo |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa de la familia YOLO26 de Ultralytics, en su variante media (yolo26m.pt), reentrenada para un conjunto cerrado de 13 clases. No se trata de un transformer generativo ni de un modelo de lenguaje: es una red convolucional de deteccion con cabeza de clasificacion y regresion de cajas, pensada para inferencia en tiempo real.

El entrenamiento combina cuatro fuentes: License Plates EU (MIT), Large-License-Plate-Detection-Dataset (CC0), Polish Traffic Signs Dataset (Apache 2.0) y Polish Traffic Signs Detection Computer Vision Dataset (CC BY 4.0). Tras el afinado, el modelo se cuantizo a w8a16 y se exporto a .tflite. El autor senala que el desequilibrio entre clases y el tamano reducido de algunos objetos afectaron al rendimiento, y que la brecha entre mAP@50 y mAP@50-95 indica margen de mejora en la localizacion precisa de las cajas. No se detallan el numero de imagenes, epocas, aumentos de datos ni hiperparametros de entrenamiento.

## Capacidades

- Deteccion de 12 clases de senales de trafico polacas: give_way, no_overtaking, pedestrian_crossing, priority_road, priority_road_ends, stop, no_left_turn, one_way_road, no_entry, no_stopping, speed_bump y rondabout.
- Deteccion de matriculas de vehiculos europeas como clase license_plate.
- Inferencia sobre video en directo; el autor la valida con un Google Pixel 7.
- Ejecucion en dispositivos moviles y embebidos gracias a la exportacion a TensorFlow Lite con cuantizacion w8a16.
- Salida de cajas delimitadoras y clases, apta para tareas de conteo, seguimiento o alerta en tiempo real.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Asistencia a la conduccion (ADAS) basica: el modelo puede detectar senales de stop, ceda el paso o limites de velocidad en el flujo de video de una camara frontal y emitir avisos al conductor, aprovechando su formato TFLite para ejecutarse en el propio vehiculo o en un movil.
- Peajes y control de acceso: la deteccion de license_plate permite localizar la matricula en la imagen para, en una segunda etapa, aplicar OCR y registrar la entrada o salida de vehiculos en un aparcamiento o vialidad.
- Analitica de trafico urbano: procesando grabaciones de camaras fijas se pueden contar senales visibles y vehiculos, o auditar el estado y la presencia de senalizacion en una via.
- Aplicaciones moviles de accesibilidad o turismo: una app que reconozca senales polacas en tiempo real y las traduzca o explique al usuario, ejecutando el modelo en el propio telefono sin conexion.
- Prototipado rapido en robotica: como punto de partida para un robot movil o dron que necesite reconocer senalizacion viaria, dado que el autor lo plantea como base para afinados posteriores.
- Preprocesado en pipelines de vision: usar las detecciones como etapa de recorte (por ejemplo, aislar la matricula) antes de pasarla a un modelo de OCR o de clasificacion mas especifico.
- Control de calidad de flotas o seguros: revision automatica de imagenes de siniestros o de vehiculos para localizar la matricula y las senales presentes en la escena.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP@50 global | 0,712 |
| mAP@50-95 | no disponible (el autor solo indica que hay margen de mejora) |
| Precision / recall por clase | no disponible en cifras; se adjuntan curvas en la model card |
| Rendimiento en dispositivo | validado en Google Pixel 7 sobre video en directo, sin cifras de latencia ni FPS |

El autor destaca alta precision en clases bien representadas como speed_bump y stop, y un rendimiento desigual atribuido al desequilibrio del dataset y al tamano reducido de algunos objetos. No se publican resultados comparativos con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo TFLite cuantizado w8a16, el consumo de memoria es reducido y cabe en la memoria de un movil de gama media-alta.
- GPU recomendadas: no se especifican; para entrenamiento o reentrenamiento se puede usar cualquier GPU compatible con Ultralytics (por ejemplo, RTX 4090, A100), pero no hay datos publicados.
- Cabe en GPU de consumo: si, dado su tamano reducido y su formato TFLite; tambien en CPU y en aceleradores moviles.
- Opciones de despliegue: TensorFlow Lite (formato publicado), y, partiendo de los pesos originales de YOLO26, Ultralytics, ONNX Runtime o TensorRT si se reexporta.
- Latencia y throughput: no disponibles; el autor solo confirma resultados aceptables en video en directo con un Pixel 7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pl-sign-and-plate-detector | no disponible | no aplica | 0,712 | CC BY 4.0 | Hugging Face (.tflite) |
| YOLO26 (Ultralytics, base) | no disponible | no aplica | no disponible | licencia Ultralytics (AGPL-3.0 o comercial) | Ultralytics |
| Detectores de senales polacas en Roboflow Universe | no disponible | no aplica | no disponible | variable (Apache 2.0, CC BY 4.0, etc.) | Roboflow |

No se dispone de datos publicados que permitan una comparacion cuantitativa fiable con alternativas de la misma categoria; los modelos comparables de deteccion de senales y matriculas suelen ser afinados especificos sin benchmarks estandarizados.

## Limitaciones y advertencias

- El propio autor lo describe como punto de partida para mejoras, no como modelo listo para produccion.
- Rendimiento desigual entre clases por desequilibrio del dataset; las clases poco representadas pueden fallar con frecuencia.
- Dificultad con objetos pequenos, como matriculas o senales lejanas, segun indica el autor.
- Brecha entre mAP@50 y mAP@50-95, lo que implica cajas menos precisas de lo deseable.
- Sesgo geografico: entrenado con senales polacas y matriculas europeas; no es fiable fuera de ese dominio.
- Riesgo de falsos positivos y negativos en condiciones de iluminacion adversa, oclusion o angulos poco habituales; no se documentan pruebas en esos escenarios.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero conviene revisar las licencias de los datasets de origen y de la base YOLO26 de Ultralytics.
- No se publican pesos originales ni scripts de entrenamiento en el repo (tamano 0.0 GB), lo que dificulta reproducir o reentrenar el modelo.
- Ausencia de cifras de latencia y FPS impide dimensionar el despliegue sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkgorka12/pl-sign-and-plate-detector
- Documentacion de YOLO26: https://docs.ultralytics.com/models/yolo26
- Dataset License Plates EU: https://universe.roboflow.com/license-plates-cz/license-plates-eu/dataset/4
- Dataset Large-License-Plate-Detection-Dataset: https://www.kaggle.com/datasets/fareselmenshawii/large-license-plate-dataset
- Dataset Polish Traffic Signs Dataset: https://www.kaggle.com/datasets/chriskjm/polish-traffic-signs-dataset/data
- Dataset Polish Traffic Signs Detection Computer Vision Dataset: https://universe.roboflow.com/object-detection-exlbj/polish-traffic-signs-detection/dataset/15
- Senales de trafico en Polonia (Wikipedia): https://en.wikipedia.org/wiki/Road_signs_in_Poland
- Google Pixel 7 (Wikipedia): https://en.wikipedia.org/wiki/Pixel_7
