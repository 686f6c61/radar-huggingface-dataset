# Has1tas/yolo12s-aerial-vehicle-person

## Resumen

YOLO12s aerial vehicle and person detector es un modelo de deteccion de objetos basado en la arquitectura YOLOv12s de Ultralytics, ajustado para identificar vehiculos y personas en imagenes aereas capturadas por drones. Lo desarrolla el autor independiente Has1tas (publicado tambien bajo el alias 1at33) en el contexto de la competicion TEKNOFEST, un certamen turco de tecnologia aeronautica. El modelo resuelve el problema de la deteccion de blancos pequenos desde perspectiva cenital, un escenario donde los detectores genericos entrenados en imagenes terrestres rinden por debajo de lo esperado.

Se distribuye como un unico checkpoint de pesos en formato PyTorch (`.pt`) compatible con la libreria Ultralytics 8.4.38, con dos clases: persona y vehiculo. El checkpoint almacena metricas de validacion agregadas sobre el propio split del proyecto (mAP50 de 0,885 y mAP50-95 de 0,506), aunque no se ha publicado una evaluacion independiente. Su relevancia actual reside en que es un ejemplo de ajuste fino de YOLOv12 para dominio aereo con licencia AGPL-3.0, lo que permite inspeccionar y reutilizar el pipeline completo.

El modelo es de proposito especifico: no incluye clases de zonas de aterrizaje ni estimacion de movimiento, y su dataset de entrenamiento es privado y de tamano no documentado. Es, por tanto, una pieza de portafolio y competicion mas que un detector listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv12s (detector de una etapa, segun `yolov12s.yaml`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se publica checkpoint PyTorch `.pt`; no hay GGUF, ONNX ni TensorRT en el repo) |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas de clase estan en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (checkpoint Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv12s, un detector de objetos de una etapa de la familia YOLO mantenida por Ultralytics. El checkpoint embebido referencia el fichero de configuracion `yolov12s.yaml`, lo que confirma la variante "small" de la familia. No se dispone de informacion sobre el numero exacto de parametros ni sobre innovaciones de atencion especificas de esta version en la documentacion proporcionada.

El entrenamiento se realizo con Ultralytics 8.4.38, con `imgsz=640`, batch de 8 y 100 epochs solicitadas; el checkpoint guardado corresponde a la epoch 48 (indice base cero), con fecha 2026-04-17. El dataset es privado, de tamano no documentado y especifico de imagenes de competicion TEKNOFEST; no se especifica el numero de imagenes, la composicion ni si hubo aumentos de datos particulares. No consta RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector. El autor indica que se elimino el estado del optimizador y se sanitizaron rutas personales del checkpoint, preservando hiperparametros, metricas y fechas.

## Capacidades

- Deteccion de objetos en imagenes aereas con dos clases: persona (ID 0) y vehiculo (ID 1).
- Salida de cajas delimitadoras, IDs de clase y puntuaciones de confianza accesibles via `results[0].boxes`.
- Inferencia en CPU sin GPU NVIDIA, segun la model card.
- Compatibilidad con el ecosistema Ultralytics: carga con `YOLO(path)`, prediccion con `model.predict(...)` y guardado de imagenes anotadas.
- Umbral de confianza configurable (ejemplo con `conf=0.25`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No incluye capacidades multilingues, vision-lenguaje, audio ni modo thinking.
- No detecta zonas de aterrizaje ni estima movimiento de vehiculos a partir de una sola imagen.

## Casos de uso

- Monitorizacion de trafico aereo no tripulado: el modelo puede procesar fotogramas de un dron para contar vehiculos y personas en una zona, aprovechando su entrenamiento en perspectiva cenital y su inferencia ligera en CPU o GPU.
- Analisis posterior de vuelos (post-flight analytics): dado un conjunto de imagenes capturadas durante una mision, el detector etiqueta vehiculos y personas para generar mapas de ocupacion y estadisticas de densidad.
- Prototipado en competiciones de vision aerea: sirve como baseline ajustado para TEKNOFEST y certamenes similares, permitiendo a equipos partir de pesos ya adaptados al dominio aereo en lugar de entrenar desde cero.
- Busqueda y rescate simulado: en escenarios de entrenamiento, el detector puede localizar personas en imagenes aereas para validar protocolos de respuesta, siempre con supervision humana y sin uso como sistema certificado.
- Investigacion en deteccion de objetos pequenos: util como punto de partida para estudiar el rendimiento de YOLOv12s en blancos de baja resolucion y comparar con otros detectores en el mismo dataset.
- Integracion en pipelines de vision con Ultralytics: al cargarse con la API estandar, puede encadenarse con modulos de seguimiento, georreferenciacion o conteo para construir demos y cuadros de mando.
- Educacion y divulgacion: ejemplo reproducible de ajuste fino de un detector YOLO para dominio aereo, con checkpoint sanitizado y documentacion de hiperparametros.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas de validacion agregadas almacenadas en el checkpoint, calculadas sobre el split propio del proyecto (no son un benchmark independiente):

| Metrica | Valor |
|---|---|
| Precision (B) | 0,87772 |
| Recall (B) | 0,84781 |
| mAP50 (B) | 0,88524 |
| mAP50-95 (B) | 0,50612 |
| val/box_loss | 2,31104 |
| val/cls_loss | 2,80552 |
| val/dfl_loss | 1,02543 |
| fitness | 0,50612 |

No se han publicado resultados de benchmarks independientes (COCO, VisDrone u otros) en la informacion disponible, ni metricas por clase.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un detector YOLOv12s a `imgsz=640` en FP32 se sitúa tipicamente en el rango de 1 a 3 GB, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas por el autor. Por el tamano de la variante "s", cabria esperar buen rendimiento en RTX 3060/4060/4090, A100 o H100, pero no hay datos medidos.
- CPU: la model card confirma que la inferencia funciona en CPU sin GPU NVIDIA, con `device="cpu"`.
- Despliegue: la via documentada es Ultralytics (`pip install ultralytics huggingface_hub`) y `hf_hub_download`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp u Ollama (no aplicables a un detector).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO12s aerial vehicle and person (este) | no disponible | imagen 640x640 | mAP50 0,885 / mAP50-95 0,506 (split propio) | AGPL-3.0 | Hugging Face |
| yolo26s-aerial-uav (mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| yolo26m-landing-zones (mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| YOLOv12s base (Ultralytics) | no disponible | imagen variable | no disponible en esta ficha | AGPL-3.0 | GitHub Ultralytics |

No se dispone de datos comparativos con detectores aereos de terceros (por ejemplo, variantes de VisDrone) en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento privado y de tamano no documentado; la composicion exacta del split no se establece en los metadatos.
- Las imagenes y etiquetas son especificas de competicion, por lo que puede no generalizar a nuevas camaras, altitudes, ubicaciones o condiciones de iluminacion.
- Objetos pequenos, oclusiones y escenas no familiares pueden provocar detecciones perdidas o etiquetas incorrectas.
- Las metricas agregadas no permiten conocer el rendimiento por clase; no hay evaluacion independiente.
- El autor corrige en esta release el orden de las etiquetas de clase (los IDs y pesos se mantienen), lo que puede confundir a quien haya usado el checkpoint original.
- No es un sistema certificado de control de vuelo, respuesta a emergencias ni seguridad de aterrizaje.
- Licencia AGPL-3.0: el uso comercial exige cumplir las obligaciones de copyleft del proyecto Ultralytics; conviene revisar los terminos antes de integrarlo en productos propietarios.
- Riesgo de alucinacion en sentido estricto no aplica (no es generativo), pero si existe riesgo de falsos positivos y negativos.
- No disponible informacion sobre sesgos demograficos o geograficos del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Has1tas/yolo12s-aerial-vehicle-person
- Pesos: https://huggingface.co/1at33/yolo12s-aerial-vehicle-person/blob/main/yolo12s-aerial-vehicle-person.pt
- Metadatos del checkpoint: https://huggingface.co/1at33/yolo12s-aerial-vehicle-person/blob/main/checkpoint_info.json
- Proyecto companion y codigo fuente: https://github.com/hasbitas/aerial-detection-pipeline
- Licencia del proyecto: https://github.com/hasbitas/aerial-detection-pipeline/blob/main/LICENSE
- Modelo relacionado yolo26s-aerial-uav: https://huggingface.co/1at33/yolo26s-aerial-uav
- Modelo relacionado yolo26m-landing-zones: https://huggingface.co/1at33/yolo26m-landing-zones
- Perfil del autor: https://github.com/hasbitas
- Ultralytics (framework base): https://github.com/ultralytics/ultralytics
