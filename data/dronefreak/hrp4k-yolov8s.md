# dronefreak/hrp4k-yolov8s

## Resumen
hrp4k-yolov8s es un modelo de deteccion de objetos derivado de Ultralytics YOLOv8s y ajustado mediante fine-tuning por el usuario dronefreak sobre el dataset HRP4K, un conjunto de 4.000 imagenes de carretera de very alta resolucion (3840x2160) orientado a la deteccion de baches. El modelo resuelve una tarea muy concreta: localizar baches (una unica clase, `pothole`) en imagenes de perspectiva de superficie vial, un problema tipico de inspeccion de infraestructuras.

El modelo parte de la arquitectura YOLOv8s preentrenada de Ultralytics (11,16 millones de parametros) y se ha entrenado con el framework DetectionBench, compartiendo receta y evaluacion con el resto de la model zoo del autor. Su relevancia actual radica en que, con apenas 11,2 M de parametros y una latencia de red de 3,72 ms en TensorRT bf16 sobre una RTX 4070 SUPER, ofrece un punto de partida reproducible para pipelines de inspeccion vial automatizada, incluso en entornos con restricciones de computo.

El interes practico esta en la combinacion de tamano reducido y contexto de imagen de alta resolucion: el autor evalua a 1536 px porque los baches medianos miden alrededor de 61 px de ancho en el fotograma nativo de 4K, de modo que una reduccion a 640 px haria colapsar los objetivos pequenos a unos pocos pixeles. La ficha refleja los datos disponibles, incluidos sus caveats (dataset incompleto, split de test pequeno, una sola clase) y la licencia AGPL-3.0 heredada de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (detector de objetos one-stage, familia Ultralytics YOLOv8) |
| Parametros totales | 11.156.019 (11,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de inferencia 1536 px en evaluacion) |
| Tipos de cuantizacion | no disponible en la model card; exportacion estandar de Ultralytics (TensorRT bf16 reportado) |
| Idiomas soportados | no aplica (modelo de vision, no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors en el repo (se descarga `best.pt` de Ultralytics/PyTorch) |

## Arquitectura y entrenamiento
YOLOv8s es un detector one-stage de la familia Ultralytics YOLOv8, con backbone convolucional, cuello de agregacion tipo PAN-FPN y cabeza de deteccion sin anchors. El modelo es un fine-tune del checkpoint `Ultralytics/YOLOv8` sobre el dataset HRP4K (`dronefreak/HRP4K`), que contiene imagenes de carretera en perspectiva de 3840x2160 px con anotaciones de una sola clase, `pothole`.

El autor detalla la receta de entrenamiento: 150 epocas planificadas, detenidas en la 108 con paciencia 30, batch automatico, resolucion de entrada de 1536 px, optimizador AdamW con learning rate 0,001 y semilla 0, usando el flujo de DetectionBench. La evaluacion se realiza con `val` de Ultralytics a 1536 px (conf 0,001, IoU 0,7). Cabe senalar que el split de train subido por el autor es incompleto: el `train.json` oficial referencia 4.203 imagenes, pero solo se publican 2.286 (con 2.790 cajas), mientras que validacion y test estan completos con 900 imagenes cada uno. El autor no reporta tecnicas de RLHF, DPO ni innovaciones adicionales; el peso descriptivo lo ponen la resolucion de entrenamiento y el ajuste fino sobre datos de dominio.

## Capacidades
- Deteccion de objetos de una sola clase (`pothole`) en imagenes de carretera de alta resolucion.
- Localizacion precisa de objetivos pequenos: el bache mediano mide unos 61 px de ancho en el fotograma nativo 4K (0,05 % del area; el 5 % mas pequeno por debajo de 16 px), por lo que el modelo explota resoluciones de entrada altas (1536 px).
- Deteccion de cajas con perspectiva de superficie vial: la caja mediana tiene una proporcion anchura/altura de aproximadamente 2,9, acorde con la vista de perspectiva del dataset.
- Inferencia rapida en imagen unica: 3,72 ms de red (269 FPS) en TensorRT bf16 sobre RTX 4070 SUPER, sin contar NMS.
- Integracion directa con la libreria Ultralytics: `YOLO(...).predict(...)` y visualizacion con `results[0].show()`.
- Exportacion estandar de Ultralytics a distintos backends (PyTorch, TensorRT, ONNX) segun el flujo de la libreria; el autor reporta el benchmark en TensorRT bf16.
- No soporta tool calling, razonamiento multimodal, texto, audio ni agentes; es exclusivamente un detector de imagenes.

## Casos de uso
- **Inspeccion automatizada de carreteras con camaras de vehiculo**: el modelo detecta baches a 1536 px y puede integrarse en un pipeline donde la camara captura fotogramas 4K o recortes y el detector propone candidatos para revision posterior; su baja latencia (3,72 ms de red) permite procesar flujos de video en tiempo real en hardware moderado.
- **Priorizacion de mantenimiento vial a partir de imagenes de dron**: aunque el autor advierte que la generalizacion a camaras aereas no esta probada, el modelo es un punto de partida razonable para experimentos con imagenes de dron, ya que la clase y la geometria de oclusiones son similares a las de superficie vial.
- **Conteo y localizacion de baches en informes de municipios**: en imagenes georreferenciadas, las detecciones pueden exportarse y asociarse a coordenadas para generar mapas de deterioro, dado el bajo coste de inferencia y la posibilidad de batching en GPU.
- **Sistema de alerta a conductores en tiempo real**: con 269 FPS de red en RTX 4070 SUPER y un detector de 11 M de parametros, el modelo puede desplegarse en un vehiculo equipado con GPU consumer para avisar de baches en el carril.
- **Procesamiento en bloque de archivos historicos de inspeccion**: dado el formato `best.pt` y la simplicidad de la API de Ultralytics, se puede lanzar sobre miles de imagenes de archivo en servidores modestos para clasificar y localizar baches.
- **Generacion de datos etiquetados para revisar a ojo**: las detecciones de mayor confianza pueden usarse como pre-etiquetado y filtrarse manualmente antes de reentrenar el modelo, reduciendo el coste de anotacion en un dominio especifico.

## Benchmarks y rendimiento
Los resultados declarados por el autor en la model card y el `model-index` son los siguientes (test split de HRP4K a 1536 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall al mejor F1; latencia en TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 56,04 | 31,54 | 62,01 | 55,48 | 4,76 |
| RF-DETR Medium | 55,66 | 31,81 | 64,25 | 51,90 | 6,64 |
| RF-DETR Nano | 52,06 | 28,62 | 62,03 | 47,88 | 3,29 |
| YOLO26m | 51,62 | 29,83 | 57,33 | 49,89 | 9,92 |
| YOLO26s | 48,65 | 27,16 | 60,04 | 46,91 | 4,55 |
| YOLOv8n | 48,58 | 26,24 | 58,00 | 46,58 | 1,68 |
| **YOLOv8s (este modelo)** | **47,59** | **26,71** | **59,81** | **44,30** | **3,72** |
| YOLOv8m | 47,26 | 26,77 | 59,56 | 44,52 | 9,13 |

Resultados por clase del modelo: la unica clase, `pothole`, alcanza mAP@50 = 47,59 % y mAP@50-95 = 26,71 %, coincidiendo con las metricas globales al haber una sola clase.

## Requisitos de hardware
- **VRAM estimada**: no disponible en la model card; con 11,2 M de parametros, la inferencia en bf16 o fp16 ocupa un rango de cientos de MB a ~1 GB con overhead de activaciones a 1536 px, aunque el autor no da el dato exacto.
- **GPU recomendadas**: el autor midio latencia en una RTX 4070 SUPER; para produccion con mayores tasas de fotogramas son razonables GPUs consumer modernas (RTX 4080/4090) o profesionales (A100, H100) para procesado por lotes, aunque no hay datos reportados en estas.
- **GPU consumer**: si, cabe holgadamente en cualquier GPU consumer con suficiente VRAM (p. ej. RTX 4070 SUPER usada en el benchmark); no se han reportado mediciones en GPUs de menos de 8 GB.
- **Opciones de despliegue**: libreria Ultralytics (`YOLO(...).predict(...)`), exportacion a TensorRT (medido en bf16 por el autor) y exportacion estandar de Ultralytics (ONNX u otros backends soportados por la libreria).
- **Latencia y throughput**: 3,72 ms (269 FPS) de red en TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS; la precision fue medida en PyTorch, no sobre el motor bf16.

## Comparativa con modelos similares
La tabla comparativa del autor dentro de la misma model zoo HRP4K permite la comparacion directa con los modelos del mismo esquema de evaluacion:

| Modelo | Params | mAP@50 (%) | mAP@50-95 (%) | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLOv8s (este modelo) | 11,2 M | 47,59 | 26,71 | 3,72 | AGPL-3.0 | HF `dronefreak/hrp4k-yolov8s` |
| YOLOv8n | no disponible (menor) | 48,58 | 26,24 | 1,68 | AGPL-3.0 (herencia Ultralytics) | zoo HRP4K del autor |
| YOLOv8m | no disponible (mayor) | 47,26 | 26,77 | 9,13 | AGPL-3.0 (herencia Ultralytics) | zoo HRP4K del autor |
| YOLO26s | no disponible | 48,65 | 27,16 | 4,55 | no disponible | zoo HRP4K del autor |
| RF-DETR Small | no disponible | 56,04 | 31,54 | 4,76 | no disponible | zoo HRP4K del autor |

Nota del autor: con un test de 900 imagenes y 921 cajas, las diferencias de aproximadamente un punto de mAP entre modelos estan dentro del ruido.

## Limitaciones y advertencias
- **Datos de entrenamiento incompletos**: el `train.json` oficial referencia 4.203 imagenes, pero el archivo publicado contiene solo 2.286 (con 2.790 cajas); validacion y test estan completos con 900 imagenes cada uno.
- **Clase unica y objetivos dispersos**: solo se detecta `pothole`, con unas 1,2 cajas por imagen y aproximadamente un tercio de imagenes sin baches por split (789/2.286 en train, 300/900 en valid, 300/900 en test). Un falso positivo en una carretera limpia reduce directamente la precision.
- **Objetivos pequenos sobre imagenes enormes**: las imagenes nativas son 3840x2160 y el bache mediano mide ~61 px de ancho (0,05 % del area; el 5 % mas pequeno por debajo de 16 px); entrenar o inferir a 640 px empequenece los objetivos hasta unos pocos pixeles.
- **Cajas anchas en perspectiva**: la caja mediana es ~2,9 veces mas ancha que alta, lo que refleja la perspectiva de superficie vial; la generalizacion a otras posiciones de camara (p. ej. aerea o de otro angulo) no esta testeada.
- **Test split pequeno**: 900 imagenes con 921 cajas; las diferencias de ~1 punto de mAP entre modelos deben leerse con cautela.
- **Riesgo de alucinacion de detecciones**: como todo detector, puede producir cajas falsas en bordes, texturas o sombras; no hay datos de falsos positivos por escenario.
- **Licencia AGPL-3.0**: heredada de Ultralytics; cualquier uso comercial o de red debe cumplir las obligaciones copyleft de la AGPL, lo que puede ser restrictivo para productos cerrados.
- **Precision medida en PyTorch**: el autor advierte que la exactitud se midio en PyTorch, no sobre el motor TensorRT bf16 usado para la latencia, por lo que el rendimiento real en produccion puede variar.
- **Sesgos**: no disponible; no se reportan analisis de sesgos, y los datos provienen de un unico dataset de carreteras en perspectiva.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/hrp4k-yolov8s
- Dataset HRP4K: https://huggingface.co/datasets/dronefreak/HRP4K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper de HRP4K (Chen et al., Scientific Data, 2026; DOI 10.1038/s41597-026-07317-w): https://doi.org/10.1038/s41597-026-07317-w
