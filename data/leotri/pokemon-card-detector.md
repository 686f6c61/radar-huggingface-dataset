# LeoTri/pokemon-card-detector

## Resumen

pokemon-card-detector es un modelo de deteccion de puntos clave (keypoint detection) especializado en localizar cartas Pokemon dentro de fotografias y devolver las cuatro esquinas de cada carta en orientacion vertical. Lo desarrolla LeoTri (Leopold Tripot) y se publica como un unico archivo ONNX de 11 MB en fp32 (3,4 MB en int8), pensado para ejecutarse en CPU con un coste de unos 25 ms por imagen en un solo hilo. Esta construido sobre YOLO11n-pose de Ultralytics, con entrada de 640 px y una sola clase.

El modelo resuelve un problema acotado dentro de un pipeline mayor de escaneo de cartas: dado un anuncio de segunda mano con una o varias cartas sobre una mesa, una mano o una funda, detectar cada carta y sus esquinas para alimentar despues un matcher, un verificador y un lector de numero de carta. Es un modelo destilado del detector QuadDet de CardCorpus (el "teacher"), del que hereda los fallos pero del que gana velocidad: aproximadamente 5 veces mas rapido en un hilo de CPU (24,8 ms frente a 131,5 ms) con una precision superior y una recall ligeramente inferior.

Su relevancia es doble. Por un lado, demuestra que la destilacion de un detector grande a un YOLO11n-pose de 640 px permite mantener una calidad casi equivalente en una tarea geometrica concreta, con un modelo que cabe en cualquier dispositivo. Por otro, publica junto al modelo un conjunto de fotos etiquetadas y un protocolo de evaluacion con intervalos de confianza, algo poco habitual en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n-pose (Ultralytics), detector de cajas y puntos clave, destilado de CardCorpus QuadDet |
| Parametros totales | no disponible (pesos fp32 de 11,0 MB; int8 de 3,4 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640x640) |
| Tipos de cuantizacion | fp32 y int8 (QDQ estatico) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (card-detector-640-fp32.onnx, card-detector-640-int8.onnx) |

## Arquitectura y entrenamiento

La arquitectura es una YOLO11n-pose con entrada de 1x3x640x640 en float32 RGB normalizado a [0, 1] y letterbox con gris 114. La salida `output0` tiene forma 1x17xN: para cada deteccion devuelve la caja (cx, cy, w, h), la puntuacion y cuatro puntos clave (x, y, visibilidad) correspondientes a las esquinas superior izquierda, superior derecha, inferior derecha e inferior izquierda de la carta en orientacion vertical. El grafo no incluye NMS; el autor recomienda aplicarlo con IoU 0,6. Hay una sola clase (carta).

El entrenamiento combina cajas del modelo teacher (QuadDet de CardCorpus) sobre fotos de eBay, slabs y anuncios clasificados, con cajas revisadas por humanos en anuncios clasificados y escenas sinteticas de cartas como calentamiento. Se reservaron para test y validacion las fotos de anuncios clasificados y todo el conjunto `slabs` (762 fotos, segundo protocolo). El umbral de confianza se selecciono sobre una particion de validacion separada: 0,525 para fp32 y 0,625 para int8. La receta de entrenamiento esta en el directorio `training/` del repositorio de GitHub.

## Capacidades

- Deteccion de cartas Pokemon en fotografias de anuncios (manos, mesas, binders, slabs, fundas).
- Localizacion de las cuatro esquinas de cada carta con orientacion vertical.
- Prediccion de visibilidad por punto clave.
- Deteccion multi-carta en una misma imagen (la salida admite N detecciones).
- Inferencia en CPU: 24,8 ms en un hilo con fp32 y 19,2 ms con int8 en cuatro hilos.
- Exportacion a ONNX con dos variantes de cuantizacion listas para produccion.
- No soporta tool calling, agentes, texto, vision general ni audio; es un detector geometrico de una sola clase.

## Casos de uso

- Digitalizacion de colecciones: dado un lote de fotos de anuncios, el modelo extrae las esquinas de cada carta y las rectifica a una vista frontal para alimentar un matcher de identificacion de carta (el pipeline CardCorpus reporta 95,5 % de top-1 con estas cajas).
- Tasacion automatica de lotes en marketplaces: procesar las fotos de un anuncio, detectar cuantas cartas contiene y pasarlas a un lector de numero de carta permite estimar el valor del lote sin intervencion manual.
- Preprocesado en apps moviles de escaneo: los 3,4 MB del modelo int8 y su latencia en CPU lo hacen viable en un telefono o en un servidor modesto para recortar y enderezar cartas antes de una busqueda.
- Control de calidad en inventarios: verificar que una foto contiene exactamente las cartas esperadas de un pedido comparando el numero de detecciones con el manifiesto.
- Etiquetado asistido de datasets: usar el modelo como preanotador para generar cajas y esquinas que un humano revisa, reduciendo el coste de construir nuevos conjuntos de fotos de cartas.
- Investigacion en destilacion: servir como caso de estudio reproducible de destilacion de un detector grande a un YOLO11n-pose con evaluacion estadistica (intervalos de confianza al 95 %), util para quienes trabajan en modelos de vision de bajo coste.

## Benchmarks y rendimiento

Evaluacion sobre fotos de anuncios clasificados reservadas, con cajas revisadas por humanos (239 fotos, 291 cartas). El umbral se eligio en una particion de validacion separada.

| Modelo | Precision | Recall (todas las cartas) | Error de esquina (px, lado largo 1600) | ms CPU, 1 hilo |
|---|---|---|---|---|
| Teacher (QuadDet) | 0,898 | 0,901 | referencia | 131,5 |
| Este modelo, fp32 | 0,963 | 0,882 | 31,4 | 24,8 |
| Este modelo, int8 | 0,959 | 0,873 | 31,2 | 36,8 (19,2 con 4 hilos; fp32 con 4 hilos: 21,0) |

Evaluacion de extremo a extremo con el pipeline completo de CardCorpus (matcher, selector, verificador y lector de numero) alimentado con estas cajas en lugar de las del teacher: top-1 de identificacion de carta 95,5 % frente a 97,3 % con el teacher, diferencia de -1,7 puntos con intervalo de confianza al 95 % de [-4,7, +1,0].

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, el modelo ocupa menos de 1 GB en fp32 (11 MB de pesos mas activaciones de una sola imagen de 640x640).
- GPU recomendadas: cualquier GPU moderna sirve; no hay datos publicados de latencia en GPU. En CPU es donde el autor ha medido el rendimiento.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU: el modelo int8 de 3,4 MB esta pensado para CPU.
- Opciones de despliegue: ONNX Runtime (probado por el autor con `onnxruntime`), y por tanto cualquier runtime compatible con ONNX. El ejemplo `example.py` usa `onnxruntime`, `opencv-python` y `numpy`.
- Latencia y throughput: 24,8 ms por imagen en un hilo de CPU con fp32; 19,2 ms con int8 en cuatro hilos. El NMS debe aplicarse fuera del grafo (IoU 0,6).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Tarea | Precision / recall | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pokemon-card-detector (este) | 11,0 MB fp32 / 3,4 MB int8 | Deteccion de esquinas de cartas Pokemon | 0,963 / 0,882 | AGPL-3.0 | ONNX en Hugging Face |
| CardCorpus QuadDet (teacher) | no disponible | Deteccion de cuadrilateros de cartas | 0,898 / 0,901 | codigo Apache-2.0; matcher bajo licencia DINOv3 | Servicio CardCorpus |
| YOLO11n-pose (Ultralytics, base) | no disponible | Pose/keypoints genericos | no disponible para esta tarea | AGPL-3.0 | Ultralytics |

No se han identificado otros detectores de cartas Pokemon publicados con los que comparar directamente en la informacion disponible.

## Limitaciones y advertencias

- Entrenado solo con fotos de cartas en anuncios (manos, mesas, binders, slabs, fundas); no probado en video, en cartas sobre un escaner ni en cartas que no sean Pokemon.
- Hereda los fallos del teacher QuadDet: las cartas que el teacher no detecta tampoco las detecta este modelo.
- Una sola clase: no distingue de forma fiable una carta de un reverso, de una caja o de una impresion en abanico; la revision humana marca esos contornos como `not_card`.
- El conjunto de test es pequeno (239 fotos, 291 cartas) y las referencias de eBay y slabs son cajas del teacher, no humanas, lo que introduce incertidumbre en la evaluacion.
- Licencia AGPL-3.0 derivada de los pesos de Ultralytics YOLO11 pose: quien ofrezca el modelo como servicio en red debe ofrecer el codigo fuente correspondiente bajo la misma licencia. El codigo del repositorio de GitHub es Apache-2.0.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si en falsos positivos geometricos: el modelo puede proponer contornos que no son cartas, especialmente con objetos rectangulares.
- Sin datos publicados sobre sesgos por tipo de foto, iluminacion o calidad de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeoTri/pokemon-card-detector
- Dataset de fotos: https://huggingface.co/datasets/LeoTri/pokemon-card-photos
- Codigo y resultados completos: https://github.com/LeopoldTr/pokemon-card-scan
- Seccion de caveats y alternativas: https://github.com/LeopoldTr/pokemon-card-scan#why-this-one
- CardCorpus (teacher): https://pokemon.cardcorpus.com
- Ultralytics YOLO: https://github.com/ultralytics/ultralytics
- TCGdex (identificadores de carta): https://tcgdex.dev
