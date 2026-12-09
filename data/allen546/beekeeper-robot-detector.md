# allen546/beekeeper-robot-detector

## Resumen

Beekeeper robot detector es un modelo de deteccion de objetos basado en Ultralytics YOLO11s, desarrollado por el usuario allen546 como componente del proyecto beekeeper, una herramienta de seguimiento de robots en retransmisiones de competiciones FIRST Tech Challenge. El modelo resuelve un problema muy concreto: localizar los cuatro robots de cada partida en el video de las camaras de retransmision oficiales de la temporada BIOBUZZ (2026-2027), para que el tracker del proyecto pueda seguir su posicion a lo largo del encuentro. Esta pensado exclusivamente para esa tarea y ese tipo de imagen.

Se trata de un detector de una sola clase ("robot") con entrada de 960 px, entrenado sobre 9.871 imagenes de entrenamiento y 1.006 de validacion extraidas de 234 clips de partidas de 13 sedes distintas. El modelo no es un LLM ni un modelo generativo: no procesa lenguaje, no admite tool calling y no tiene capacidades multilingues. Su relevancia es la de una pieza de infraestructura para analitica deportiva automatizada en el circuito FTC.

El repositorio tiene un tamano de 0,0 GB segun Hugging Face, con 0 descargas y 1 like en el momento de la consulta, lo que indica un modelo reciente y de nicho, publicado el 9 de diciembre de 2026. La licencia es AGPL-3.0, heredada de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11s (detector de objetos, una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch .pt; cuantizacion no documentada) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | .pt (PyTorch, fichero yolo_v3det.pt) |
| Resolucion de entrada | 960 px (imgsz=960) |
| Clases | 1 ("robot") |
| SHA-256 de los pesos | ba192d16f2c30adaf03af21f72e1e834dee794e29b00c4f2e070e448541373da |
| Libreria | ultralytics |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo es un YOLO11s de Ultralytics, una arquitectura de deteccion de objetos de una sola etapa con backbone convolucional y cabecera de prediccion de cajas y clases. La entrada se fija a 960 px, resolucion superior a la habitual de 640 px en YOLO, lo que tiene sentido porque los robots ocupan una fraccion pequena del fotograma en planos generales de camara de retransmision. La unica clase detectada es "robot".

El entrenamiento se realizo sobre 9.871 imagenes de entrenamiento y 1.006 de validacion, extraidas de 234 clips de partidas de 13 sedes (CNSHQ1 con 40 clips, CAONNYQ 28, CNSHQ2 23, AUWAQ 22, USWABAM2 22, USWABON1 19, USORRCM1 16, USRINKS 16, USCALAESS3 12, USCALAESS2 11, USMIWMM1 11, USOREUN 9, USMIWMM2 5). Las imagenes provienen de retransmisiones publicas de los eventos. Un dato critico: las etiquetas se generaron de forma automatica con un detector y tracker anteriores y **ninguna persona las reviso**, por lo que el conjunto de entrenamiento arrastra los sesgos y errores del modelo previo. Se reservaron cinco sedes para validacion externa: CAONMIQ, USWABAM1, USAZGLQ1, USIAMILKM1 y USMOKSSWM2. No se documenta el uso de RLHF, DPO ni tecnicas de refinamiento posteriores, algo que no aplica a un detector de objetos.

## Capacidades

- Deteccion de robots FTC en fotogramas de video de retransmision, con una unica clase de salida y cajas delimitadoras.
- Integracion con el tracker del proyecto beekeeper, que anade filtros de cajas y una mascara de campo sobre las detecciones crudas.
- Verificacion de integridad de los pesos mediante SHA-256 en el flujo de descarga de beekeeper.
- Inferencia directa con la libreria ultralytics mediante `YOLO("yolo_v3det.pt").predict(...)`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni procesamiento de lenguaje natural.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la deteccion de objetos.

## Casos de uso

- Seguimiento automatizado de partidas FTC: el detector alimenta al tracker de beekeeper para seguir a los cuatro robots de cada partida a lo largo de la retransmision, gracias a que trabaja sobre el mismo tipo de plano de camara fija que se uso en el entrenamiento.
- Analitica post-partido: extraer trayectorias y posiciones de los robots para generar estadisticas de movimiento, zonas de ocupacion del campo y patrones de juego a partir de los clips grabados.
- Generacion de datos de anotacion asistida: usar las detecciones como punto de partida para etiquetar nuevos clips de sedes no vistas, revisando manualmente las cajas antes de incorporarlas a un reentrenamiento.
- Prototipado rapido en robótica educativa: equipos de FTC pueden usar el modelo para experimentar con vision por computador sobre el video de sus propias partidas sin entrenar un detector desde cero.
- Monitorizacion en directo de retransmisiones: integrar el detector en un pipeline que procese el stream de un evento y marque la posicion de los robots en tiempo real, siempre que la latencia del pipeline completo sea aceptable.
- Investigacion sobre deteccion en dominios de camara fija: sirve como caso de estudio de un detector de una clase entrenado con etiquetas auto-generadas y validacion en sedes reservadas, util para medir el impacto del ruido en las etiquetas.
- Base para fine-tuning en otras competiciones de robotica: al ser un YOLO11s estandar, puede reentrenarse con el flujo habitual de Ultralytics sobre imagenes de otras ligas o temporadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la precision de deteccion por sede no se publica en esa pagina y remite a los ficheros de `docs/measurements/` del repositorio de beekeeper, que recogen resultados de tracking sobre unas pocas partidas, con el tamano de muestra indicado en cada fichero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un YOLO11s con entrada de 960 px, es un modelo ligero que en la practica cabe en GPU de consumo, pero no se aportan cifras oficiales.
- GPU recomendadas: no disponibles. Por el tamano de la arquitectura (YOLO11s), es esperable que funcione en GPU de consumo tipo RTX 3060 o superiores, aunque el autor no lo documenta.
- Cabe en GPU de consumo: previsiblemente si, dado que es un YOLO11s; sin confirmacion oficial en la model card.
- Opciones de despliegue: inferencia directa con la libreria `ultralytics` (PyTorch). No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros runtimes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beekeeper robot detector | YOLO11s | 1 (robot) | 960 px | AGPL-3.0 | Hugging Face, repo de 0,0 GB |
| YOLO11s preentrenado (Ultralytics) | YOLO11s | 80 (COCO) | configurable | AGPL-3.0 | Amplia, via Ultralytics |
| YOLOv8s preentrenado (Ultralytics) | YOLOv8s | 80 (COCO) | configurable | AGPL-3.0 | Amplia, via Ultralytics |

La comparacion con los pesos genericos de Ultralytics es la mas directa: mismo backbone y misma licencia, pero este modelo esta especializado en una unica clase de un dominio muy concreto (robots FTC en retransmision), a cambio de perder toda generalidad. No se dispone de datos de rendimiento comparativo entre este detector y los modelos COCO, por lo que no es posible cuantificar la mejora en su dominio.

## Limitaciones y advertencias

- Etiquetas de entrenamiento generadas automaticamente y no revisadas por una persona: el modelo hereda los errores y sesgos del detector y tracker previos usados para etiquetar.
- Un solo estilo de camara: camaras fijas de retransmision sobre el campo, entre 720p y 1080p. Las vistas desde la camara del propio robot quedan fuera de alcance.
- Robots parcialmente ocultos por personas, otros robots o elementos del campo suelen perderse o detectarse solo en parte; el tracker de beekeeper mitiga esto, pero el detector por si solo no.
- La precision por sede no se publica; las mediciones disponibles en beekeeper cubren solo unas pocas partidas.
- Sedes nuevas pueden diferir en iluminacion, angulo de camara y entorno del campo; hay que probar sobre material propio antes de confiar en el modelo.
- La salida cruda produce mas cajas falsas (personas, elementos del campo) que las que ve el tracker, que aplica sus propios filtros y mascara de campo.
- Licencia AGPL-3.0: el uso comercial o en servicios en red puede obligar a liberar el codigo derivado bajo los mismos terminos; conviene revisar las implicaciones antes de integrarlo en un producto.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allen546/beekeeper-robot-detector
- Repositorio del proyecto beekeeper: https://github.com/allen546/beekeeper
- Ultralytics (libreria y documentacion de YOLO): https://github.com/ultralytics/ultralytics
