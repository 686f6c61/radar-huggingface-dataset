# dronefreak/uavdt-yolo26x

## Resumen

`dronefreak/uavdt-yolo26x` es un detector de objetos YOLO26x (variante extra large de la familia YOLO26 de Ultralytics) afinado por el usuario dronefreak sobre el conjunto de datos UAVDT, orientado a deteccion de vehiculos en imagenes aereas capturadas por drones. El modelo resuelve el problema de detectar objetos muy pequenos (mediana de 0,14 % del area de la imagen) en escenas de trafico aereo con fuerte desequilibrio de clases: coches, camiones y autobuses.

El entrenamiento y la evaluacion se realizaron con el framework DetectionBench del autor, con una receta comun para todo un zoo de comparacion que incluye YOLO26, YOLO11, YOLOv10, YOLOv9, YOLOv8 y RF-DETR. El modelo tiene 59,0 M de parametros, 536,3 GFLOPs a 1024 px y una latencia de red de 10,00 ms (100 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER, sin incluir NMS.

Es relevante ahora porque ofrece una referencia reproducible y comparable de deteccion de objetos pequenos en dominio UAV, con resultados declarados de 32,65 % mAP@50 y 19,22 % mAP@50-95 en el split de test, y porque permite evaluar el techo practico de las arquitecturas YOLO actuales en un regimen de datos dificil. La licencia AGPL-3.0 y el uso exclusivamente investigador del dataset condicionan su aplicacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26x (detector de un solo estadio de la familia Ultralytics YOLO26) |
| Parametros totales | 58.921.290 (~59,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen a 1024 px) |
| Tipos de cuantizacion | No disponible (se menciona exportacion TensorRT bf16 en la medicion de latencia) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors en el repo de Hugging Face; `best.pt` (PyTorch) para Ultralytics |

## Arquitectura y entrenamiento

YOLO26x es un detector de objetos de un solo estadio de la familia YOLO26 de Ultralytics, con backbone y cuello convolucionales y cabeza de deteccion densa. El autor declara 59,0 M de parametros y 536,3 GFLOPs a 1024 px de resolucion de entrada. El modelo se obtiene por afinado (fine-tuning) del checkpoint base `Ultralytics/YOLO26`.

El ajuste se hizo con la receta de DetectionBench sobre UAVDT: 30 epocas con parada temprana en la epoca 11, paciencia 8, batch de 8, imagenes a 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. El conjunto etiquetado ronda las 40,7 k imagenes derivadas de 50 secuencias de video; las 50 secuencias solo de tracking de UAVDT, sin etiquetas de deteccion, quedan excluidas. El split de validacion se separa por secuencia (no por fotograma) para evitar fuga de informacion, aunque la correlacion entre fotogramas consecutivos reduce la diversidad efectiva. La evaluacion se realiza con la funcion `val` de Ultralytics a 1024 px, con confianza 0,001 e IoU 0,7; la latencia se midio con TensorRT bf16, batch 1, en una RTX 4070 SUPER, solo red y sin NMS. No se documentan etapas de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron (UAV), con tres clases: `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos: la caja mediana ocupa el 0,14 % del area de la imagen (media 0,26 %).
- Inferencia sobre imagenes estaticas a 1024 px mediante la API de Ultralytics (`model.predict`).
- Exportacion a TensorRT bf16 documentada para despliegue de baja latencia (red sin NMS: 10,00 ms, 100 FPS en RTX 4070 SUPER).
- Integracion con `huggingface_hub` para descarga del checkpoint `best.pt`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Seguimiento de trafico en carretera desde dron: el modelo detecta vehiculos en fotogramas aereos a 1024 px y puede alimentar un pipeline de conteo y clasificacion por clase (`car`, `truck`, `bus`) sobre secuencias de video.
- Monitorizacion de aparcamientos y zonas urbanas: al detectar coches con mAP@50 del 73,58 % en la clase `car`, es adecuado para estimar ocupacion en imagenes cenitales de alta resolucion.
- Analisis de infraestructuras viarias: permite inventariar vehiculos en corredores concretos y comparar densidad entre secuencias, siempre que se acepte el bajo rendimiento en clases minoritarias.
- Linea base de investigacion en deteccion de objetos pequenos: sirve como referencia reproducible frente a RF-DETR, YOLO11 y YOLOv8 bajo la misma receta DetectionBench.
- Prototipado de vigilancia aerea con requisitos de latencia estrictos: los 100 FPS de red en TensorRT bf16 permiten procesar video en tiempo real en GPU consumer, anadiendo el coste de NMS aparte.
- Evaluacion comparativa de arquitecturas en dominio UAV: el zoo publicado (27 modelos con la misma receta y split) facilita seleccionar variante segun compromiso entre mAP y latencia.
- Deteccion de vehiculos pesados en entornos controlados: aunque `truck` (8,0 % mAP@50) y `bus` (16,37 %) rinden mucho peor, el modelo puede usarse en escenarios con alta prevalencia de esas clases y revision humana posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el split de test de UAVDT, a 1024 px, con `val` de Ultralytics (conf 0,001, IoU 0,7):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 32,65 |
| mAP@50-95 (%) | 19,22 |
| Precision (%) | 41,85 |
| Recall (%) | 38,19 |
| Parametros | 59,0 M |
| FLOPs | 536,3 G @ 1024 px |
| Latencia | 10,00 ms (100 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS |

Resultados por clase (split de test):

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| car | 73,58 | 40,59 |
| truck | 8,00 | 5,17 |
| bus | 16,37 | 11,89 |

Comparativa dentro del zoo UAVDT del autor (misma receta, split de test; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, YOLO a 1024 px y RF-DETR a 640 px):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 |
| YOLO26x (este modelo) | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 | 10,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |

Precision y recall corresponden a la confianza de mejor F1 y siguen la convencion de cada framework; la exactitud se midio en PyTorch, no sobre el motor bf16. En este regimen YOLO26x rinde por debajo de modelos mas pequenos de la misma familia (YOLO26m, YOLO26s) y los RF-DETR muestran precision y recall sensiblemente mayores con latencias menores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Por tamano (59,0 M de parametros, unos 236 MB en fp32) el modelo cabe holgadamente en cualquier GPU con 4 GB o mas, aunque a 1024 px el coste de activaciones y batch es el factor dominante.
- GPU recomendadas: la medicion del autor usa una RTX 4070 SUPER con TensorRT bf16 (10,00 ms, 100 FPS sin NMS). GPUs de datacenter como A100 o H100 no estan documentadas.
- GPU consumer: si, cabe en GPUs consumer modernas; la referencia medida es RTX 4070 SUPER. No hay datos de otras consumer (RTX 4090, series 30 o 20).
- Opciones de despliegue: Ultralytics con PyTorch (flujo documentado en la model card: `YOLO(hf_hub_download(..., "best.pt"))`); exportacion TensorRT bf16 usada para medir latencia. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector).
- Latencia y throughput: 10,00 ms por imagen (100 FPS), batch 1, TensorRT bf16 en RTX 4070 SUPER, red unicamente; el coste de NMS no esta incluido.

## Comparativa con modelos similares

Comparativa con alternativas de la misma tarea evaluadas por el mismo autor sobre UAVDT (test split):

| Modelo | Parametros | Contexto / entrada | mAP@50 (%) | mAP@50-95 (%) | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| YOLO26x (este) | 59,0 M | imagen 1024 px | 32,65 | 19,22 | 10,00 | AGPL-3.0 | Hugging Face `dronefreak/uavdt-yolo26x` |
| YOLO26m | no disponible | imagen 1024 px | 33,43 | 19,56 | 4,03 | no disponible | Zoo DetectionBench |
| RF-DETR Medium | no disponible | imagen 640 px | 33,28 | 20,54 | 2,43 | no disponible | Zoo DetectionBench |
| YOLO26s | no disponible | imagen 1024 px | 32,98 | 19,61 | 1,79 | no disponible | Zoo DetectionBench |
| YOLO11x | no disponible | imagen 1024 px | 31,05 | 18,31 | 10,01 | no disponible | Zoo DetectionBench |
| YOLOv8x | no disponible | imagen 1024 px | 30,47 | 17,66 | 11,71 | no disponible | Zoo DetectionBench |

En resumen, YOLO26x obtiene el mejor mAP@50 de la familia YOLO26 respecto a YOLO26l, pero queda por detras de YOLO26s y YOLO26m y es el mas lento de esa familia; los RF-DETR ofrecen el mejor mAP@50-95 con mayor precision y recall a menor latencia.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son raras; el rendimiento en las clases minoritarias (8,0 % y 16,37 % mAP@50) se mide sobre muy pocos ejemplos.
- Objetos muy pequenos: la caja mediana cubre el 0,14 % del area de la imagen (media 0,26 %), por lo que el mAP absoluto es bajo en todas las arquitecturas; los numeros deben leerse como comparativa relativa, no como detector listo para produccion.
- Datos correlacionados: las ~40,7 k imagenes provienen de 50 secuencias de video, con fotogramas consecutivos casi duplicados; la diversidad efectiva es mucho menor que el recuento de imagenes.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en validacion y 22,7 en test; las metricas de validacion no predicen directamente las de test.
- Licencia AGPL-3.0: impone obligaciones de copyleft y de publicacion de fuente, lo que limita su uso comercial cerrado sin revision legal.
- Dataset solo para investigacion: UAVDT se distribuye "for research purpose only" y sin derecho de redistribucion; no se refleja en el Hub y debe obtenerse de la fuente oficial.
- Riesgo de alucinacion y sesgos: como detector clasico, puede producir falsos positivos y negativos, especialmente con objetos ocultos, desenfoque de movimiento o clases no representadas; no hay evaluacion de sesgos por geografia, hora del dia o tipo de escena.
- Sin evaluacion en produccion: no hay datos de robustez ante cambio de dominio, oclusion, condiciones meteorologicas ni series temporales largas; el rendimiento medido depende del split especifico de UAVDT.
- Resultados no verificados: las metricas son declaradas por el autor y marcadas como `verified: false` en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo26x
- Dataset UAVDT: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Paper referenciado (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Demo banner: https://huggingface.co/dronefreak/uavdt-yolo26x/resolve/main/assets/demo_banner.mp4
- Matriz de confusion: https://huggingface.co/dronefreak/uavdt-yolo26x/blob/main/confusion_matrix_normalized.png
