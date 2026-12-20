# dronefreak/brackish-yolo11x

## Resumen

`dronefreak/brackish-yolo11x` es un modelo de deteccion de objetos YOLO11x (Ultralytics) ajustado con fine-tuning sobre el dataset Brackish Underwater, un conjunto de imagenes submarinas de agua salobre. Lo publica el usuario `dronefreak` y esta pensado para detectar fauna marina en condiciones de visibilidad variable: cangrejos, peces, medusas, gambas, peces pequenos y estrellas de mar.

El modelo parte de la arquitectura YOLO11 en su variante extra-large (57,0 M de parametros, 196,0 GFLOPs a 640 px) y se entrenó durante 500 epocas (detenido en la 477) con paciencia 100, batch 32, resolucion 640 px y learning rate 0,001. El autor reporta en el split de test mAP@50 de 98,89 %, mAP@50-95 de 86,3 %, precision de 98,84 % y recall de 98,25 %.

Es relevante porque forma parte de un zoo comparativo de modelos YOLO (v8, YOLO11 y YOLO26 en distintos tamanos) entrenados con la misma receta (DetectionBench) sobre el mismo dataset, lo que permite comparar familias de forma directa. El modelo se distribuye en formato PyTorch (`.pt`) y safetensors, con licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11x (Ultralytics), red de deteccion de objetos de una etapa |
| Parametros totales | 56.974.210 (~57,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos publicados en `.pt` y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`, fichero `best.pt`) y safetensors; tamano del repo 0,2 GB |
| Tarea | object-detection (`pipeline_tag: object-detection`) |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLO11 |
| Dataset de entrenamiento | dronefreak/Brackish (Brackish Underwater) |
| Resolucion de inferencia | 640 px (entrenamiento y evaluacion) |
| FLOPs | 196,0 GFLOPs a 640 px |

## Arquitectura y entrenamiento

YOLO11x es la variante extra-large de la familia YOLO11 de Ultralytics, un detector de objetos de una etapa basado en una red convolucional con cuello de agregacion de caracteristicas y cabezas de deteccion ancladas libres. No existe un articulo oficial de Ultralytics sobre YOLO11; el autor cita como referencia el analisis independiente de Khanam y Hussain (arXiv:2410.17725).

El ajuste fino se realizo con la receta de DetectionBench sobre el dataset Brackish Underwater: 500 epocas (detenido en la 477), paciencia 100, batch 32, resolucion 640 px, learning rate 0,001 y semilla 0. El dataset proviene de una camara fija situada a 9 metros de profundidad en el puente de Limfjords (Dinamarca) y fue convertido a formato YOLO mediante una exportacion de terceros con Roboflow, con imagenes pre-redimensionadas a 1920x1080. La evaluacion se hizo con `val` de Ultralytics a 640 px, confianza 0,001 e IoU 0,7.

## Capacidades

- Deteccion de objetos en imagenes submarinas de agua salobre: seis clases (`crab`, `fish`, `jellyfish`, `shrimp`, `small_fish`, `starfish`).
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase.
- Inferencia sobre imagenes individuales o lotes mediante la API de Ultralytics.
- Rendimiento alto en clases mayoritarias (cangrejo, pez, estrella de mar) y menor en clases minoritarias (medusa, gamba).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision-lenguaje ni audio: es exclusivamente un detector de objetos.

## Casos de uso

- Monitorizacion de fauna marina en acuicultura: el modelo detecta y cuenta peces, gambas y cangrejos en grabaciones de camaras subacuaticas, aprovechando su mAP@50-95 de 86,3 % en el dataset de referencia.
- Seguimiento de biodiversidad en estuarios: se puede integrar en pipelines de analisis de video para inventariar especies en agua salobre, con deteccion por clase (pez, pez pequeno, estrella de mar, medusa, gamba, cangrejo).
- Automatizacion de conteos en estudios ecologicos: al ser un YOLO de una etapa, procesa fotogramas a 640 px con baja latencia, adecuado para conteos por lotes de horas de video.
- Deteccion de medusas y especies raras con umbral ajustable: aunque las clases minoritarias tienen menor mAP, el umbral de confianza (`conf`) permite priorizar recall o precision segun el estudio.
- Prototipado rapido con Ultralytics: la API `YOLO(...).predict()` permite integrar el modelo en scripts de Python en pocas lineas, util para pruebas de concepto en laboratorio.
- Vision embarcada en vehiculos submarinos no tripulados (ROV/AUV): el modelo de 57 M de parametros y 196 GFLOPs a 640 px es desplegable en GPU de consumo o en hardware de borde con TensorRT/ONNX, aunque no se documentan conversiones oficiales.
- Benchmark comparativo de familias YOLO: sirve como referencia dentro del zoo de DetectionBench para evaluar YOLOv8, YOLO11 y YOLO26 sobre el mismo dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de Brackish Underwater (640 px, `val` de Ultralytics, conf 0,001, IoU 0,7; precision y recall al mejor F1). Los valores no estan verificados (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 98,89 |
| mAP@50-95 (%) | 86,3 |
| Precision (%) | 98,84 |
| Recall (%) | 98,25 |

Comparativa dentro del zoo Brackish del autor (misma receta DetectionBench, mismo split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLOv8s | 99,3 | 85,65 | 99,36 | 98,53 |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 |
| **YOLO11x** | **98,89** | **86,3** | **98,84** | **98,25** |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 |

Resultados por clase (YOLO11x):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,5 | 95,63 |
| fish | 99,48 | 89,23 |
| jellyfish | 96,4 | 74,85 |
| shrimp | 99,43 | 80,17 |
| small_fish | 99,04 | 78,51 |
| starfish | 99,5 | 99,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa de un YOLO11x de 57 M de parametros en FP32, los pesos ocupan aproximadamente 220 MB, por lo que caben en cualquier GPU de consumo con holgura, pero no se documenta el consumo real.
- GPU recomendadas: no disponibles datos especificos del autor. Por tamano del modelo, es ejecutable en RTX 3060/4060 o superiores, y tambien en A100/H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, por tamano de pesos (0,2 GB de repo), aunque no se publican mediciones de VRAM.
- Opciones de despliegue: Ultralytics (API `YOLO`), exportacion a ONNX/TensorRT/OpenVINO mediante las utilidades de Ultralytics (no documentadas en la model card), y despliegue en Python con `huggingface_hub` + `ultralytics`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50-95 (Brackish) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11x (este modelo) | 57,0 M | no aplica | 86,3 | AGPL-3.0 | Hugging Face, via ultralytics |
| YOLOv8m | no disponible | no aplica | 86,04 | AGPL-3.0 | Hugging Face / Ultralytics |
| YOLO26m | no disponible | no aplica | 85,93 | AGPL-3.0 | Hugging Face / Ultralytics |
| YOLOv8s | no disponible | no aplica | 85,65 | AGPL-3.0 | Hugging Face / Ultralytics |

Dentro del zoo Brackish, YOLO11x obtiene el mejor mAP@50-95 (86,3) pese a no liderar mAP@50, donde YOLOv8s alcanza 99,3. Los modelos mas pequenos (YOLO11n, YOLOv8n, YOLO26n) quedan por debajo de 84 en mAP@50-95.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `crab` (34,6 %) y `small_fish` (30,4 %) concentran cerca de dos tercios de las cajas anotadas, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son clases raras; la precision por clase en las clases minoritarias se mide sobre muy pocos ejemplos.
- Alrededor del 15 % de las imagenes no tienen objetos anotados (fotogramas solo de fondo), por diseno del dataset.
- Captura de una sola ubicacion y una sola camara: todo el material proviene de una camara fija a 9 metros de profundidad en el puente de Limfjords (Dinamarca); la generalizacion a otras camaras, ubicaciones o tipos de agua (salobre frente a marina o dulce) no esta probada.
- Procedencia en dos saltos: el dataset se convirtio a formato YOLO mediante una exportacion de terceros con Roboflow, no desde la publicacion original de video anotado, y las imagenes estan pre-redimensionadas a 1920x1080.
- Licencia AGPL-3.0 para el modelo: impone obligaciones de copyleft y publicacion de codigo fuente en caso de distribucion o uso en red; revisar antes de uso comercial.
- El dataset Brackish tiene licencia CC BY-SA 4.0 (atribucion y compartir igual); consultar la dataset card para los terminos completos.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos en condiciones de visibilidad baja o especies no presentes en el entrenamiento; no se documentan metricas fuera de dominio.
- No se documentan cuantizaciones oficiales ni benchmarks en hardware de borde; las estimaciones de VRAM y latencia no estan publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolo11x
- Dataset Brackish: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de referencia de YOLO11 (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Dataset original Brackish (Pedersen et al., CVPR Workshops 2019): https://openaccess.thecvf.com/content_CVPRW_2019/html/Underwater/Pedersen_Detection_of_Marine_Animals_in_a_New_Underwater_Dataset_with_Varying_CVPRW_2019_paper.html
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
