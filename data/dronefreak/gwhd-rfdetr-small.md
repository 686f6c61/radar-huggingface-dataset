# dronefreak/gwhd-rfdetr-small

## Resumen

gwhd-rfdetr-small es un modelo de deteccion de objetos basado en RF-DETR Small (de Roboflow) y ajustado por el usuario dronefreak sobre el Global Wheat Head Dataset (GWHD), un conjunto de imagenes de campo de trigo con anotaciones densas de espigas. Resuelve una tarea concreta de vision por computador para agricultura de precision: localizar y contar espigas de trigo en imagenes RGB de parcelas, con escenas muy densas (unas 45 espigas por imagen de media y hasta 129 en un caso) y fuerte solapamiento entre cajas. El modelo es de una sola clase (`wheat_head`), con 32,1 M de parametros, y se distribuye en safetensors/PyTorch con licencia Apache 2.0.

Su relevancia practica esta en el coste computacional: con 1,63 ms de latencia en red (615 FPS) medidos con TensorRT bf16 en una RTX 4070 SUPER, y sin necesidad de NMS al ser un detector tipo DETR, encaja en pipelines de fenotipado a gran escala y en captura desde dron o robot agricola. El autor publica, dentro del proyecto DetectionBench, una comparativa homogenea frente a la familia YOLO (v8, v11, v26) en el mismo split de test, lo que permite situar el modelo en su nicho de precision frente a velocidad.

La model card documenta el entrenamiento completo (124 epocas efectivas, batch 6, 512 px, AdamW, lr 1e-4, semilla 42) y resultados por pais, lo que facilita evaluar su generalizacion a distintas condiciones de campo (Australia, China, Japon, Mexico, Sudan y EE. UU.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector basado en transformer, familia DETR de Roboflow); modelo base Roboflow/rf-detr-small |
| Parametros totales | 32,1 M (segun la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; resolucion de inferencia documentada: 512 px) |
| Tipos de cuantizacion | No disponible explicitamente; la latencia reportada usa TensorRT bf16 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tag del repo) y `checkpoint_best_total.pth` (PyTorch, segun quick start); libreria `rfdetr` |

Datos adicionales del repositorio: tamano del repo 0,3 GB; pipeline `object-detection`; creado el 2026-08-11 y actualizado el 2026-12-24; 61 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de RF-DETR Small de Roboflow, un detector basado en arquitectura transformer de la familia DETR (no requiere NMS posterior, como confirma la model card al indicar "network only (no NMS needed)"). El ajuste fino se realizo sobre el Global Wheat Head Dataset con la receta de DetectionBench: 500 epocas configuradas y detenidas a la 124 con paciencia 100, batch de 6, resolucion de 512 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El dataset es monoclase (`wheat_head`) y de deteccion densa: aproximadamente 45 espigas por imagen de media, hasta 129 en una sola imagen, y cerca del 54 % de las cajas ocupan menos del 0,5 % del area de la imagen, con solapamiento y oclusion frecuentes entre espigas adyacentes. Un 1,4 % del split de entrenamiento no contiene espigas y se conserva con ground truth vacio, siguiendo la convencion del release oficial.

El conjunto agrega imagenes de campo de varios paises e instituciones, con genotipos, estadios de crecimiento y condiciones de captura variados. El autor advierte explicitamente de que el rendimiento sobre variedades o condiciones no representadas en esa mezcla no ha sido probado. Los datos se distribuyen bajo CC BY 4.0 (atribucion obligatoria, uso comercial permitido).

## Capacidades

- Deteccion de objetos monoclase: localiza cajas de la clase `wheat_head` en imagenes RGB de campo, a resolucion de 512 px.
- Deteccion densa: capacitada para escenas con alto solapamiento y oclusion entre objetos pequenos (media de ~45 instancias por imagen).
- Prediccion de cajas sin NMS: el pipeline `predict` devuelve detecciones con un umbral de confianza configurable (ejemplo de la model card: `threshold=0.25`).
- Integracion sencilla via la libreria `rfdetr` y `huggingface_hub` (descarga del checkpoint `checkpoint_best_total.pth`).
- Inferencia de baja latencia: 1,63 ms por imagen (615 FPS) con TensorRT bf16 y batch 1 en una RTX 4070 SUPER, solo red.
- Conteo y mapeo de espigas: al ser las cajas de una unica clase, la salida se usa directamente para estimar densidad de espigas por imagen o parcela.
- No es un modelo de texto ni multimodal: no dispone de generacion de texto, tool calling, agentes ni capacidad multilingue.

## Casos de uso

- Fenotipado de parcelas experimentales: procesar imagenes RGB de microparcelas para contar y localizar espigas por unidad de superficie, aprovechando la ventana de inferencia de 512 px y el throughput de 615 FPS en TensorRT para lotes de miles de imagenes por campana.
- Vuelo de dron y ortomosaicos: integrar el modelo en un pipeline de deteccion sobre teselas de dron; la ausencia de NMS y la baja latencia facilitan el procesado casi en tiempo real y reducen el postprocesado sobre cientos de teselas por vuelo.
- Robotica agricola de campo: montar el detector embarcado en un vehiculo o rover para estimar densidad de espigas en tiempo real; 1,63 ms por imagen (solo red) deja margen suficiente para el resto del pipeline de percepcion en hardware con GPU.
- Investigacion en mejora genetica: cuantificar el numero y la distribucion de espigas como proxy de rendimiento por genotipo, usando los resultados por pais documentados para ponderar el dominio de aplicacion.
- Benchmarking de detectores en agricultura: usar el modelo y la metodologia DetectionBench como referencia reproducible (misma receta y evaluacion, semilla 42) para comparar nuevas arquitecturas sobre GWHD antes de publicar resultados.
- Priorizacion de inspeccion en campo: generar automaticamente cajas y confianzas para seleccionar imagenes o zonas con alta densidad o con baja confianza de deteccion, que un operador revisa posteriormente con anotacion asistida.
- Analisis retrospectivo de series de imagen: reprocesar con una receta uniforme inventarios historicos de imagen GWHD de distintos paises y comparar el mismo modelo entre campanas y ubicaciones (Australia, China, Japon, Mexico, Sudan, EE. UU.).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados por el usuario; no se aportan otros datos):

| Metrica | Valor (test split, 512 px) |
|---|---|
| mAP@50 | 64,51 |
| mAP@50-95 | 26,12 |
| Precision | 77,6 |
| Recall | 63,61 |

Notas de la medicion segun la model card: test split a 512 px, metrica mAP de Supervision; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5; precision medida en PyTorch, no sobre el motor bf16. Latencia de 1,63 ms en red con TensorRT bf16 y batch 1 en una RTX 4070 SUPER, sin necesidad de NMS.

Comparativa del propio proyecto (mismo split y receta DetectionBench):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO11x | 74,25 | 34,92 | 83,37 | 67,92 | 4,32 |
| YOLO26m | 71,58 | 33,48 | 79,94 | 62,74 | 1,73 |
| YOLO26s | 70,49 | 31,39 | 79,47 | 63,43 | 0,86 |
| YOLOv8m | 69,55 | 29,34 | 80,69 | 63,74 | 1,94 |
| YOLOv8s | 68,29 | 29,48 | 79,89 | 62,52 | 0,80 |
| RF-DETR Medium | 67,10 | 27,11 | 78,60 | 65,66 | 2,22 |
| YOLOv8n | 66,19 | 28,21 | 78,69 | 60,30 | 0,44 |
| RF-DETR Small (este modelo) | 64,51 | 26,12 | 77,60 | 63,61 | 1,63 |
| RF-DETR Nano | 53,82 | 19,65 | 72,52 | 53,64 | 1,21 |

Las latencias son de red con TensorRT bf16 y batch 1 en RTX 4070 SUPER; YOLO se evaluo a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px. En YOLOv8 e YOLO11 el NMS no esta incluido en la latencia.

Desglose por pais (mismo modelo, mAP@50 / mAP@50-95 / imagenes de test):

| Pais | mAP@50 | mAP@50-95 | Imagenes de test |
|---|---:|---:|---:|
| Australia | 55,34 | 21,20 | 281 |
| China | 83,83 | 38,19 | 200 |
| Japon | 69,56 | 37,73 | 60 |
| Mexico | 63,80 | 25,41 | 205 |
| Sudan | 72,84 | 32,30 | 30 |
| EE. UU. | 64,84 | 24,91 | 605 |

## Requisitos de hardware

- Parametros: 32,1 M. La model card no publica VRAM estimada; no se infiere tamano de pesos ni VRAM a partir del recuento de parametros.
- GPU de referencia en las mediciones: RTX 4070 SUPER (consumidor), con TensorRT bf16 y batch 1.
- Latencia y throughput reportados: 1,63 ms por imagen (615 FPS) en solo red, sin NMS.
- Cabe en GPU de consumo: la medicion realizada sobre una RTX 4070 SUPER confirma viabilidad de inferencia en gama consumidora; no se ofrece lista de tarjetas alternativas.
- Opciones de despliegue: libreria `rfdetr` (PyTorch) via `RFDETRSmall(pretrain_weights=...)` y TensorRT bf16 (esquema usado para las latencias). No hay referencias a llama.cpp, Ollama, vLLM ni TGI, que no aplican a un detector de vision.
- Dispositivos por defecto (CPU, NPU, otros backends): no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion evaluada | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---|---:|---:|---:|---:|---|
| RF-DETR Small (este) | 32,1 M | 512 px | 64,51 | 26,12 | 1,63 | Apache 2.0 |
| RF-DETR Medium | No disponible | 576 px | 67,10 | 27,11 | 2,22 | No disponible en la informacion |
| RF-DETR Nano | No disponible | 384 px | 53,82 | 19,65 | 1,21 | No disponible en la informacion |
| YOLOv8s | No disponible | 640 px | 68,29 | 29,48 | 0,80 (sin NMS) | No disponible en la informacion |
| YOLO11x | No disponible | 640 px | 74,25 | 34,92 | 4,32 (sin NMS) | No disponible en la informacion |

Los datos de RF-DETR Medium, Nano y los YOLO provienen de la comparativa publicada por el autor dentro de DetectionBench; el modelo evaluado es el mismo ajuste de GWHD, con evaluacion comun. No se dispone de parametros ni licencias de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos y generalizacion: el dataset mezcla genotipos, estadios y condiciones de captura de varios paises e instituciones; el rendimiento sobre variedades o condiciones no representadas no ha sido probado. Los resultados por pais muestran una brecha notable (mAP@50-95 del 21,20 en Australia frente al 38,19 en China), lo que sugiere sensibilidad al dominio.
- Tarea monoclase: toda caja es `wheat_head`; el modelo no discrimina variedades, enfermedades ni fases del cultivo.
- Densidad extrema: las escenas tienen ~45 espigas por imagen, hasta 129, con ~54 % de cajas cubriendo menos del 0,5 % del area; la deteccion en cabezas muy pequenas y con oclusion severa puede degradarse.
- Alucinacion/falsos positivos: la precision al umbral de F1 es del 77,6 %, por lo que una parte de las detecciones son falsos positivos; en conteo de campo conviene fijar umbrales segun el objetivo (precision frente a recall) y validar sobre datos locales.
- Metrica y rendimiento: mAP@50-95 de 26,12 indica localizacion de cajas poco precisa en terminos absolutos; ademas, la precision se midio en PyTorch y no sobre el motor bf16 usado para medir latencia, de modo que hay diferencia entre la configuracion evaluada y la de produccion.
- Contexto y resolucion: las metricas corresponden a 512 px; otro tamano de entrada o imagenes muy grandes sin teselar pueden cambiar el resultado.
- Licencia del modelo: Apache 2.0, permisiva y con uso comercial permitido. El dataset GWHD se distribuye bajo CC BY 4.0, que requiere atribucion; conviene revisar la provenance del dataset para publicaciones y productos derivados.
- No apto para tareas fuera de vision por computador: no maneja texto, audio ni contexto conversacional.
- Descargas y comunidad muy reducidas (61 descargas, 1 like en la fecha de consulta); el soporte y el mantenimiento del checkpoint no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gwhd-rfdetr-small
- Repositorio de evaluacion DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset Global Wheat Head Dataset (dronefreak/GWHD): https://huggingface.co/datasets/dronefreak/GWHD
- Modelo base Roboflow/rf-detr-small: https://huggingface.co/Roboflow/rf-detr-small
- Paper de referencia citado en los tags: arxiv:2511.09554
- Paper de referencia citado en los tags: arxiv:2304.07193
