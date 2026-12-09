# FishingROV/cascade_teacher_yolo_swin

## Resumen

Cascade Teacher Bundle es un paquete de inferencia en cascada publicado por FishingROV para la deteccion y clasificacion de vieiras (scallops) en imagenes y video submarino. No es un modelo unico, sino un ensemble de dos componentes: un detector de objetos de una sola clase basado en YOLO (denominado internamente "Chungus 1cls") y un clasificador de imagen SwinV2-B a resolucion 384, encadenados mediante un runner configurable que procesa video o carpetas de imagenes y emite salidas en formatos VIAME CSV y DIVE JSON.

El modelo resuelve un problema de vision por computador aplicada a pesca y acuicultura: localizar vieiras sobre el fondo marino captado por camaras de ROV y clasificar cada deteccion en categorias de interes (king, queen, dead y not_a_scallop, segun la configuracion por defecto). Esta orientado a flujos de trabajo de investigacion y monitorizacion, no a produccion comercial validada. El autor lo describe explicitamente como una salida de investigacion provisional, conservada publicamente por transparencia, y advierte de que no es la version actual del pipeline ni una herramienta validada de evaluacion de stock.

La relevancia actual del bundle es doble: por un lado, documenta un patron de arquitectura en cascada (deteccion seguida de clasificacion) reutilizable en otros dominios de imagen cientifica; por otro, su model card retira las metricas anteriores por estar medidas sobre conjuntos sesgados y remite a una F1 de aproximadamente el 50% en imagenes de test con fondo vacio incluido, lo que lo convierte en un caso instructivo sobre honestidad metodologica en modelos de vision aplicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada detector YOLO (1 clase) + clasificador SwinV2-B a 384 px |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (vision; etiquetas de clase en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (pickle) y TorchScript; el autor indica que las versiones nuevas son safetensors y ONNX |

## Arquitectura y entrenamiento

El bundle implementa una cascada de dos etapas. La primera etapa es un detector YOLO de una sola clase (pesos `chungus_1cls_best.pt`) que localiza candidatos sobre el fotograma completo a un tamano de inferencia configurable (por defecto 1280 px, reducible a 960 en hardware limitado) con un umbral de confianza por defecto de 0.1. La segunda etapa es un clasificador SwinV2-B a 384 px (`swinv2_384_best.pt`, variante "clean4") que asigna a cada recorte detectado una de las categorias configuradas (por defecto `king`, `queen`, `dead` y `not_a_scallop`). El runner aplica recortes por regiones izquierda y derecha, ROI vertical y fusion de detecciones mediante IoU configurable.

No se detallan en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento, ni si se emplearon tecnicas de RLHF o ajuste fino supervisado mas alla del entrenamiento estandar de deteccion y clasificacion. El autor reconoce que las cifras de evaluacion anteriores se midieron sobre conjuntos con pocos fotogramas de fondo vacio o sobre recortes y mosaicos no representativos de fotogramas completos de survey, y por ello las ha retirado. La innovacion destacable no es arquitectonica sino de ingenieria: un runner dirigido por configuracion JSON que permite ajustar umbrales, lotes, resolucion y muestreo de FPS sin tocar codigo, y que exporta a formatos estandar de anotacion cientifica (VIAME CSV, DIVE JSON).

## Capacidades

- Deteccion de objetos en imagenes y video submarino, con una unica clase generica de "objeto de interes" en la primera etapa.
- Clasificacion fine-grained de cada deteccion en categorias de vieira (king, queen, dead, not_a_scallop) mediante SwinV2-B.
- Procesamiento de video con muestreo configurable de fotogramas (`video.fps_sample`) y de carpetas de imagenes en formatos jpg, jpeg, png, bmp y webp.
- Inferencia por lotes con tamanos de lote independientes para detector y clasificador, ajustables por clase de hardware.
- Filtrado por regiones de interes (coordenadas x e y configurables) y fusion de detecciones por IoU.
- Umbrales de confianza por clase mediante `runtime.class_thresholds`.
- Exportacion a VIAME CSV y DIVE JSON, con atributos y resumen de ejecucion por corrida.
- Descarga automatica de pesos desde Hugging Face mediante `scripts/fetch_weights.sh`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Monitorizacion de poblaciones de vieiras en transectos de ROV: el bundle procesa video completo con muestreo de FPS configurable y genera detecciones georreferenciables en CSV VIAME, utiles para conteos preliminares que un biologo revisa manualmente.
- Anotacion asistida de datasets: las salidas en DIVE JSON pueden cargarse en la herramienta DIVE para que anotadores humanos corrijan y completen las propuestas del modelo, acelerando el etiquetado de nuevos surveys.
- Investigacion en vision submarina: sirve como linea base reproducible de una arquitectura en cascada detector-clasificador para comparar con pipelines propios, gracias a su configuracion JSON y a la separacion clara de etapas.
- Clasificacion de estado de captura: la etapa SwinV2 distingue individuos vivos (king, queen) de individuos muertos (`dead`), lo que permite estimaciones preliminares de mortalidad en fondos de cultivo.
- Filtrado de falsos positivos sobre fondo marino: la clase `not_a_scallop` y los umbrales por clase permiten descartar detecciones espurias antes de la revision humana, reduciendo carga de trabajo en lotes grandes.
- Despliegue en hardware modesto para pruebas de campo: con `yolo_batch=1`, `cls_batch=2-4` e `imgsz=960` el bundle puede ejecutarse en CPU o GPU de baja memoria, adecuado para prototipos embarcados en embarcaciones de investigacion.
- Docencia y formacion tecnica: el repositorio documenta scripts, dependencias y parametros de ajuste, lo que lo hace util como ejemplo practico de pipeline de inferencia en cascada con exportacion a formatos cientificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor ha retirado expresamente las cifras anteriores de la model card por considerarlas no representativas y remite a una F1 de aproximadamente el 50% en imagenes de test con fondo vacio incluido, sin desglose por clase ni por conjunto. No se dispone de datos de latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor ofrece recomendaciones por clase de hardware en funcion de los tamanos de lote del detector y del clasificador.
- CPU o GPU de baja memoria: `runtime.yolo_batch=1`, `runtime.cls_batch=2-4`, `runtime.imgsz=960` y reduccion de `video.fps_sample` si el throughput es bajo.
- GPU de gama media: `runtime.yolo_batch=1`, `runtime.cls_batch=8-16`, mantener `runtime.imgsz=1280` si la memoria lo permite.
- GPU de alta memoria: aumentar primero `runtime.cls_batch` y, opcionalmente, subir `runtime.yolo_batch` a 2 si la ejecucion es estable.
- GPU concretas recomendadas: no disponibles en la informacion; no se confirma compatibilidad con A100, H100 ni RTX 4090 de forma especifica.
- Cabe en GPU de consumo: si, segun las recomendaciones de lotes reducidos del autor, aunque no se detalla modelo concreto.
- Opciones de despliegue: scripts propios (`run_video.sh`, `run_images.sh`, `run_from_config.py`) sobre Python 3.11+, PyTorch, Ultralytics, timm, torchvision, OpenCV y Pillow; conversion y verificacion opcionales con el CLI `dive`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FishingROV Cascade Teacher (YOLO 1cls + SwinV2 384) | Cascada deteccion + clasificacion | no disponible | 384 px en clasificador, 1280 px por defecto en detector | AGPL-3.0 | Hugging Face (repo de 0.5 GB) |
| YOLOv8 / YOLO11 (Ultralytics) | Detector de objetos | no disponible | Resolucion configurable | AGPL-3.0 | Hugging Face y repositorio oficial |
| SwinV2-B (Microsoft) | Clasificador de imagen | no disponible | 256/384 px | MIT (pesos originales) | Hugging Face |

No se dispone de comparativas de rendimiento publicadas entre este bundle y alternativas de deteccion submarina en la informacion proporcionada. La comparacion anterior es estructural (componentes y licencias), no de metricas.

## Limitaciones y advertencias

- Salida de investigacion provisional: el autor la describe como no validada para evaluacion de stock ni como pipeline actual de FishingROV.
- Rendimiento limitado: F1 de aproximadamente 50% en imagenes de test con fondo vacio incluido, segun la referencia del autor; insuficiente para automatizacion sin revision humana.
- Metricas retiradas: las cifras anteriores se midieron sobre conjuntos con pocos fotogramas de fondo vacio o sobre recortes no representativos, por lo que no deben citarse.
- Riesgo de falsos positivos y negativos en fondos con baja visibilidad, oclusion o geometria de panel distinta de la calibrada.
- Requiere ajuste de ROI y regiones izquierda/derecha si se cambia de camara o de configuracion de panel.
- Los pesos `.pt` y TorchScript usan pickle de Python y pueden ejecutar codigo al cargarse: el autor recomienda cargarlos solo desde el repositorio oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y sobre el uso en red; revisar implicaciones antes de integrarlo en productos comerciales.
- No dispone de soporte multilingue, tool calling ni razonamiento; cualquier uso fuera de vision submarina requiere reentrenamiento.
- No se documentan sesgos demograficos, pero si sesgos de dominio: el modelo esta entrenado para un tipo de camara, profundidad y especie concretas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FishingROV/cascade_teacher_yolo_swin
- Pesos del detector (Chungus 1cls): https://huggingface.co/FishingROV/cascade_teacher_yolo_swin/resolve/main/weights/chungus_1cls_best.pt
- Pesos del clasificador (SwinV2 384): https://huggingface.co/FishingROV/cascade_teacher_yolo_swin/resolve/main/weights/swinv2_384_best.pt
- Sitio del proyecto FishingROV: https://fishingrov.com
- Ultralytics (framework del detector): https://github.com/ultralytics/ultralytics
- timm (framework del clasificador): https://github.com/huggingface/pytorch-image-models
- VIAME (formato de salida CSV): https://www.viametoolkit.org
- DIVE (formato de salida JSON y herramienta de anotacion): https://github.com/Kitware/dive
