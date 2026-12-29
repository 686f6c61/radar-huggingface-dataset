# dronefreak/pklot-yolov8n

## Resumen

`dronefreak/pklot-yolov8n` es un modelo de deteccion de objetos derivado de Ultralytics YOLOv8n (la variante nano, 3.021.638 parametros) y afinado por el usuario dronefreak sobre el conjunto de datos PKLot, un corpus de imagenes de aparcamientos etiquetadas a nivel de plaza. El modelo resuelve un problema concreto de vision por computador: detectar y clasificar cada plaza de aparcamiento marcada como `vacant` u `occupied` en imagenes de camaras fijas.

La relevancia practica del modelo reside en su coste computacional minimo: al tratarse de la variante nano de YOLOv8, puede ejecutarse en GPU de consumo o incluso en dispositivos de borde, lo que lo hace apto para sistemas de ocupacion de aparcamientos en tiempo real. El autor publica el modelo dentro de un zoo comparativo (YOLO11n, YOLO26n, YOLO26m, YOLOv8s, YOLO26s, RF-DETR Nano y YOLOv8m) entrenado y evaluado con la misma receta (DetectionBench), lo que permite comparar familias de detectores sobre la misma tarea.

La ficha debe interpretarse con cautela: el propio autor advierte que las metricas reflejan una tarea mas sencilla que la deteccion generica de vehiculos, porque las plazas estan en posiciones fijas y casi identicas en las tres camaras del conjunto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de objetos de una etapa, basado en CNN) |
| Parametros totales | 3.021.638 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 960 px) |
| Tipos de cuantizacion | no disponible (formato de exportacion TensorRT bf16 usado en la medicion de latencia; no se documentan otras cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision sin capacidades linguisticas) |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors (metadatos de Hub); el quick start carga `best.pt` mediante Ultralytics |

## Arquitectura y entrenamiento

El modelo es un afinado (fine-tuning) de Ultralytics YOLOv8, una arquitectura de deteccion de objetos de una sola etapa con backbone convolucional y cabeza de deteccion anclada sin anclas. La variante `n` (nano) es la mas pequena de la familia y, segun la model card, rinde 19.6B FLOPs a 960 px de resolucion de entrada.

El entrenamiento se realizo con la receta de DetectionBench: 60 epocas, paciencia de 15, batch automatico, resolucion de 960 px, optimizador AdamW con tasa de aprendizaje 0.001 y semilla 0. El conjunto de datos PKLot utilizado es `dronefreak/PKLot`, con 12.417 fotogramas procedentes de tres camaras estacionarias (PUCPR, UFPR04 y UFPR05) y particiones agrupadas por (aparcamiento, dia de captura). No se documenta en la informacion disponible el numero de tokens, la composicion detallada del dataset ni el uso de tecnicas de RLHF/DPO; al ser un modelo de vision, estos conceptos no aplican directamente.

## Capacidades

- Deteccion de objetos por caja delimitadora sobre imagenes de aparcamientos, con dos clases: `vacant` y `occupied`.
- Clasificacion por plaza ocupada o vacia en imagenes de camara fija; aproximadamente 56 cajas por imagen de media (mediana 40, maximo 100).
- Inferencia de alta densidad: soporta hasta 100+ plazas marcadas por imagen (el aparcamiento PUCPR tiene mas de 100 plazas).
- Ejecucion en tiempo real: 0.77 ms por imagen (1302 FPS) con TensorRT bf16, batch 1, en RTX 4070 SUPER, solo red (sin NMS).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues (es un modelo puramente de vision).
- No es un detector generico de coches: esta afinado para la tarea de clasificacion por plaza de PKLot.

## Casos de uso

- Monitorizacion de ocupacion en aparcamientos existentes: el modelo clasifica cada plaza marcada como `vacant` u `occupied`, lo que permite calcular en tiempo real el porcentaje de ocupacion a partir de la salida de deteccion y agregar por zona o planta.
- Sistemas de informacion al conductor: integrado en un pipeline de videovigilancia existente, puede publicar plazas libres en paneles o aplicaciones moviles; su coste de 19.6B FLOPs a 960 px permite refrescar el estado cada segundo en hardware modesto.
- Gestion de aparcamientos en infraestructura de borde: con una red de 3.2M de parametros, el modelo cabe en GPUs de consumo o aceleradores embebidos, por lo que puede desplegarse junto a la camara sin enviar video a la nube.
- Analisis historico de ocupacion: procesando tandas de imagenes de camaras fijas (como los 12.417 fotogramas de PKLot), permite estimar patrones por dia de captura y comparar franjas horarias.
- Control de cumplimiento en zonas reservadas: al distinguir plazas vacias y ocupadas con cajas por plaza, se puede auditar el uso de plazas reservadas (movilidad reducida, carga y descarga) a partir de la secuencia de inferencias.
- Prototipado rapido de vision para tareas de deteccion densa: con aproximadamente 56 cajas por imagen, sirve como linea base para experimentar con recetas de deteccion de alta densidad en otros dominios con disposicion fija (estanterias, asientos, cultivos).
- Evaluacion comparativa de detectores: el zoo publicado (YOLO11n, YOLO26n/m/s, RF-DETR Nano, YOLOv8s/m) con la misma receta permite elegir el equilibrio precision/latencia para un despliegue concreto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, sobre la particion de test de PKLot a 960 px, con `val` de Ultralytics (conf 0.001, IoU 0.7). La precision y el recall se dan en la confianza de mejor F1.

| Metrica | Valor |
|---|---|
| mAP@50 (test split) | 99.42 |
| mAP@50-95 (test split) | 94.85 |
| Precision (test split) | 99.49 |
| Recall (test split) | 98.68 |

Comparativa del zoo del autor con la misma receta (latencias TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS; YOLO a 960 px y RF-DETR a 512 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO11n | 99.42 | 94.99 | 99.78 | 99.92 | 0.84 |
| YOLO26n | 99.42 | 94.60 | 99.66 | 99.37 | 0.91 |
| YOLOv8n (este modelo) | 99.42 | 94.85 | 99.49 | 98.68 | 0.77 |
| YOLO26m | 99.41 | 94.92 | 99.60 | 99.64 | 3.71 |
| YOLOv8s | 99.33 | 95.33 | 99.50 | 96.18 | 1.62 |
| YOLO26s | 99.31 | 94.32 | 99.52 | 92.31 | 1.73 |
| RF-DETR Nano | 98.93 | 91.63 | 99.66 | 99.81 | 1.58 |
| YOLOv8m | 98.41 | 95.40 | 99.55 | 97.67 | 3.86 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| vacant | 99.48 | 96.94 |
| occupied | 99.35 | 92.76 |

Nota metodologica del autor: la precision se midio en PyTorch y no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 3.021.638 parametros y 19.6B FLOPs a 960 px, el modelo es de tamano minimo y cabe con holgura en cualquier GPU de consumo actual.
- GPU recomendadas: el autor reporta 0.77 ms (1302 FPS) en RTX 4070 SUPER con TensorRT bf16, batch 1, solo red y sin NMS.
- Cabe en GPU de consumo: si, por el tamano de red (3.2M de parametros); no se publican mediciones en otras GPU concretas.
- Opciones de despliegue: Ultralytics (carga de `best.pt` con `YOLO(...)`, tal como aparece en el quick start); exportacion a TensorRT bf16 usada para medir latencia; no se documentan en la informacion disponible opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 0.77 ms por imagen (1302 FPS) con TensorRT bf16, batch 1, RTX 4070 SUPER; la medicion no incluye NMS.

## Comparativa con modelos similares

La comparativa se limita al zoo publicado por el mismo autor con la misma receta (DetectionBench) en PKLot; no se dispone de datos de otros modelos comparables fuera de ese zoo.

| Modelo | Parametros | Contexto/entrada | mAP@50 / mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---|---|---:|---|---|
| YOLOv8n (este modelo) | 3.021.638 | 960 px | 99.42 / 94.85 | 0.77 | agpl-3.0 | Hub: dronefreak/pklot-yolov8n |
| YOLO11n | no disponible en la informacion | 960 px | 99.42 / 94.99 | 0.84 | no disponible | zoo del autor |
| YOLO26n | no disponible en la informacion | 960 px | 99.42 / 94.60 | 0.91 | no disponible | zoo del autor |
| YOLOv8s | no disponible en la informacion | 960 px | 99.33 / 95.33 | 1.62 | no disponible | zoo del autor |
| RF-DETR Nano | no disponible en la informacion | 512 px | 98.93 / 91.63 | 1.58 | no disponible | zoo del autor |

No se dispone de parametros, contexto, licencia ni disponibilidad de los modelos del zoo fuera de lo mostrado; los datos de latencia del zoo excluyen NMS para YOLOv8, YOLO11 y YOLO26.

## Limitaciones y advertencias

- Memorizacion de camara fija: todos los fotogramas provienen de 3 camaras estacionarias (PUCPR, UFPR04, UFPR05), por lo que cada plaza ocupa una posicion de pixel casi identica en los 12.417 fotogramas; el detector puede memorizar la disposicion de cada camara. Las particiones se agrupan por (aparcamiento, dia de captura), de modo que validacion y test miden generalizacion a dias no vistos en camaras ya vistas, no a aparcamientos o camaras nuevas.
- No es deteccion generica de vehiculos: PKLot define la tarea como clasificacion por plaza en ubicaciones fijas y especificas de camara; el adaptador trata cada plaza marcada como una caja a detectar y clasificar, por lo que las puntuaciones no representan deteccion general de coches ni los numeros de la literatura de clasificacion.
- mAP@50 poco discriminativo: el autor advierte que mAP@50 satura rapidamente por el tipado de la tarea; mAP@50-95 es mas informativo para comparar modelos.
- Densidad extrema: aproximadamente 56 cajas por imagen de media (mediana 40, maximo 100); cerca de un tercio de las imagenes alcanza el techo de 100 plazas en el aparcamiento PUCPR.
- Cajas mas holgadas en un subconjunto: 7.671 plazas etiquetadas (1,1%, todas en UFPR04) carecen de poligono de contorno en la publicacion y solo tienen rectangulo rotado; su caja alineada a ejes es mas holgada (IoU medio ~0.85 frente a las cajas derivadas de contorno donde ambas existen).
- Clima poco representado: los dias soleados y nublados dominan el periodo de captura; los fotogramas de lluvia son comparativamente escasos, por lo que el rendimiento bajo lluvia se mide con menos ejemplos.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red; conviene revisar implicaciones antes de integrarlo en productos propietarios.
- Precision medida en PyTorch: las metricas de precision no se midieron sobre el motor bf16 de TensorRT utilizado para la latencia.
- Sesgos conocidos: no se documentan sesgos adicionales en la informacion disponible, mas alla de la dependencia de camaras fijas y del dominio del dataset PKLot.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/pklot-yolov8n
- Dataset PKLot (dronefreak): https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper PKLot: https://doi.org/10.1016/j.eswa.2015.02.009
