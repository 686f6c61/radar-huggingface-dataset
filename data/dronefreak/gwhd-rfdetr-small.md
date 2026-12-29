# dronefreak/gwhd-rfdetr-small

## Resumen

`dronefreak/gwhd-rfdetr-small` es un modelo de deteccion de objetos basado en RF-DETR Small (arquitectura transformer de deteccion de Roboflow) afinado por el autor `dronefreak` sobre el Global Wheat Head Dataset (GWHD) para localizar espigas de trigo en imagenes de campo. El modelo resuelve un problema de deteccion densa de una sola clase (`wheat_head`), con imagenes que contienen de media unas 45 espigas y hasta 129 en un mismo fotograma, donde la dificultad principal es la localizacion precisa en escenarios de solapamiento y oclusion, no la discriminacion entre clases.

El modelo cuenta con 32,1 M de parametros y se distribuye en formato PyTorch (`.pth`) bajo licencia Apache 2.0, con pesos derivados de `Roboflow/rf-detr-small`. Su relevancia actual radica en que ofrece una alternativa basada en DETR (sin NMS) dentro de un zoo comparativo reproducible, DetectionBench, que evalua con una misma receta y split de test frente a familias YOLO (YOLOv8, YOLO11, YOLO26) y otros tamanos de RF-DETR. Con 72 descargas y 1 like, es un modelo de nicho orientado a investigacion en agricultura de precision.

Los datos publicados por el autor reportan 64,51 de mAP@50 y 26,12 de mAP@50-95 en el split de test a 512 px, con una latencia de red de 1,63 ms (615 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER. No se dispone de informacion sobre el contexto de texto, idiomas ni cuantizaciones, ya que se trata de un modelo puramente de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (transformer de deteccion de objetos, familia DETR) |
| Parametros totales | 32,1 M (segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | no disponible; el autor reporta un motor TensorRT en bf16 para medir latencia, pero no se listan cuantizaciones publicadas |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`; archivo `checkpoint_best_total.pth`) y safetensors segun los tags del repo |

Otros datos del repositorio: pipeline `object-detection`, libreria `rfdetr`, tamano del repo 0,3 GB, modelo base `Roboflow/rf-detr-small`, creado el 2026-08-11 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento

El modelo es un RF-DETR Small afinado: un detector basado en transformer (familia DETR) que produce predicciones de cajas directamente sin necesidad de NMS, lo que explica la nota del autor de que la latencia reportada es "network only (no NMS needed)". El backbone y los pesos de partida provienen de `Roboflow/rf-detr-small`, y el ajuste fino se realizo con la receta de DetectionBench sobre el dataset GWHD.

La configuracion de entrenamiento reportada es: 500 epocas configuradas (detenido en la epoca 125), paciencia 100, batch 6, resolucion de 512 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El dataset es de una sola clase (`wheat_head`) con anotaciones muy densas: aproximadamente 45 espigas por imagen de media (hasta 129), con cerca del 54 % de las cajas ocupando menos del 0,5 % del area de la imagen, lo que implica solapamiento y oclusion frecuentes entre espigas adyacentes. Cerca del 1,4 % de las imagenes del split de entrenamiento no contienen espigas y se incluyeron con ground truth vacio, siguiendo la convencion de la publicacion oficial. No se indica en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion (no aplicables a un detector). El dataset GWHD se distribuye bajo CC BY 4.0 (atribucion requerida, uso comercial permitido).

## Capacidades

- Deteccion de objetos de una sola clase: localizacion de espigas de trigo (`wheat_head`) en imagenes RGB de campo.
- Deteccion densa: maneja escenas con decenas de objetos por imagen (media de 45, maximo de 129) y cajas pequenas (cerca del 54 % por debajo del 0,5 % del area).
- Inferencia sin NMS: la arquitectura DETR genera las cajas directamente, lo que simplifica el pipeline de postprocesado.
- Salida con umbral configurable de confianza (`threshold=0.25` en el ejemplo de la model card).
- Integracion con la libreria `rfdetr` y descarga de pesos via `huggingface_hub`.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes, vision general ni multimodalidad fuera de la deteccion de espigas de trigo.

## Casos de uso

- Monitorizacion de densidad de espigas en parcelas: el modelo permite contar espigas por imagen aerea o de campo para estimar densidad de cultivo, gracias a su capacidad de deteccion densa (hasta 129 objetos por imagen) en resolucion 512 px.
- Fenotipado de cultivos en investigacion agronomica: investigadores pueden procesar lotes de imagenes de ensayos para medir el numero de espigas como rasgo fenotipico, apoyandose en la evaluacion por paises del dataset (Australia, China, Japon, Mexico, Sudan, EEUU).
- Agricultura de precision en drones: con una latencia de red de 1,63 ms (615 FPS en TensorRT bf16 sobre RTX 4070 SUPER), el modelo es adecuado para procesamiento en tiempo real o casi real de flujos de video aereo embarcado.
- Estimacion de rendimiento asistida por vision: combinando el recuento de espigas detectadas con modelos agronomicos se pueden generar estimaciones preliminares de produccion por parcela.
- Control de calidad de anotaciones y benchmarking: el modelo y su receta DetectionBench sirven como linea base reproducible para comparar nuevos detectores sobre GWHD con el mismo split y metricas.
- Filtrado automatico de imagenes en pipelines de datos: el umbral de confianza configurable permite descartar o priorizar imagenes con presencia de trigo en grandes volumenes de capturas de campo.
- Educacion y prototipado en vision por computador: la API sencilla (`rfdetr.RFDETRSmall` + `model.predict`) y la licencia Apache 2.0 facilitan su uso en cursos y proyectos de deteccion de objetos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el split de test (512 px, Supervision mAP; la precision y el recall se miden en el umbral de confianza que maximiza F1 con IoU 0,5). Todos los valores estan marcados como no verificados (`verified: false`) en el model-index.

| Metrica | Valor |
|---|---|
| mAP@50 | 64,51 |
| mAP@50-95 | 26,12 |
| Precision | 77,6 |
| Recall | 63,61 |
| Parametros | 32,1 M |
| FLOPs | no disponible |
| Latencia | 1,63 ms (615 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS |

Comparativa del zoo GWHD del autor (misma receta y split; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px; NMS de YOLO no incluida):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO11x | 74,25 | 34,92 | 83,37 | 67,92 | 4,32 |
| YOLO26m | 71,58 | 33,48 | 79,94 | 62,74 | 1,73 |
| YOLO26s | 70,49 | 31,39 | 79,47 | 63,43 | 0,86 |
| YOLOv8m | 69,55 | 29,34 | 80,69 | 63,74 | 1,94 |
| YOLOv8s | 68,29 | 29,48 | 79,89 | 62,52 | 0,80 |
| RF-DETR Medium | 67,10 | 27,11 | 78,60 | 65,66 | 2,22 |
| YOLOv8n | 66,19 | 28,21 | 78,69 | 60,30 | 0,44 |
| **RF-DETR Small (este modelo)** | **64,51** | **26,12** | **77,60** | **63,61** | **1,63** |
| RF-DETR Nano | 53,82 | 19,65 | 72,52 | 53,64 | 1,21 |

Resultados por pais en el split de test (mAP@50 / mAP@50-95 / imagenes de test):

| Pais | mAP@50 | mAP@50-95 | Imagenes de test |
|---|---:|---:|---:|
| Australia | 55,34 | 21,20 | 281 |
| China | 83,83 | 38,19 | 200 |
| Japon | 69,56 | 37,73 | 60 |
| Mexico | 63,80 | 25,41 | 205 |
| Sudan | 72,84 | 32,30 | 30 |
| EE. UU. | 64,84 | 24,91 | 605 |

Nota del autor: la precision se midio en PyTorch, no en el motor bf16 de TensorRT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 32,1 M de parametros, los pesos en fp32 rondan los 128 MB (16,05 M parametros x 4 bytes por parametro = 128,4 MB), y en bf16 alrededor de 64 MB, aunque el autor no publica cifras de VRAM; no se infiere VRAM a partir del recuento de parametros.
- GPU recomendadas: la unica referencia medida por el autor es una RTX 4070 SUPER con TensorRT bf16, batch 1, a 1,63 ms por imagen (615 FPS). No se publican mediciones en A100, H100, RTX 4090 ni otras GPU.
- Cabe en GPU de consumo: si, segun la unica referencia medida (RTX 4070 SUPER); no hay datos para otras GPU de consumo.
- Opciones de despliegue: la model card documenta la libreria `rfdetr` (`rfdetr.RFDETRSmall`) con pesos descargados de Hugging Face; el autor emplea TensorRT en bf16 para la medicion de latencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision).
- Latencia y throughput: 1,63 ms (615 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo GWHD evaluadas por el autor con la misma receta y split (parametros solo disponibles para este modelo; el resto no se publica en la informacion):

| Modelo | Parametros | Contexto | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| RF-DETR Small (este modelo) | 32,1 M | no disponible | 64,51 | 26,12 | 1,63 | Apache 2.0 | Hugging Face (`dronefreak/gwhd-rfdetr-small`) |
| RF-DETR Medium | no disponible | no disponible | 67,10 | 27,11 | 2,22 | no disponible | no disponible |
| RF-DETR Nano | no disponible | no disponible | 53,82 | 19,65 | 1,21 | no disponible | no disponible |
| YOLO26s | no disponible | no disponible | 70,49 | 31,39 | 0,86 | no disponible | no disponible |
| YOLOv8s | no disponible | no disponible | 68,29 | 29,48 | 0,80 | no disponible | no disponible |

En esta comparativa, RF-DETR Small queda por debajo en mAP@50 y mAP@50-95 que RF-DETR Medium, YOLO26s y YOLOv8s, y por encima de RF-DETR Nano en precision de deteccion, con una latencia intermedia (1,63 ms) entre RF-DETR Medium (2,22 ms) y YOLO26s (0,86 ms). La comparativa no incluye NMS en los modelos YOLO, lo que debe tenerse en cuenta al interpretar la latencia.

## Limitaciones y advertencias

- Modelo de una sola clase: solo detecta `wheat_head`; no distingue variedades, estados de crecimiento ni otras clases de objetos.
- Rendimiento desigual por pais: Australia obtiene 55,34 de mAP@50 frente a 83,83 en China; el modelo puede degradarse en variedades de trigo o condiciones de campo no representadas en el dataset (genotipos, etapas de crecimiento, condiciones de captura).
- Anotaciones muy densas y cajas pequenas (54 % por debajo del 0,5 % del area) con solapamiento y oclusion frecuentes, lo que puede provocar omisiones en escenas extremadamente densas.
- Cerca del 1,4 % de las imagenes de entrenamiento tienen ground truth vacio, lo que puede introducir falsos positivos si el modelo no ha aprendido suficientemente a predecir "sin detecciones".
- Riesgo de alucinacion: como todo detector, puede generar cajas falsas en imagenes sin espigas o con ruido; el autor recomienda un umbral de confianza (0,25 en el ejemplo).
- Los valores de precision se midieron en PyTorch y no en el motor bf16 de TensorRT, por lo que puede haber diferencias entre la evaluacion y el despliegue real.
- Licencia Apache 2.0 para los pesos, pero el dataset GWHD es CC BY 4.0 (atribucion requerida); conviene revisar las obligaciones de atribucion en producto.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) en el model-index.
- No se dispone de informacion sobre sesgos, cuantizaciones, latencia en otras GPU ni soporte de idiomas (no aplicable al ser un modelo de vision).
- No se publican FLOPs ni tamano de entrada recomendado mas alla de los 512 px usados en test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gwhd-rfdetr-small
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset Global Wheat Head en Hugging Face: https://huggingface.co/datasets/dronefreak/GWHD
- Modelo base RF-DETR Small: https://huggingface.co/Roboflow/rf-detr-small
- Paper GWHD 2021 (Plant Phenomics, doi:10.34133/2021/9846158): citado en la model card
- Referencias arxiv en tags: arxiv:2511.09554 y arxiv:2304.07193 (no se detalla su contenido en la informacion disponible)
