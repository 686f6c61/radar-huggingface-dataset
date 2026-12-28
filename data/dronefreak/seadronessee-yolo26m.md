# dronefreak/seadronessee-yolo26m

## Resumen

SeaDronesSee-YOLO26m es un modelo de deteccion de objetos en imagenes aereas maritimas, obtenido por ajuste fino del detector YOLO26m de Ultralytics sobre el conjunto de datos SeaDronesSee. Lo publica el usuario dronefreak en Hugging Face y forma parte de un zoo de modelos comparados bajo una misma receta de entrenamiento y evaluacion (DetectionBench). Su tarea es localizar y clasificar cinco clases: nadador, embarcacion, moto acuatica, equipo de salvamento y boya.

El modelo es relevante porque combina un backbone YOLO26m con 21,8 millones de parametros y una cabeza NMS-free con un ajuste especifico para objetivos pequenos y de bajo contraste sobre agua, un escenario tipico de busqueda y salvamento con drones (UAV). Con 75,4 GFLOPs a 640 px y una latencia de red de 1,73 ms en TensorRT bf16 sobre una RTX 4070 SUPER (579 FPS), se situa en el rango de tiempo real embarcado.

Frente a las alternativas publicadas en el mismo zoo, YOLO26m alcanza 82,38 de mAP@50 y 49,57 de mAP@50-95 en el split de validacion, el mejor mAP@50-95 de la comparativa y una precision del 90,01 %, con un coste de calculo inferior al de YOLO11x y RF-DETR Medium. La licencia AGPL-3.0 condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos de una etapa con cabeza NMS-free |
| Parametros totales | 21.836.790 (21,9 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el autor reporta latencia con TensorRT bf16) |
| Idiomas soportados | no aplica (vision por computador; etiquetas de clase en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tag del Hub) y best.pt para Ultralytics; repo de 0,1 GB |
| Pipeline | object-detection |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLO26 |
| Dataset de ajuste | dronefreak/SeaDronesSee |
| Entrada | imagen RGB a 640 px |
| FLOPs | 75,4 GFLOPs a 640 px |
| Clases | swimmer, boat, jetski, life_saving_appliances, buoy |

## Arquitectura y entrenamiento

YOLO26m es un detector de una etapa de la familia YOLO26 de Ultralytics, con una cabeza de deteccion sin NMS (el autor indica `nms=False` en la evaluacion). El ajuste fino se realizo con la receta de DetectionBench sobre el dataset SeaDronesSee, orientado a deteccion de personas y objetos en mar abierto desde drones. El modelo tiene 21,9 M de parametros y requiere 75,4 GFLOPs por imagen de 640 px.

El entrenamiento se ejecuto durante 500 epocas con parada temprana en la epoca 157 (paciencia 100), batch de 32, resolucion de 640 px, optimizador en modo `auto`, tasa de aprendizaje de 0,001 y semilla 0. El dataset presenta un desequilibrio severo de clases: `swimmer` (64,22 %) y `boat` (22,55 %) concentran cerca del 87 % de las cajas anotadas, mientras que `life_saving_appliances` representa el 1,60 %. Ademas, aproximadamente el 79 % de las cajas cubren menos del 0,1 % del area de la imagen, por lo que el ajuste esta dominado por objetos pequenos y de bajo contraste sobre agua. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de refinamiento posteriores al entrenamiento supervisado.

## Capacidades

- Deteccion de objetos en imagenes aereas maritimas en cinco clases: nadador, embarcacion, moto acuatica, equipo de salvamento y boya.
- Deteccion de objetivos pequenos y de bajo contraste sobre agua, gracias al ajuste sobre un dataset con el 79 % de cajas por debajo del 0,1 % del area de la imagen.
- Inferencia en tiempo real: 1,73 ms de red por imagen (579 FPS) en TensorRT bf16 con batch 1 sobre RTX 4070 SUPER.
- Cabeza NMS-free, lo que simplifica el postprocesado en pipelines de produccion.
- Integracion directa con la libreria `ultralytics` mediante `YOLO(...)` y `model.predict(...)`.
- Soporte de evaluacion con `model.val()` de Ultralytics sobre el split de validacion.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, audio ni vision multimodal; es exclusivamente un detector de imagenes.

## Casos de uso

- Busqueda y salvamento con drones: el modelo detecta nadadores y embarcaciones en imagenes de UAV sobre mar abierto, con 82,38 de mAP@50 y 90,01 % de precision, y puede ejecutarse a bordo con 1,73 ms de latencia por fotograma.
- Vigilancia costera automatizada: integrado en un pipeline de videovigilancia que procesa fotogramas a 640 px y activa alertas cuando aparece una embarcacion o una moto acuatica fuera de zona.
- Monitorizacion de playas y reservas marinas: deteccion de nadadores y boyas para control de aforo o de zonas de bano, aprovechando la clase `buoy` (83,32 de mAP@50).
- Analisis post-mision de vuelos: procesado por lotes de las imagenes capturadas por el dron para generar inventarios de embarcaciones y puntos de interes con coordenadas de caja.
- Localizacion de equipos de salvamento: aunque la clase `life_saving_appliances` es minoritaria (62,05 de mAP@50 y 29,17 de mAP@50-95), sirve como primera capa de triaje en imagenes de rescate.
- Benchmarking de detectores en escenarios maritimos: el modelo forma parte de un zoo con receta y evaluacion comunes (DetectionBench), por lo que es util como referencia reproducible frente a RF-DETR o YOLO11.
- Prototipado rapido con Ultralytics: una sola linea de codigo con `hf_hub_download` y `YOLO(best.pt)` permite desplegar el detector en entornos de investigacion sin reentrenar.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de SeaDronesSee a 640 px, con `val` de Ultralytics y cabeza NMS-free (`nms=False`). Precision y recall se miden en el umbral de confianza de mejor F1. Los valores de `verified` son `false` en el model-index.

| Metrica | Valor |
|---|---:|
| mAP@50 | 82,38 |
| mAP@50-95 | 49,57 |
| Precision | 90,01 |
| Recall | 81,18 |
| Parametros | 21,9 M |
| FLOPs | 75,4 G a 640 px |
| Latencia | 1,73 ms (579 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| swimmer | 81,35 | 34,4 |
| boat | 96,36 | 72,17 |
| jetski | 88,81 | 59,73 |
| life_saving_appliances | 62,05 | 29,17 |
| buoy | 83,32 | 52,4 |

Comparativa del zoo SeaDronesSee publicado por el autor (misma receta DetectionBench, split de validacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 83,47 | 47,49 | 87,01 | 83,33 | 2,20 |
| YOLO26m (este modelo) | 82,38 | 49,57 | 90,01 | 81,18 | 1,73 |
| RF-DETR Small | 80,97 | 45,31 | 85,68 | 80,16 | 1,63 |
| YOLO26s | 80,14 | 47,35 | 88,5 | 77,51 | 0,85 |
| YOLO11x | 74,82 | 45,56 | 87,37 | 72,46 | 4,32 |
| YOLOv8s | 72,94 | 43,05 | 84,52 | 71,25 | 0,79 |
| RF-DETR Nano | 72,38 | 39,83 | 81,37 | 74,08 | 1,20 |
| YOLO11n | 69,93 | 40,41 | 82,87 | 69,04 | 0,46 |
| YOLOv8n | 69,22 | 40,35 | 82,46 | 68,36 | 0,44 |
| YOLOv8m | 62,08 | 34,41 | 77,3 | 61,01 | 1,93 |

Notas de medicion: la latencia corresponde a TensorRT bf16 con batch 1 en una RTX 4070 SUPER, solo red (sin NMS); los YOLO se evaluaron a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px. La precision se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- Inferencia en GPU: 21,9 M de parametros y 75,4 GFLOPs por imagen a 640 px; el peso en bf16 ocupa del orden de decenas de MB, por lo que cabe sobradamente en cualquier GPU de consumo actual.
- GPU recomendadas: el autor publica 1,73 ms por imagen (579 FPS) en una RTX 4070 SUPER con TensorRT bf16; por tamano y calculo, tambien es adecuada para RTX 4060, RTX 4090, A100 o H100 sin requisitos especiales.
- GPU de consumo: si, cabe en tarjetas consumer de gama media y alta (RTX 30/40). No se aportan datos de latencia para GPU integrada ni para CPU.
- Despliegue: libreria `ultralytics` (PyTorch), exportacion a TensorRT bf16 (formato con el que se midio la latencia) y opciones habituales de exportacion de Ultralytics; no se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Throughput: 579 FPS con batch 1 en RTX 4070 SUPER, solo red, sin NMS (la cabeza de YOLO26 es NMS-free).
- Memoria y latencia en otros entornos: no disponible en la informacion proporcionada.
- Repositorio: 0,1 GB, con pesos safetensors y `best.pt`.

## Comparativa con modelos similares

Del mismo zoo SeaDronesSee (evaluacion y receta comunes):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| YOLO26m (este) | 21,9 M | 82,38 | 49,57 | 1,73 | AGPL-3.0 | Hugging Face (dronefreak) |
| RF-DETR Medium | no disponible | 83,47 | 47,49 | 2,20 | no disponible | en el zoo del autor |
| YOLO26s | no disponible | 80,14 | 47,35 | 0,85 | no disponible | en el zoo del autor |
| YOLO11x | no disponible | 74,82 | 45,56 | 4,32 | no disponible | en el zoo del autor |
| YOLOv8m | no disponible | 62,08 | 34,41 | 1,93 | no disponible | en el zoo del autor |

Frente a RF-DETR Medium, YOLO26m obtiene un mAP@50 1,09 puntos menor pero un mAP@50-95 2,08 puntos mayor, con 0,47 ms menos de latencia. Frente a YOLO26s, gana 2,24 puntos de mAP@50 y 2,22 de mAP@50-95 a cambio de duplicar la latencia (1,73 frente a 0,85 ms). Frente a YOLO11x, gana 7,56 puntos de mAP@50 y 4,01 de mAP@50-95 con una latencia 2,5 veces menor.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `swimmer` (64,22 %) y `boat` (22,55 %) dominan el dataset, y `life_saving_appliances` (1,60 %) apenas tiene ejemplos; su rendimiento (mAP@50-95 de 29,17) se mide sobre muy pocas muestras.
- Objetos pequenos: alrededor del 79 % de las cajas ocupan menos del 0,1 % del area de la imagen; la precision cae en nadadores y boyas, que son objetivos de bajo contraste sobre agua.
- Evaluacion solo en `valid`: el split oficial `images/test/` no tiene etiquetas publicas, por lo que los resultados no son comparables con el leaderboard oficial de SeaDronesSee.
- Generalizacion no probada: no se ha evaluado en escenas aereas no maritimas, otras condiciones de agua o iluminacion, ni altitudes fuera del rango de captura del dataset.
- Riesgo de alucinacion: como cualquier detector, puede generar falsos positivos en superficies brillantes, olas o reflejos; conviene calibrar el umbral de confianza por escenario.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte en desarrollo y en distribucion de servicios en red; debe revisarse antes de integrarlo en productos propietarios.
- Medicion mixta: la precision se midio en PyTorch y la latencia en TensorRT bf16, de modo que no hay una medicion unica end-to-end con el mismo backend.
- Precision/recall dependen del umbral de confianza de mejor F1 y de la convencion de cada framework, por lo que no son directamente intercambiables entre familias.
- Adopcion baja: 1 like y 298 descargas en el momento de la consulta; no hay validacion independiente de terceros (metricas `verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/seadronessee-yolo26m
- Dataset: https://huggingface.co/datasets/dronefreak/SeaDronesSee
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper SeaDronesSee (arXiv 2105.01922): https://arxiv.org/abs/2105.01922
- Paper YOLO26 (arXiv 2606.03748): https://arxiv.org/abs/2606.03748
