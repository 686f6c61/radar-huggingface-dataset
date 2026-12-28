# dronefreak/visdrone-rtdetrv4-s

## Resumen

RT-DETRv4-S Finetuned on VisDrone es un detector de objetos basado en la arquitectura RT-DETRv4-S, afinado por el usuario dronefreak sobre el conjunto de datos VisDrone2019-DET para deteccion de objetos en imagenes aereas y de dron. El modelo parte de los pesos preentrenados en COCO de RT-DETRv4-S y se ha entrenado durante 132 epocas a resolucion 960x960 con destilacion de un profesor DINOv3 congelado (dinov3_vitb16_pretrain_lvd1689m.pth), que no es necesario en inferencia.

Con 10,4 millones de parametros y 52,5 GFLOPs, el modelo ocupa un espacio muy reducido (el repositorio pesa 0,1 GB) y esta pensado para escenarios de deteccion de objetos pequenos desde altitud, donde la densidad media es de unas 53 cajas anotadas por imagen y el 69 % de las cajas cubren menos del 0,1 % del area de la imagen. Se distribuye bajo licencia Apache 2.0 con pesos en formato PyTorch (`model.pth`, solo EMA) y una configuracion de entrenamiento completamente resuelta (`config.yaml`), consumibles desde el codigo de RT-DETRv4.

Su relevancia actual reside en que ofrece una alternativa ligera y de codigo abierto a la familia YOLO y a RF-DETR para vision aerea, con resultados declarados de 46,28 mAP@50 y 27,36 mAP@50-95 en el split de test de VisDrone a 960x960, y con soporte de exportacion a ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv4-S (transformer de deteccion end-to-end tipo DETR con encoder ligero destilado de DINOv3 ViT-B/16) |
| Parametros totales | 10.553.339 (10,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen a 960x960) |
| Tipos de cuantizacion | no disponible (pesos en float PyTorch; exportacion a ONNX documentada) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pth`, EMA); exportable a ONNX |

Datos adicionales: 52,5 GFLOPs, pipeline `object-detection`, tarea de deteccion con 11 clases de VisDrone (pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor, others).

## Arquitectura y entrenamiento

El modelo es un RT-DETRv4-S, variante ligera de la familia RT-DETR (Real-Time Detection Transformer). Se trata de un detector end-to-end basado en transformer que evita NMS y utiliza un encoder de imagen eficiente complementado por un decoder de queries de objeto. Segun la model card, el encoder ligero se destila durante el entrenamiento a partir de un profesor DINOv3 congelado (`dinov3_vitb16_pretrain_lvd1689m.pth`), que no se emplea en inferencia.

El afinado se realizo sobre VisDrone2019-DET partiendo de los pesos RT-DETRv4-S preentrenados en COCO. La configuracion de entrenamiento documentada es: 132 epocas, batch 6, resolucion 960x960, optimizador AdamW con learning rate 7,5e-05, weight decay 0,0001, planificador flatcosine y semilla 0. El checkpoint publicado corresponde a `best_stg2.pth` (pesos EMA guardados en la epoca 121). No se menciona el uso de RLHF ni DPO, algo esperable en un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes aereas y de dron (VisDrone): peatones, personas, bicicletas, coches, furgonetas, camiones, triciclos, triciclos con toldo, autobuses, motocicletas y clase "others".
- Deteccion end-to-end sin NMS, propia de la arquitectura DETR, con hasta 100 detecciones por imagen en la evaluacion COCO-style.
- Deteccion de objetos pequenos y de alta densidad (media de ~53 cajas por imagen, 69 % con area inferior al 0,1 % de la imagen).
- Inferencia sobre imagenes individuales y sobre video (el script `torch_inf.py` acepta ficheros de imagen o video).
- Exportacion a ONNX mediante `tools/deployment/export_onnx.py` e inferencia ONNX con `onnx_inf.py`.
- No dispone de soporte de lenguaje natural, tool calling, agentes, capacidades multilingues ni modos de razonamiento; es exclusivamente un modelo de vision por computador.

## Casos de uso

- Vigilancia con drones en tiempo real: el modelo detecta peatones, vehiculos y motocicletas en imagenes aereas de 960x960 con 10,4 M de parametros, lo que permite ejecutarlo embarcado o en hardware modesto para seguimiento de trafico o control de multitudes.
- Analisis de imagenes de satelite o UAV para conteo de vehiculos: la clase `car` alcanza 82,49 mAP@50, por lo que es adecuada para estimar densidad de aparcamientos, flotas o congestion viaria en image­nes capturadas desde altitud.
- Monitorizacion de zonas urbanas con camaras elevadas: la deteccion end-to-end sin NMS simplifica el pipeline y reduce la latencia, util en sistemas de alerta sobre flujos peatonales (clases `pedestrian` y `people`).
- Procesamiento por lotes de archivos de video: el script de inferencia admite ficheros de video, de modo que se puede extraer trayectorias de vehiculos o personas en grabaciones completas de dron.
- Integracion en pipelines de vision en produccion via ONNX: al exportar a ONNX se puede desplegar en servidores de inferencia con TensorRT u ONNX Runtime, aprovechando las 52,5 GFLOPs para obtener latencias bajas en GPU.
- Investigacion en deteccion de objetos pequenos: sirve como linea base reproducible (seed 0, config.yaml publicada) para comparar tecnicas de destilacion, resolucion o aumento de datos sobre VisDrone.
- Prototipado rapido de aplicaciones de analitica aerea: el peso de 0,1 GB y los 10,4 M de parametros permiten cargar el modelo en portatiles con GPU consumer, facilitando pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el split de test de VisDrone, evaluacion COCO-style a 960x960 con un maximo de 100 detecciones por imagen:

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 46,28 |
| mAP@50-95 (%) | 27,36 |
| Precision (%) | 55,42 |
| Recall (%) | 49,17 |

La precision y el recall se calculan en la confianza de mejor F1 promediado por clase. El autor advierte que el modelo se entreno con el codigo de RT-DETRv4 (no con la receta DetectionBench) y que, por tanto, no es directamente comparable con el zoo que publica en la model card.

Resultados por clase declarados (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 43,07 | 18,39 |
| people | 33,53 | 12,84 |
| bicycle | 25,90 | 12,20 |
| car | 82,49 | 53,82 |
| van | 49,37 | 34,39 |
| truck | 53,74 | 36,33 |
| tricycle | 31,43 | 17,90 |
| awning-tricycle | 26,65 | 16,51 |
| bus | 69,43 | 50,26 |
| motor | 47,16 | 21,02 |
| others | 0,00 | 0,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 10,4 M de parametros en float32 el peso de los parametros ronda los 42 MB, y a 960x960 las activaciones son el factor dominante, por lo que se recomienda al menos 4 GB de VRAM.
- GPU recomendadas: el autor mide latencias en una RTX 4070 SUPER con TensorRT bf16 (no publica la latencia de este modelo en concreto). Para servidor, GPU de datacenter (A100, H100) son sobredimensionadas para este tamano.
- GPU consumer: el modelo cabe con holgura en cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090), e incluso en hardware embarcado tipo Jetson Orin, dada su reducida huella de parametros.
- Opciones de despliegue: codigo de RT-DETRv4 (PyTorch), exportacion a ONNX con `tools/deployment/export_onnx.py`, inferencia ONNX con `onnx_inf.py`, y despliegue via ONNX Runtime o TensorRT. No hay paquete pip; el autor indica que no existe integracion con vLLM, llama.cpp ni Ollama por ser un modelo de vision.
- Latencia y throughput estimados: no disponibles para este modelo concreto. Como referencia, la model card publica latencias del zoo de VisDrone (no directamente comparables) medidas con TensorRT bf16, batch 1, RTX 4070 SUPER: por ejemplo, 2,42 ms para RF-DETR Medium o entre 1,18 y 6,49 ms para distintos modelos YOLO.

## Comparativa con modelos similares

La model card publica un zoo de VisDrone (receta DetectionBench, no directamente comparable con este modelo) que sirve de referencia orientativa:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RT-DETRv4-S VisDrone (este modelo, otra receta) | 46,28 | 27,36 | 55,42 | 49,17 | no disponible |
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |

Precaucion: el autor indica explicitamente que las filas del zoo se entrenaron con la receta DetectionBench y la suya con el codigo RT-DETRv4, por lo que la comparacion no es equivalente en condiciones de entrenamiento. La latencia de este modelo no aparece medida en la informacion disponible.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` (42,21 %) y `pedestrian` (23,12 %) concentran dos tercios de las cajas del conjunto de entrenamiento, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son muy raras, lo que penaliza su rendimiento (25,9 y 31,43 mAP@50 respectivamente).
- La clase `others` no tiene ninguna instancia anotada en el entrenamiento y es inutilizable (0,0 AP).
- Sesgo por dominio: el modelo esta afinado exclusivamente sobre imagenes aereas de VisDrone; su comportamiento fuera de ese dominio (camaras terrestres, interiores, otra geografia) no esta documentado.
- Objetos extremadamente pequenos: el 69 % de las cajas tiene area inferior al 0,1 % de la imagen; el redimensionado a resoluciones cuadradas fijas reduce aun mas el tamano aparente, lo que puede degradar la deteccion en imagen­nes de menor resolucion.
- Riesgo de alucinacion: como todo detector, puede producir falsos positivos con score bajo; el autor evalua con maximo 100 detecciones por imagen y no documenta umbrales de confianza recomendados para produccion.
- La metrica de precision/recall depende de la convencion de mejor F1 de cada framework y no es directamente comparable entre familias.
- La licencia del modelo es Apache 2.0, pero los autores originales licencian VisDrone bajo CC BY: conviene revisar las condiciones de uso del dataset si se redistribuye.
- El modelo no tiene paquete pip ni integracion con frameworks de inferencia estandar fuera de ONNX y del codigo de RT-DETRv4.
- No se dispone de validacion externa de los resultados: las metricas del model-index estan marcadas como `verified: false`.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/visdrone-rtdetrv4-s
- Repositorio de codigo: https://github.com/dronefreak/RT-DETRv4
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Paper de VisDrone (arXiv:1804.07437): https://arxiv.org/abs/1804.07437
- Paper referenciado (arXiv:2510.25257): https://arxiv.org/abs/2510.25257
- Paper referenciado (arXiv:2508.10104): https://arxiv.org/abs/2508.10104
