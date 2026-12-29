# dronefreak/gc10det-yolov8n

## Resumen

`dronefreak/gc10det-yolov8n` es un detector de objetos YOLOv8n (la variante nano de Ultralytics) ajustado mediante fine-tuning sobre el conjunto de datos GC10-DET, un corpus de imagenes industriales en escala de grises de superficies de acero laminado con diez clases de defectos superficiales. Lo publica el usuario de Hugging Face `dronefreak` dentro de su proyecto DetectionBench, que agrupa una familia de checkpoints entrenados con una receta y una evaluacion comunes.

El modelo resuelve una tarea concreta de inspeccion industrial: localizar y clasificar defectos como arrugas, inclusiones, manchas de aceite, poros de laminacion o lineas de soldadura en imagenes de linea de produccion. Con 3,02 millones de parametros totales y 8,7 GFLOPs a 640 px, esta pensado para inferencia de muy baja latencia (0,44 ms por imagen en TensorRT bf16 sobre una RTX 4070 SUPER), lo que lo hace adecuado para inspeccion en linea o en dispositivos de borde.

Su relevancia actual radica en que es una de las primeras entradas de dominio industrial del zoo DetectionBench y en que publica resultados por clase junto con una comparativa homogenea frente a YOLO11, YOLO26 y RF-DETR. La licencia AGPL-3.0 y el tamano reducido del conjunto de datos (2.300 imagenes totales, 1.840 de entrenamiento) son factores clave a evaluar antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (Ultralytics YOLOv8, variante nano, red convolucional de deteccion de una etapa) |
| Parametros totales | 3.023.198 (3,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en punto flotante; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors en el Hub; la guia de inicio rapido utiliza `best.pt` (formato PyTorch de Ultralytics) |
| Libreria | ultralytics |
| Tarea (pipeline) | object-detection |
| Carga computacional | 8,7 GFLOPs a 640 px |
| Latencia declarada | 0,44 ms (2256 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |
| Modelo base | Ultralytics/YOLOv8 |
| Dataset de entrenamiento | dronefreak/GC10-DET (10 clases, 2.300 imagenes) |
| Descargas / likes | 194 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo parte de YOLOv8n de Ultralytics, una red convolucional de deteccion de una etapa con cabecera de deteccion sin anclas (anchor-free) y asignacion de etiquetas tipo Task-Aligned Assigner. La variante nano emplea bloques C2f, convoluciones separables en profundidad y una cabeza desacoplada de clasificacion y regresion de caja. El checkpoint tiene 3.023.198 parametros y consume 8,7 GFLOPs a 640 px.

El fine-tuning se realizo con la receta de DetectionBench: 180 epocas configuradas, parada temprana en la epoca 120, paciencia 25, batch automatico, resolucion de 640 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. No se documenta en la informacion disponible el numero de tokens de preentrenamiento (no aplica), la composicion exacta del dataset de preentrenamiento del base model, ni si hubo fases de RLHF o DPO (no aplican a un detector). GC10-DET no define una division oficial de entrenamiento/validacion/test, por lo que el autor genera una particion determinista 80/10/10 sobre la lista de imagenes ordenada y luego mezclada con semilla.

Las innovaciones relevantes no son arquitectonicas sino de protocolo: el zoo DetectionBench comparte receta y evaluacion, publica metricas por clase y reporta latencias homogeneas en TensorRT bf16, lo que permite comparar directamente modelos de familias distintas (YOLOv8, YOLO11, YOLO26 y RF-DETR).

## Capacidades

- Deteccion de objetos en imagenes industriales en escala de grises de superficies de acero laminado.
- Clasificacion y localizacion de 10 clases de defectos: `crease`, `crescent_gap`, `inclusion`, `oil_spot`, `punching_hole`, `rolled_pit`, `silk_spot`, `waist_folding`, `water_spot` y `welding_line`.
- Inferencia de una etapa a 640 px con tiempos de red de sub-milisegundo en GPU de gama media-alta.
- Salida compatible con la API de Ultralytics (`model.predict`, confianza configurable, visualizacion con `results[0].show()`).
- Instanciacion directa desde el Hub con `hf_hub_download` y `YOLO(...)`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo de vision generativo, audio ni etiquetas de razonamiento tipo think.

## Casos de uso

- Inspeccion en linea de bandas de acero laminado: el modelo procesa imagenes de camara de linea a 640 px y marca defectos superficiales a 0,44 ms por imagen en TensorRT bf16, ritmo suficiente para inspeccion en tiempo real en cadenas de alta velocidad.
- Control de calidad en fabricacion con GPU de borde: por su tamano de 3,2 M de parametros y 8,7 GFLOPs, puede desplegarse en tarjetas de bajo consumo o en equipos industriales con GPU integrada dentro de la propia planta.
- Filtrado y triaje de piezas en galerias de imagen: sirve para clasificar lotes de imagenes ya capturadas y priorizar manualmente solo las piezas con defectos detectados, usando el umbral de confianza para ajustar la tasa de falsos positivos.
- Monitorizacion de procesos de soldadura: la clase `welding_line` detecta lineas de soldadura (89,01 % mAP@50), util para verificar la presencia o posicion de costuras en piezas metalicas.
- Deteccion de defectos de laminacion (`rolled_pit`, `waist_folding`, `crescent_gap`): estas clases presentan los mejores resultados por clase (99,5 %, 94,14 % y 96,78 % de mAP@50 respectivamente), lo que las hace fiables para inspeccion automatica de esos patrones.
- Prototipado rapido de pipelines de vision industrial: la integracion con Ultralytics permite reemplazar el checkpoint por otro del zoo DetectionBench y comparar arquitecturas sin cambiar codigo de inferencia.
- Dataset base para fine-tuning adicional: al estar entrenado con una division reproducible y documentada, puede usarse como punto de partida para transferencia a otras superficies metalicas o a nuevas clases de defecto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el test split de GC10-DET a 640 px, con la funcion `val` de Ultralytics (conf 0,001, IoU 0,7); precision y recall se miden en la confianza de mejor F1. La accuracy se midio en PyTorch, no sobre el motor bf16. Los valores figuran como no verificados en el model-index.

| Metrica | Valor |
|---|---|
| mAP@50 (test split) | 73,25 % |
| mAP@50-95 (test split) | 38,74 % |
| Precision | 67,99 % |
| Recall | 70,87 % |
| Parametros | 3,2 M |
| FLOPs | 8,7 B a 640 px |
| Latencia | 0,44 ms (2256 FPS), TensorRT bf16, RTX 4070 SUPER, solo red |

Comparativa dentro del zoo GC10-DET (todos con la receta DetectionBench; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 640 px, RF-DETR a 384/512/576 px segun variante; NMS no incluido para YOLO):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 | 0,53 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 | 1,73 |
| YOLOv8n (este modelo) | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 | 0,79 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 | 1,94 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,20 |

Resultados por clase de este checkpoint:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 32,63 | 13,23 |
| crescent_gap | 96,78 | 61,17 |
| inclusion | 40,45 | 9,81 |
| oil_spot | 47,72 | 21,42 |
| punching_hole | 90,23 | 49,13 |
| rolled_pit | 99,5 | 69,65 |
| silk_spot | 54,39 | 19,51 |
| waist_folding | 94,14 | 56,46 |
| water_spot | 87,65 | 57,78 |
| welding_line | 89,01 | 29,19 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 3,2 M de parametros y 640 px de entrada, la huella de pesos en FP32 esta por debajo de 20 MB y la del motor TensorRT bf16 es aun menor; la mayor parte del consumo proviene de las activaciones a 640 px y del batch elegido.
- GPU de referencia utilizada por el autor: RTX 4070 SUPER con TensorRT bf16, batch 1 (0,44 ms solo de red).
- Cabe con holgura en GPU de consumo: cualquier tarjeta con soporte CUDA y TensorRT (serie RTX 30/40/50) puede ejecutar la inferencia; el cuello de botella sera el preprocesado y el NMS, no la red.
- Opciones de despliegue: Ultralytics (PyTorch) y exportacion a TensorRT (formato usado para medir latencia). Tambien son viables exportaciones estandar de Ultralytics como ONNX; no se documentan formatos GGUF ni ejecucion en llama.cpp ni Ollama (no aplican a un detector YOLO).
- Latencia y throughput: 0,44 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER, lo que corresponde a 2256 FPS declarados (solo red, sin NMS). El autor advierte que la precision se midio en PyTorch y no sobre el motor bf16.

## Comparativa con modelos similares

Alternativas de la misma tarea (deteccion de defectos en GC10-DET) y de la misma familia del zoo DetectionBench, segun los datos del autor:

| Modelo | mAP@50 | mAP@50-95 | Latencia (ms) | Parametros | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| YOLOv8n (este modelo) | 73,25 | 38,74 | 0,44 | 3,2 M | AGPL-3.0 | Hugging Face (dronefreak/gc10det-yolov8n) |
| YOLO26n | 74,25 | 38,31 | 0,53 | no disponible | no disponible | zoo DetectionBench |
| YOLO11n | 70,44 | 40,09 | 0,48 | no disponible | no disponible | zoo DetectionBench |
| RF-DETR Nano | 70,17 | 38,06 | 1,20 | no disponible | no disponible | zoo DetectionBench |
| YOLOv8s | 72,54 | 37,79 | 0,80 | no disponible | no disponible | zoo DetectionBench |
| RF-DETR Small | 76,07 | 42,51 | 1,64 | no disponible | no disponible | zoo DetectionBench |

Frente a YOLO26n, este checkpoint pierde 1,0 punto de mAP@50 pero es mas rapido (0,44 ms frente a 0,53 ms). Frente a RF-DETR Small, que obtiene el mejor mAP@50 (76,07) y mejor mAP@50-95 (42,51), YOLOv8n es aproximadamente 3,7 veces mas rapido. Frente a su hermano mayor YOLOv8s, YOLOv8n obtiene mejor mAP@50 y a una latencia casi la mitad.

## Limitaciones y advertencias

- Division no oficial: GC10-DET no define train/valid/test; la particion 80/10/10 la genera el autor con semilla, por lo que los resultados no son comparables a articulos que usen otra division.
- Conjunto de datos muy pequeno: 1.840 imagenes de entrenamiento y 2.300 totales repartidas en 10 clases, lo que hace las metricas sensibles a la particion concreta.
- Desbalanceo severo de clases: `silk_spot` representa el 24,8 % de todas las cajas, mientras que `crease` cuenta con solo 74 instancias (2,1 %); las metricas de clases raras deben leerse con cautela. `crease` (32,63 % mAP@50) e `inclusion` (40,45 %) son las clases con peor rendimiento.
- Imagenes dispersas: 1,55 instancias por imagen de media (mediana 1, maximo 11) y cajas grandes (mediana del 3,48 % del area de la imagen), por lo que el modelo no esta validado para escenas densas ni objetos pequenos.
- Dominio visual distinto: GC10-DET son imagenes industriales en escala de grises de linea de escaneo, no fotografia natural; los resultados no extrapolan a deteccion en escenas exteriores ni al contrario.
- Latencia declarada sin NMS: la cifra de 0,44 ms excluye la supresion no maxima, que anade coste en produccion.
- La precision se midio en PyTorch y no en el motor TensorRT bf16 objeto de la medicion de latencia.
- Licencia AGPL-3.0: impone copyleft en servicios en red en los terminos de la AGPL, algo a revisar en despliegues comerciales cerrados. El uso comercial esta permitido solo cumpliendo las condiciones de la licencia.
- Posibilidad de confundir defectos superficiales de morfologia parecida (`oil_spot` frente a `water_spot` o `silk_spot`), reflejada en la matriz de confusion publicada.
- Modelo de vision sin idioma ni contexto de texto: no admite prompts en lenguaje natural ni razonamiento.
- No hay datos publicados sobre cuantizacion, calibracion en INT8 ni sobre rendimiento en dispositivos CPU o de borde.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolov8n
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper del dataset GC10-DET (Lv et al., Sensors 2020): https://doi.org/10.3390/s20061562
