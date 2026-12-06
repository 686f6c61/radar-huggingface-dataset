# FishingROV/cascade_teacher_yolo_swin

## Resumen

FishingROV Cascade Teacher Bundle es un paquete de inferencia para deteccion y clasificacion de vieiras (scallops) en imagenes y video submarino, desarrollado por el proyecto FishingROV. No es un modelo de lenguaje ni un transformer generativo: combina un detector de objetos YOLO de una sola clase (denominado "Chungus 1cls") con un clasificador de imagenes SwinV2-B a 384 px, organizados en una cascada deteccion-clasificacion. El repositorio incluye pesos, scripts de inferencia y configuracion para ejecutar el pipeline sobre video o carpetas de imagenes, con salida en formatos VIAME CSV y DIVE JSON.

El modelo resuelve un problema acotado de vision por computador en el dominio de la acuicultura y la pesca: localizar vieiras en el fondo marino captado por camaras de ROV y clasificarlas en categorias (king, queen, dead, not_a_scallop). La relevancia actual es limitada: el propio autor lo etiqueta como "provisional research output" y advierte que no es el pipeline vigente ni una herramienta validada de evaluacion de stock. La model card actualizada en diciembre de 2026 retira las metricas anteriores por considerarlas medidas sobre conjuntos poco representativos.

El bundle tiene un tamano de repositorio de 0,5 GB, se distribuye bajo licencia AGPL-3.0 y depende de la libreria Ultralytics. Los pesos se ofrecen en formato `.pt` (pickle de Python) y TorchScript, con la advertencia explicita de que solo deben cargarse desde el repositorio oficial, ya que el pickle puede ejecutar codigo al cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada detector YOLO (1 clase) + clasificador SwinV2-B a 384 px |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (vision; sin soporte linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch/pickle) y TorchScript |

## Arquitectura y entrenamiento

La arquitectura es una cascada de dos etapas. La primera etapa es un detector YOLO de una sola clase (etiquetado internamente como "Chungus 1cls") que localiza regiones candidatas de vieira en el fotograma completo. La segunda etapa es un clasificador de imagenes SwinV2-B con entrada a 384 px que asigna cada deteccion a una de las clases configuradas: king, queen, dead o not_a_scallop. El pipeline incluye logica de fusion de detecciones mediante umbral IoU (`runtime.merge_iou`), umbrales de confianza por clase (`runtime.class_thresholds`) y recorte de region de interes (`runtime.left_xmin`, `runtime.left_xmax`, `runtime.right_xmin`, `runtime.right_xmax`, `runtime.roi_ymin`, `runtime.roi_ymax`).

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de vision de este tipo). La model card menciona que las metricas anteriores fueron retiradas porque se midieron sobre conjuntos con pocos fotogramas de fondo vacio o sobre recortes y tiles que no reflejan fotogramas completos de sondeo. El autor indica que las versiones mas recientes de FishingROV usan exclusivamente safetensors y ONNX, lo que sugiere un cambio de formato en releases posteriores.

## Capacidades

- Deteccion de objetos en imagenes y video submarino, limitada a la clase vieira.
- Clasificacion de cada deteccion en cuatro categorias: king, queen, dead y not_a_scallop.
- Procesamiento de video con muestreo configurable de fotogramas (`video.fps_sample`).
- Procesamiento por lotes de carpetas de imagenes en formatos jpg, jpeg, png, bmp y webp.
- Salida en formatos VIAME CSV y DIVE JSON, con atributos y resumen de ejecucion.
- Conversion y verificacion opcionales mediante la CLI `dive` (se puede omitir con `--skip-convert`).
- Descarga automatica de pesos desde URLs de Hugging Face mediante `scripts/fetch_weights.sh`.
- Ajuste de umbrales de confianza por clase y de fusion de detecciones.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Anotacion asistida de sondeos submarinos: el pipeline genera propuestas de deteccion en VIAME CSV que un anotador humano revisa y corrige, reduciendo el tiempo de etiquetado manual en campanas de evaluacion de vieiras.
- Preprocesado para conteo exploratorio: sobre video de ROV, el detector localiza candidatos y el clasificador separa king, queen y dead, permitiendo un primer recuento por transecto antes de la validacion humana.
- Investigacion en vision submarina: sirve como linea base reproducible para experimentos de cascada deteccion-clasificacion en dominios de baja visibilidad y fondos marinos heterogeneos.
- Integracion en flujos DIVE: la salida DIVE JSON permite cargar resultados en la plataforma DIVE para revision colaborativa y anotacion posterior.
- Filtrado de falsos positivos en datasets existentes: el clasificador SwinV2 puede reetiquetar detecciones previas como not_a_scallop, depurando conjuntos de entrenamiento.
- Prototipado en estaciones de bajo consumo: con `runtime.yolo_batch=1`, `runtime.cls_batch` entre 2 y 4 e `imgsz` reducido a 960, el bundle puede ejecutarse en CPU o GPU de gama baja para pruebas de campo.
- Generacion de material docente: los scripts y la configuracion permiten demostrar un pipeline completo de vision por computador aplicado a pesca en cursos tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card retira explicitamente las cifras anteriores y remite a fishingrov.com, donde se indica una puntuacion de deteccion (F1) de aproximadamente la mitad sobre imagenes de test reservadas, incluyendo fondo vacio. No se ofrecen valores de MMLU, HumanEval, GSM8K ni equivalentes, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 0,5 GB y contiene los pesos del detector y del clasificador, por lo que la VRAM necesaria sera del orden de unos pocos GB segun el tamano de lote y `imgsz`.
- GPU recomendadas: no especificadas por el autor. La configuracion sugiere clases de hardware por memoria: GPU de gama baja (lotes pequenos, `imgsz` reducido), GPU de gama media (`cls_batch` 8-16, `imgsz` 1280) y GPU de alta memoria (aumentar `cls_batch` primero y `yolo_batch` a 2 si es estable).
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del bundle, aunque no hay cifras oficiales de VRAM.
- Opciones de despliegue: scripts propios sobre Ultralytics y timm (`run_video.sh`, `run_images.sh`, `run_from_config.py`); requiere Python 3.11+, numpy, torch, ultralytics, timm, torchvision, opencv-python, Pillow y pyyaml. La CLI `dive` es opcional.
- Latencia y throughput: no disponibles. El rendimiento dependera de `runtime.imgsz`, `yolo_batch`, `cls_batch` y `video.fps_sample`.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FishingROV cascade (YOLO 1cls + SwinV2-B 384) | Deteccion y clasificacion de vieiras en imagen submarina | no disponible | no aplica | AGPL-3.0 | Hugging Face |
| YOLOv8/YOLO11 estandar (Ultralytics) | Deteccion de objetos generica | no disponible | no aplica | AGPL-3.0 | Hugging Face / Ultralytics |
| SwinV2-B preentrenado (timm) | Clasificacion de imagenes generica | no disponible | no aplica | MIT (codigo) / licencia de pesos segun origen | Hugging Face / timm |

No se dispone de datos comparativos de rendimiento entre estos modelos en el dominio de vieiras submarinas. La comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo provisional de investigacion: el autor lo declara explicitamente como no validado y no vigente.
- Metricas retiradas: las cifras anteriores se midieron sobre conjuntos poco representativos; el F1 aproximado de 0,5 sobre test con fondo vacio es bajo para uso autonomo.
- Toda salida debe tratarse como propuesta sujeta a revision humana.
- Riesgo de alucinacion en sentido amplio: falsos positivos y clasificaciones erroneas en fondos marinos con poca visibilidad, oclusiones o geometrias de panel distintas a las de entrenamiento.
- Sesgo de dominio: entrenado para camaras y geometria de panel especificas; requiere ajustar `left_xmin`, `left_xmax`, `right_xmin`, `right_xmax`, `roi_ymin` y `roi_ymax` para otras configuraciones.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribucion; revisar compatibilidad antes de uso comercial.
- Seguridad de los pesos: los archivos `.pt` y TorchScript usan pickle de Python y pueden ejecutar codigo al cargarse; cargarlos unicamente desde el repositorio oficial. Las releases nuevas usan safetensors y ONNX.
- Idiomas: no aplica; el modelo no procesa texto.
- Dependencia de la CLI `dive` para conversion y verificacion; si no esta disponible, usar `--skip-convert`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FishingROV/cascade_teacher_yolo_swin
- Peso del detector (Chungus 1cls): https://huggingface.co/FishingROV/cascade_teacher_yolo_swin/resolve/main/weights/chungus_1cls_best.pt
- Peso del clasificador (SwinV2 384): https://huggingface.co/FishingROV/cascade_teacher_yolo_swin/resolve/main/weights/swinv2_384
- Sitio del proyecto: https://fishingrov.com
