# dronefreak/rareplanes-yolo11n

## Resumen

`dronefreak/rareplanes-yolo11n` es un modelo de deteccion de objetos basado en YOLO11n (variante nano de Ultralytics), afinado sobre el conjunto de datos RarePlanes para detectar aeronaves en imagenes satelitales cenitales. Lo publica el usuario `dronefreak` como parte de un zoo de modelos comparados bajo una misma receta de entrenamiento y evaluacion (DetectionBench), con el objetivo de ofrecer una linea base ligera y reproducible para deteccion de aviones en imagen aerea.

El modelo resuelve la tarea de localizacion y clasificacion de aeronaves civiles y militares en recortes de WorldView-3 RGB de 512x512 px con resolucion de 0,31-0,40 m por pixel. Su relevancia practica esta en el coste computacional: con 2,6 millones de parametros y 6,6 GFLOPs a 640 px, cabe en cualquier GPU de consumo y alcanza 0,46 ms por imagen en TensorRT bf16 sobre una RTX 4070 SUPER.

En la evaluacion sobre el split de test de RarePlanes obtiene 62,76 de mAP@50 y 50,11 de mAP@50-95, con 79,58 % de precision y 60,81 % de recall. El rendimiento es solido en clases civiles frecuentes (por encima de 94 de mAP@50) pero muy debil en clases militares raras como bombarderos y entrenadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (detector de una etapa basado en CNN de Ultralytics) |
| Parametros totales | 2.606.581 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de imagen de 512x512 px, inferencia a 640 px) |
| Tipos de cuantizacion | no disponible de forma explicita; el autor reporta inferencia con motor TensorRT bf16 |
| Idiomas soportados | no disponible (modelo de vision, sin salida textual) |
| Licencia | AGPL-3.0 (modelo); el dataset RarePlanes es CC BY-SA 4.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`, con arquitectura Ultralytics) |

## Arquitectura y entrenamiento

El modelo parte de `Ultralytics/YOLO11` en su variante nano y se afina mediante el pipeline de DetectionBench. YOLO11 es un detector de objetos de una etapa derivado de la familia YOLO, con 2,6 millones de parametros y 6,6 GFLOPs por imagen a 640 px. No hay informacion detallada en la model card sobre los bloques internos concretos (cabeza, cuellos, atencion) mas alla de la referencia al analisis arquitectonico de Khanam y Hussain (arXiv:2410.17725).

El entrenamiento se realizo durante 150 epocas con parada temprana en la epoca 136, paciencia de 30, lote de 16, resolucion de 640 px, optimizador SGD con learning rate 0.01 y semilla 0. Los datos provienen de RarePlanes, con recortes satelitales de 512x512 px de WorldView-3 en RGB; las teselas de entrenamiento y test proceden de escenas distintas. El autor advierte de que `best.pt` corresponde en realidad a los pesos de la ultima epoca, porque el split de validacion tiene muy pocas cajas de clases militares para seleccionar una epoca optima. No se menciona uso de RLHF, DPO ni tecnicas de refuerzo, logicamente por tratarse de un detector.

## Capacidades

- Deteccion de objetos en imagenes: localizacion con cajas delimitadoras y clasificacion de aeronaves en siete clases.
- Clases detectadas: Small Civil Transport/Utility, Medium Civil Transport/Utility, Large Civil Transport/Utility, Military Transport/Utility/AWAC, Military Bomber, Military Fighter/Interceptor/Attack y Military Trainer.
- Inferencia sobre imagenes cenitales satelitales RGB de 512x512 px (WorldView-3, 0,31-0,40 m por pixel).
- Integracion nativa con la libreria `ultralytics`: carga via `YOLO()`, prediccion con `model.predict()` y visualizacion con `results[0].show()`.
- Exportacion a formatos de despliegue compatibles con Ultralytics (TensorRT se ha medido explicitamente en bf16).
- No dispone de salida textual, tool calling, capacidades de agente ni modo de razonamiento: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Inventario de flotas en imagenes satelitales: detectar y contar aeronaves civiles en recortes de 512x512 px para estimar ocupacion de pistas y aparcamientos, aprovechando el alto rendimiento en las clases civiles (mAP@50 superior a 94 en las tres variantes civiles).
- Monitorizacion de bases aereas y deteccion de cambios: comparar detecciones entre dos capturas de la misma escena para identificar altas y bajas de aeronaves, con el modelo ejecutandose a 0,46 ms por imagen en una RTX 4070 SUPER.
- Procesamiento masivo en GPU de consumo: desplegar en un portatil o estacion con RTX 4060/4070 para analizar cientos de miles de teselas por hora, dado que el modelo solo ocupa 2,6 millones de parametros.
- Filtrado previo en pipelines de teledeteccion: usar este YOLO11n como primera etapa barata que descarte teselas sin aeronaves antes de pasar las candidatas a un detector mas pesado como RF-DETR Medium (85,12 de mAP@50).
- Linea base reproducible para investigacion: el modelo forma parte de un zoo evaluado con la misma receta (DetectionBench), lo que permite comparar arquitecturas bajo condiciones identicas en el split de test de RarePlanes.
- Prototipado rapido y docencia: cargar el modelo con tres lineas de codigo de Ultralytics y obtener cajas y etiquetas sobre imagenes de test, util para validar un caso de uso de deteccion aerea antes de invertir en modelos mayores.
- Integracion en aplicaciones de analisis geoespacial: exportar a TensorRT bf16 y servir las detecciones mediante una API encima de un ortomosaico, siempre que las imagenes respeten la resolucion y el tipo de fuente de RarePlanes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de RarePlanes (evaluacion Ultralytics `val`, 640 px, conf 0.001, IoU 0.7; precision y recall en el umbral de mejor F1):

| Metrica | Valor |
|---|---:|
| mAP@50 | 62,76 |
| mAP@50-95 | 50,11 |
| Precision | 79,58 |
| Recall | 60,81 |
| mAP@50-95 en las 5 clases comunes | 68,5 |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS) | 0,46 ms (2174 FPS) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Small Civil Transport/Utility | 95,31 | 75,69 |
| Medium Civil Transport/Utility | 95,32 | 82,24 |
| Large Civil Transport/Utility | 94,44 | 82,68 |
| Military Transport/Utility/AWAC | 82,54 | 67,39 |
| Military Bomber | 1,56 | 0,39 |
| Military Fighter/Interceptor/Attack | 57,24 | 34,42 |
| Military Trainer | 12,89 | 8,0 |

Comparativa dentro del zoo RarePlanes del autor (misma receta, mismo split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Clases comunes (mAP@50-95) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|---:|
| RF-DETR Medium | 85,12 | 64,05 | 92,77 | 91,78 | 74,8 | 2,42 |
| RF-DETR Nano | 84,96 | 63,04 | 92,53 | 91,37 | 73,8 | 2,32 |
| RF-DETR Small | 84,48 | 61,02 | 91,12 | 92,57 | 73,9 | 2,38 |
| YOLO26s | 81,8 | 63,08 | 79,95 | 78,06 | 74,2 | 0,85 |
| RF-DETR Large | 80,2 | 62,81 | 92,22 | 92,54 | 75,3 | 3,04 |
| YOLO26m | 75,02 | 62,47 | 76,4 | 73,39 | 75,2 | 1,74 |
| YOLOv8m | 74,53 | 62,21 | 69,03 | 75,81 | 74,6 | 1,94 |
| YOLO26n | 70,84 | 56,47 | 84,88 | 64,33 | 69,9 | 0,53 |
| YOLOv8s | 68,08 | 55,7 | 68,87 | 67,88 | 71,4 | 0,79 |
| YOLOv8n | 65,56 | 52,92 | 81,76 | 59,17 | 69,0 | 0,44 |
| YOLO11n (este modelo) | 62,76 | 50,11 | 79,58 | 60,81 | 68,5 | 0,46 |

Nota del autor: latencias medidas con TensorRT bf16, batch 1, sobre RTX 4070 SUPER, solo red neuronal y sin NMS para los modelos YOLO; los YOLO y RF-DETR Nano/Small/Medium a 640 px y RF-DETR Large a 704 px.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; con 2,6 millones de parametros y 6,6 GFLOPs por imagen, la huella es minima (del orden de cientos de MB contando pesos y buffer de activaciones a 640 px).
- GPU de datacenter: no requiere A100 ni H100; el modelo esta pensado para GPUs de consumo.
- GPU de consumo: cabe en cualquier GPU NVIDIA moderna; el autor mide latencia en una RTX 4070 SUPER (0,46 ms por imagen en TensorRT bf16).
- CPU: no se publican datos de inferencia en CPU; al ser un modelo nano, cabria esperar tiempos del orden de decenas o centenas de milisegundos por imagen, pero no hay medicion oficial.
- Opciones de despliegue: Ultralytics (`ultralytics` + `huggingface_hub`), exportacion a TensorRT bf16 (formato medido por el autor) y cualquier backend compatible con modelos Ultralytics. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a un detector.
- Latencia y throughput: 0,46 ms por imagen (2174 FPS) con TensorRT bf16, batch 1, red neuronal sin NMS, sobre RTX 4070 SUPER. La latencia end-to-end con NMS y preprocesado no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (RarePlanes) | mAP@50-95 (RarePlanes) | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLO11n (este modelo) | 2,6 M | 62,76 | 50,11 | 0,46 | AGPL-3.0 | Hugging Face |
| YOLOv8n | no disponible | 65,56 | 52,92 | 0,44 | AGPL-3.0 (Ultralytics) | Zoo del mismo autor |
| YOLO26n | no disponible | 70,84 | 56,47 | 0,53 | no disponible | Zoo del mismo autor |
| RF-DETR Nano | no disponible | 84,96 | 63,04 | 2,32 | no disponible | Zoo del mismo autor |
| RF-DETR Medium | no disponible | 85,12 | 64,05 | 2,42 | no disponible | Zoo del mismo autor |

Los datos de parametros de los modelos comparados no constan en la informacion disponible. En terminos de precision bruta, los RF-DETR superan ampliamente al YOLO11n (mas de 20 puntos de mAP@50), pero a cambio de una latencia entre 5 y 6 veces mayor. Dentro de la familia YOLO, el YOLO26n del mismo zoo obtiene 8 puntos mas de mAP@50 con una latencia solo 0,07 ms superior, lo que convierte a YOLO11n en una opcion principalmente por su minima huella y su papel de linea base.

## Limitaciones y advertencias

- Rendimiento muy bajo en clases militares raras: Military Bomber obtiene 1,56 de mAP@50 (4 cajas en test) y Military Trainer 12,89 (10 cajas en test). El autor advierte de que cada clase pesa un septimo en la mAP agregada, por lo que el 62,76 global esta penalizado por estas clases.
- Dominio muy restringido: entrenado exclusivamente con teselas satelitales WorldView-3 RGB de 512x512 px a 0,31-0,40 m por pixel. No se ha probado con fotos de dron, otras resoluciones ni otras fuentes de imagen.
- Objetos en bordes de tesela: las aeronaves que quedan cortadas en el limite del recorte no se detectan correctamente.
- Riesgo de alucinacion: en un detector esto se traduce en falsos positivos o cajas mal clasificadas, especialmente entre clases militares visualmente similares. El recall del 60,81 % indica que se escapan aproximadamente un 39 % de los objetos en el umbral de mejor F1.
- Seleccion de checkpoint: `best.pt` corresponde a los pesos de la ultima epoca, no a la mejor validacion, porque el split de validacion contiene solo 5 cajas conjuntas para tres clases militares.
- Licencia AGPL-3.0 para el modelo: uso en servicios de red o distribucion de derivados implica obligaciones de liberacion del codigo fuente bajo la misma licencia. Para explotacion comercial propietaria puede ser necesario contactar con Ultralytics.
- Dataset RarePlanes bajo CC BY-SA 4.0: si se usan los datos o derivados hay que acreditar a los autores y compartir los datos adaptados bajo la misma licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion adicional de la comunidad.
- Sin informacion en la model card sobre sesgos, evaluacion en otras regiones geograficas, ni metricas de calibracion de confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rareplanes-yolo11n
- Dataset RarePlanes en Hugging Face: https://huggingface.co/datasets/dronefreak/RarePlanes
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Analisis arquitectonico de YOLO11 (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Poster de demo: https://huggingface.co/dronefreak/rareplanes-yolo11n/resolve/main/assets/demo_banner_poster.jpg
- Video de demo: https://huggingface.co/dronefreak/rareplanes-yolo11n/resolve/main/assets/demo_banner.mp4
- Matriz de confusion normalizada: confusion_matrix_normalized.png (en el repositorio del modelo)
- Paper de RarePlanes (WACV 2021): https://doi.org/10.1109/WACV48630.2021.00025
