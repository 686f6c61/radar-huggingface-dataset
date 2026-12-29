# dronefreak/pklot-yolo26n

## Resumen

`dronefreak/pklot-yolo26n` es un modelo de deteccion de objetos basado en YOLO26n y ajustado por el desarrollador dronefreak sobre el conjunto de datos PKLot para clasificar plazas de aparcamiento como `vacant` u `occupied`. El problema que resuelve es la ocupacion de parking en camaras fijas: en lugar de clasificar cada plaza con coordenadas conocidas, el adaptador trata cada plaza marcada como una caja a detectar y clasificar en una sola pasada. Es relevante porque combina un backbone ultraligero (2.523.572 parametros) con una precision declarada de mAP@50 del 99,42 % y 1096 FPS en TensorRT bf16 sobre una RTX 4070 SUPER, lo que permite desplegarlo en infraestructura de videovigilancia de bajo coste.

El modelo se publica con licencia AGPL-3.0, en formato `safetensors` y `best.pt` compatible con la libreria `ultralytics`, y cuenta con 105 descargas en el Hub. Su contexto de uso es acotado: no es un detector generico de coches, sino un modelo especializado en las tres camaras fijas del dataset PKLot (PUCPR, UFPR04, UFPR05).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (red de deteccion end-to-end de la familia YOLO26 de Ultralytics) |
| Parametros totales | 2.523.572 (~2,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen fijada a 960 px en evaluacion) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; la evaluacion de latencia usa TensorRT bf16 |
| Idiomas soportados | No disponible (modelo de vision, sin salida de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y `best.pt` (Ultralytics/PyTorch) |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Datos de entrenamiento | PKLot (`dronefreak/PKLot`), 12.417 imagenes etiquetadas |
| Carga computacional | 13,7 GFLOPs a 960 px |
| Latencia declarada | 0,91 ms (1096 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, red only (sin NMS) |
| Fecha de creacion | 2026-09-23 |
| Ultima actualizacion | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `Ultralytics/YOLO26` en su variante nanos, una red de deteccion de objetos de una etapa que, en la familia YOLO26 (articulo arXiv:2606.03748), esta orientada a inferencia real-time y end-to-end. La salida es por plaza de aparcamiento, con dos clases: `vacant` y `occupied`. La deteccion se evalua a 960 px de resolucion de entrada.

El ajuste se realizo con el recipe DetectionBench sobre PKLot: 60 epocas, paciencia 15, batch automatico, resolucion de 960 px, optimizador AdamW con learning rate 0,001 y semilla 0. Los splits estan agrupados por (parking, dia de captura), de modo que validacion y test miden generalizacion a dias no vistos en las mismas camaras. No se indica en la informacion proporcionada la composicion completa del dataset, si hubo tecnicas de aumento de datos o si se aplico alguna innovacion adicional sobre el entrenamiento base de YOLO26.

## Capacidades

- Deteccion de objetos con clasificacion binaria (`vacant` / `occupied`) por plaza de aparcamiento, con cajas delimitadoras.
- Deteccion muy densa: la mediana es de 40 cajas por imagen y la media de 56, con un maximo de 100 (el parking PUCPR tiene mas de 100 plazas marcadas).
- Inferencia en tiempo real: 0,91 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER sin NMS, y 1096 FPS.
- Integracion nativa con el ecosistema Ultralytics (`YOLO`, `predict`, `val`).
- Entrada de imagen RGBA/RGB a 960 px en evaluacion; no hay procesamiento de texto ni generacion.
- No dispone de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos de tipo thinking: sus unicas salidas son cajas y etiquetas.

## Casos de uso

- Monitorizacion de ocupacion en parkings gestionados con camaras fijas: se ejecuta el detector sobre cada fotograma y se cuenta el numero de plazas `occupied` para publicar la ocupacion en tiempo real; la precision y el recall declarados (>99 %) hacen fiable el recuento directo.
- Aplicacion de movilidad urbana con alerta de plazas libres: el modelo puede desplegarse en un Jetson o una GPU de borde junto a la camara y emitir el estado agregado cada segundo, aprovechando las 1096 FPS para procesar varios flujos por dispositivo.
- Auditoria historica de ocupacion: a partir de grabaciones existentes del parking se pueden generar series temporales de ocupacion por plaza, utiles para planificacion de aforo y tarifacion dinamica.
- Deteccion de uso indebido de plazas reservadas: con las coordenadas de cada caja clasificada como `occupied` se pueden cruzar con el poligono de plazas reservadas (minusvalidos, carga y descarga) para levantar alertas.
- Validacion de sistemas de guiado de parking: los resultados se pueden comparar con los sensores fisicos de plaza para medir deriva o fallos de calibracion, dado que el modelo usa posiciones de plaza memorizadas por camara.
- Investigacion en deteccion densa: al alcanzar unos 56 boxes por imagen en promedio, sirve como referencia para evaluar metodos de deteccion en escenas con alta densidad de objetos pequenos y cuasi-identicos.
- Pipeline de analitica de aparcamiento sin infraestructura de borde: ejecutado en GPU de servidor (vLLM no aplica; se usaria TensorRT o el motor de Ultralytics) se pueden procesar lotes de imagenes de varios parkings cada minuto.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (model-index y model card; no verificados en el Hub):

| Metrica | Valor | Conjunto |
|---|---|---|
| mAP@50 | 99,42 % | Test split PKLot, 960 px |
| mAP@50-95 | 94,60 % | Test split PKLot, 960 px |
| Precision | 99,66 % | Test split PKLot |
| Recall | 99,37 % | Test split PKLot |

Por clase (test split):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| vacant | 99,49 | 97,03 |
| occupied | 99,36 | 92,17 |

Zoo PKLot del autor (todos con el mismo recipe DetectionBench; YOLO a 960 px, RF-DETR a 512 px; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, red only):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---|---|---|---|---|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 | 0,84 |
| **YOLO26n (este modelo)** | **99,42** | **94,60** | **99,66** | **99,37** | **0,91** |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 | 0,77 |
| YOLO26m | 99,41 | 94,92 | 99,60 | 99,64 | 3,71 |
| YOLOv8s | 99,33 | 95,33 | 99,50 | 96,18 | 1,62 |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 | 1,73 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 | 1,58 |
| YOLOv8m | 98,41 | 95,40 | 99,55 | 97,67 | 3,86 |

Nota del autor: mAP@50 satura rapidamente por la memorizacion de camara fija; mAP@50-95 discrimina mejor entre modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,6 M de parametros y entrada a 960 px, un modelo de esta familia cabe comodamente en GPU consumer con menos de 2 GB de memoria para el grafo y pocas centenas de MB adicionales para buffers y batching.
- GPU recomendadas: RTX 4070 SUPER es la plataforma de referencia del autor (0,91 ms por imagen en TensorRT bf16). En GPUs de datacenter (A100, H100) el coste de inferencia seria despreciable; para despliegue masivo se puede usar una sola tarjeta para decenas de camaras.
- Cabe en GPU consumer: si, en RTX 30/40/50, GTX 16xx y GPUs de borde tipo Jetson Orin (aunque no hay datos de latencia en Jetson en la informacion proporcionada).
- Opciones de despliegue: Ultralytics (`YOLO(...).predict`), exportacion a TensorRT bf16 (medicion del autor), ONNX/TensorRT para produccion; llama.cpp, Ollama, vLLM o TGI no aplican a este tipo de modelo.
- Latencia y throughput: 0,91 ms por imagen (1096 FPS) en TensorRT bf16 con batch 1 sobre RTX 4070 SUPER, sin incluir NMS. Con NMS y postprocesado en PyTorch la latencia sera mayor; no se proporcionan esas cifras.

## Comparativa con modelos similares

| Modelo | Tipo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|---:|---|---|
| pklot-yolo26n (este) | YOLO26n finetuned PKLot | 99,42 | 94,60 | 99,66 | 99,37 | 0,91 | AGPL-3.0 | Hugging Face |
| YOLO11n (PKLot) | YOLO11n finetuned PKLot | 99,42 | 94,99 | 99,78 | 99,92 | 0,84 | No disponible en la informacion | Zoo del autor (DetectionBench) |
| YOLOv8n (PKLot) | YOLOv8n finetuned PKLot | 99,42 | 94,85 | 99,49 | 98,68 | 0,77 | No disponible en la informacion | Zoo del autor (DetectionBench) |
| YOLO26m (PKLot) | YOLO26m finetuned PKLot | 99,41 | 94,92 | 99,60 | 99,64 | 3,71 | No disponible en la informacion | Zoo del autor (DetectionBench) |
| RF-DETR Nano (PKLot) | RF-DETR finetuned PKLot | 98,93 | 91,63 | 99,66 | 99,81 | 1,58 | No disponible en la informacion | Zoo del autor (DetectionBench) |

La comparativa no dispone de datos de parametros ni de longitud de contexto para las alternativas porque no son modelos de lenguaje; el contexto no aplica y la comparacion relevante es de precision y latencia.

## Limitaciones y advertencias

- No es un detector generalista de coches: la tarea de PKLot es clasificacion de plaza con ubicacion fija por camara. El adaptador trata cada plaza marcada como caja a detectar, de modo que las metricas reflejan una tarea mas facil y dependiente de la ubicacion, no la deteccion de vehiculos en escenas arbitrarias.
- Memorizacion de camara fija: los fotogramas provienen de 3 camaras estaticas (PUCPR, UFPR04, UFPR05) y cada plaza ocupa una posicion casi identica en las 12.417 imagenes. Los splits estan agrupados por (parking, dia de captura), asi que validacion y test miden generalizacion a dias no vistos en las mismas camaras, no a nuevos parkings ni a nuevas colocaciones de camara. El mAP@50 satura de forma muy rapida en consecuencia.
- Cajas ensanchadas en un subconjunto: 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) no tienen poligono de contorno en la publicacion, solo un rectangulo rotado, por lo que su caja axis-aligned es mas holgada (IoU medio ~0,85 frente a las derivadas del contorno).
- Condiciones climaticas poco representadas: los dias soleados y nublados dominan el periodo de captura; las imagenes de lluvia son comparativamente escasas, por lo que el rendimiento bajo lluvia se mide sobre menos ejemplos.
- Alta densidad: mediana de 40 cajas e maximo de 100 por imagen; aproximadamente un tercio de las imagenes del parking PUCPR alcanzan el techo de 100 plazas, lo que puede provocar confusiones en zonas muy saturadas.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo derivado y sobre la distribucion en red del servicio; para uso comercial en producto cerrado conviene revisar el cumplimiento o negociar una licencia alternativa con el autor o con Ultralytics (el modelo base YOLO26 tiene su propio regimen de licencias de Ultralytics, no detallado en la informacion proporcionada).
- No es fiable para despliegues fuera de las camaras y condiciones de PKLot sin reentrenamiento y validacion propios.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si hay riesgo de falsos positivos en plazas muy saturadas o con sombras, y de clasificacion erronea por iluminacion adversa.
- El repo tiene 0,0 GB de tamano reportado en el Hub y el modelo pesa 2,6 M de parametros; conviene verificar la integridad de `best.pt` al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/pklot-yolo26n
- Dataset PKLot en Hugging Face: https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench (recipe de evaluacion): https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Articulo YOLO26: arXiv:2606.03748 (Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models)
- Articulo PKLot: https://doi.org/10.1016/j.eswa.2015.02.009 (Expert Systems with Applications, 2015)
