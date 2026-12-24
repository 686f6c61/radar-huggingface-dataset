# khoraiss/visdrone-yolo11n-aerostream

## Resumen
AeroStream-Vision es un detector de objetos YOLO11n (variante "nano" de Ultralytics) ajustado durante 50 epocas a resolucion 960 px sobre el dataset aereo VisDrone, orientado a deteccion en imagenes capturadas desde drones (UAV). Lo publica el usuario khoraiss dentro del proyecto de codigo abierto `udp-object-realtime`, un pipeline de streaming de video por UDP con mosaico en rejilla y seguimiento multiobjeto mediante ByteTrack bajo perdida de paquetes en rafagas (modelo de Gilbert-Elliott).

El modelo pesa 5,3 MB y esta pensado para inferencia en tiempo real en entornos con recursos limitados o en el borde de la red, donde el cuello de botella no es solo la precision sino la latencia de transporte. Su valor practico es doble: por un lado ofrece pesos entrenados especificamente para perspectiva cenital (donde los objetos son pequenos y densos), y por otro viene acompanado de un benchmark de seguimiento multiobjeto con perdida de paquetes del 20 %, algo poco habitual en repositorios de deteccion.

La relevancia actual radica en la combinacion de tres factores: arquitectura YOLO11n muy ligera, licencia MIT sin restricciones comerciales y metricas de validacion y de pipeline publicadas junto a los pesos. Es un modelo de nicho, con 86 descargas y sin likes en el momento de redactar la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (familia Ultralytics YOLO11, variante nano, red convolucional de una etapa) |
| Parametros totales | no disponible (el autor solo indica 5,3 MB de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en `.pt`, sin variantes INT8/FP16 documentadas) |
| Idiomas soportados | no aplica (vision por computador) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` de Ultralytics (`weights/visdrone_yolo11n.pt`), 5,3 MB |

## Arquitectura y entrenamiento
El modelo se basa en YOLO11n, la variante nano de la familia YOLO11 de Ultralytics, un detector de una etapa con backbone convolucional y cabeza de prediccion densa. Se ha ajustado (fine-tuning) durante 50 epocas a `imgsz=960`, resolucion mayor que la habitual (640 px) para mitigar el problema clasico de VisDrone, donde los objetos son muy pequenos respecto al marco. No se indica si el ajuste partio de pesos preentrenados en COCO ni se detalla la composicion exacta del split de VisDrone empleado.

El dataset de entrenamiento es VisDrone, un corpus de imagenes aereas capturadas por UAV con clases como peatones, vehiculos, bicicletas y furgonetas. No se documenta el numero de tokens ni epochs de preentrenamiento porque no es un modelo de lenguaje; tampoco se menciona uso de tecnicas como RLHF, DPO o decodificacion especulativa, que no aplican. La innovacion principal no esta en la arquitectura sino en el ecosistema publicado: el modelo se evalua integrado en un pipeline de streaming UDP con mosaico 8x8, compresion JPEG (calidad 75) y seguimiento ByteTrack, con un modelo de perdida de paquetes Gilbert-Elliott (`burst_length=4.0`) y dos estrategias de ocultacion de tramas perdidas (`zero` y `prev`).

## Capacidades
- Deteccion de objetos en imagenes aereas/cenitales de drones con YOLO11n a 960 px.
- Clasificacion y localizacion de bounding boxes para las clases de VisDrone (personas, vehiculos, bicicletas, etc.).
- Integracion directa con la libreria Ultralytics (`YOLO(weights).predict(...)`).
- Compatible con seguimiento multiobjeto mediante ByteTrack en el pipeline AeroStream-Vision (no es una capacidad intrinseca del peso, sino del proyecto).
- Inferencia en tiempo real sobre frames transmitidos por UDP con rejilla de mosaico 8x8 y compresion JPEG.
- Tolerancia razonada a perdida de paquetes del 20 % en rafagas, mediante ocultacion `prev` o `zero` (ver benchmark).
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling ni agentes.
- No dispone de modo thinking, audio ni capacidades multimodales mas alla de la vision.

## Casos de uso
- Vigilancia aerea en tiempo real desde drones: el modelo detecta peatones y vehiculos en fotogramas cenitales a 960 px, y su tamano de 5,3 MB permite ejecutarlo a bordo de un UAV o en un nodo intermedio sin GPU de datacenter.
- Seguimiento multiobjeto en flotas de drones: combinado con ByteTrack (como hace el proyecto AeroStream-Vision), se obtienen trazas estables de vehiculos y personas con vida media de 96-103 fotogramas incluso con 20 % de perdida de paquetes usando ocultacion `prev`.
- Monitorizacion de trafico urbano desde aeronaves no tripuladas: las clases de VisDrone cubren coches, motos, autobuses y camiones, suficientes para conteo y densidad de trafico en imagenes aereas.
- Aplicaciones de busqueda y rescate: deteccion de personas en terreno abierto desde dron con resolucion 960 px, donde objetos de pocos pixeles siguen siendo detectables.
- Gestion de aparcamientos y logistica en recintos al aire libre: deteccion de vehiculos y furgonetas en imagenes cenitales para estimar ocupacion o controlar accesos.
- Streaming de video en redes inalambricas degradadas: el benchmark UDP con Gilbert-Elliott y ocultacion `prev` demuestra que el pipeline aguanta 20 % de perdida de paquetes manteniendo 37,58 detecciones por fotograma frente a 37,87 en condiciones ideales.
- Prototipado rapido con Ultralytics: carga en una linea con `hf_hub_download` y `YOLO(...)`; adecuado para validar ideas de deteccion aerea antes de invertir en modelos mayores.
- Analisis forense de grabaciones de dron: procesado offline de fotogramas exportados con `imgsz=960` para inventariar objetos en escenas aereas.

## Benchmarks y rendimiento
Metricas de validacion publicadas por el autor (epoch 50, VisDrone, `imgsz=960`):

| Metrica | Valor |
|---|---|
| mAP@50 | 41,76 % (0,4176) |
| mAP@50-95 | 24,52 % (0,2452) |
| Precision | 53,98 % (0,5398) |
| Recall | 40,17 % (0,4017) |
| Tamano de pesos | 5,3 MB |

Benchmark de seguimiento multiobjeto UDP (rejilla 8x8, JPEG q=75, 960 px, Gilbert-Elliott `burst_length=4.0`, ByteTrack):

| Secuencia | Perdida | Ocultacion | Det/frame | IDs unicos | Vida media de traza (frames) |
|---|---|---|---|---|---|
| `uav0000086` | 0 % | `zero` | 37,87 | 170 | 103,3 |
| `uav0000086` | 20 % | `zero` | 28,46 (-24,8 %) | 164 | 80,5 |
| `uav0000086` | 20 % | `prev` | 37,58 | 181 | 96,3 |
| `uav0000117` | 0 % | `zero` | 32,12 | 300 | 37,4 |
| `uav0000117` | 20 % | `zero` | 22,46 (-30,1 %) | 318 | 24,6 (-34,2 %) |
| `uav0000117` | 20 % | `prev` | 32,09 | 360 (+20 % ghosting) | 31,1 |

No se han publicado resultados de benchmarks comparativos frente a otros detectores (YOLOv8n, YOLO11s, RT-DETR, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; como referencia, un YOLO11n de 5,3 MB en `.pt` suele requerir menos de 1 GB en FP16 a `imgsz=960`, pero el autor no publica cifras.
- GPU recomendadas: no disponibles. El proyecto esta orientado a streaming UDP y uso en tiempo real, lo que sugiere despliegue en GPU consumer o en el borde, pero no hay lista concreta.
- Cabe en GPU consumer: previsiblemente si (modelo de 5,3 MB), aunque no hay confirmacion del autor.
- Opciones de despliegue: Ultralytics (`YOLO`), `huggingface_hub` para descarga; no se documentan exportaciones a ONNX, TensorRT ni formatos GGUF.
- Latencia y throughput: no disponibles de forma directa; el benchmark UDP reporta detecciones por fotograma, no milisegundos ni FPS.
- Verificacion de integridad: el repositorio incluye `SHA256SUMS.txt` para validar los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `khoraiss/visdrone-yolo11n-aerostream` | no disponible (5,3 MB de pesos) | 960 px | mAP@50 41,76 %, mAP@50-95 24,52 % | MIT | Hugging Face |
| YOLO11n (Ultralytics, COCO) | ~2,6 M (dato de referencia del autor original) | configurable | no evaluado en VisDrone en esta ficha | AGPL-3.0 / comercial | Ultralytics |
| YOLOv8n (Ultralytics) | ~3,2 M (dato de referencia del autor original) | configurable | no disponible en esta ficha | AGPL-3.0 / comercial | Ultralytics |
| `khoraiss/tinyplc-z1b-onnx` (mismo autor) | no disponible | no aplica (audio) | no disponible | [no indicada en esta ficha] | Hugging Face |

Nota: la fila de YOLO11n y YOLOv8n se incluye por su relacion arquitectonica con el modelo de esta ficha; los datos de parametros provienen de la documentacion publica de Ultralytics y no de la model card, y no se ha comparado su rendimiento en VisDrone.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados por el autor; VisDrone tiene una distribucion geografica y de escenarios particular (drones civiles en entornos mayoritariamente asiaticos), por lo que el rendimiento puede caer fuera de ese dominio.
- Riesgo de alucinacion: los detectores de una etapa pueden producir falsos positivos en texturas aereas complejas (arboles, sombras, coerccion); con precision 53,98 % y recall 40,17 %, la tasa de falsos positivos y negativos es significativa.
- Limitacion de idioma / contexto: no aplica como modelo de lenguaje, pero el modelo no es multimodal y no genera descripciones; solo bounding boxes con clase y confianza.
- mAP@50-95 de 24,52 %: adecuado para prototipado y streaming de bajo coste, no para aplicaciones de seguridad critica sin validacion adicional.
- Licencia MIT: permite uso comercial y modificaciones, pero se recomienda revisar la licencia de Ultralytics subyacente al framework (AGPL-3.0 para la libreria, salvo licencia comercial) al integrar el modelo en productos.
- El benchmark UDP se limita a dos secuencias (`uav0000086`, `uav0000117`) y a un unico modelo de perdida (Gilbert-Elliott con `burst_length=4.0`); no generaliza a otras condiciones de red.
- La ocultacion `prev` incrementa un 20 % el numero de IDs unicos ("ghosting"), por lo que puede degradar la calidad del seguimiento en escenarios con trazas cercanas.
- Sin cuantizaciones publicadas (INT8/FP16/ONNX/TensorRT): el despliegue en hardware heterogeneo requiere exportacion manual.
- Repositorio muy reciente (creado el 2026-12-17) y con pocas descargas (86): no hay evidencia comunitaria de produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/khoraiss/visdrone-yolo11n-aerostream
- Repositorio del proyecto: https://github.com/egemenkhorais/udp-object-realtime
- Proyecto hermano (audio UDP): https://huggingface.co/khoraiss/tinyplc-z1b-onnx
- Demo de audio PLC: https://huggingface.co/spaces/khoraiss/tinyplc-audio-plc-demo
- Documentacion del benchmark (referenciada en la model card): `docs/phase3_findings.md` del repositorio
