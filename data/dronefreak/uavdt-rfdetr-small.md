# dronefreak/uavdt-rfdetr-small

## Resumen

`dronefreak/uavdt-rfdetr-small` es un detector de objetos DETR (RF-DETR Small de Roboflow) ajustado con fine-tuning sobre el conjunto de datos UAVDT, orientado a la deteccion de vehiculos pequenos en imagenes aereas captadas por drones (UAV). Lo publica el usuario dronefreak y esta pensado como pieza de una familia comparativa de detectores ("model zoo") evaluados con una receta comun de DetectionBench sobre el mismo split de test.

El modelo resuelve un problema concreto: la deteccion de objetos de pequeno tamano (la caja mediana cubre solo el 0,14 % del area de la imagen) en escenas aereas con fuerte desequilibrio de clases, donde la clase `car` concentra el 94,6 % de las anotaciones. Frente a la familia YOLO, el RF-DETR Small obtiene 32,62 mAP@50 y 20,21 mAP@50-95 a 640 px, con una latencia declarada de 2,37 ms (423 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Es relevante porque ofrece una alternativa sin NMS y de arquitectura DETR en el regimen de objetos pequenos aereos, con pesos bajo Apache 2.0 y un rendimiento en precision/recall (73,83 / 71,63) notablemente mas equilibrado que los YOLO del mismo barrido, aunque el modelo y el conjunto de datos siguen siendo de caracter experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (detector basado en DETR, fine-tuned) |
| Parametros totales | 32,1M (declarados en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (vision por computador; entrada a 640 px) |
| Tipos de cuantizacion | no disponible (latencia medida en TensorRT bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y checkpoint PyTorch (`checkpoint_best_total.pth`) |

- Tarea: object-detection
- Libreria: `rfdetr`
- Modelo base: Roboflow/rf-detr-small
- Dataset: dronefreak/UAVDT
- Tamano del repo: 0,4 GB
- FLOPs: no disponible

## Arquitectura y entrenamiento

El modelo parte de `Roboflow/rf-detr-small`, un detector DETR de 32,1M de parametros con decoder de consultas (queries), sin necesidad de NMS en post-procesado. Se ha ajustado mediante fine-tuning sobre el conjunto UAVDT usando la receta de DetectionBench.

El entrenamiento declarado consiste en 20 epocas configuradas, con parada temprana en la epoca 7 (patience 5), batch 12, resolucion de 640 px, optimizador AdamW con learning rate 5e-05 y semilla 42. El split de validacion se obtiene separando por secuencia (no por fotograma) para evitar fuga de informacion entre fotogramas correlativos, ya que las aproximadamente 40,7k imagenes etiquetadas provienen de 50 secuencias de video.

No se indica en la informacion disponible el numero de tokens, la composicion del dataset mas alla del reparto de clases (`car` 94,6 %, `truck` 3,1 %, `bus` 2,3 %), ni el uso de tecnicas como RLHF o DPO (no aplican a un detector).

## Capacidades

- Deteccion de objetos en imagenes aereas de dron (pipeline `object-detection`).
- Clasificacion y localizacion de tres clases de vehiculos: `car`, `truck`, `bus`.
- Deteccion de objetos pequenos (regimen de caja mediana del 0,14 % del area de imagen).
- Inferencia a 640 px, sin necesidad de NMS.
- Exportacion y ejecucion via TensorRT bf16 (segun la model card, con latencia de 2,37 ms / 423 FPS en RTX 4070 SUPER).
- API de inferencia en Python con `rfdetr.RFDETRSmall(...).predict(...)`.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision-lenguaje ni multilingue.

## Casos de uso

- **Analitica de trafico desde dron**: procesar secuencias de video aereo y contar/rastrear vehiculos por clase (`car`, `truck`, `bus`) a 640 px; adecuado por la baja latencia (423 FPS en RTX 4070 SUPER) y porque la clase dominante es `car`.
- **Vigilancia de carreteras y autopistas**: despliegue en un pipeline de video streaming con frames correlativos; el modelo tolera bien escenas densas (hasta 22,7 instancias por imagen en test), aunque las clases minoritarias son poco fiables.
- **Sistemas de monetizacion de aforo viario**: integracion como detector en una cadena YOLO-style de conteo por zona; util como comparativa frente a detectores YOLO del mismo barrido.
- **Prototipado de investigacion en deteccion aerea**: benchmark reproducible contra la tabla del zoo UAVDT (YOLO26, YOLOv8/9/10/11, RF-DETR Nano/Medium) con la misma receta DetectionBench.
- **Componente de un pipeline multi-modelo**: usar RF-DETR Small como segunda opinion o ensemble junto a YOLO26s/YOLO26m, dado que el modelo obtiene mejor precision/recall que la mayoria de YOLO del barrido (73,83/71,63 frente a 38-43/38-40).
- **Deteccion previa a refinamiento**: como primera etapa de un pipeline de deteccion de vehiculos pequenos sobre los que despues se aplica recorte y un clasificador mas fino, porque el regimen de objetos pequenos hace que el detector generalista tenga mAP absoluto bajo (20,21 mAP@50-95).

## Benchmarks y rendimiento

Resultados declarados por el autor (mAP@50, mAP@50-95, precision y recall sobre el split de test de UAVDT, a 640 px; precision/recall en el umbral de confianza que maximiza F1 con IoU 0.5; metrica de Supervision mAP; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red):

| Metrica | Valor |
|---|---:|
| mAP@50 | 32,62 |
| mAP@50-95 | 20,21 |
| Precision | 73,83 |
| Recall | 71,63 |
| Parametros | 32,1M |
| FLOPs | no disponible |
| Latencia | 2,37 ms (423 FPS) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 75,28 | 44,10 |
| truck | 5,78 | 3,86 |
| bus | 16,80 | 12,66 |

Comparativa con otros detectores del mismo barrido (mismo split, misma receta, latencia TensorRT bf16 sobre RTX 4070 SUPER; YOLO a 1024 px, RF-DETR a 640 px; no incluye NMS en YOLOv8/9/11):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | no disponible |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | no disponible |
| YOLOv10l | 29,16 | 16,54 | 36,90 | 35,60 | no disponible |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | no disponible |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,10 | 16,60 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 | no disponible |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

## Requisitos de hardware

- No se ha publicado en la informacion disponible una estimacion explicita de VRAM; la model card no la indica y el recuento de parametros no debe usarse para inferirla.
- GPU de referencia para latencia declarada: NVIDIA RTX 4070 SUPER con TensorRT bf16, batch 1.
- Recomendacion orientativa: GPU con soporte TensorRT y bf16 para reproducir los 2,37 ms / 423 FPS reportados.
- Despliegue: inferencia en PyTorch via libreria `rfdetr`, y exportacion a TensorRT bf16 (latencia medida en ese backend). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un detector).
- Latencia declarada: 2,37 ms por imagen (423 FPS), red neuronal solo, sin NMS.
- No se documentan requisitos para modelos comparables en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Params | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|---|
| dronefreak/uavdt-rfdetr-small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 | 32,1M | apache-2.0 | Hugging Face |
| RF-DETR Medium (mismo zoo) | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 | no disponible | no disponible en la informacion | dentro del zoo UAVDT |
| RF-DETR Nano (mismo zoo) | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 | no disponible | no disponible en la informacion | dentro del zoo UAVDT |
| YOLO26m (mismo zoo) | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 | no disponible | no disponible en la informacion | dentro del zoo UAVDT |
| YOLO26s (mismo zoo) | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 | no disponible | no disponible en la informacion | dentro del zoo UAVDT |

El RF-DETR Small queda practicamente empatado en mAP@50 con YOLO26s y RF-DETR Nano, y por debajo de YOLO26m y RF-DETR Medium, pero destaca en recall (71,63) frente a todas las variantes YOLO del barrido (maximo 40,38). No se dispone de datos de comparativas ajenas al zoo de DetectionBench.

## Limitaciones y advertencias

- **Desequilibrio severo de clases**: `car` concentra el 94,6 % de las cajas anotadas; `truck` (3,1 %) y `bus` (2,3 %) son raras y el rendimiento en ellas es muy bajo (truck: 5,78 mAP@50; bus: 16,80 mAP@50). No es un detector fiable para esas dos clases.
- **Objetos extremadamente pequenos**: la caja mediana cubre el 0,14 % del area de imagen (media 0,26 %). Los mAP absolutos son bajos para todas las arquitecturas; las cifras deben leerse como comparativa relativa, no como calidad de produccion.
- **Fotogramas altamente correlacionados**: las ~40,7k imagenes provienen de 50 secuencias de video; los fotogramas consecutivos son casi duplicados y la diversidad efectiva es mucho menor que el recuento de imagenes sugiere.
- **Densidad distinta entre splits**: 15,7 instancias/imagen en train, 28,0 en valid y 22,7 en test; las metricas de validacion no predicen directamente las de test.
- **Datos solo para investigacion**: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion. El dataset no se replica; hay que obtenerlo de la fuente oficial y revisar sus terminos.
- **Riesgo de alucinacion en deteccion**: propio del regimen de objetos pequenos y de la clase minoritaria; los falsos positivos y negativos en `truck` y `bus` son elevados.
- **Licencia del modelo**: Apache 2.0, con las obligaciones de atribucion habituales; el uso del dataset UAVDT puede imponer restricciones adicionales que prevalecen sobre la licencia del modelo.
- **Entrenamiento corto**: parada temprana en la epoca 7; el modelo esta subentrenado segun la propia receta (20 epocas configuradas).
- **Sin validacion externa de los resultados**: las metricas del model-index estan marcadas como no verificadas (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-rfdetr-small
- Dataset UAVDT (dronefreak): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Roboflow/rf-detr-small: https://huggingface.co/Roboflow/rf-detr-small
- Paper RF-DETR (arxiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DETR (arxiv:2304.07193): https://arxiv.org/abs/2304.07193
