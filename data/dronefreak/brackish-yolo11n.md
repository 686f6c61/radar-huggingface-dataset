# dronefreak/brackish-yolo11n

## Resumen

`dronefreak/brackish-yolo11n` es un modelo de deteccion de objetos basado en YOLO11n (variante nano de Ultralytics) ajustado mediante fine-tuning sobre el dataset Brackish Underwater, una coleccion de imagenes submarinas con visibilidad variable captadas en agua salobre. Lo desarrolla el usuario `dronefreak` y se distribuye en Hugging Face con la libreria `ultralytics`. Su proposito es detectar seis clases de fauna marina (cangrejo, pez, medusa, camarón, pez pequeño y estrella de mar) en imagenes de 640 px.

El modelo es relevante por su relacion tamano-rendimiento: con solo 2,6 M de parametros (2.606.386 pesos segun metadatos del Hub) y 6,6 GFLOPs a 640 px, el autor reporta un mAP@50 de 98,87 % y un mAP@50-95 de 83,27 % en el split de test. Ademas, la model card publica una comparativa completa contra otras variantes de YOLOv8, YOLO11 y YOLO26 entrenadas con la misma receta (DetectionBench), lo que permite evaluar el coste/beneficio del modelo frente a alternativas mas grandes. La licencia AGPL-3.0 y la procedencia mono-camara del dataset son factores criticos a considerar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics YOLO11 nano, red de deteccion en una sola etapa) |
| Parametros totales | 2.606.386 (~2,6 M) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; no procesa texto) |
| Tipos de cuantizacion | No disponible en la model card (se menciona exportacion a TensorRT bf16) |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (PyTorch); repo con safetensors en los tags del Hub |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Resolucion de entrenamiento | 640 px |
| FLOPs | 6,6 G @ 640 px |
| Dataset de fine-tuning | dronefreak/Brackish (CC BY-SA 4.0) |
| Modelo base | Ultralytics/YOLO11 |
| Descargas / likes | 167 / 3 (a 2026-12-29) |
| Creado / actualizado | 2026-08-12 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura YOLO11 en su variante nano de Ultralytics, una red de deteccion de objetos en una sola etapa con backbone y cabeza de deteccion clasicos de la familia YOLO. El autor no publica la estructura interna en detalle; la referencia arquitectonica enlazada es el articulo independiente de Khanam y Hussain (arXiv:2410.17725). El fine-tuning se realizo con la receta DetectionBench: 500 epocas, paciencia 100, batch 32, imagenes a 640 px, learning rate 0,001 con ajuste automatico y semilla 0. Los resultados reportados corresponden a la evaluacion con `val` de Ultralytics sobre el split de test (confianza 0,001, IoU 0,7).

La captura del dataset de origen es mono-localizacion: todo el material proviene de una camara fija a 9 metros de profundidad en el puente Limfjord (Dinamarca), con imagenes pre-redimensionadas a 1920x1080 por una exportacion de Roboflow a formato YOLO. No se documentan fases de RLHF, DPO ni refuerzo; se trata de aprendizaje supervisado puro de deteccion. El reparto de clases presenta desequilibrio severo: cangrejo (34,6 %) y pez pequeño (30,4 %) suman aproximadamente dos tercios de las cajas anotadas, mientras que camarón (1,46 %) y medusa (1,82 %) son clases raras. Alrededor del 15 % de las imagenes no contienen objetos anotados por diseno del dataset.

## Capacidades

- Deteccion de objetos en imagenes submarinas para seis clases: `crab`, `fish`, `jellyfish`, `shrimp`, `small_fish` y `starfish`.
- Inferencia por imagen a 640 px con salida estandar de YOLO (cajas, etiquetas y puntuaciones de confianza).
- Ejecucion con la libreria `ultralytics` en Python (`model.predict`) y con `hf_hub_download` para descarga directa.
- Exportacion a TensorRT bf16 (documentada por el autor, rendimiento de 0,47 ms por lote 1 en RTX 4070 SUPER, red sola sin NMS).
- No dispone de: modalidad de texto, tool calling, funcionamiento como agente, capacidades multilingues, modo thinking, vision multimodal generativa, audio ni generacion de contenido.
- No hay deteccion de instancia de segmentacion, keypoints, trackeo ni clasificacion documentados en la model card.

## Casos de uso

- Monitorizacion de fauna marina en acuicultura: conteo automatico de peces, cangrejos y camarones en camaras subacuaticas para estimar biomasa o salud del cultivo, aprovechando la inferencia a 2147 FPS en RTX 4070 SUPER para flujos de video en vivo.
- Vigilancia de puertos y estructuras sumergidas: deteccion de organismos adheridos (estrellas de mar, medusas) como senal de colonizacion biologico sobre pilotes y cascos, con la solidez del recall de 96,69 % sobre el split de test.
- Investigacion en biologia marina: extraccion automatizada de densidad y distribucion de la fauna en video capturado en agua salobre, reduciendo el etiquetado manual para estudios de biodiversidad.
- Sistemas de alerta temprana de medusas: la clase `jellyfish` (mAP@50 97,02 %) habilita alertas visuales en zonas costeras o tomas de agua industrial, aunque con la cautela del bajo numero de ejemplos de la clase.
- Analisis de infraestructura de turbinas y redes: deteccion de presencia biologica en camaras fijas de campo, con la baja huella de 2,6 M de parametros permitiendo despliegue en dispositivos periféricos.
- Pipeline de analisis offline de grabaciones: procesar archivos de video ya almacenados a 640 px con el `model.predict` de Ultralytics, para conteos retrospectivos y comparativas de visibilidad por horario.
- Prototipado en robótica submarina: el peso minimo y la latencia de 0,47 ms lo hacen apto para pruebas de deteccion en ROV con GPU embebida, siempre que el dominio visual coincida con agua salobre y camara similar.

## Benchmarks y rendimiento

Resultados declarados por el autor (los datos de `verified` figura como `false` en el model-index; no estan verificados de forma independiente). Test split a 640 px, evaluacion con `val` de Ultralytics (confianza 0,001, IoU 0,7); precision y recall al umbral de mejor F1.

| Metrica | Valor |
|---|---|
| mAP@50 | 98,87 % |
| mAP@50-95 | 83,27 % |
| Precision | 98,76 % |
| Recall | 96,69 % |
| Parametros | 2,6 M |
| FLOPs | 6,6 G @ 640 px |
| Latencia | 0,47 ms (2147 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red sin NMS |

### Comparativa del zoo Brackish (misma receta DetectionBench, mismo test split)

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLOv8s | 99,3 | 85,65 | 99,36 | 98,53 | 0,79 |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 | 1,93 |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 | 0,86 |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 | 0,53 |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 | 4,32 |
| **YOLO11n (este modelo)** | **98,87** | **83,27** | **98,76** | **96,69** | **0,47** |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 | 1,73 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 | 0,44 |

Mismo escenario de latencia: TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS, a 640 px.

### Resultados por clase

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,5 | 91,03 |
| fish | 99,4 | 87,55 |
| jellyfish | 97,02 | 72,19 |
| shrimp | 99,48 | 77,1 |
| small_fish | 98,31 | 72,61 |
| starfish | 99,5 | 99,17 |

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Con 2,6 M de parametros y 6,6 GFLOPs por imagen, la huella de pesos en precision completa (fp32) es de unos 10 MB, por lo que cabe en cualquier GPU comercial o integrada.
- GPU recomendadas: el autor mide latencia en RTX 4070 SUPER con TensorRT bf16. Para inferencia en produccion con video se recomienda GPU NVIDIA con soporte TensorRT (serie RTX 30/40/50, A4000/A5000, L4, A100, H100). Cualquier GPU con CUDA basica soporta la ejecucion en PyTorch.
- Cabe en GPU de consumo: si, incluida la RTX 4070 SUPER testada y practicamente cualquier GPU consumer de los ultimos anos. Tambien en CPU y en dispositivos ARM con la exportacion adecuada de Ultralytics.
- Opciones de despliegue: `ultralytics` (PyTorch), `hf_hub_download` + `YOLO`, exportacion a TensorRT bf16 (documentada), y formatos de exportacion estandar de Ultralytics (ONNX, OpenVINO, CoreML, TFLite, Edge TPU) aunque no listados explicitamente en la model card. No se documentan configuraciones de vLLM, llama.cpp ni TGI (no aplican a un detector).
- Latencia y throughput: 0,47 ms con TensorRT bf16, batch 1, red sola sin NMS, en RTX 4070 SUPER, equivalente a 2147 FPS. En PyTorch la latencia no esta publicada.
- Aviso: los resultados de precision se midieron en PyTorch y no sobre el motor bf16.

## Comparativa con modelos similares

Dentro del zoo Brackish del mismo autor (misma receta y mismo split), los alternativos mas cercanos son:

| Modelo | Parametros | Contexto (imagen) | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11n (este) | 2,6 M | 640 px | 83,27 % | AGPL-3.0 | Hugging Face, 167 descargas |
| YOLOv8n | no disponible (variante nano) | 640 px | 83,01 % | no disponible en la fuente | zoo del autor (no publicado en el Hub segun la informacion disponible) |
| YOLO26n | no disponible | 640 px | 83,66 % | no disponible en la fuente | zoo del autor |
| YOLOv8s | no disponible (variante small) | 640 px | 85,65 % | no disponible en la fuente | zoo del autor |
| YOLO11x | no disponible (variante extra large) | 640 px | 86,3 % | AGPL-3.0 | zoo del autor |

Frente a los modelos comparables de la misma categoria y receta, YOLO11n destaca por la menor latencia (0,47 ms) y una precision de mAP@50-95 casi identica a YOLOv8n (83,27 % vs 83,01 %) y YOLO26n (83,66 %), a costa de un recall algo menor (96,69 % vs 97,23 % de YOLO26n). Los modelos mayores (YOLO11x, YOLOv8m, YOLO26m) ganan 2,5-3 puntos de mAP@50-95 con latencias 4-9 veces mayores. No hay comparativas publicadas frente a detectores bajo el agua fuera de esta familia.

## Limitaciones y advertencias

- Sesgo de dominio fuerte: todas las imagenes provienen de una unica camara fija a 9 metros en el puente Limfjord (Dinamarca). La generalizacion a otras camaras, ubicaciones, agua marina o dulce no esta evaluada.
- Desequilibrio severo de clases: cangrejo (34,6 %) y pez pequeño (30,4 %) dominan el dataset; medusa (1,82 %) y camarón (1,46 %) son raras. Las metricas por clase en esas categorias se calculan sobre muy pocos ejemplos: medusa 72,19 % y pez pequeño 72,61 % de mAP@50-95.
- Aproximadamente el 15 % de las imagenes no contiene objetos anotados por diseno (fotogramas de fondo), lo que puede influir en la calibracion de falsos positivos en produccion.
- Procedencia indirecta: el dataset se convirtio a formato YOLO mediante una exportacion de terceros (Roboflow), no desde la publicacion original de video anotado; las imagenes fueron pre-redimensionadas a 1920x1080 por esa exportacion.
- Licencia AGPL-3.0: uso comercial sujeto a obligaciones copyleft; si se integra en un servicio en red, la AGPL puede exigir distribucion del codigo fuente. El dataset de origen es CC BY-SA 4.0, con obligaciones de atribucion y share-alike.
- Metrica de precision medida en PyTorch, no en el motor bf16 usado para la latencia. No se ha verificado de forma independiente (`verified: false`).
- Riesgo de alucinacion: como todo detector de objetos, puede generar falsas detecciones en condiciones de turbidez, baja visibilidad o cambio de iluminacion; no hay estudio de calibracion de confianza.
- No hay informacion sobre sesgos de genero, raza o etnicos (no aplica a deteccion de fauna), ni sobre robustez frente a perturbaciones (sal, burbujas, movimiento).
- No apto para: clasificacion de texto, generacion, tool calling, agentes, vision generativa ni tareas fuera de la deteccion visual de fauna marina en agua salobre.
- Falta de documentacion sobre cuantizaciones alternativas (INT8, FP16) y sobre exportaciones a ONNX/OpenVINO, aunque Ultralytics las soporta por defecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolo11n
- Dataset Brackish: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de YOLO11 (analisis independiente): https://arxiv.org/abs/2410.17725
- Paper del dataset Brackish (Pedersen et al., CVPR Workshops 2019): no disponible como enlace directo en la informacion proporcionada; citado por BibTeX en la model card
- Ultralytics (base_model): https://huggingface.co/Ultralytics/YOLO11
- Confusion matrix y showcase del modelo: referenciados como imagenes dentro del repo (`confusion_matrix_normalized.png`, `brackish_yolo11n_showcase.jpg`)
