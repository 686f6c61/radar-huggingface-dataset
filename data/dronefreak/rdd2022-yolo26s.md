# dronefreak/rdd2022-yolo26s

## Resumen

YOLO26s Finetuned on RDD2022 Road Damage es un modelo de deteccion de objetos especializado en daños en la calzada, desarrollado por el usuario dronefreak a partir del modelo base Ultralytics/YOLO26 en su variante "s". Se ha ajustado sobre el conjunto de datos RDD2022 (Road Damage Dataset), que reune imagenes de carreteras de seis paises capturadas con smartphone, camara de salpicadero y dron. El modelo detecta cuatro clases de daño: grieta longitudinal, grieta transversal, grieta de cocodrilo (alligator) y bache (pothole).

Con aproximadamente 10 millones de parametros (9.988.944 en los metadatos del Hub) y 22,8 GFLOPs a 640 px, el modelo esta pensado para inferencia en tiempo real en tareas de inspeccion de infraestructura viaria y conduccion autonoma. Su relevancia radica en la combinacion de un backbone YOLO26 orientado a extremo a extremo (sin NMS en la variante TensorRT) con un ajuste reproducible mediante la pipeline DetectionBench, lo que permite comparar de forma homogenea distintos detectores sobre el mismo split de evaluacion.

El modelo obtiene un mAP@50 de 61,27 % y un mAP@50-95 de 33,3 % en el split de test, con una latencia de 0,85 ms (1175 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER. Se distribuye bajo licencia AGPL-3.0 y en formato safetensors/PyTorch compatible con la libreria Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante "s") de Ultralytics; detector de objetos de una etapa orientado a extremo a extremo |
| Parametros totales | 9.988.944 (10,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; resolucion de entrada de 640 px) |
| Tipos de cuantizacion | No disponible (el autor reporta uso de TensorRT bf16 para la medicion de latencia) |
| Idiomas soportados | No aplica (modelo de vision; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (.pt) compatible con Ultralytics; libreria `ultralytics` |
| Tarea | Deteccion de objetos (object-detection) |
| Dataset de entrenamiento | RDD2022 (dronefreak/RDD2022), 4 clases |
| FLOPs | 22,8 B @ 640 px |
| Carga computacional | ~10 M parametros, 22,8 GFLOPs |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26 de Ultralytics, presentada en el articulo "Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models" (arXiv:2606.03748). Se trata de un detector de una etapa que en la variante YOLO26 prescinde de NMS (non-maximum suppression) en el camino de inferencia, lo que se refleja en la nota del autor sobre la latencia medida ("network only, no NMS needed"). El modelo base es Ultralytics/YOLO26 en su version "s" (small).

El ajuste fino se ha realizado con la pipeline DetectionBench (repositorio github.com/dronefreak/DetectionBench) sobre el dataset RDD2022, que contiene imagenes etiquetadas de daños en carretera de seis paises. La configuracion de entrenamiento reportada es: 50 epocas, paciencia (early stopping) de 10, batch de 16, resolucion de entrada de 640 px, optimizador Adam con learning rate 0,001 y semilla 0. El split de evaluacion es una particion 70/15/15 de las imagenes publicamente etiquetadas, fusionadas entre paises; el split de test es un 15 % reservado (held-out).

La taxonomia se reduce a cuatro clases (longitudinal_crack, transverse_crack, alligator_crack y pothole), descartando el quinto bucket "other" de los datos originales (~6,5k cajas de grietas en bloque, reparaciones y codigos especificos por pais) para alinearse con las cuatro clases que puntua el reto CRDDC2022. La distribucion de clases es desequilibrada: longitudinal_crack representa el 44,0 % de las cajas, mientras que pothole (18,1 %) y alligator_crack (17,9 %) son las mas raras. Aproximadamente un tercio de las imagenes no contiene daño dentro de la taxonomia (fotogramas de calzada limpia), con una media de 1,5 cajas por imagen.

## Capacidades

- Deteccion de objetos en imagenes de carretera para cuatro clases de daño: grieta longitudinal, grieta transversal, grieta de cocodrilo y bache.
- Inferencia en tiempo real: 0,85 ms por imagen (1175 FPS) en TensorRT bf16 a 640 px sobre RTX 4070 SUPER.
- Deteccion en imagenes de alta resolucion (hasta mas de 4000 px de ancho en los datos originales), aunque con perdida de estructuras finas al reescalar.
- Funcionamiento en modo extremo a extremo en la variante YOLO26 (sin NMS en la inferencia medica).
- Integracion con la API de Ultralytics (`model.predict`, `results[0].show()`).
- Evaluacion estandarizada mediante DetectionBench para comparar con otros detectores del zoo de RDD2022.
- No dispone de capacidades de texto, razonamiento, tool calling, agentes, vision-lenguaje ni audio: es exclusivamente un modelo de vision por computador para deteccion.

## Casos de uso

- Inspeccion automatizada de carreteras con dron: el modelo procesa fotogramas capturados por dron y localiza grietas y baches a 1175 FPS, permitiendo inspeccionar kilometros de calzada en una sola pasada sin cuello de botella de inferencia.
- Monitorizacion continua con camara de salpicadero en vehiculos de flota: integrado en el vehiculo, detecta daños en tiempo real (sub-milisegundo por fotograma) y genera alertas de mantenimiento preventivo por tramo.
- Conduccion autonoma y sistemas ADAS: el detector alimenta modulos de percepcion de superficie vial con la localizacion de baches y grietas, permitiendo ajustar estrategias de suspension o trayectoria.
- Planificacion de mantenimiento preventivo municipal: procesamiento por lotes de imagenes de inventario para priorizar reparaciones segun la densidad y severidad de daños detectados por tramo.
- Generacion de inventarios GIS de infraestructura: las cajas detectadas se proyectan sobre mapas para construir capas de estado de la calzada y analitica historica.
- Evaluacion comparativa de detectores (benchmarking): el modelo sirve como referencia reproducible dentro del zoo DetectionBench para estudiar el compromiso precision/latencia entre YOLO26, YOLOv8 y RF-DETR.
- Prototipado rapido de sistemas de inspeccion vial en entornos con recursos limitados: con 10 M de parametros y 22,8 GFLOPs, el modelo cabe en hardware modesto y se despliega con una unica llamada a Ultralytics.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, evaluados en PyTorch sobre el split de test a 640 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall al mejor F1):

| Metrica | Valor |
|---|---|
| mAP@50 | 61,27 % |
| mAP@50-95 | 33,3 % |
| Precision | 64,42 % |
| Recall | 57,13 % |
| Latencia | 0,85 ms (1175 FPS) |

Comparativa del zoo RDD2022 del autor (mismo protocolo, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | 2,22 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 | 1,64 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 | 1,93 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 | 0,79 |
| **YOLO26s** | **61,27** | **33,3** | **64,42** | **57,13** | **0,85** |
| YOLO26m | 61,24 | 33,38 | 63,7 | 57,27 | 1,73 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,3 | 1,21 |
| YOLOv8n | 58,8 | 32,05 | 62,03 | 56,08 | 0,44 |

Resultados por clase (YOLO26s):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| longitudinal_crack | 54,67 | 29,67 |
| transverse_crack | 53,81 | 25,94 |
| alligator_crack | 62,08 | 32,12 |
| pothole | 74,52 | 45,48 |

Notas de medicion: la latencia se ha medido en TensorRT bf16, batch 1, sobre RTX 4070 SUPER, solo red (sin NMS en YOLO26); YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px; la NMS de YOLOv8 no se incluye. La exactitud se midio en PyTorch, no en el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion aportada; con ~10 M de parametros y 22,8 GFLOPs, el modelo es muy ligero y cabe holgadamente en GPU consumer.
- GPU recomendadas: el autor valida sobre RTX 4070 SUPER con TensorRT bf16 (0,85 ms por imagen). Cualquier GPU NVIDIA con soporte TensorRT puede ejecutar la inferencia; para entrenamiento y fine-tuning se recomienda una GPU de gama media (RTX 30/40 o superior).
- Cabe en GPU consumer: si. Con 10 M de parametros (pesos del orden de decenas de MB), cabe en RTX 4060, RTX 4070, RTX 4090 y similares con amplio margen.
- Opciones de despliegue: libreria Ultralytics (`ultralytics`), exportacion a TensorRT (bf16, segun el autor), y en general cualquier backend compatible con pesos YOLO (.pt/safetensors), incluyendo ONNX y otros formatos exportables desde Ultralytics.
- Latencia y throughput estimados: 0,85 ms por imagen / 1175 FPS (TensorRT bf16, batch 1, RTX 4070 SUPER, solo red); no se reportan cifras de batch mayor.
- Tamano del repositorio en el Hub: 0,0 GB segun metadatos (pesos muy pequenos).

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Params (si conocido) | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| YOLO26s (este modelo) | 61,27 | 33,3 | 10,0 M | 0,85 | AGPL-3.0 | Hub: dronefreak/rdd2022-yolo26s |
| YOLOv8s (mismo zoo) | 61,45 | 33,53 | No disponible | 0,79 | AGPL-3.0 (Ultralytics) | Zoo del autor |
| YOLOv8m (mismo zoo) | 62,03 | 34,08 | No disponible | 1,93 | AGPL-3.0 (Ultralytics) | Zoo del autor |
| RF-DETR Small (mismo zoo) | 64,71 | 35,73 | No disponible | 1,64 | No disponible | Zoo del autor |
| RF-DETR Medium (mismo zoo) | 65,08 | 36,02 | No disponible | 2,22 | No disponible | Zoo del autor |

Conclusion de la comparativa: YOLO26s ofrece un equilibrio entre precision y latencia muy similar a YOLOv8s (0,85 vs 0,79 ms, mAP@50 61,27 vs 61,45), pero con la ventaja de la arquitectura extremo a extremo sin NMS. Los RF-DETR Small y Medium obtienen mayor exactitud (64,71-65,08 mAP@50) a costa de latencias entre 1,6 y 2,2 ms. YOLO26m no mejora a la variante "s" en este dataset (61,24 vs 61,27 mAP@50) con el doble de latencia.

## Limitaciones y advertencias

- No comparable con el leaderboard oficial de CRDDC2022: el conjunto de test del reto no tiene etiquetas publicas, por lo que el split de test es un 15 % reservado de las imagenes publicamente etiquetadas, fusionado entre paises; las puntuaciones solo son comparables entre los modelos del zoo del autor.
- Desequilibrio de clases: longitudinal_crack supone el 44,0 % de las cajas frente a pothole (18,1 %) y alligator_crack (17,9 %), lo que produce diferencias notables de exactitud por clase (mAP@50-95 de 25,94 para transverse_crack frente a 45,48 para pothole).
- Taxonomia de cuatro clases: se descarto el bucket "other" (~6,5k cajas de grietas en bloque, reparaciones y codigos especificos por pais), por lo que esos daños no se detectan.
- Objetivos finos y dispersos: un tercio de las imagenes son calzada limpia, con una media de 1,5 cajas por imagen; las grietas son estructuras finas que se pierden al reescalar imagenes originales de mas de 4000 px a la entrada de 640 px.
- Mezcla heterogenea de paises y capturas: imagenes de seis paises con proporciones muy distintas de smartphone, camara de salpicadero y dron; el rendimiento puede variar sustancialmente por pais y la generalizacion a regiones no vistas o a otras convenciones de etiquetado no esta evaluada.
- Datos con clausula share-alike: las imagenes de RDD2022 son CC BY-SA 4.0, lo que anade obligaciones de atribucion y copyleft sobre los datos.
- Licencia AGPL-3.0 del modelo: impone obligaciones copyleft fuertes en caso de distribucion o exposicion del modelo como servicio en red; revisar el cumplimiento antes de uso comercial cerrado.
- Riesgo de alucinacion/falsos positivos: no se reportan metricas especificas de falsos positivos fuera del umbral de confianza 0,001; en produccion conviene calibrar el umbral de confianza y aplicar verificacion posterior.
- Evaluacion de latencia en bf16 TensorRT sin NMS y en PyTorch para exactitud: la exactitud del motor bf16 no se ha medido, por lo que puede haber una ligera degradacion respecto a los numeros reportados.
- No apto para tareas fuera de deteccion de daños viales: no procesa texto ni otras modalidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-yolo26s
- Dataset RDD2022: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: Ultralytics/YOLO26 (https://huggingface.co/Ultralytics/YOLO26)
- Paper RDD2022: https://arxiv.org/abs/2209.08538
- Paper YOLO26: https://arxiv.org/abs/2606.03748
