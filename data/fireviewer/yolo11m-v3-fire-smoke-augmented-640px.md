# fireviewer/yolo11m-v3-fire-smoke-augmented-640px

## Resumen

YOLO11M V3 E10 es un detector de objetos basado en la arquitectura YOLO11 de Ultralytics, especializado en la localizacion de llama y humo visibles en imagenes RGB de 640 px. Lo desarrolla el usuario fireviewer y se publica bajo el identificador `fireviewer/yolo11m-v3-fire-smoke-augmented-640px`. El modelo parte de un checkpoint previo (`fireviewer/yolo11m-flame-smoke-resume-a100`) y se ha afinado sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`, con dos clases: `0 = flame` y `1 = smoke`.

La relevancia del modelo radica en su aplicacion a la deteccion temprana de incendios forestales mediante vision por computador, un caso de uso donde la latencia y la capacidad de procesar imagenes aereas o de camaras fijas en tiempo real son criticas. Al estar construido sobre YOLO11, se beneficia del ecosistema Ultralytics (exportacion a ONNX, TensorRT, etc.) y de un pipeline de inferencia sencillo en Python.

El modelo se distribuye como un unico archivo `best.pt` y no se acompana de una licencia explicita en la model card, lo que condiciona su uso en produccion. El autor lo restringe explicitamente a investigacion offline y advierte de que no debe emplearse para decisiones de emergencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), deteccion de objetos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se menciona FP32 en evaluacion) |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | no disponible (el autor no afirma licencia alguna) |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en su variante M (medium), una red neuronal convolucional de deteccion de objetos en una sola etapa. La entrada es una imagen RGB redimensionada mediante letterbox de Ultralytics a `imgsz=640`. La salida son cajas delimitadoras con clase y puntuacion de confianza para dos categorias: llama y humo.

El entrenamiento parte del checkpoint `fireviewer/yolo11m-flame-smoke-resume-a100` y se afina sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`. El nombre del repositorio indica que se aplico aumento de datos ("augmented") y que la resolucion de entrenamiento es de 640 px. No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion exacta del dataset ni el numero de epocas o hiperparametros empleados. La evaluacion se realizo con Ultralytics 8.4.226 sobre una NVIDIA L4 en FP32, con NMS class-aware (IoU 0.70), sin aumento de datos y con un suelo de confianza de 0.001 y hasta 300 detecciones por imagen.

## Capacidades

- Deteccion de llama y humo visibles en imagenes RGB a 640 px.
- Salida de cajas delimitadoras con etiqueta de clase (`flame` o `smoke`) y puntuacion de confianza.
- Inferencia en un unico paso (single-stage detection) apta para tiempo real.
- Integracion con la libreria Ultralytics (`YOLO`), con soporte para exportacion a formatos como ONNX o TensorRT.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni tool calling.
- No soporta entrada de video de forma nativa, aunque puede aplicarse fotograma a fotograma.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Vigilancia forestal con camaras fijas: el modelo puede procesar fotogramas a 640 px para detectar columnas de humo o llama en torres de observacion, gracias a su inferencia en un solo paso y a su tamano medio que permite despliegue en GPU de gama media.
- Analisis de imagenes aereas o de dron: al estar entrenado sobre un dataset de incendios, es adecuado para revisar capturas de vuelos de reconocimiento y priorizar zonas con presencia de llama o humo.
- Alerta temprana en sistemas de monitorizacion: integrado en un pipeline que reciba imagenes periodicamente, puede generar avisos con coordenadas de las detecciones para su revision humana.
- Investigacion en vision por computador aplicada a incendios: sirve como linea base afinada para comparar tecnicas de aumento de datos o arquitecturas alternativas sobre el mismo dataset.
- Etiquetado asistido: las detecciones del modelo pueden emplearse para pre-anotar imagenes y acelerar la creacion de nuevos conjuntos de datos.
- Analisis retrospectivo de archivos fotograficos: permite procesar colecciones de imagenes historicas para estudiar la presencia de humo o llama en eventos pasados.
- Prototipado de sistemas de deteccion en entornos con recursos limitados: al ser un modelo YOLO11M, puede exportarse a ONNX o TensorRT y ejecutarse en dispositivos edge con GPU integrada.

## Benchmarks y rendimiento

Evaluacion sobre el subconjunto de test de FASDD_CV V9, filtrado para excluir 2.095 IDs con solapamientos conocidos (13.789 imagenes resultantes), realizada el 9 de diciembre de 2026 con Ultralytics 8.4.226, NVIDIA L4, FP32, NMS class-aware (IoU 0.70), sin aumento de datos:

| Metrica | Valor |
|---|---|
| mAP50-95 | 49.12% |
| Box recall (conf. 0.25 / IoU 0.50) | 71.93% |
| Imagenes negativas con deteccion (conf. 0.25) | 426 / 4.863 (8.76%) |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la evaluacion se realizo en una NVIDIA L4 en FP32. Por el tamano de un YOLO11M, se espera que quepa en GPU consumer con 4-8 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: NVIDIA L4 (utilizada en la evaluacion). No se especifican otras.
- Compatibilidad con GPU consumer: no confirmada explicitamente, pero el tamano del modelo (YOLO11M) sugiere que puede ejecutarse en RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: Ultralytics (`YOLO`), con posibilidad de exportacion a ONNX y TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. El propio autor enlaza a una pagina de comparacion de modelos en su espacio de Hugging Face, pero los resultados de esa comparacion no se incluyen en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11M V3 E10 (este modelo) | no disponible | no aplica | mAP50-95 49.12% en FASDD_CV V9 filtrado | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor restringe explicitamente el uso a investigacion offline y advierte de que el modelo no debe emplearse para decisiones de emergencia.
- No se afirma ninguna licencia para los pesos; es necesario consultar los terminos aplicables del repositorio antes de redistribuir.
- Las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen.
- Tasa de falsos positivos en imagenes negativas: 8.76% de las imagenes sin incendio generaron al menos una deteccion con confianza 0.25. El autor aclara que esta metrica no equivale a una tasa de falsas alarmas de emergencia.
- La evaluacion se realizo sobre un subconjunto filtrado del dataset FASDD_CV V9; pueden persistir solapamientos no detectados.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni rendimiento en condiciones de iluminacion, clima o resolucion distintas a las evaluadas.
- El umbral de confianza de 0.25 usado en los ejemplos es ilustrativo y no constituye una recomendacion de despliegue.
- No se proporcionan datos sobre latencia, throughput ni requisitos de VRAM verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo11m-v3-fire-smoke-augmented-640px
- Checkpoint evaluado (`best.pt`): https://huggingface.co/fireviewer/yolo11m-v3-fire-smoke-augmented-640px/blob/2798616195b406e80aee9318506339e09d83d2e3/best.pt
- Modelo base: https://huggingface.co/fireviewer/yolo11m-flame-smoke-resume-a100
- Dataset: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Catalogo FireViewer: https://huggingface.co/spaces/fireviewer/README/blob/main/docs/RESOURCE_INDEX.md
- Comparacion de modelos: https://huggingface.co/spaces/fireviewer/README/blob/main/README.md#model-comparison
- Dataset FASDD_CV (DOI): https://doi.org/10.57760/sciencedb.j00104.00103
- Imagen Wedge Fire (NPS): https://npgallery.nps.gov/AssetDetail/5b0434ca-0d09-42d9-b9a7-0b2a1371bfc2
- Imagen KNP Complex (NPS): https://npgallery.nps.gov/AssetDetail/704a5870-6772-4288-82f1-f39628facab4
