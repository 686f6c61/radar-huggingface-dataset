# dronefreak/rareplanes-rfdetr-small

## Resumen

RF-DETR Small finetuneado sobre RarePlanes es un modelo de deteccion de objetos desarrollado por el usuario `dronefreak` a partir del modelo base `Roboflow/rf-detr-small`. Está especializado en la deteccion de aeronaves en imagenes satelitales de tipo overhead (vista cenital), empleando el dataset RarePlanes con imagenes WorldView-3 en RGB a una resolucion de 0,31-0,40 m por pixel.

El modelo resuelve el problema de localizar y clasificar aeronaves en recortes satelitales de 512x512 pixeles, con siete categorias (civiles pequenas, medianas y grandes, transporte/utilitario militar, bombarderos, cazas/interceptores y entrenadores). Se entrenó con la receta de DetectionBench y se evalua a 640 px de resolucion.

Es relevante porque RF-DETR es un detector transformer de tiempo real que no requiere NMS, y este finetune concreto reporta 84,48 de mAP@50 y 61,02 de mAP@50-95 en el split de test, lo que lo situa por delante de alternativas YOLO en la mayoria de metricas en este dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), DETR con backbone y decodificador tipo transformer |
| Parametros totales | 32,1M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada 512 px en entrenamiento, evaluado a 640 px) |
| Tipos de cuantizacion | bf16 (motor TensorRT mencionado en la model card); no se detallan otros formatos |
| Idiomas soportados | no disponible (no aplica, modelo de vision) |
| Licencia | Apache-2.0 (del modelo); el dataset RarePlanes es CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`checkpoint_best_total.pth`), safetensors en el repo |

## Arquitectura y entrenamiento

El modelo es un RF-DETR Small, una arquitectura de deteccion de objetos basada en transformer (DETR) disenada para inferencia en tiempo real y que no necesita post-procesado NMS. El finetune parte de los pesos de `Roboflow/rf-detr-small` y fue realizado con el framework DetectionBench.

El entrenamiento se realizó durante 60 epochs configuradas (detenido en la epoch 37 con paciencia 15), batch de 9, resolucion de 640 px, optimizador AdamW con learning rate 1e-4 y semilla 42. Los datos provienen del dataset RarePlanes (imagenes WorldView-3 RGB a 512x512 pixeles, 0,31-0,40 m por pixel). No se mencionan tecnicas de RLHF/DPO (no aplicable a deteccion) ni innovaciones adicionales mas alla de las propias de RF-DETR.

## Capacidades

- Deteccion de aeronaves en imagenes satelitales overhead (vista cenital) en siete clases: Small/Medium/Large Civil Transport/Utility, Military Transport/Utility/AWAC, Military Bomber, Military Fighter/Interceptor/Attack y Military Trainer.
- Deteccion en tiempo real sin NMS (el modelo genera directamente las cajas y clases).
- Inferencia a 640 px de resolucion (tamano de entrenamiento) con predicciones mediante `model.predict()` y umbral de confianza ajustable.
- Salida de detecciones con cajas y confianza por clase a traves de la libreria `rfdetr`.
- Capacidades multilingues, de texto, audio o tool calling: no disponibles (modelo exclusivamente de vision para deteccion).

## Casos de uso

- Vigilancia de trafico aereo en imagenes satelitales: procesar recortes de escenas para detectar y contar aeronaves en pistas y plataformas de aeropuertos, aprovechando la inferencia en tiempo real (2,38 ms por imagen en TensorRT bf16).
- Monitorizacion de bases aereas militares: clasificar aeronaves militares por tipo (transporte, bombardero, caza, entrenador) para analisis de actividad, con deteccion por clase y precision/recall en torno al 91-92 %.
- Analisis de flotas comerciales en aeropuertos: localizar aeronaves civiles (pequenas, medianas y grandes) para estimar ocupacion de Terminales o inventario de flota en imagenes periodicamente adquiridas.
- Integracion en pipelines de teledeteccion: el modelo puede usarse en flujos automatizados que reciben tiles satelitales (512x512) y generan detecciones paraGIS o sistemas de informacion geoespacial.
- Investigacion academica en deteccion aerea: como baseline reproducible (receta DetectionBench, semilla fija 42) para comparar tecnicas en el dataset RarePlanes, con todas las metricas por clase documentadas.
- Evaluacion de modelos de deteccion: el modelo zoo de RarePlanes permite comparar RF-DETR frente a YOLO (YOLO26, YOLOv8, YOLO11) en igualdad de condiciones, util para seleccionar arquitecturas en proyectos de vision por computador.
- Verificacion de activos en imagenes de archivo: detectar aeronaves en series historicas WorldView-3 para estudios de cambio o catalogacion, siempre que las imagenes compartan la misma escala y sensor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test a 640 px (mAP de Supervision; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5). Los resultados NO estan verificados (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@50 | 84,48 |
| mAP@50-95 | 61,02 |
| Precision | 91,12 |
| Recall | 92,57 |
| Numero de parametros | 32,1M |
| FLOPs | no disponible |
| Latencia | 2,38 ms (420 FPS, TensorRT bf16, batch 1, RTX 4070 SUPER, red sola) |

Resultados por clase (test split):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| Small Civil Transport/Utility | 96,62 | 77,19 |
| Medium Civil Transport/Utility | 95,04 | 83,94 |
| Large Civil Transport/Utility | 94,36 | 83,39 |
| Military Transport/Utility/AWAC | 88,57 | 73,99 |
| Military Bomber | 100,0 | 26,59 |
| Military Fighter/Interceptor/Attack | 79,11 | 50,91 |
| Military Trainer | 37,65 | 31,13 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada (el modelo tiene 32,1M de parametros y el repo pesa 0,3 GB, por lo que cabe holgadamente en GPUs de consumo, aunque no se especifica la cifra exacta).
- GPU recomendadas: RTX 4070 SUPER es la GPU sobre la que se midio la latencia (TensorRT bf16, batch 1). Al ser un modelo pequeno (32,1M), es adecuado para GPUs de gama media y alta de consumo (RTX 30/40) y para GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: si (por tamano de parametros y repo de 0,3 GB); no se da una cifra minima de VRAM oficial.
- Opciones de despliegue: libreria `rfdetr` con PyTorch (`checkpoint_best_total.pth`), exportacion a TensorRT bf16 para latencia minima. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo de vision).
- Latencia y throughput: 2,38 ms por imagen (420 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, red sola sin NMS.

## Comparativa con modelos similares

Comparativa dentro del model zoo de RarePlanes (misma receta DetectionBench, mismo split de test, latencia TensorRT bf16, batch 1, RTX 4070 SUPER):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 85,12 | 64,05 | 92,77 | 91,78 | 2,42 |
| RF-DETR Nano | 84,96 | 63,04 | 92,53 | 91,37 | 2,32 |
| **RF-DETR Small (este)** | **84,48** | **61,02** | **91,12** | **92,57** | **2,38** |
| YOLO26s | 81,8 | 63,08 | 79,95 | 78,06 | 0,85 |
| YOLO26m | 75,02 | 62,47 | 76,4 | 73,39 | 1,74 |
| YOLOv8m | 74,53 | 62,21 | 69,03 | 75,81 | 1,94 |
| YOLO26n | 70,84 | 56,47 | 84,88 | 64,33 | 0,53 |
| YOLOv8s | 68,08 | 55,7 | 68,87 | 67,88 | 0,79 |
| YOLOv8n | 65,56 | 52,92 | 81,76 | 59,17 | 0,44 |
| YOLO11n | 62,76 | 50,11 | 79,58 | 60,81 | 0,46 |

Nota: RF-DETR Small lidera en mAP@50 frente a la familia YOLO, con YOLO26s como alternativa mas rapida (0,85 ms) pero con peor mAP@50 y precision. Frente a los otros RF-DETR, el Small es el mejor en Recall (92,57) y en mAP@50-95 sobre las cinco clases comunes (73,9). La comparativa no incluye otros modelos ajenos a este zoo.

## Limitaciones y advertencias

- Sesgos y debilidades por clase: las clases raras (Military Bomber con 4 cajas de test y Military Trainer con 10) tienen resultados muy pobres en mAP@50-95 (26,59 y 31,13 respectivamente), aunque cuentan cada una un septimo del mAP global. La clase Trainer tiene solo 37,65 de mAP@50.
- Riesgo de alucinacion / falsos positivos: no se reporta tasa especifica; la precision de 91,12 y el recall de 92,57 al umbral de F1 implican margen de error. No se recomienda su uso en tareas criticas sin validacion.
- Limitacion de dominio: entrenado con tiles satelitales WorldView-3 RGB de 512x512 a 0,31-0,40 m/px. No ha sido probado en fotos de drone ni en otras resoluciones.
- Objetos cortados: las aeronaves en los bordes de los tiles quedan cortadas y no se detectan correctamente.
- Split de evaluacion: la validacion tiene solo 5 cajas para tres clases militares en conjunto, insuficiente para elegir una mejor epoch; el checkpoint `checkpoint_best_total.pth` contiene los pesos de la ultima epoch.
- Diferencia entrenamiento/evaluacion: el modelo se entrenó a 512 px pero se evalua a 640 px; la exactitud se midio en PyTorch, no en el motor bf16 de TensorRT.
- Demos: los tiles de demo pertenecen al split de test y fueron seleccionados por etiqueta, no por rendimiento del modelo.
- Licencia: el modelo es Apache-2.0, pero el dataset RarePlanes es CC BY-SA 4.0, por lo que se debe dar credito a los autores del dataset y compartir los datos derivados bajo la misma licencia.
- Riesgo en produccion: sin verificacion de resultados por parte de terceros (`verified: false`) y con un numero de descargas y likes igual a cero en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rareplanes-rfdetr-small
- Dataset RarePlanes: https://huggingface.co/datasets/dronefreak/RarePlanes
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-small
- Paper RF-DETR (arXiv 2511.09554): https://arxiv.org/abs/2511.09554
- Paper relacionado (arXiv 2304.07193): https://arxiv.org/abs/2304.07193
- Video de demo: https://huggingface.co/dronefreak/rareplanes-rfdetr-small/resolve/main/assets/demo_banner.mp4
- Poster de demo: https://huggingface.co/dronefreak/rareplanes-rfdetr-small/resolve/main/assets/demo_banner_poster.jpg
