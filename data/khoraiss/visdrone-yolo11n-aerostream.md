# khoraiss/visdrone-yolo11n-aerostream

## Resumen

AeroStream-Vision es un modelo de deteccion de objetos basado en YOLO11n (la variante "nano" de la familia YOLO11 de Ultralytics), ajustado (fine-tuning) durante 50 epocas a resolucion de 960 px sobre el conjunto de datos VisDrone, orientado a imagen aerea captada por drones (UAV). Lo publica el usuario khoraiss bajo licencia MIT y esta pensado como pieza de un sistema propio llamado AeroStream-Vision, que combina streaming de video por UDP con teselado en rejilla y seguimiento multiobjeto mediante ByteTrack en escenarios con perdida de paquetes por rafagas.

El modelo es extremadamente ligero (5,3 MB de pesos) y esta disenado para inferencia en tiempo real en entornos con recursos limitados, como plataformas embebidas a bordo de un dron o estaciones de tierra. Su relevancia radica en la combinacion de un detector muy compacto con un pipeline de tolerancia a perdida de paquetes, un problema poco cubierto en la literatura de vision aerea.

No se dispone de informacion sobre idiomas soportados ni sobre arquitectura interna detallada mas alla de la propia de YOLO11n. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo recien publicado y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (red neuronal convolucional de deteccion en una etapa, familia Ultralytics YOLO11) |
| Parametros totales | no disponible (pesos de 5,3 MB en formato PyTorch) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se menciona el peso en `.pt`; no se documentan variantes INT8/FP16/GGUF) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, archivo `weights/visdrone_yolo11n.pt`) |

## Arquitectura y entrenamiento

El modelo es un YOLO11n, la variante mas pequena de la familia YOLO11 de Ultralytics. Se trata de un detector de objetos en una etapa con backbone y cabeza de deteccion propios de YOLO11, optimizado para bajo coste computacional. El ajuste se realizo durante 50 epocas a una resolucion de entrada de 960 px sobre el conjunto de datos VisDrone, un benchmark de deteccion en imagenes aereas captadas por drones con categorias como peatones, vehiculos, bicicletas y otros objetos vistos desde arriba.

No se documentan en la model card detalles sobre el numero de tokens, composicion exacta del dataset, tecnicas de aumento de datos, funcion de perdida ni si se aplico algun tipo de reentrenamiento adicional. Tampoco se especifica si el ajuste parte de pesos preentrenados en COCO o de otra inicializacion. La innovacion principal del proyecto no esta en la arquitectura del detector, sino en su integracion con un pipeline de streaming UDP con teselado 8x8, compresion JPEG q=75 y seguimiento ByteTrack bajo un modelo de perdida de paquetes Gilbert-Elliott con longitud de rafaga 4,0.

## Capacidades

- Deteccion de objetos en imagenes aereas (UAV) en tiempo real, con clases propias de VisDrone (peatones, vehiculos, bicicletas, etc.).
- Inferencia a resolucion 960 px, adecuada para objetos pequenos vistos desde gran altura.
- Integracion con ByteTrack para seguimiento multiobjeto (MOT) a partir de las detecciones.
- Tolerancia a perdida de paquetes en streaming UDP mediante mecanismos de ocultacion ("concealment") de fotogramas perdidos.
- Ejecucion en hardware modesto gracias al tamano reducido de los pesos (5,3 MB).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No se documentan capacidades de vision mas alla de la deteccion (no hay segmentacion, pose, clasificacion ni captioning).

## Casos de uso

- Vigilancia aerea con drones: el modelo detecta peatones y vehiculos en fotogramas de 960 px captados por la camara de un UAV, y su tamano de 5,3 MB permite ejecutarlo a bordo en placas embebidas con GPU integrada.
- Seguimiento multiobjeto en tiempo real: combinado con ByteTrack, mantiene identidades de objetos a lo largo de secuencias de video, util para conteo de trafico o analisis de flujos peatonales desde el aire.
- Streaming de video sobre redes inestables: el pipeline AeroStream-Vision transporta fotogramas por UDP en teselas 8x8 con JPEG q=75; el modelo sigue detectando objetos incluso con un 20 % de perdida de paquetes por rafagas (la tabla de la model card muestra 37,58 detecciones por fotograma con ocultacion "prev" frente a 37,87 sin perdida en la secuencia uav0000086).
- Busqueda y rescate: deteccion rapida de personas en imagenes aereas de zonas amplias, con la ventaja de que el modelo cabe en un dron de bajo coste y no requiere conexion a un servidor central.
- Monitorizacion de infraestructuras: inspeccion de carreteras, aparcamientos o zonas industriales desde dron, detectando vehiculos y peatones en tiempo real.
- Investigacion en vision aerea: punto de partida ligero para experimentar con VisDrone, teselado UDP y tecnicas de robustez frente a perdida de paquetes, con pesos de solo 5,3 MB faciles de reentrenar.
- Prototipado de sistemas de deteccion en el borde (edge): al ser un YOLO11n, se integra directamente con la libreria Ultralytics y se puede exportar a formatos como ONNX o TensorRT si el usuario lo necesita (aunque la model card no documenta exportaciones verificadas).

## Benchmarks y rendimiento

Metricas de validacion en la epoca 50 sobre VisDrone a `imgsz=960` (segun la model card):

| Metrica | Valor |
|---|---|
| mAP@50 | 41,76 % (0,4176) |
| mAP@50-95 | 24,52 % (0,2452) |
| Precision | 53,98 % (0,5398) |
| Recall | 40,17 % (0,4017) |
| Tamano de pesos | 5,3 MB |

Rendimiento del pipeline UDP + ByteTrack bajo perdida de paquetes (extracto de la model card, fase 3):

| Secuencia | Perdida | Ocultacion | Det/fotograma | IDs unicos | Vida media de pista (fotogramas) |
|---|---|---|---|---|---|
| uav0000086 | 0 % | zero | 37,87 | 170 | 103,3 |
| uav0000086 | 20 % | zero | 28,46 (-24,8 %) | 164 | 80,5 |
| uav0000086 | 20 % | prev | 37,58 | 181 | 96,3 |
| uav0000117 | 0 % | zero | 32,12 | 300 | 37,4 |
| uav0000117 | 20 % | zero | 22,46 (-30,1 %) | 318 | 24,6 (-34,2 %) |
| uav0000117 | 20 % | prev | 32,09 | 360 (+20 % ghosting) | 31,1 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano de los pesos (5,3 MB) y la resolucion de 960 px, es esperable un consumo muy bajo, pero no se documenta una cifra concreta.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en tiempo real en hardware modesto, incluido hardware embebido a bordo de un dron.
- Cabida en GPU de consumo: por el tamano de YOLO11n (5,3 MB), es razonable esperar que quepa en practicamente cualquier GPU de consumo, aunque no se aportan mediciones.
- Opciones de despliegue: la model card muestra uso con la libreria Ultralytics (`YOLO(weights)` y `model.predict(..., imgsz=960)`). No se documentan opciones como vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision). Tampoco se documentan exportaciones a ONNX, TensorRT u OpenVINO.
- Latencia y throughput: no disponibles. La model card no aporta FPS ni tiempos de inferencia medidos.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia cualitativa, el modelo pertenece a la categoria de detectores YOLO ligeros ajustados a VisDrone, donde existirian alternativas como YOLOv8n o YOLO11n preentrenados en COCO y ajustados a VisDrone, pero no se han encontrado metricas de esas alternativas en la informacion disponible para comparar de forma rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| khoraiss/visdrone-yolo11n-aerostream | no disponible (pesos 5,3 MB) | no aplica | mAP@50 41,76 %, mAP@50-95 24,52 % en VisDrone | MIT | Hugging Face |
| Alternativas YOLO ligeras en VisDrone | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste se realiza solo sobre VisDrone, por lo que el modelo puede degradarse fuera de la distribucion de imagenes aereas de dron (angulos, alturas, iluminacion o categorias distintas).
- Riesgo de alucinacion: como detector, el riesgo se traduce en falsos positivos y falsos negativos; la precision (53,98 %) y el recall (40,17 %) son moderados, lo que implica una tasa no despreciable de detecciones erroneas y objetos no detectados.
- Limitaciones de contexto o idioma: no aplica (modelo de vision). La resolucion de entrenamiento es 960 px; usar resoluciones muy distintas puede afectar al rendimiento.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero conviene revisar las condiciones de Ultralytics y de VisDrone por separado, ya que el modelo se apoya en la libreria Ultralytics y en un dataset con sus propias condiciones de uso.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, es de creacion muy reciente y no cuenta con validacion comunitaria. La model card no documenta cuantizacion, exportaciones ni latencias medidas. El pipeline UDP con ByteTrack muestra degradacion notable con un 20 % de perdida de paquetes sin ocultacion (hasta -30,1 % de detecciones por fotograma en uav0000117) y un aumento del 20 % de "ghosting" de IDs con ocultacion "prev", lo que debe tenerse en cuenta en despliegues reales.

## Enlaces

- Hugging Face: https://huggingface.co/khoraiss/visdrone-yolo11n-aerostream
- Repositorio del proyecto AeroStream-Vision: https://github.com/egemenkhorais/udp-object-realtime
- Dataset VisDrone: no se proporciona enlace directo en la informacion disponible
- Paper o blog del modelo: no disponible
