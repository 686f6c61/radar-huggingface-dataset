# dronefreak/uavdt-yolo26n

## Resumen

uavdt-yolo26n es un detector de objetos de la familia YOLO26, en su variante nano (2,6 millones de parametros), afinado por el usuario dronefreak sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Benchmark) para deteccion de vehiculos en imagenes aereas captadas por drones. El modelo parte de los pesos preentrenados de Ultralytics/YOLO26 y se ha entrenado con el pipeline DetectionBench, que unifica receta de entrenamiento y evaluacion para todos los modelos del zoo publicado por el autor.

La relevancia de esta ficha radica en que documenta un regimen de deteccion particularmente dificil: objetos muy pequenos (la caja mediana ocupa solo el 0,14 % del area de la imagen), fuerte desequilibrio de clases (el 94,6 % de las anotaciones son coches) y fotogramas derivados de video con alta correlacion entre imagenes consecutivas. Los resultados publicados (mAP@50 de 28,88 % y mAP@50-95 de 16,79 % en el split de test a 1024 px) deben interpretarse como una comparativa relativa entre arquitecturas, no como un detector listo para produccion.

El modelo se distribuye en formato PyTorch (best.pt) bajo licencia AGPL-3.0, con 128 descargas y ningun "like" en el momento de redactar esta ficha. No es un modelo de lenguaje: no tiene contexto, no genera texto y no soporta tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | 2.523.962 (2,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos PyTorch; no se documentan variantes INT8/FP16/GGUF) |
| Idiomas soportados | no disponible (modelo de vision; las clases son car, truck, bus) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (best.pt); el repositorio incluye tambien confusion_matrix_normalized.png y assets de demo |
| Tamano del repositorio | 0,0 GB (según metadatos del Hub) |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Modelo base | Ultralytics/YOLO26 |
| Dataset de afinado | dronefreak/UAVDT |
| Coste computacional | 15,6 GFLOPs @ 1024 px |
| Resolucion de evaluacion | 1024 px |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa de la familia YOLO26, en su variante mas pequena (n), con 2,6 millones de parametros y 15,6 GFLOPs a 1024 px. La arquitectura concreta de YOLO26 (backbone, neck y cabeza) no se detalla en la informacion disponible; la model card solo indica que el modelo parte de Ultralytics/YOLO26 y que se ha afinado sobre UAVDT. No se documenta si se empleo decodificacion especulativa, atencion lineal ni otras innovaciones de la arquitectura base.

El entrenamiento se realizo durante 30 epocas con parada temprana en la epoca 14 (paciencia 8), batch automatico, resolucion de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. No se indica el numero de tokens ni la composicion detallada del dataset (al ser vision, la metrica relevante seria el numero de imagenes: aproximadamente 40,7 k imagenes etiquetadas procedentes de 50 secuencias de video). Tampoco se documenta el uso de RLHF/DPO, algo que no aplica a un detector. La evaluacion se realizo con la utilidad `val` de Ultralytics (confianza 0,001, IoU 0,7) sobre el split de test a 1024 px; precision y recall se reportan en el umbral de mejor F1.

## Capacidades

- Deteccion de objetos en imagenes aereas captadas por drones (UAV), en particular vehiculos.
- Tres clases anotadas: `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos (caja mediana de 0,14 % del area de imagen).
- Inferencia en imagenes individuales mediante `model.predict` de Ultralytics, con umbral de confianza configurable.
- Integracion con el ecosistema Ultralytics (entrenamiento, validacion, exportacion a otros formatos soportados por la libreria; la lista concreta de formatos exportados no se documenta).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No se documentan capacidades de vision-lenguaje, audio ni modo de razonamiento.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo detecta vehiculos en fotogramas de video aereo a 1024 px, adecuado para conteo aproximado de coches en escenas con objetos pequenos, siempre que se acepte el bajo mAP absoluto.
- Analisis de afluencia en vias urbanas: permite estimar densidad de `car` en secuencias de drone; la clase `car` alcanza mAP@50 de 70,95 %, muy superior a `truck` y `bus`, por lo que es el caso de uso mas realista.
- Prototipado de investigacion en deteccion de objetos pequenos: sirve como linea base reproducible (receta DetectionBench, semilla 0, 1024 px) para comparar arquitecturas en el regimen UAVDT.
- Benchmarking comparativo de detectores: el zoo del autor incluye YOLO26, YOLOv8, YOLOv9, YOLOv10, YOLO11 y RF-DETR evaluados con la misma receta, lo que permite usar este modelo como referencia nano en estudios comparativos.
- Sistemas de alerta temprana en infraestructuras: al ser un modelo de 2,6 M de parametros y 15,6 GFLOPs, puede desplegarse en hardware de borde (drones, Jetson) para inferencia en tiempo real a baja resolucion, aceptando la perdida de precision.
- Docencia y formacion en vision por computador: el repositorio incluye matriz de confusion normalizada y script de inicio rapido con `huggingface_hub` y Ultralytics, util para demostrar el flujo completo de afinado y evaluacion.
- Generacion de pseudoetiquetas para preentrenamiento: dado su bajo coste, puede usarse para etiquetar automaticamente grandes volumenes de imagenes aereas antes de un refinamiento supervisado, con revision humana obligatoria.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT (1024 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall en el mejor F1). Los valores no estan verificados (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@50 | 28,88 % |
| mAP@50-95 | 16,79 % |
| Precision | 33,14 % |
| Recall | 35,66 % |
| Parametros | 2,6 M |
| FLOPs | 15,6 G @ 1024 px |

Resultados por clase del mismo modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| car | 70,95 % | 39,58 % |
| truck | 4,58 % | 2,85 % |
| bus | 11,11 % | 7,96 % |

Comparativa dentro del zoo UAVDT del autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 |
| YOLO26n (este modelo) | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 2,6 M de parametros en FP32 ocupa aproximadamente 10 MB de pesos, por lo que el cuello de botella sera la activacion a 1024 px y no el almacenamiento de pesos.
- GPU recomendadas: no se especifican. Por tamano, cabria en cualquier GPU consumer moderna (RTX 3060, RTX 4090) y en aceleradores de borde tipo Jetson; no se documentan pruebas en A100/H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM a 1024 px; no se aportan mediciones concretas.
- Opciones de despliegue: Ultralytics (via `YOLO(...)` y `model.predict`), con descarga desde el Hub mediante `huggingface_hub`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO, TFLite ni integraciones con vLLM, llama.cpp, Ollama o TGI (estas ultimas no aplican a un detector).
- Latencia y throughput estimados: no disponibles. El coste computacional declarado es de 15,6 GFLOPs a 1024 px, pero no se publican tiempos por imagen ni FPS en ningun hardware.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo UAVDT (misma receta y evaluacion, split de test). Se incluyen el modelo nano de la generacion anterior (YOLO11n) y el detector RF-DETR Nano, que lidera en precision/recall:

| Modelo | Parametros | Contexto | mAP@50 | mAP@50-95 | Precision | Recall | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| uavdt-yolo26n (este) | 2,6 M | no aplica | 28,88 | 16,79 | 33,14 | 35,66 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLO11n (UAVDT) | no disponible | no aplica | 28,56 | 16,3 | 38,04 | 32,26 | AGPL-3.0 (Ultralytics) | zoo del autor |
| YOLOv8n (UAVDT) | no disponible | no aplica | 27,8 | 15,34 | 35,42 | 33,61 | AGPL-3.0 (Ultralytics) | zoo del autor |
| RF-DETR Nano (UAVDT) | no disponible | no aplica | 32,78 | 20,31 | 73,6 | 66,98 | no disponible | zoo del autor |
| YOLO26s (UAVDT) | no disponible | no aplica | 32,98 | 19,61 | 43,86 | 40,38 | AGPL-3.0 (Ultralytics) | zoo del autor |

Lectura: YOLO26n supera ligeramente a YOLO11n y YOLOv8n en mAP, pero queda por detras de todas las variantes mayores de YOLO26 y de RF-DETR Nano, que logra precision y recall mucho mas altos con un mAP@50-95 tambien superior.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son raras. El rendimiento en clases minoritarias es muy bajo (mAP@50 de 4,58 % en `truck` y 11,11 % en `bus`) y se mide sobre muy pocos ejemplos.
- Objetos muy pequenos: la caja mediana cubre solo el 0,14 % del area de la imagen (media 0,26 %), lo que situa el problema en un regimen dificil; los valores absolutos de mAP son bajos para todas las arquitecturas y deben leerse como comparativa relativa, no como calidad de produccion.
- Fotogramas derivados de video altamente correlacionados: las aproximadamente 40,7 k imagenes etiquetadas provienen de 50 secuencias de video, por lo que fotogramas consecutivos son casi duplicados. La diversidad efectiva es muy inferior al numero de imagenes. Las 50 secuencias de solo tracking de UAVDT no tienen etiquetas de deteccion y se excluyeron.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en validacion y 22,7 en test, porque los splits contienen secuencias distintas. Las metricas de validacion no predicen directamente las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion, por lo que el dataset no se replica en el Hub; debe obtenerse de la fuente oficial y revisar sus terminos antes de cualquier uso mas alla de la investigacion.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y sobre el uso en red; para uso comercial en producto propietario conviene revisar con asesoria legal o contactar con Ultralytics por licencia comercial.
- Riesgo de alucinacion: al ser un detector, el riesgo se traduce en falsos positivos y falsos negativos; con precision y recall en torno al 33-36 % en el global, la tasa de errores es alta.
- Sesgos conocidos: no se documentan sesgos geograficos, de iluminacion o de tipo de camara, pero el dataset proviene de un unico benchmark con condiciones acotadas, por lo que la generalizacion fuera de ese dominio no esta garantizada.
- Restricciones de contexto o idioma: no aplican; no es un modelo de lenguaje.
- Caveats para produccion: el autor advierte explicitamente que los numeros no representan un detector de calidad de produccion; ademas, los resultados de benchmark estan marcados como no verificados en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo26n
- Dataset UAVDT (dronefreak): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Articulo referenciado en tags (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Paper de UAVDT (Du et al., ECCV 2018): https://arxiv.org/abs/1804.07437 (referencia de la cita incluida en la model card; no se enlaza explicitamente en el texto original)
- Demo en video: https://huggingface.co/dronefreak/uavdt-yolo26n/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/uavdt-yolo26n/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion: https://huggingface.co/dronefreak/uavdt-yolo26n/blob/main/confusion_matrix_normalized.png
