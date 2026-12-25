# berkimren/roadsight-road-intersections-yolo26s-640-v1

## Resumen

`roadsight-road-intersections-yolo26s-640-v1` es un detector de objetos YOLO26S de Ultralytics, entrenado por el usuario berkimren sobre el conjunto de datos ROADSIGHT de intersecciones viarias en imagenes aereas de dron (UAV) capturadas en Finlandia. Detecta tres clases: glorietas (`roundabout`), intersecciones en T (`t_intersection`) e intersecciones en X (`x_intersection`).

El modelo parte de pesos preentrenados en COCO y se ha ajustado a 640 px durante un maximo de 100 epocas en una unica GPU, mediante la plataforma EVREN. El problema que aborda es la deteccion automatica y multiclase de la tipologia de intersecciones en ortomosaicos y fotogramas de UAV, una tarea relevante para inventariado de carreteras, planificacion de trafico y analisis geoespacial. Con 1.416 imagenes y 3.133 cajas anotadas, el dataset es pequeno y estacionalmente diverso (verano, otono e invierno).

Es relevante como linea base reproducible y ligera (variante S) de la nueva generacion YOLO26, con resultados publicados por clase que permiten identificar rapidamente donde falla (intersecciones en T y en X) y donde acierta (glorietas, con un AP@50 del 99,5 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa, familia Ultralytics YOLO26 (variante S) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (checkpoint Ultralytics/PyTorch); no se ofrecen GGUF ni safetensors |

## Arquitectura y entrenamiento

YOLO26S es un detector de objetos de una etapa de la familia Ultralytics YOLO26, en su tamano Small (S). Se entrenó desde pesos preentrenados en COCO a una resolucion de entrada de 640 px durante hasta 100 epocas en una sola GPU, en la plataforma EVREN. No se especifica en la informacion disponible la composicion exacta del backbone/neck, la funcion de perdida ni tecnicas auxiliares (asignacion de etiquetas, aumentos de datos, decodificacion).

El conjunto de datos ROADSIGHT contiene 1.416 imagenes de 960x640 px (verano, otono e invierno) con 3.133 cajas: 376 glorietas, 1.464 intersecciones en T y 1.293 intersecciones en X. 147 imagenes son de fondo (sin objetos). El particionado se mantiene agrupado por sitio de captura (977 / 210 / 229) para evitar fuga de informacion; 302 imagenes sin telemetria quedan fuera de la comprobacion de sitio del origen. No consta en la informacion disponible el uso de RLHF/DPO (no aplica a un detector), ni el numero de tokens o iteraciones.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron a 640 px.
- Clasificacion en tres clases: `roundabout`, `t_intersection`, `x_intersection`.
- Inferencia estandar de Ultralytics YOLO mediante `model.predict(..., imgsz=640)`.
- Compatibilidad con el ecosistema Ultralytics (exportacion a formatos soportados por la libreria, inferencia por lotes, visualizacion con `results.show()`).
- Soporte parcial de imagenes de fondo (clase negativa), util en escenas sin intersecciones.
- No dispone de tool calling, generacion de texto, agentes ni capacidades multimodales generativas.

## Casos de uso

- Inventariado de intersecciones viarias: procesar fotogramas de UAV u ortomosaicos para contar y localizar glorietas, intersecciones en T y en X, aprovechando el AP@50 del 99,5 % en glorietas.
- Analisis estacional de carreteras: el dataset incluye verano, otono e invierno, de modo que el modelo sirve como base para estudiar deteccion bajo nieve u hojas, siempre validando por separado con datos propios.
- Planificacion de trafico y seguridad vial: extraer la tipologia de intersecciones de una zona para priorizar estudios de accidentalidad.
- Actualizacion de cartografia: combinar las cajas detectadas con georreferenciacion de fotogramas para revisar capas de red viaria en sistemas GIS.
- Control de calidad de anotaciones: usar el modelo como preetiquetador en una pipeline de etiquetado humano para reducir el coste por imagen.
- Investigacion en vision aerea: linea base reproducible (100 epocas, 1 GPU, dataset publico) para comparar variantes YOLO26 u otros detectores.
- Monitorizacion con drones: despliegue en borde con un modelo S de 640 px por su coste computacional reducido, con la precaucion de las limitaciones de recall en T y X.

## Benchmarks y rendimiento

Resultados declarados por el autor (mAP sin verificar) sobre el conjunto de validacion de ROADSIGHT:

| Metrica | Valor |
|---|---|
| box mAP@50 | 73,889 % (0.73889) |
| box mAP@50-95 | 41,904 % (0.41904) |
| Precision | 76,9 % |
| Recall | 70,6 % |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| roundabout | 99,5 % | 98,4 % | 100,0 % |
| x_intersection | 66,2 % | 71,3 % | 61,8 % |
| t_intersection | 53,4 % | 56,6 % | 52,3 % |

No se han publicado otros benchmarks (por ejemplo, comparativas con otros modelos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por la variante S y la entrada de 640 px, es previsible que quepa en GPU de consumo actual, pero no se confirma con datos del autor.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 1 GPU sin especificar modelo.
- Cabe en GPU de consumo: no confirmado por el autor; probable en RTX 30/40/50, pero es una estimacion no documentada.
- Opciones de despliegue: Ultralytics (inferencia Python con `YOLO`), exportaciones soportadas por la libreria Ultralytics; no consta despliegue con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion proporcionada con otros detectores (otros tamanos de YOLO26, YOLOv11, YOLOv8, RT-DETR) sobre ROADSIGHT. Datos no disponibles.

## Limitaciones y advertencias

- Dataset pequeno (1.416 imagenes, 1.293 cajas de X y 1.464 de T): el rendimiento en intersecciones en T (AP@50 53,4 %) y en X (66,2 %) es limitado, frente a glorietas casi perfectas.
- Posible sesgo geografico: todas las imagenes proceden de Finlandia y de condiciones estacionales concretas; la generalizacion a otras regiones o paises no esta validada.
- 302 imagenes sin telemetria quedan fuera de la comprobacion de sitio del origen, lo que puede afectar la comparabilidad de las metricas.
- Metricas marcadas como no verificadas (`verified: false`), autorreportadas.
- Riesgo de falsos negativos en intersecciones en T con recall del 52,3 %; no usar en produccion sin validacion local.
- Licencia AGPL-3.0 en los pesos: cualquier uso comercial en red o en producto puede requerir licencia Enterprise de Ultralytics; el uso de los datos esta bajo CC BY 4.0 con obligacion de atribucion a los autores del dataset.
- No se especifican formatos de exportacion adicionales ni cuantizaciones certificadas; requiere validar cualquier conversion antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/roadsight-road-intersections-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/roadsight-road-intersections-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24274498
- Entrenamiento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-goruntulerinde-yol-kavsagi-tespiti-roadsi-yolo26s
- Cita del dataset: Bappy, A. S., Ariram, S., Mäenpää, T., & Röning, J. (2026). ROADSIGHT: A Multi-Season UAV Dataset for Road Intersection Detection. Zenodo. (CC BY 4.0)
