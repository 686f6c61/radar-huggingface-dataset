# berkimren/centrifuge-hematocrit-rbc-plasma-yolo11s-seg-640-v1

## Resumen

El modelo `centrifuge-hematocrit-rbc-plasma-yolo11s-seg-640-v1`, publicado por el usuario berkimren, es un modelo de segmentacion de instancias basado en Ultralytics YOLO11S-SEG entrenado para identificar y segmentar columnas de globulos rojos (RBC) y plasma en imagenes de tubos de hematocrito dentro de rotores de centrifuga. Resuelve el problema de automatizar la medicion del hematocrito, una tarea de laboratorio que habitualmente se realiza de forma manual midiendo la altura relativa de ambas columnas en el tubo.

Se trata de un modelo pequeno (variante S de YOLO11, orientada a inferencia rapida), afinado desde pesos preentrenados en COCO a una resolucion de 640 px durante hasta 100 epocas. Su relevancia radica en que ofrece una base funcionando de segmentacion con dos clases (RBC y plasma) sobre una tarea muy especifica, lo que permite construir pipelines de analisis hematologico automatizado con hardware modesto.

El modelo se distribuye en formato PyTorch (`best.pt`) compatible con la libreria Ultralytics y se publica bajo licencia AGPL-3.0, con datos de entrenamiento bajo CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics, segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de vision) |
| Tipos de cuantizacion | no disponible (los pesos se publican en `best.pt` de PyTorch; las conversiones a otros formatos no estan documentadas) |
| Idiomas soportados | no disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), compatible con Ultralytics |

## Arquitectura y entrenamiento

El modelo parte de los pesos preentrenados de Ultralytics YOLO11S-SEG en COCO y se ha afinado a 640 px de resolucion de entrada durante hasta 100 epocas en una sola GPU, sobre la plataforma EVREN. Es una arquitectura de deteccion y segmentacion de instancias de una etapa, disenada para predecir mascaras poligonales/por pixeles por objeto directamente desde la imagen de entrada.

El conjunto de entrenamiento es `berkimren/centrifuge-hematocrit-rbc-plasma-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.22060370), compuesto por 411 imagenes unicas tras eliminar duplicados byte a byte (MD5). Las etiquetas son poligonos para las clases RBC y plasma. La particion se realizo de forma aleatoria en 70/20/10 (288/82/41 imagenes, seed 42). No se documenta uso de RLHF/DPO (no aplica a modelos de vision) ni innovaciones tecnicas mas alla del entrenamiento estandar de Ultralytics.

## Capacidades

- Segmentacion de instancias con dos clases: columna de globulos rojos (RBC) y columna de plasma.
- Deteccion de cajas delimitadoras ademas de mascaras, segun las metricas reportadas (box y mask).
- Inferencia sobre imagenes de rotores de centrifuga con multiples tubos de hematocrito.
- Compatible con la API de Ultralytics (`YOLO(...).predict(...)`), lo que habilita su integracion en pipelines Python.
- Capacidades multilingues, tool calling y agentes: no disponibles (no aplica a un modelo de vision).
- Vision: si, orientada exclusivamente a la tarea de segmentacion de tubos de hematocrito. No se documentan otras capacidades (thinking mode, audio, etc.).

## Casos de uso

- Automatizacion de la medicion de hematocrito: extraer la altura (o los pixeles) de las mascaras de RBC y plasma por tubo y calcular el porcentaje de hematocrito sin intervencion manual.
- Control de calidad en laboratorio clinico: segmentar las columnas para verificar visualmente si las capas estan bien separadas tras la centrifugacion y detectar muestras con separacion deficiente.
- Triaje de alto volumen: aplicar el modelo a lotes grandes de imagenes de rotores para priorizar lecturas o generar lecturas preliminares antes de la revision manual.
- Sistemas de adquisicion de imagen en dispositivos de sobremesa: al ser YOLO11S y 640 px, cabe en GPUs de consumo, lo que permite inferencia local en el propio analizador o en un PC de laboratorio.
- Prototipado e investigacion: usar las mascaras como etiquetas de base para entrenar modelos finales o comparar distintas estrategias de segmentacion sobre el dataset publico.
- Generacion de anotaciones asistidas: emplear las predicciones como preanotaciones para agilizar la etiquetacion de nuevas imagenes en la misma tarea.
- Integracion en pipelines Python de Ultralytics: descargar `best.pt` desde Hugging Face y ejecutar `model.predict("image.jpg", imgsz=640)` sobre cada frame del proceso de captura.

## Benchmarks y rendimiento

Metricas declaradas por el autor en la model card (no verificadas):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 99.5 % | 98.7 % |
| mAP@50-95 | 89.2 % | 62.1 % |
| Precision | 99.8 % | 98.7 % |
| Recall | 99.3 % | 97.8 % |

Metricas por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| RBC | 99.5 % | 99.6 % | 99.6 % |
| Plasma | 99.5 % | 100.0 % | 98.9 % |

Conjunto de evaluacion: `berkimren/centrifuge-hematocrit-rbc-plasma-yoloseg`, tarea `image-segmentation`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un YOLO11S-SEG a 640 px, la huella tipica es de pocos GB de VRAM en inferencia en precision completa.
- GPU recomendadas: no documentadas por el autor. Por las caracteristicas de la arquitectura (variante S, 640 px) es apto para GPUs consumer como NVIDIA RTX 3060, RTX 4070, RTX 4090, y tambien para GPUs de datacenter (A100, H100) si se rueda en lote.
- Ejecucion en GPU consumer: si, segun las caracteristicas de la variante S y la resolucion 640 px, aunque el autor no aporta mediciones concretas.
- Opciones de despliegue: libreria Ultralytics (PyTorch) tal y como se muestra en la model card (`YOLO(hf_hub_download(...))`). Otras opciones como vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de modelo; la exportacion a formatos como ONNX o TensorRT no esta documentada.
- Latencia y throughput: no disponibles (no se reportan datos de inferencia).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye referencias a otros modelos de segmentacion entrenados sobre el mismo dataset o la misma tarea (segmentacion de tubos de hematocrito), por lo que no se puede establecer una comparativa fiable con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. El dataset es pequeno (411 imagenes) y proviene de un unico origen, por lo que la generalizacion a otros tipos de tubos, iluminaciones, rotaciones de rotor o dispositivos de captura no esta evaluada.
- Riesgo de alucinacion: aplicable de forma limitada (es un modelo de vision); puede generar mascaras espurias en imagenes fuera de dominio, pero no hay evaluaciones documentadas de falsos positivos en imagenes ajenas al dataset.
- Limitaciones de contexto o idioma: no aplica; es un modelo de vision sin capacidad de texto.
- Restricciones de licencia: los pesos se publican bajo AGPL-3.0, de modo que el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y obligan a citar a los autores (Perera, Kalubowila & Gayan, 2026, Zenodo DOI 10.5281/zenodo.22060370).
- Caveats para produccion: las metricas declaradas no estan verificadas (`verified: false` en el model-index). El informe de `mask mAP@50-95 = 62.1 %` es sensiblemente inferior al de cajas (`89.2 %`), por lo que la precision geometrica de las mascaras debe validarse antes de usarla en mediciones cuantitativas de hematocrito.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la ficha; el proyecto parece reciente (creado y actualizado el 2026-12-29) y con validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/centrifuge-hematocrit-rbc-plasma-yolo11s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/centrifuge-hematocrit-rbc-plasma-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.22060370
- Plataforma EVREN (pagina del modelo): https://evren.ssyz.org.tr/models/u9f8927a84422/santrifuj-rotorunda-hematokrit-tupu-bolutleme-yolo11s-seg
