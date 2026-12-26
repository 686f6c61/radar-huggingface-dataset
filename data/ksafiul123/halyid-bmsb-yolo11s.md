# ksafiul123/halyid-bmsb-yolo11s

## Resumen

`ksafiul123/halyid-bmsb-yolo11s` es un detector de objetos basado en YOLO11s, ajustado por MD. Safiul Karim (usuario `ksafiul123`) para localizar ejemplares adultos de *Halyomorpha halys* (chinche apestosa marmolada, BMSB) en imagenes aereas capturadas con drones sobre cultivos de pera. El modelo parte de los pesos preentrenados de Ultralytics `yolo11s.pt` sobre COCO y se reentrena con los subconjuntos UAV (2021-2023) del dataset abierto Haly.ID, a una resolucion de entrada de 1280 px.

La relevancia practica radica en la agricultura de precision: la BMSB es una plaga invasora que causa danos economicos severos en frutales, y la deteccion automatica desde UAV permite monitorizar parcelas sin inspeccion manual. El modelo ocupa apenas 0,1 GB en el repositorio y ofrece tres formatos de exportacion (PyTorch, ONNX y TensorRT FP16), con un mAP50 de 0,697 y un mAP50-95 de 0,367 sobre el conjunto de test global.

Se trata de un modelo especializado de vision por computador, no de un modelo de lenguaje: no procesa texto ni tiene ventana de contexto conversacional. Su utilidad depende de la calidad y la escala de las imagenes de dron y de la similitud con el entorno de entrenamiento (huertos de pera en Italia, 2021-2023).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (red neuronal convolucional de deteccion de objetos en una etapa, Ultralytics) |
| Parametros totales | No disponible en la informacion proporcionada (peso FP32 de 19,3 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; resolucion de entrada de 1280 px) |
| Tipos de cuantizacion | FP32 (PyTorch .pt), exportacion ONNX estatica 1280x1280 y TensorRT FP16 (.engine) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt`, ONNX y TensorRT `.engine` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11s de Ultralytics, una red de deteccion en una sola etapa con backbone y cuello basados en convoluciones y modulos de atencion propios de la familia YOLO11. Se parte de `yolo11s.pt` preentrenado en COCO y se realiza un ajuste fino supervisado sobre las imagenes aereas del dataset Haly.ID.

El entrenamiento uso los subconjuntos `uav-2021`, `uav-2022` y `uav-2023` de Haly.ID con las particiones oficiales 70/20/10 (semilla 42), con imagenes reducidas a 2048 px en su lado mayor. Se configuraron 100 epocas maximas con parada temprana (paciencia 25), batch de 8, programacion de tasa de aprendizaje coseno y ejecucion en una Tesla T4 de Google Colab. No se menciona el uso de RLHF, DPO ni tecnicas de refuerzo; es un entrenamiento supervisado de deteccion con anotaciones de cajas.

## Capacidades

- Deteccion de cajas delimitadoras y clases (una sola clase: adulto de *Halyomorpha halys*) en imagenes aereas de huertos.
- Inferencia sobre imagenes de dron a resolucion de 1280 px, con umbral de confianza configurable (ejemplo con `conf=0.25`).
- Exportacion a ONNX estatica y a TensorRT FP16 para despliegue optimizado.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de audio al no ser un modelo de lenguaje.
- Integracion nativa con la libreria `ultralytics` y con `huggingface_hub` para descarga de pesos.

## Casos de uso

- Monitorizacion de plagas en huertos de pera: procesar imagenes capturadas por dron y contar detecciones de BMSB por parcela para activar tratamientos fitosanitarios localizados.
- Agricultura de precision con UAV: integrar el modelo en el flujo de vuelo para generar mapas de calor de presencia de la plaga y focalizar la aplicacion de insecticidas o trampas.
- Investigacion agronomica: analizar series temporales de imagenes 2021-2023 para estudiar la dinamica estacional de la BMSB en cultivos italianos.
- Sistemas de alerta temprana: desplegar el modelo en un servicio que procese las imagenes recibidas de drones o camaras fijas de campo y dispare avisos al superar un umbral de detecciones.
- Validacion de trampas y muestreos manuales: usar la deteccion automatica como apoyo para contrastar censos realizados por tecnicos en campo.
- Prototipado con ONNX Runtime o TensorRT: exportar el modelo a TensorRT FP16 (13,1 ms por imagen en Tesla T4) para explorar despliegues en tiempo casi real en estaciones de borde.
- Demostraciones interactivas: el autor publica un Space de Hugging Face para probar el detector con imagenes de ejemplo.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado (segun la model card):

| Subconjunto | Imagenes de test | Precision | Recall | mAP50 | mAP50-95 |
|---|---:|---:|---:|---:|---:|
| all | 124 | 0,766 | 0,634 | 0,697 | 0,367 |
| uav-2021 | 65 | 0,842 | 0,755 | 0,820 | 0,523 |
| uav-2022 | 41 | 0,836 | 0,696 | 0,736 | 0,312 |
| uav-2023 | 18 | 0,436 | 0,518 | 0,379 | 0,197 |

Rendimiento por formato de exportacion (test set, Tesla T4):

| Formato | Tamano (MB) | mAP50 | mAP50-95 | Inferencia (ms/imagen) |
|---|---:|---:|---:|---:|
| PyTorch .pt (FP32) | 19,3 | 0,6974 | 0,3671 | 27,6 |
| ONNX | 38,4 | 0,7052 | 0,3715 | 1210,2 |
| TensorRT .engine (FP16) | 316,1 | 0,7039 | 0,3647 | 13,1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de modelos de lenguaje, dado que este modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica explicitamente; el peso FP32 es de 19,3 MB y la exportacion TensorRT ocupa 316,1 MB, por lo que la huella en memoria es reducida. Con imagenes de 1280x1280 se requiere memoria adicional para las activaciones; no se proporcionan cifras exactas.
- GPU recomendadas: el autor midio en una Tesla T4; tambien deberia funcionar en RTX 4090, A100 o H100 por ser un modelo pequeno, aunque no hay mediciones publicadas en esas GPU.
- Cabe en GPU de consumo: si, dado el tamano reducido del modelo (YOLO11s); se recomienda una GPU con al menos 8 GB de VRAM para resolucion de 1280 px, aunque no se aportan datos de consumo.
- Opciones de despliegue: Ultralytics (`YOLO.predict`), ONNX Runtime (con el ONNX estatico 1280x1280), OpenCV DNN, o generacion propia de motor TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput: en Tesla T4, 27,6 ms/imagen con PyTorch FP32, 1210,2 ms/imagen con ONNX y 13,1 ms/imagen con TensorRT FP16 (segun la tabla de export formats). El throughput no se publica.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resolucion / contexto | Rendimiento (mAP) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| halyid-bmsb-yolo11s | YOLO11s especializado en BMSB | No disponible (19,3 MB .pt) | 1280 px | mAP50 0,697; mAP50-95 0,367 (test all) | AGPL-3.0 | Hugging Face + GitHub |
| yolo11s.pt (Ultralytics COCO) | YOLO11s generico | No disponible | Configurable | No comparable en BMSB (clase no incluida en COCO) | AGPL-3.0 | Ultralytics |
| Otros detectores de la familia YOLO (p. ej. YOLOv8s) | Deteccion en una etapa | No disponible | Configurable | No disponible para esta tarea | AGPL-3.0 | Ultralytics |

No se dispone de datos publicados de otros detectores especializados en BMSB en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas equivalentes queda como no disponible.

## Limitaciones y advertencias

- Los objetos son de pocos pixeles; los insectos pequenos u ocluidos se pierden (recall global 0,634).
- La precision varia fuertemente por temporada: mAP50 cae a 0,379 en el subconjunto 2023, aunque solo cuenta con 18 imagenes de test, lo que introduce incertidumbre.
- No esta validado fuera del huerto, la configuracion de camara o la region del dataset Haly.ID; el rendimiento en otros cultivos o paises puede degradarse.
- Riesgo de falsos positivos y negativos sin datos explicitos de calibracion fuera del dominio; se recomienda fijar umbrales de confianza y validar en campo.
- Licencia AGPL-3.0 derivada de Ultralytics YOLO: impone obligaciones de distribucion de codigo fuente en caso de uso en red; es necesario revisar el cumplimiento antes de uso comercial.
- El dataset Haly.ID se distribuye bajo CC BY 4.0 y debe citarse junto con el modelo.
- El ONNX tiene una latencia muy superior (1210,2 ms/imagen) que la exportacion TensorRT, lo que condiciona su uso en produccion.
- No es un modelo de lenguaje; no se le deben atribuir capacidades de texto, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ksafiul123/halyid-bmsb-yolo11s
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ksafiul123/bmsb-stink-bug-detector
- Codigo y resultados completos: https://github.com/ksafiul123/halyid-bmsb-yolo
- DOI del modelo: https://doi.org/10.5281/zenodo.25544931
- Dataset Haly.ID: https://doi.org/10.5281/zenodo.20431348
