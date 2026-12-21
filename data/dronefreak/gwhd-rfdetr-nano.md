# dronefreak/gwhd-rfdetr-nano

## Resumen

`dronefreak/gwhd-rfdetr-nano` es un modelo de deteccion de objetos basado en RF-DETR Nano de Roboflow, ajustado (fine-tuning) por el usuario dronefreak sobre el Global Wheat Head Dataset (GWHD) para localizar espigas de trigo en imagenes de campo. El modelo resuelve un problema de deteccion densa de una unica clase (`wheat_head`), donde el reto principal es la localizacion precisa de objetos muy pequenos y solapados, no la discriminacion entre clases.

La arquitectura es RF-DETR, un detector transformer (DETR) con backbone preentrenado, en su variante Nano de 30,5 millones de parametros. Se distribuye en formato PyTorch (`.pth`) y se carga mediante la libreria `rfdetr`, con pesos derivados de `Roboflow/rf-detr-nano`. La licencia es Apache 2.0 y el modelo se publica junto a una evaluacion reproducible en el proyecto DetectionBench.

Su relevancia radica en que ofrece una linea base ligera y abierta para agricultura de precision, con metricas desglosadas por pais y un recetario de entrenamiento documentado (384 px, 500 epocas configuradas, parada temprana en la epoca 110) que permite comparar familias de detectores (YOLO11, YOLO26, YOLOv8 y RF-DETR) sobre el mismo split de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector transformer tipo DETR) |
| Parametros totales | 30,5 M (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pth`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision; no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`, fichero `checkpoint_best_total.pth`) |

## Arquitectura y entrenamiento

El modelo parte de `Roboflow/rf-detr-nano`, un detector de la familia RF-DETR (Real-Time Detection Transformer) que combina un backbone convolucional preentrenado con un decoder transformer para prediccion de cajas y clases. La variante Nano tiene 30,5 M de parametros; el numero de FLOPs no esta disponible en la informacion proporcionada.

El ajuste se realizo sobre el Global Wheat Head Dataset con el recetario de DetectionBench: 500 epocas configuradas con parada temprana en la epoca 110 (paciencia 100), batch de 7, resolucion de 384 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El dataset es de clase unica y anotacion muy densa: aproximadamente 45 espigas por imagen de media (hasta 129 en una sola imagen), con cerca del 54 % de las cajas ocupando menos del 0,5 % del area de la imagen, lo que implica solapamiento y oclusion frecuentes entre espigas adyacentes. Alrededor del 1,4 % de las imagenes de entrenamiento no contienen espigas y se incluyen con ground truth vacio, siguiendo la convencion de la publicacion oficial. Los datos provienen de imagenes de campo de varios paises e instituciones con genotipos, estados de crecimiento y condiciones de captura diversos.

## Capacidades

- Deteccion de objetos de una unica clase (`wheat_head`) en imagenes RGB de campo.
- Deteccion densa de objetos pequenos y solapados, con cajas que en su mayoria ocupan menos del 0,5 % del area de la imagen.
- Inferencia a 384 px de resolucion, adecuada para imagenes de dron y de campo.
- API de prediccion sencilla mediante `rfdetr.RFDETRNano` con umbral de confianza configurable (`threshold`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision por computador.
- No dispone de modo de razonamiento ni de capacidades de audio o video.

## Casos de uso

- Conteo de espigas en parcelas experimentales: el modelo localiza cada espiga y permite estimar densidad de cabezas por metro cuadrado a partir de imagenes de dron o de camara de campo, usando el umbral de confianza para ajustar precision frente a recall.
- Fenotipado de alto rendimiento en programas de mejora vegetal: al detectar espigas en imagenes de distintos paises y condiciones, se puede automatizar la medicion de densidad y desarrollo del cultivo en ensayos multi-entorno.
- Monitorizacion de cultivos con drones: su resolucion de trabajo de 384 px y su tamano reducido (30,5 M de parametros) permiten procesar lotes de imagenes aereas en equipos modestos, integrandose en pipelines de fotogrametria.
- Estimacion de rendimiento como componente de un pipeline: las detecciones por imagen sirven de entrada a modelos agronomicos que relacionan densidad de espigas con produccion.
- Linea base de comparacion para investigacion: el model card publica resultados por pais y un zoo de modelos (YOLO11x, YOLO26m/s, YOLOv8m/s/n, RF-DETR Medium/Small/Nano) evaluados con el mismo recetario, lo que facilita reproducir y comparar experimentos.
- Prototipado en agricultura de precision con hardware limitado: al ser la variante Nano de la familia, es la opcion mas ligera del zoo y sirve para validar ideas antes de escalar a RF-DETR Small o Medium.
- Deteccion en imagenes con ground truth vacio: el modelo se entreno incluyendo imagenes sin espigas, por lo que puede emplearse en tareas de cribado para descartar imagenes sin cultivo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (test split a 384 px, metrica mAP de Supervision; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5). Los valores no estan verificados (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 | 53,82 |
| mAP@50-95 | 19,65 |
| Precision | 72,52 |
| Recall | 53,64 |

Comparativa del zoo GWHD publicado por el autor (mismo recetario y split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO11x | 74,25 | 34,92 | 83,37 | 67,92 |
| YOLO26m | 71,58 | 33,48 | 79,94 | 62,74 |
| YOLO26s | 70,49 | 31,39 | 79,47 | 63,43 |
| YOLOv8m | 69,55 | 29,34 | 80,69 | 63,74 |
| YOLOv8s | 68,29 | 29,48 | 79,89 | 62,52 |
| RF-DETR Medium | 67,10 | 27,11 | 78,60 | 65,66 |
| YOLOv8n | 66,19 | 28,21 | 78,69 | 60,30 |
| RF-DETR Small | 64,51 | 26,12 | 77,60 | 63,61 |
| RF-DETR Nano (este modelo) | 53,82 | 19,65 | 72,52 | 53,64 |

Resultados por pais (mismo modelo y split, segun `domain_metadata.json`):

| Pais | mAP@50 | mAP@50-95 | Imagenes de test |
|---|---:|---:|---:|
| Australia | 35,40 | 10,86 | 281 |
| China | 79,78 | 33,58 | 200 |
| Japon | 61,07 | 30,42 | 60 |
| Mexico | 54,51 | 19,27 | 205 |
| Sudan | 61,42 | 24,15 | 30 |
| EE. UU. | 58,70 | 20,90 | 605 |

Resultado por clase: `wheat_head` con mAP@50 de 53,82 y mAP@50-95 de 19,65 (al ser un dataset de clase unica, el desglose colapsa a una sola fila).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 30,5 M de parametros y entradas de 384 px, el modelo es ligero, pero el autor no publica cifras de memoria.
- GPU recomendadas: no disponible. Por tamano, es apto para GPUs de consumo, aunque no se documentan modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repo (0,2 GB) y los 30,5 M de parametros, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: la unica via documentada es la libreria `rfdetr` con PyTorch (`rfdetr.RFDETRNano` y `predict`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo GWHD (mismos datos, mismo recetario y mismo split de test):

| Modelo | Parametros | Contexto | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RF-DETR Nano (este) | 30,5 M | no aplica | 53,82 | 19,65 | Apache 2.0 | Hugging Face |
| RF-DETR Small | no disponible | no aplica | 64,51 | 26,12 | no disponible | Hugging Face (zoo del autor) |
| RF-DETR Medium | no disponible | no aplica | 67,10 | 27,11 | no disponible | Hugging Face (zoo del autor) |
| YOLOv8n | no disponible | no aplica | 66,19 | 28,21 | no disponible | zoo del autor |
| YOLO11x | no disponible | no aplica | 74,25 | 34,92 | no disponible | zoo del autor |

RF-DETR Nano es la variante mas ligera del zoo y tambien la de menor mAP@50 (53,82 frente a 64,51 de RF-DETR Small y 66,19 de YOLOv8n). La licencia Apache 2.0 del modelo base y del ajuste facilita el uso comercial, aunque no se detalla la licencia de los demas modelos del zoo.

## Limitaciones y advertencias

- Rendimiento desigual por pais: Australia obtiene mAP@50 de 35,40 frente a 79,78 en China, lo que indica sensibilidad a condiciones de captura, genotipos y estados de crecimiento no representados en el entrenamiento.
- El autor advierte de que el rendimiento en variedades de trigo o condiciones de campo no presentes en el dataset no ha sido probado.
- Dataset de clase unica: el modelo solo detecta `wheat_head`; no discrimina entre clases ni detecta otros objetos.
- Anotacion muy densa con solapamiento y oclusion frecuentes: el recall (53,64) es notablemente inferior a la precision (72,52), por lo que en escenas muy densas pueden perderse espigas.
- Riesgo de falsos positivos y negativos en imagenes con iluminacion, resolucion o angulos distintos a los del dataset; no se documentan analisis de calibracion ni de incertidumbre.
- Metricas no verificadas: los resultados del model-index tienen `verified: false` y provienen del propio autor.
- Licencia Apache 2.0 para el modelo; el dataset GWHD se distribuye bajo CC BY 4.0 (atribucion obligatoria, uso comercial permitido), por lo que el uso comercial del modelo derivado debe respetar la atribucion del dataset.
- No hay informacion sobre sesgos demograficos ni geograficos mas alla del desglose por pais; el desequilibrio en numero de imagenes de test (605 en EE. UU. frente a 30 en Sudan) limita la fiabilidad de algunas cifras por pais.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gwhd-rfdetr-nano
- Dataset GWHD en Hugging Face: https://huggingface.co/datasets/dronefreak/GWHD
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
- Paper GWHD 2021 (Plant Phenomics): https://doi.org/10.34133/2021/9846158
- Paper GWHD 2020 (Plant Phenomics): https://doi.org/10.34133/2020/3521852
