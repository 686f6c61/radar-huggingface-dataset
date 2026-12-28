# dronefreak/uavdt-yolov10x

## Resumen

uavdt-yolov10x es un detector de objetos YOLOv10x ajustado (fine-tuned) sobre el conjunto de datos UAVDT, orientado a la deteccion de vehiculos (coche, camion y autobus) en imagenes aereas capturadas desde drones. Lo publica el usuario dronefreak en Hugging Face como parte de su banco de pruebas DetectionBench, una comparativa homogenea de arquitecturas de deteccion entrenadas con la misma receta sobre UAVDT. Se basa en el modelo base Ultralytics/YOLOv10 y cuenta con 31.802.258 parametros (31,8 M), con un coste computacional de 439,8 GFLOPs a 1024 px.

El modelo resuelve el problema de la deteccion de objetos pequenos en escenarios aereos con fuerte desbalanceo de clases, un regimen dificil donde el objeto mediano ocupa solo el 0,14 % del area de la imagen. Es relevante ahora porque forma parte de una comparativa reproducible (misma receta y evaluacion) que permite situar a YOLOv10x frente a YOLOv8, YOLOv9, YOLO11, YOLO26 y RF-DETR en datos reales de vigilancia de trafico con drones. Su licencia es AGPL-3.0 y los datos UAVDT son solo para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10x (familia YOLO, detector de una sola etapa, basado en Ultralytics/YOLOv10) |
| Parametros totales | 31.802.258 (31,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; se evalua a 1024 px de resolucion) |
| Tipos de cuantizacion | no disponible (pesos en precision original .pt; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision, sin idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt, best.pt); el repo tambien declara safetensors |
| Resolucion de entrada | 1024 px (entrenamiento y evaluacion) |
| Coste computacional | 439,8 GFLOPs a 1024 px |
| Tarea | Object detection |
| Clases | car, truck, bus |

## Arquitectura y entrenamiento

Se trata de un detector monofasico de la familia YOLOv10, en su variante extra-large (x), reentrenado desde el modelo base Ultralytics/YOLOv10 sobre el dataset UAVDT. El ajuste se realizo con la receta de DetectionBench: 30 epocas con parada temprana a la 15, paciencia de 8, batch de 8, resolucion de 1024 px, optimizador AdamW con lr 0.0005 y semilla 0. La evaluacion se hizo con la funcion `val` de Ultralytics a conf 0.001 e IoU 0.7 en el split de test, con precision y recall calculados en la confianza de mejor F1.

Las innovaciones tecnicas destacables provienen de la arquitectura base YOLOv10 (deteccion consistente con doble asignacion y cabeza sin NMS), que reduce la latencia de posprocesado. El dataset UAVDT contiene aproximadamente 40,7 k imagenes etiquetadas derivadas de 50 secuencias de video, con fuerte solapamiento entre fotogramas consecutivos. El reparto de validacion se hizo por secuencia (no por fotograma) para evitar fuga de datos, pero la diversidad efectiva es mucho menor que la del recuento de imagenes. Las clases estan muy desbalanceadas: car supone el 94,6 % de las cajas anotadas, truck el 3,1 % y bus el 2,3 %. La densidad de instancias por imagen varia entre splits: 15,7 en train, 28,0 en validation y 22,7 en test.

## Capacidades

- Deteccion de objetos en imagenes aereas, orientada a vehiculos (coche, camion, autobus).
- Deteccion de objetos muy pequenos (la caja mediana cubre el 0,14 % del area de imagen; media 0,26 %).
- Inferencia sobre imagenes individuales a 1024 px de resolucion de entrada.
- Diseñado para vigilancia de trafico con drones (UAV) y analisis de secuencias de video aereo.
- Salida de cajas delimitadoras y clases mediante la API de Ultralytics (`model.predict`).
- No es un modelo de lenguaje: no dispone de generacion de texto, razonamiento simbolico, codigo, tool calling ni capacidades multiagente.
- No se documenta soporte multilingue ni capacidades multimodales mas alla de vision por objetos.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo puede procesar fotogramas capturados por un UAV para localizar y contar vehiculos en tiempo real o en postproceso, dado que el dataset UAVDT procede precisamente de secuencias de vigilancia aerea.
- Analisis de congestion viaria: sobre imagenes aereas a 1024 px, el detector identifica coches (la clase dominante y mejor aprendida) para estimar densidad de trafico por zona.
- Investigacion en deteccion de objetos pequenos: sirve como referencia reproducible para comparar arquitecturas en el regimen de objetos muy pequenos sobre datos aereos.
- Benchmarking de arquitecturas de deteccion: integrado en DetectionBench, permite comparar YOLOv10x frente a YOLOv8, YOLOv9, YOLO11, YOLO26 y RF-DETR con la misma receta y evaluacion.
- Prototipado de sistemas de aparcamiento inteligente basados en camaras elevadas, siempre con fines de investigacion o bajo cumplimiento del AGPL-3.0.
- Filtrado de escenas con camara fija elevada o de dron para analisis offline de flujo vehicular, al ser una alternativa ligera (31,8 M de parametros) desplegable con Ultralytics.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT (1024 px, Ultralytics `val`, conf 0.001, IoU 0.7):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 29,38 |
| mAP@50-95 (%) | 17,15 |
| Precision (%) | 37,29 |
| Recall (%) | 35,15 |
| Parametros | 31,8 M |
| FLOPs | 439,8 G @ 1024 px |

Resultados por clase en el test:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| car | 71,55 | 40,36 |
| truck | 9,64 | 5,92 |
| bus | 6,95 | 5,17 |

Comparativa con modelos del mismo zoo DetectionBench sobre UAVDT (mAP@50 / mAP@50-95 / latencia ms, TensorRT bf16 batch 1 en RTX 4070 SUPER):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 | 10,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | – |
| **YOLOv10x** | **29,38** | **17,15** | **37,29** | **35,15** | **–** |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 | – |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | – |

Nota: el autor indica que, por el regimen de objetos muy pequenos y el desbalanceo, los valores absolutos de mAP son bajos para todas las arquitecturas y deben leerse como comparativa relativa, no como detector de calidad productiva.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 31,8 M de parametros en precision FP32 (unos 127 MB de pesos) el modelo cabe con holgura en cualquier GPU de consumo, aunque el coste de FLOPs (439,8 G a 1024 px) condiciona el throughput.
- GPU recomendadas: el autor mide latencias con TensorRT bf16 en una RTX 4070 SUPER; GPU de gama alta como A100 o H100 no se han reportado.
- Cabe en GPU de consumo: si, incluida la serie RTX 4070 SUPER donde se midieron latencias del zoo; la latencia concreta de YOLOv10x no se proporciona (figura como "–").
- Opciones de despliegue: libreria Ultralytics (PyTorch, via `huggingface_hub.hf_hub_download` y `YOLO`); exportacion a TensorRT bf16 observada en las mediciones; no se documentan exportaciones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput: latencia de YOLOv10x no medida en la tabla del autor; modelos comparables del zoo muestran entre 0,83 ms (YOLOv8n) y 23,43 ms (YOLOv9e) en RTX 4070 SUPER a 1024 px (RF-DETR a 640 px).

## Comparativa con modelos similares

Comparativa en el split de test de UAVDT (mismo zoo DetectionBench):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Latencia (ms) |
|---|---|---:|---:|---|---:|
| uavdt-yolov10x (este) | 31,8 M | 29,38 | 17,15 | AGPL-3.0 | no disponible |
| YOLOv10m | no disponible | 30,12 | 17,33 | AGPL-3.0 (YOLOv10) | no disponible |
| YOLOv8x | no disponible | 30,47 | 17,66 | AGPL-3.0 (Ultralytics) | 11,71 |
| YOLO11x | no disponible | 31,05 | 18,31 | AGPL-3.0 (Ultralytics) | 10,01 |
| YOLO26x | no disponible | 32,65 | 19,22 | no disponible | 10,00 |
| RF-DETR Medium | no disponible | 33,28 | 20,54 | no disponible | 2,43 |

En esta comparativa, YOLOv10x no es el mejor de la familia en mAP@50: queda por debajo de YOLOv10m, YOLOv8x, YOLO11x, YOLO26x y RF-DETR Medium, aunque su resultado es cercano al de YOLOv10l y supera a YOLOv10s.

## Limitaciones y advertencias

- Fuerte desbalanceo de clases: car concentra el 94,6 % de las cajas; truck (3,1 %) y bus (2,3 %) son raras y el modelo rinde mucho peor en ellas (mAP@50 de 9,64 y 6,95 frente a 71,55 en car).
- Objetos muy pequenos: la caja mediana ocupa el 0,14 % del area de la imagen; los valores de mAP absolutos son bajos y deben interpretarse como comparativa relativa, no como calidad de produccion.
- Correlacion entre fotogramas: las ~40,7 k imagenes etiquetadas proceden de 50 secuencias de video, por lo que la diversidad efectiva es mucho menor de lo que sugiere el recuento.
- Densidad distinta por split (15,7 en train, 28,0 en validation, 22,7 en test): las metricas de validacion no predicen directamente las de test.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso comercial o en red; revisar antes de integrar en productos.
- Datos UAVDT solo para investigacion: se distribuyen "for research purpose only" sin permiso de redistribucion, por lo que el dataset no se replica en el repo; hay que obtenerlo de la fuente oficial y revisar sus terminos.
- Riesgo de alucinacion: en deteccion de objetos se traduce en falsos positivos y cajas inestables, especialmente en clases minoritarias; validar con datos propios antes de desplegar.
- No se documentan sesgos especificos por condiciones de iluminacion o geografia, pero el dataset proviene de un numero limitado de secuencias aereas.
- No es un modelo de lenguaje: no admite prompt textual, agentes ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov10x
- Dataset UAVDT (Hugging Face): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Demo banner: https://huggingface.co/dronefreak/uavdt-yolov10x/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/uavdt-yolov10x/resolve/main/assets/demo_banner_poster.jpg
