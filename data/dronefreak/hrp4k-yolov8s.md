# dronefreak/hrp4k-yolov8s

## Resumen

`dronefreak/hrp4k-yolov8s` es un ajuste fino (fine-tuning) del detector de objetos Ultralytics YOLOv8s, especializado en la detección de baches en carretera sobre imagenes de muy alta resolucion (4K, 3840x2160 px) en perspectiva de conduccion. Lo publica el usuario de Hugging Face `dronefreak` como parte de su zoo de modelos DetectionBench, todos entrenados y evaluados con la misma receta sobre el conjunto de datos HRP4K. El modelo tiene 11,2 millones de parametros y una sola clase detectable: `pothole`.

El interes practico radica en el escenario: deteccion de objetos pequeños (la mediana del bache mide unos 61 px de ancho en el fotograma nativo, un 0,05% del area) dentro de imagenes 4K con objetos en perspectiva muy anchos (la caja mediana es 2,9 veces mas ancha que alta). Es un caso de small object detection con entrada de alta resolucion, algo que la mayoria de detectores genericos no cubren bien con las resoluciones de inferencia habituales.

Se trata de un modelo especifico de vision por computador para inspeccion de infraestructuras viarias, no de un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso. Su relevancia para un desarrollador es como linea base cuantificada de la familia YOLOv8 frente a alternativas como RF-DETR o YOLO26 dentro del mismo benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (Ultralytics), red neuronal convolucional de una etapa para deteccion de objetos; backbone CSPDarknet y cabeza anchor-free |
| Parametros totales | 11.156.019 (11,2 M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; resolucion de entrada de entrenamiento y evaluacion: 1536 px) |
| Tipos de cuantizacion | no disponible (no declarados en la informacion proporcionada; el repo incluye `best.pt` en PyTorch) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (PyTorch/Ultralytics); el repositorio declara la etiqueta `safetensors` en los metadatos del Hub. Tamano del repo: 0,0 GB |

Datos adicionales de computo: 164,7 GFLOPs a 1536 px.

## Arquitectura y entrenamiento

Base `Ultralytics/YOLOv8` en la variante small (YOLOv8s), con 11,2 millones de parametros, ajustada para una unica clase (`pothole`). El pipeline de entrenamiento sigue la receta de DetectionBench: 150 epocas configuradas (parada anticipada a la epoca 108), paciencia 30, batch automatico, resolucion de 1536 px, optimizador AdamW con lr 0.001 y semilla 0.

El conjunto de entrenamiento efectivo es de 2.286 imagenes con 2.790 cajas, no las 4.203 imagenes que referencia el `train.json` oficial: el archivo liberado de HRP4K solo incluye 2.286. Las particiones de validacion y test estan completas, con 900 imagenes cada una. Los objetivos son dispersos (unas 1,2 cajas por imagen) y aproximadamente un tercio de las imagenes de cada particion no contienen ningun bache: 789 de 2.286 en entrenamiento, 300 de 900 en validacion y 300 de 900 en test. Todas las imagenes son de 3840x2160 px. El ajuste se realizo sobre una sola clase y sin innovaciones tecnicas adicionales declaradas (no hay decodificacion especulativa, atencion lineal ni mecanismos hibridos).

## Capacidades

- Deteccion de objetos de una sola clase: baches (`pothole`) en imagenes de carretera en perspectiva de conduccion.
- Deteccion de objetos pequenos en fotogramas 4K, donde la mediana del objetivo ocupa en torno al 0,05% del area de la imagen.
- Manejo de cajas muy anchas y poco altas (relacion mediana de anchura/altura de 2,9), coherente con la perspectiva de la superficie de la carretera.
- Compatible con el ecosistema Ultralytics: carga directa con `YOLO(...)`, `model.predict()`, renderizado de resultados con `show()`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generalista, audio, tool calling, function calling ni agentes multi-paso.
- Capacidades multilingues: no aplica.

## Casos de uso

- Inspeccion automatica de firmes con camara a bordo: procesar fotogramas de 4K con `best.pt` a 1536 px o superior para localizar baches en tiempo de analisis posterior al recorrido, aprovechando la resolucion de entrenamiento del modelo.
- Priorizacion de reparaciones municipales: pasar el modelo sobre el archivo de imagenes de carretera de un municipio y exportar las detecciones a un sistema de gestion de activos para ordenar baches por ubicacion y frecuencia de aparicion.
- Etiquetado asistido de nuevos conjuntos de datos: usar las detecciones con confianza alta como preetiquetas y corregirlas manualmente, reduciendo el coste de anotacion de baches en imagenes nuevas.
- Control de calidad en pipelines de vehiculos de inspeccion: integrar el detector en un flujo por lotes que marque fotogramas con posible dano para revision humana, aceptando la precision de 59,81% y el recall de 44,3% como umbrales de referencia para calibrar la confianza.
- Linea base de investigacion en small object detection: comparar resultados de nuevas arquitecturas frente a los valores publicados (mAP@50 47,59%) bajo la misma receta de DetectionBench y el mismo split de test de HRP4K.
- Prototipado con Ultralytics: desplegar rapidamente en un entorno con la libreria Ultralytics instalada para validar el modelo sobre imagenes propias de carretera antes de invertir en modelos mayores del zoo (RF-DETR, YOLO26).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de HRP4K, a 1536 px, con `val` de Ultralytics (confianza 0,001, IoU 0,7); precision y recall en el umbral de mejor F1. Estado de verificacion en el model-index: `verified: false` para todas las metricas.

| Metrica | Valor (%) |
|---|---:|
| mAP@50 (test split) | 47,59 |
| mAP@50-95 (test split) | 26,71 |
| Precision (test split) | 59,81 |
| Recall (test split) | 44,3 |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pothole | 47,59 | 26,71 |

Comparativa dentro del zoo de HRP4K publicado por el autor, misma receta de DetectionBench y mismo split de test:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Small | 56,04 | 31,54 | 62,01 | 55,48 |
| RF-DETR Medium | 55,66 | 31,81 | 64,25 | 51,9 |
| RF-DETR Nano | 52,06 | 28,62 | 62,03 | 47,88 |
| YOLO26m | 51,62 | 29,83 | 57,33 | 49,89 |
| YOLO26s | 48,65 | 27,16 | 60,04 | 46,91 |
| YOLOv8n | 48,58 | 26,24 | 58,0 | 46,58 |
| **YOLOv8s** | **47,59** | **26,71** | **59,81** | **44,3** |
| YOLOv8m | 47,26 | 26,77 | 59,56 | 44,52 |

Nota del autor: con solo 900 imagenes y 921 cajas en test, las diferencias de aproximadamente un punto de mAP estan dentro del ruido y deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, los 11,2 M de parametros del modelo implican un peso en memoria del orden de decenas de MB en precision completa; la memoria real de inferencia dependera de la resolucion de entrada (el entrenamiento y la evaluacion se hacen a 1536 px) y del framework.
- GPU recomendadas: no disponible; no hay datos de latencia ni throughput publicados para ninguna GPU concreta.
- Cabe en GPU de consumo: si, por tamano de parametros, aunque no hay mediciones declaradas. El coste dominante es la resolucion de entrada (imagenes 4K, evaluacion a 1536 px), no el numero de parametros.
- Opciones de despliegue: Ultralytics (libreria oficial, `pip install ultralytics`) con PyTorch mediante `best.pt` y `huggingface_hub.hf_hub_download`; conversiones a otros formatos (ONNX, TensorRT, OpenVINO, TFLite, GGUF) son posibles dentro del ecosistema Ultralytics pero no estan declaradas en la informacion disponible.
- Latencia y throughput estimados: no disponible. El autor solo declara 164,7 GFLOPs a 1536 px.

## Comparativa con modelos similares

Comparativa de los modelos del mismo zoo publicado por el autor sobre HRP4K (misma receta y mismo split de test). La licencia y los parametros exactos de los modelos de comparacion no estan disponibles en la informacion proporcionada; el modelo base de la familia YOLOv8 se distribuye bajo AGPL-3.0.

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Parametros | Licencia |
|---|---:|---:|---:|---:|---|---|
| hrp4k-yolov8s (este modelo) | 47,59 | 26,71 | 59,81 | 44,3 | 11,2 M | AGPL-3.0 |
| YOLOv8n (HRP4K) | 48,58 | 26,24 | 58,0 | 46,58 | no disponible | no disponible |
| YOLOv8m (HRP4K) | 47,26 | 26,77 | 59,56 | 44,52 | no disponible | no disponible |
| YOLO26s (HRP4K) | 48,65 | 27,16 | 60,04 | 46,91 | no disponible | no disponible |
| YOLO26m (HRP4K) | 51,62 | 29,83 | 57,33 | 49,89 | no disponible | no disponible |
| RF-DETR Nano (HRP4K) | 52,06 | 28,62 | 62,03 | 47,88 | no disponible | no disponible |
| RF-DETR Small (HRP4K) | 56,04 | 31,54 | 62,01 | 55,48 | no disponible | no disponible |
| RF-DETR Medium (HRP4K) | 55,66 | 31,81 | 64,25 | 51,9 | no disponible | no disponible |

En mAP@50 el modelo queda en la parte baja del zoo: RF-DETR Small supera en 8,45 puntos y YOLO26s en 1,06 puntos. En mAP@50-95 el modelo (26,71) esta por delante de YOLOv8n (26,24) y practicamente empatado con YOLOv8m (26,77), pero por detras de todas las variantes de RF-DETR (28,62 a 31,81) y de YOLO26 (27,16 y 29,83).

## Limitaciones y advertencias

- Conjunto de entrenamiento incompleto: el `train.json` oficial de HRP4K referencia 4.203 imagenes pero el archivo liberado solo contiene 2.286, con 2.790 cajas. El modelo se entreno con esa fraccion reducida.
- Una unica clase y objetivos dispersos: todas las cajas son `pothole` y hay aproximadamente 1,2 cajas por imagen. No detecta otros danos viales ni otros objetos.
- Tercios de imagenes vacias: 300 de 900 imagenes de test no contienen ningun bache, y cada falso positivo sobre una carretera limpia reduce directamente la precision. La precision declarada (59,81%) lo refleja.
- Objetivos muy pequenos: la mediana del bache mide unos 61 px en el fotograma nativo y el 5% mas pequeno esta por debajo de 16 px. A 640 px de entrada la mayoria de baches quedan reducidos a unos pocos pixeles y el rendimiento se degrada; los resultados publicados son a 1536 px.
- Cajas en perspectiva muy anchas (relacion mediana 2,9:1): la generalizacion a otras posiciones de camara, como aerea o montada en vehiculo con otro angulo, no ha sido evaluada.
- Split de test pequeno: 900 imagenes y 921 cajas; diferencias de en torno a un punto de mAP entre modelos son indistinguibles del ruido estadistico.
- Metricas no verificadas: todas las cifras del model-index llevan `verified: false`, es decir, son declaradas por el autor.
- Riesgo de alucinacion: en el contexto de un detector de objetos se traduce en falsos positivos sobre asfalto limpio y en cajas mal localizadas sobre baches pequenos; no hay datos de calibracion de confianza publicados.
- Licencia AGPL-3.0: es una licencia copyleft de red. El uso comercial de pago requiere una licencia de Ultralytics o el cumplimiento de las obligaciones AGPL (publicar el codigo del servicio derivado), algo que debe evaluarse antes de integrarlo en un producto propietario.
- Sin datos de cuantizacion ni de latencia: no hay informacion publicada para estimar el rendimiento en produccion ni para elegir un formato de despliegue optimizado.
- Sesgos conocidos: no disponibles; el autor no documenta analisis de sesgo geografico, climatico ni de tipo de asfalto.
- Idiomas: no aplica; es un modelo de vision. No se documenta el pais de origen de las imagenes del conjunto de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hrp4k-yolov8s
- Conjunto de datos HRP4K: https://huggingface.co/datasets/dronefreak/HRP4K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Modelo base: https://huggingface.co/Ultralytics/YOLOv8
- Articulo del conjunto de datos (Scientific Data, 2026, doi:10.1038/s41597-026-07317-w): no se proporciona URL directa en la informacion disponible
