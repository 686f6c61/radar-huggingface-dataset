# dronefreak/pklot-yolo26m

## Resumen

`dronefreak/pklot-yolo26m` es un detector de objetos YOLO26m afinado para estimar la ocupacion de plazas de aparcamiento, distinguiendo entre plazas vacias (`vacant`) y ocupadas (`occupied`). Lo publica el usuario dronefreak en Hugging Face como adaptador derivado del modelo base `Ultralytics/YOLO26`, y forma parte de una familia de modelos YOLO y RF-DETR entrenados con la misma receta en el repositorio DetectionBench.

El modelo resuelve un problema concreto de vision por computador aplicada a infraestructura: la monitorizacion de aparcamientos desde camaras fijas o drones. Con 21,8 millones de parametros y 169,7 GFLOPs a 960 px, el autor reporta un mAP@50 del 99,41 % y un mAP@50-95 del 94,92 % sobre el conjunto de test de PKLot, con una latencia de red de 3,71 ms (270 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Es relevante ahora porque PKLot se ha convertido en un banco de pruebas muy saturado: al tratarse de camaras fijas con plazas en posiciones casi identicas, los mAP@50 se acercan al techo y dejan de discriminar entre modelos. La ficha incluye advertencias explicitas del autor sobre memorizacion de camaras y sobre la diferencia entre este reformulamiento como deteccion de cajas y la tarea original de clasificacion por plaza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos de una etapa, familia Ultralytics); variante de tamano medio (`m`) |
| Parametros totales | 21.832.164 (21,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible como listado oficial; el autor reporta ejecucion en TensorRT bf16 |
| Idiomas soportados | no disponible (modelo de vision; etiquetas `vacant` / `occupied` en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tag del repo) y `best.pt` para Ultralytics; repo de 0,1 GB |

## Arquitectura y entrenamiento

YOLO26 es la generacion 2026 de la familia Ultralytics, presentada en el preprint arXiv:2606.03748 ("Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models"). Se trata de un detector de una etapa en PyTorch, con inferencia sin NMS segun indica el autor ("network only, no NMS needed" en la medicion de latencia para YOLO26). La variante `m` emplea 21,9 M de parametros y consume 169,7 GFLOPs a 960 px. No se detallan en la informacion disponible los datos de preentrenamiento del modelo base (tokens equivalentes, composicion del dataset ni si hubo etapas de RLHF/DPO, que en un detector no aplican del mismo modo).

El ajuste fino sobre PKLot se realizo con 60 epocas, paciencia de 15, batch automatico, resolucion de 960 px, optimizador AdamW con lr 0,001 y semilla 0. La tarea se reformula: en lugar de clasificar cada plaza predefinida, el modelo detecta una caja por plaza marcada y la clasifica como `vacant` u `occupied`. El conjunto PKLot contiene 12.417 fotogramas de tres camaras fijas (PUCPR, UFPR04 y UFPR05) y los splits se agrupan por (parking, dia de captura), de modo que validacion y test miden generalizacion a dias no vistos sobre camaras ya vistas.

## Capacidades

- Deteccion de cajas en imagenes de aparcamiento con dos clases: `vacant` y `occupied`.
- Escenas densas: alrededor de 56 cajas por imagen de media (mediana 40, hasta 100), adecuado para parkings grandes.
- Inferencia en tiempo real con salida sin NMS en YOLO26, con latencia de red de 3,71 ms en bf16/TensorRT a 960 px.
- Compatibilidad con el ecosistema Ultralytics (entrenamiento, validacion, prediccion y exportacion de formatos).
- Soporte de despliegue mediante `YOLO(...).predict()` sobre el fichero `best.pt` descargado del Hub.
- No dispone de capacidades de texto, razonamiento simbolico, tool calling ni agentes: es exclusivamente un detector visual.
- Capacidades multilingues: no aplicables; las etiquetas de salida estan en ingles.

## Casos de uso

- Monitorizacion de ocupacion en parkings publicos: el modelo detecta cada plaza y su estado, permitiendo agregar ocupacion por zona con las ~56 cajas por imagen y su ventana de deteccion densa.
- Integracion en paneles de movilidad urbana: a partir de los conteos `vacant`/`occupied` se generan series temporales de disponibilidad por calle o aparcamiento y se alimenta un panel de smart parking.
- Valet y gestion de accesos: en combinacion con camaras fijas existentes, se puede cablear el modelo a un pipeline de alertas cuando el porcentaje de ocupacion supera un umbral.
- Analisis de series historicas de capturas: los splits agrupados por dia permiten entrenar y validar modelos que estimen patrones de ocupacion por dia de la semana y climatologia.
- Prototipado rapido de deteccion en entornos de investigacion: los scripts de `huggingface_hub` + `ultralytics` permiten cargar `best.pt` en una sola linea y reproducir los resultados del zoo.
- Benchmarking de familias de detectores: al compartir receta con el zoo de PKLot (YOLOv8, YOLO11, YOLO26, RF-DETR), sirve como linea base frente a la que medir nuevas arquitecturas.
- Vigilancia de parkings mediante dron: la latencia sub-4 ms y la resolucion 960 px encajan con cargas ligeras en borde, siempre que el despliegue se haga sobre GPU o motor TensorRT.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por el Hub) en el test split de PKLot, a 960 px con Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall medidos en el mejor F1.

| Metrica | Valor |
|---|---|
| mAP@50 | 99,41 % |
| mAP@50-95 | 94,92 % |
| Precision | 99,60 % |
| Recall | 99,64 % |
| Parametros | 21,9 M |
| FLOPs | 169,7 B @ 960 px |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER) | 3,71 ms (270 FPS) |

Por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| vacant | 99,48 % | 96,51 % |
| occupied | 99,34 % | 93,34 % |

Comparativa del zoo PKLot publicada por el autor (misma receta DetectionBench):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---|---|---|---|---|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 | 0,84 |
| YOLO26n | 99,42 | 94,60 | 99,66 | 99,37 | 0,91 |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 | 0,77 |
| YOLO26m | 99,41 | 94,92 | 99,60 | 99,64 | 3,71 |
| YOLOv8s | 99,33 | 95,33 | 99,50 | 96,18 | 1,62 |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 | 1,73 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 | 1,58 |
| YOLOv8m | 98,41 | 95,40 | 99,55 | 97,67 | 3,86 |

Nota del autor: las latencias son de red (TensorRT bf16, batch 1, RTX 4070 SUPER); YOLO a 960 px y RF-DETR a 512 px. El NMS de YOLOv8 y YOLO11 no esta incluido en la medicion. La precision fue medida en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial en la informacion proporcionada. Como referencia orientativa, un modelo de 21,9 M de parametros ocupa aproximadamente 87 MB en fp32 y ~44 MB en bf16, a lo que hay que sumar activaciones y buffers de inferencia, que dependen de la resolucion (960 px recomendada) y del batch.
- GPU de referencia del autor: RTX 4070 SUPER, con TensorRT bf16 y batch 1, midiendo 3,71 ms de red (270 FPS).
- Cabe en GPU de consumo: si, con amplio margen en tarjetas tipo RTX 30/40/50 y en GPUs de gama media, dado el tamano reducido de los pesos; la limitacion practica es la resolucion de entrada (960 px) y el numero de cajas a decodificar.
- Despliegue: Ultralytics (Python) como opcion principal; exportacion a TensorRT (bf16, segun la medicion del autor), ONNX u otros formatos del ecosistema Ultralytics. Servidores de inferencia tipo TGI no aplican a este formato; llama.cpp/Ollama no son aplicables a un detector YOLO.
- Latencia medida por el autor: 3,71 ms por imagen a 960 px, sin NMS, en TensorRT bf16 sobre RTX 4070 SUPER.
- Throughput: 270 FPS segun el autor en el mismo entorno.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (PKLot) | mAP@50-95 (PKLot) | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO26m (este modelo) | 21,9 M | 99,41 | 94,92 | 3,71 | AGPL-3.0 | Hugging Face, 129 descargas |
| YOLO26n | no disponible | 99,42 | 94,60 | 0,91 | AGPL-3.0 (según base) | Hugging Face |
| YOLOv8m | no disponible | 98,41 | 95,40 | 3,86 | AGPL-3.0 (según base) | Hugging Face |
| RF-DETR Nano | no disponible | 98,93 | 91,63 | 1,58 | no disponible | Hugging Face |

Observaciones derivadas de la tabla del autor: YOLO26m empatia practicamente en mAP@50 con YOLOv8m y YOLO26s, pero mejora de forma clara el mAP@50-95 frente a YOLO26s y RF-DETR Nano; frente a YOLOv8m pierde 0,48 puntos de mAP@50-95 a cambio de una latencia algo menor. Las variantes `n` son las mas rapidas pero la diferencia de mAP@50-95 sigue siendo reducida, lo que refuerza el aviso del autor de que el mAP@50 ya esta saturado.

## Limitaciones y advertencias

- No es deteccion generica de coches: el autor advierte que PKLot define la tarea como clasificacion por plaza en ubicaciones fijas y por camara, y que este adaptador detecta cajas `vacant`/`occupied`, por lo que las metricas se refieren a una tarea reformulada y mas facil, no a la literatura de clasificacion.
- Memorizacion de camaras fijas: los 12.417 fotogramas provienen de 3 camaras estaticas (PUCPR, UFPR04, UFPR05), de modo que cada plaza aparece en una posicion de pixel casi identica. Los splits estan agrupados por (parking, dia), por lo que el test mide generalizacion a dias no vistos sobre camaras ya vistas, no a nuevos parkings ni a nuevos emplazamientos.
- Riesgo de sobreajuste a la escena: el mAP@50 alcanza valores muy altos y satura rapidamente; el mAP@50-95 es la metrica mas informativa segun el autor.
- Escenas muy densas: ~56 cajas por imagen de media y hasta 100 (PUCPR tiene 100+ plazas), con aproximadamente un tercio de las imagenes en ese techo, lo que puede afectar a la decodificacion y a la post-produccion.
- Cajas menos ajustadas en un subconjunto: 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) carecen de poligono de contorno en la publicacion y solo tienen un rectangulo rotado, con una IoU media aproximada de 0,85 frente a las cajas derivadas de contorno donde ambas existen.
- Clima poco representado: predominan dias soleados y nublados y los fotogramas de lluvia son escasos, por lo que el rendimiento bajo lluvia se mide sobre menos ejemplos.
- Riesgo de falsos positivos y alucinacion de detecciones: no disponible como cifra; depende del umbral `conf` configurado y de la calidad de la iluminacion.
- Restriccion de licencia: AGPL-3.0; el uso comercial en un servicio en red exige cumplir la obligacion de liberar el codigo modificado y de distribucion, ademas de verificar la licencia del modelo base Ultralytics. No hay informacion sobre licencias separadas para pesos.
- Advertencia de produccion: los valores de precision se midieron en PyTorch y no sobre el motor bf16 de TensorRT; conviene revalidar la precision tras la exportacion.
- Idiomas: no aplica; solo no disponible en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/pklot-yolo26m
- Dataset PKLot en Hugging Face: https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper YOLO26: https://arxiv.org/abs/2606.03748
- Paper PKLot (Expert Systems with Applications, 2015, doi:10.1016/j.eswa.2015.02.009): https://doi.org/10.1016/j.eswa.2015.02.009
