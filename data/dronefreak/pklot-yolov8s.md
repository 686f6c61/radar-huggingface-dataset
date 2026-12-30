# dronefreak/pklot-yolov8s

## Resumen

`dronefreak/pklot-yolov8s` es un modelo de deteccion de objetos YOLOv8s ajustado (fine-tune) por el usuario `dronefreak` sobre el dataset PKLot de ocupacion de aparcamientos. Cada plaza marcada se trata como una caja a detectar y clasificar en dos clases: `vacant` (libre) y `occupied` (ocupada). No es un detector generico de coches, sino un adaptador especifico para el problema de ocupacion por plaza a partir de camaras fijas.

El modelo parte de Ultralytics YOLOv8s (unos 11,2 M de parametros) y se ha entrenado con la receta y evaluacion del repositorio DetectionBench del mismo autor. En el split de test declara un mAP@50 del 99,33 % y un mAP@50-95 del 95,33 %, con una latencia de red de 1,62 ms (619 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER a 1 batch.

Es relevante ahora para quienes construyen sistemas de "smart parking" o monitorizacion de aparcamientos sobre hardware modesto: el modelo es pequeno, rapido y cabe en GPUs de consumo, pero sus metricas tan altas deben interpretarse con cautela porque todos los fotogramas provienen de tres camaras fijas y las plazas aparecen casi en la misma posicion de pixel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector CNN de una etapa, familia YOLOv8s (Ultralytics) |
| Parametros totales | 11.156.406 (11,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada en pixeles, evaluado a 960 px) |
| Tipos de cuantizacion | No especificados; el autor reporta latencia con TensorRT bf16 |
| Idiomas soportados | No disponible (modelo de vision sin capacidades de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors en el repositorio; `best.pt` (PyTorch) para Ultralytics |
| Pipeline | object-detection |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLOv8 (finetune) |
| Dataset | dronefreak/PKLot |
| Clases | `vacant`, `occupied` |
| FLOPs | 64,4 G @ 960 px |
| Latencia declarada | 1,62 ms (619 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS |
| Descargas / likes | 161 descargas / 0 likes |
| Creado / actualizado | 2026-09-23 / 2026-12-28 |

## Arquitectura y entrenamiento

La arquitectura es YOLOv8s de Ultralytics, un detector de una etapa basado en red backbone convolucional con cuello de agregacion de caracteristicas y cabeza de deteccion sin ancla (anchor-free). Cuenta con 11,2 M de parametros y 64,4 GFLOPs a 960 px, lo que lo situa en la gama "small" de YOLOv8, pensada para inferencia rapida en GPU de consumo.

El ajuste fino se realizo con DetectionBench sobre el dataset PKLot (12.417 fotogramas de tres camaras fijas: PUCPR, UFPR04 y UFPR05), en 60 epocas configuradas, detenidas efectivamente en la epoca 41 con paciencia 15. Se uso auto batch, resolucion de 960 px, optimizador AdamW con learning rate 0,001 y semilla 0. Los splits estan agrupados por (aparcamiento, dia de captura), de modo que validacion y test miden generalizacion a dias no vistos pero sobre camaras ya vistas. No se documenta entrenamiento con RLHF/DPO ni tecnicas de decodificacion especulativa (no aplican a este tipo de modelo). La evaluacion se hizo con el val de Ultralytics (conf 0,001, IoU 0,7) en PyTorch, no sobre el motor bf16.

## Capacidades

- Deteccion de objetos densos sobre imagenes de camaras de aparcamiento (media de ~56 cajas por imagen, mediana 40, hasta 100).
- Clasificacion por plaza en dos clases: `vacant` y `occupied`.
- Deteccion en escenarios de alta densidad, con aparcamientos de mas de 100 plazas marcadas.
- Inferencia a alta velocidad: 1,62 ms por imagen a batch 1 en TensorRT bf16 (RTX 4070 SUPER), aunque esa cifra excluye NMS.
- Ejecucion via `ultralytics` (PyTorch) y exportacion a formatos de despliegue (TensorRT reportado).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision-lenguaje, audio ni multilingues.
- No es un detector generico de vehiculos: la tarea modelada es clasificacion por plaza en ubicaciones fijas conocidas.

## Casos de uso

- Monitorizacion de ocupacion en aparcamientos con camaras fijas: el modelo detecta y clasifica cada plaza como libre u ocupada; es adecuado porque el escenario coincide con las condiciones de entrenamiento (camaras estacionarias, plazas fijas).
- Panel de disponibilidad en tiempo real para apps de "smart parking": al procesar fotogramas a >600 FPS sin NMS, permite actualizar el estado de plazas de forma casi inmediata y agregar ocupacion por zona o planta.
- Sistemas de gestion de trafico interno en aparcamientos: detectando plazas ocupadas por franja horaria se puede construir mapas de calor y patrones de demanda para optimizar asignacion de plazas.
- Analitica historica de ocupacion: procesando lotes de imagenes archivadas de dias distintos, el modelo estima la ocupacion y se puede estudiar la estacionalidad; es adecuado por su rapido procesado por imagen.
- Automatizacion de control de aforo en aparcamientos privados: el conteo de plazas libres alimenta logica de acceso o cierre de plantas; el modelo es ligero y viable en GPU de consumo.
- Prototipado y validacion de pipelines de vision en edge: sirve como baseline para probar arquitecturas de despliegue (Ultralytics, TensorRT) antes de escalar a mas lotes o camaras.
- Comparacion metodologica en investigacion: al pertenecer al zoo de DetectionBench, permite comparar con YOLO11, YOLO26 y RF-DETR bajo la misma receta y el mismo split.
- Integracion en sistemas de vigilancia y conteo: el promedio de ~56 cajas por imagen lo hace adecuado para escenas densas, siempre que la camara sea similar a las de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de PKLot (conf 0,001, IoU 0,7, res 960 px, Ultralytics `val`, precision/recall en el mejor F1). No estan verificados por un tercero.

| Metrica | Valor | Verificado |
|---|---|---|
| mAP@50 | 99,33 | No |
| mAP@50-95 | 95,33 | No |
| Precision | 99,5 | No |
| Recall | 96,18 | No |

Resultados por clase (declarados por el autor):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| vacant | 99,46 | 97,7 |
| occupied | 99,19 | 92,96 |

Comparativa del zoo PKLot del autor (misma receta DetectionBench; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS, YOLO a 960 px y RF-DETR a 512 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 | 0,84 |
| YOLO26n | 99,42 | 94,6 | 99,66 | 99,37 | 0,91 |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 | 0,77 |
| YOLO26m | 99,41 | 94,92 | 99,6 | 99,64 | 3,71 |
| YOLOv8s (este) | 99,33 | 95,33 | 99,5 | 96,18 | 1,62 |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 | 1,73 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 | 1,58 |
| YOLOv8m | 98,41 | 95,4 | 99,55 | 97,67 | 3,86 |

Nota: YOLOv8s es el mejor del zoo en mAP@50-95, muy cerca de YOLOv8m, pero queda por debajo de YOLO11n y YOLOv8n en mAP@50.

## Requisitos de hardware

- VRAM estimada: no proporcionada por el autor. Con 11,2 M de parametros y 64,4 GFLOPs a 960 px, cabe con holgura en GPUs con 4-8 GB de VRAM a batch 1.
- GPU recomendadas (inferencia): RTX 4070 SUPER (medicion del autor, TensorRT bf16, 1,62 ms sin NMS). Adecuado tambien para GPUs de consumo tipo RTX 3060/4060 o superiores.
- Cabe en GPU de consumo: si, con las cifras de parametros y FLOPs indicadas, aunque el autor no publica memoria pico.
- Opciones de despliegue: `ultralytics` (PyTorch), exportacion a TensorRT (medicion bf16), ONNX (exportacion estandar Ultralytics), y otros formatos exportables por Ultralytics como OpenVINO o CoreML (no medidos por el autor).
- Latencia y throughput: 1,62 ms (619 FPS) por imagen en TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS.
- Requiere posprocesado NMS si el backend no lo incorpora (la latencia reportada no incluye NMS).

## Comparativa con modelos similares

| Modelo | mAP@50-95 (PKLot) | Parametros | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| YOLOv8s (este) | 95,33 | 11,2 M | 1,62 | AGPL-3.0 | HF / `dronefreak/pklot-yolov8s` |
| YOLOv8n (mismo zoo) | 94,85 | no disponible | 0,77 | AGPL-3.0 | HF (zoo DetectionBench) |
| YOLO11n (mismo zoo) | 94,99 | no disponible | 0,84 | AGPL-3.0 | HF (zoo DetectionBench) |
| RF-DETR Nano (mismo zoo) | 91,63 | no disponible | 1,58 | no disponible | HF (zoo DetectionBench) |
| YOLOv8m (mismo zoo) | 95,4 | no disponible | 3,86 | AGPL-3.0 | HF (zoo DetectionBench) |

No se dispone en la informacion de comparativas con otros modelos de deteccion de ocupacion de plazas fuera del zoo de DetectionBench.

## Limitaciones y advertencias

- No es un detector generico de coches: la tarea de PKLot es clasificacion por plaza en ubicaciones fijas; las puntuaciones reflejan esa tarea mas facil y dependiente de ubicacion.
- Memorizacion de camara fija: todos los fotogramas provienen de tres camaras estacionarias (PUCPR, UFPR04, UFPR05) y cada plaza aparece en una posicion de pixel casi identica. Las metricas medidas en dias no vistos pero sobre las mismas camaras no garantizan generalizacion a nuevos aparcamientos ni a nuevas colocaciones de camara.
- mAP@50 saturado: al ser tan alto en todos los modelos comparados, el mAP@50 discrimina mal; conviene usar mAP@50-95.
- Escenas muy densas: ~56 cajas por imagen de media (mediana 40, hasta 100), con aproximadamente un tercio de imagenes del aparcamiento PUCPR cerca del techo de 100 plazas.
- Cajas mas laxas: 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) no tienen poligono de contorno en la publicacion, solo rectangulo rotado; su caja alineada es mas suelta (IoU medio ~0,85 frente a las derivadas del contorno).
- Condiciones climaticas poco representadas: predominan dias soleados y nublados; los fotogramas de lluvia son escasos, por lo que el rendimiento bajo lluvia se mide sobre menos ejemplos.
- Licencia AGPL-3.0: restricciones relevantes para uso comercial cerrado; cualquier servicio en red derivado puede quedar sujeto a obligaciones de liberacion del codigo fuente bajo AGPL.
- Metricas no verificadas por terceros y evaluadas en PyTorch, no sobre el motor bf16; el posprocesado NMS no esta incluido en la latencia reportada.
- No se documentan sesgos adicionales ni datos sobre idiomas (no aplica).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/pklot-yolov8s
- Dataset PKLot (dronefreak): https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper PKLot: https://doi.org/10.1016/j.eswa.2015.02.009
