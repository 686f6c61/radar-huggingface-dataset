# berkimren/dairy-goat-pose-14kpt-yolo26s-640-v1

## Resumen

`dairy-goat-pose-14kpt-yolo26s-640-v1` es un modelo de deteccion de objetos y estimacion de pose (14 puntos clave) especializado en ganado caprino de leche, desarrollado por el usuario berkimren y publicado en Hugging Face el 28 de diciembre de 2026. Se trata de un baseline de la familia Ultralytics YOLO26 en variante "s" (small), entrenado a partir de pesos preentrenados en COCO, con resolucion de entrada de 640 px y hasta 100 epocas de entrenamiento sobre una sola GPU.

El modelo resuelve un problema concreto de ganaderia de precision: monitorizar el comportamiento, la postura y la salud de cabras lecheras en naves mediante camaras instaladas en el techo. La tarea combina deteccion de la caja del animal con la localizacion de 14 keypoints anatomicos, lo que permite extraer poses y, a partir de estas, indicadores de actividad, cojera o estancia en el pesebre.

Su relevancia radica en que el pipeline es completamente reproducible y abierto en cuanto a datos (dataset en Zenodo con DOI, licencia CC BY 4.0), aunque los pesos heredan la licencia AGPL-3.0 de Ultralytics, lo que condiciona su uso comercial. Al estar en formato Ultralytics (`best.pt`) y con libreria `ultralytics`, se integra directamente en flujos de inferencia en Python o en despliegues embebidos con exportacion a ONNX/TensorRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector single-stage con cabeza de pose, variante small) |
| Parametros totales | no disponible (la model card no declara el conteo exacto de parametros de la variante s) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrenamiento 640 px) |
| Tipos de cuantizacion | no disponible (no se documentan en la model card; admite las exportaciones estandar de Ultralytics como FP16/INT8 via ONNX/TensorRT) |
| Idiomas soportados | no aplica (modelo de vision; no hay idiomas) |
| Licencia | AGPL-3.0 (los pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`, libreria `ultralytics`) |

## Arquitectura y entrenamiento

YOLO26S es una arquitectura de deteccion single-stage basada en el backbone y cabeza de la familia YOLO26 de Ultralytics. El modelo conserva la salida de cajas de deteccion y anade la cabeza de regresion de 14 keypoints por instancia, en formato compatible con la API de pose de Ultralytics. El entrenamiento parte de pesos preentrenados en COCO (transfer learning) y se ejecuta hasta 100 epocas a 640 px sobre una unica GPU en la plataforma EVREN (`evren.ssyz.org.tr`).

Los datos proceden del dataset `berkimren/dairy-goat-pose-14kpt-yolo` (original DOI 10.5281/zenodo.19416750, publicado por Udugama et al., 2026), con 807 imagenes de una sola clase (`goat`) y 14 keypoints, convertido a formato YOLO pose. El split es 70/20/10 (565/161/81 imagenes). La model card advierte que los fotogramas proceden de los mismos videos, por lo que pueden aparecer imagenes muy similares en splits distintos, lo que puede inflar ligeramente las metricas de validacion. No se documenta RLHF, DPO ni tecnicas de alineacion (no aplicable a un modelo de vision).

## Capacidades

- Deteccion de una unica clase: `goat` (cabras).
- Estimacion de pose con 14 keypoints por animal en imagenes cenitales tomadas desde el techo de la nave.
- Regresion de caja delimitadora con precision 88,2 % y recall 74,0 % en validacion (box).
- Inferencia integrada en la API Ultralytics (`YOLO(...).predict("image.jpg", imgsz=640)`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no aplica).
- No se documentan capacidades de vision en sentido generativo: el modelo es unicamente de percepcion (deteccion + keypoints).
- Exportacion a formatos de despliegue estandar de Ultralytics (ONNX, TensorRT, CoreML, OpenVINO, TFLite), aunque no se documenta explicitamente en la model card.

## Casos de uso

- Monitorizacion de bienestar animal en naves lecheras: el modelo detecta cada cabra y sus 14 keypoints desde camaras cenitales; con esos datos se pueden construir indicadores de postura (tumbada, de pie, en el pesebre) y activar alertas cuando la distribucion se desvia de la normalidad diaria.
- Deteccion temprana de cojera: los keypoints de las extremidades permiten estimar angulos articulares y asimetrias de apoyo por animal, lo que se traduce en una puntuacion de locomocion automatizada sin manipular al ganado.
- Conteo y localizacion de animales en recintos: la clase `goat` y su caja delimitadora sirven para censos automaticos y mapas de ocupacion de la nave, utiles para dimensionar superficies o detectar hacinamiento.
- Clasificacion de comportamiento por zonas: cruzando la caja y la pose con regiones definidas de la imagen (pesebre, bebedero, zona de descanso) se obtiene un registro horario del tiempo dedicado a cada actividad.
- Investigacion y ensayos sobre manejo de rebanos: el modelo actua como baseline reproducible (pesos + dataset con DOI) para comparar protocolos de instalacion de camaras, alturas o iluminacion en estudios de etologia.
- Robotica y automatizacion agricola: la salida de deteccion + keypoints puede alimentar controladores de puertas, pasillos o sistemas de ordeño robotizado que necesiten localizar el animal y su orientacion.
- Integracion en pipelines de vision embebida: al proceder de Ultralytics, el modelo puede exportarse y desplegarse en dispositivos perifericos de la nave (Jetson, cajas con NPU) para procesar video local y reducir el envio de datos a la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados por terceros):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,81498 (81,5 %) |
| box mAP@50-95 | 0,54725 (54,7 %) |
| Precision (box) | 88,2 % |
| Recall (box) | 74,0 % |
| AP@50 clase `goat` | 81,5 % |
| Precision clase `goat` | 88,2 % |
| Recall clase `goat` | 74,2 % |

Dataset de evaluacion: `berkimren/dairy-goat-pose-14kpt-yolo`, "Dairy goat pose estimation from barn ceiling cameras (14 keypoints)".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible directamente en la model card; una YOLO26S a 640 px suele caber holgadamente en menos de 2 GB en FP16, pero este dato no esta documentado.
- GPU recomendadas: no disponible; el autor entreno sobre 1 GPU en la plataforma EVREN sin especificar el modelo concreto.
- Cabe en GPU de consumo: previsiblemente si (variante "s" y la resolucion de entrada es 640 px), pero la model card no lo confirma explicitamente.
- Opciones de despliegue: libreria `ultralytics` en Python (forma documentada en la model card); exportaciones a formatos estandar de Ultralytics (ONNX, TensorRT, OpenVINO, TFLite); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: no disponibles; no se reportan mediciones.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / resolucion | Licencia | Datos / disponibilidad |
|---|---|---|---|---|---|
| dairy-goat-pose-14kpt-yolo26s-640-v1 | Deteccion + pose de ganado caprino (14 kpt) | no disponible (variante S de YOLO26) | 640 px de entrenamiento | AGPL-3.0 | Peso publicado en HF; dataset CC BY 4.0 con DOI |
| Ultralytics YOLO26S generico (COCO) | Deteccion general, sin clase `goat` especifica de ganado | no disponible | 640 px | AGPL-3.0 | Disponible via Ultralytics; cabras mal representadas |
| Otros modelos de estimacion de pose animal de la familia Ultralytics (p. ej. yolo11-pose) | Deteccion + pose generica (humana) | no disponible | 640 px | AGPL-3.0 | No entrenados en ganado caprino; no comparable directamente |
| Alternativas propietarias de ganaderia (p. ej. soluciones cerradas de monitorizacion) | Deteccion + pose de ganado | no disponible | no disponible | Propietaria | No reproducibles publicamente |

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos, heredada de Ultralytics: cualquier uso comercial requiere una licencia Enterprise de Ultralytics. Este es el caveat mas relevante para produccion.
- Evaluado sobre 807 imagenes con un unico dominio (naves con camaras cenitales). La generalizacion a otras razas, alturas de camara, iluminaciones o puntos de vista no esta verificada y es probable que degrade el rendimiento fuera de ese dominio.
- La model card advierte que las imagenes proceden de los mismos videos y que fotogramas muy similares pueden aparecer en splits distintos; las metricas de validacion pueden estar ligeramente sobreestimadas.
- Clase unica (`goat`) con precision 88,2 % y recall 74,0 %: el recall es moderado, por lo que algunos animales pueden no detectarse, especialmente si estan parcialmente ocultos o en grupo.
- Riesgo de falsos positivos y de deriva por iluminacion artificial, cambios de camara u oclusiones (animales agrupados, camas, pesebres).
- No hay informacion sobre sesgos por color, raza o tamano del animal; el dataset no documenta diversidad demografica del reban o.
- No se han publicado estudios de robustez ante intentos adversariales ni ante cambios de fecha superficial (nieve, lluvia, polvo en la lente).
- No se documenta el conteo exacto de parametros ni la cuantizacion recomendada; quien vaya a producir debe medir su propio consumo de recursos.
- La licencia CC BY 4.0 del dataset requiere atribucion especifica citada en la model card (Udugama, A. et al., 2026, Zenodo DOI 10.5281/zenodo.19416750).
- No se han reportado benchmarks con modelos comparables; la realizacion tecnica es una baseline y no un estado del arte validado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/dairy-goat-pose-14kpt-yolo26s-640-v1
- Dataset en Hugging Face: https://huggingface.co/datasets/berkimren/dairy-goat-pose-14kpt-yolo
- Dataset original en Zenodo (DOI): https://doi.org/10.5281/zenodo.19416750
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/sut-kecisi-poz-tahmini-ahir-tavan-kamerasi-14-yolo26s
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
