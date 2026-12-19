# fireviewer/yolo26s-flame-smoke-l4

## Resumen

`fireviewer/yolo26s-flame-smoke-l4` es un modelo de deteccion de objetos basado en la familia YOLO26 de Ultralytics, especializado en la localizacion de llamas y humo en imagenes RGB. Lo publica el usuario `fireviewer` dentro de un catalogo propio orientado a la deteccion temprana de incendios forestales, y se distribuye con la libreria `ultralytics` en formato de pesos PyTorch (`best.pt`). El checkpoint evaluado corresponde a la variante de 928 px de entrada (`yolo26s-flame-smoke-V3-928px`), con dos clases: `0 = flame` y `1 = smoke`.

El modelo resuelve un problema de vision por computador aplicado: detectar indicios visibles de fuego en fotografias o fotogramas de video para tareas de vigilancia, investigacion y analisis posterior. Su relevancia radica en que emplea inferencia nativa end-to-end de YOLO26, lo que elimina post-procesado NMS clasico y simplifica el despliegue en pipelines de deteccion en tiempo real sobre GPU modestas como una NVIDIA L4.

La ficha se apoya en la informacion publicada en la model card y en los metadatos de Hugging Face. No hay datos disponibles sobre arquitectura interna detallada, numero de parametros, contexto (no aplica, es un detector) ni composicion exacta del dataset de entrenamiento mas alla de su identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos con inferencia end-to-end |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (la evaluacion publicada usa FP32) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), compatible con Ultralytics |
| Tamano del repositorio | 1.2 GB |
| Resolucion de entrada evaluada | 928 px (letterbox de Ultralytics) |
| Clases | 0 = flame, 1 = smoke |
| Pipeline | object-detection |
| Libreria | ultralytics (version de evaluacion 8.4.70) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia YOLO26 de Ultralytics, una evolucion de los detectores YOLO de una etapa que introduce inferencia nativa end-to-end: la red produce directamente las detecciones finales sin necesidad de aplicar Non-Maximum Suppression (NMS) en post-procesado. La model card indica que la evaluacion se realizo con Ultralytics `8.4.70` sobre una NVIDIA L4 en precision FP32, con `imgsz=928`, sin aumento de datos, y con un limite de hasta 300 detecciones por imagen y un suelo de confianza de 0.001 para el calculo de AP nativo.

El entrenamiento se realizo sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`, cuyo contenido detallado (numero de imagenes, balance de clases, procedencia) no se especifica en la informacion disponible. Tampoco se documentan en la model card el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste fino especificas como RLHF o DPO (no aplicables a un detector). La innovacion tecnica destacable es precisamente el modo end-to-end de YOLO26, que simplifica el pipeline de inferencia y reduce la dependencia de umbrales de NMS.

## Capacidades

- Deteccion de objetos en imagenes RGB con dos clases: llama (`flame`) y humo (`smoke`).
- Inferencia end-to-end nativa de YOLO26 (sin NMS en post-procesado), activada mediante `end2end=True`.
- Salida por deteccion con cajas delimitadoras (`xyxy`), clase y puntuacion de confianza.
- Procesamiento de imagenes a resolucion de 928 px con letterbox de Ultralytics.
- Limite configurable de detecciones por imagen (hasta 300 en la evaluacion publicada).
- Integracion directa con la libreria `ultralytics` y descarga de pesos via `huggingface_hub`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al ser un modelo puramente de vision.
- No se documentan capacidades de vision multimodal ni modos de "thinking".

## Casos de uso

- Vigilancia forestal con camaras fijas: el modelo puede procesarse sobre fotogramas periodicos de camaras de torre o satelite para generar alertas tempranas de llama o humo, aprovechando la inferencia end-to-end de YOLO26 para reducir latencia en GPUs modestas como la L4.
- Analisis forense de incendios: clasificacion y localizacion retrospectiva de evidencias visuales de llama y humo en archivos fotograficos o de video, con salida de cajas y confianzas que permiten reconstruir la progresion del fuego.
- Procesamiento por lotes de imagenes de dominio publico: la model card incluye ejemplos reales sobre fotografias del U.S. National Park Service (Wedge Fire, KNP Complex), lo que demuestra su uso en conjuntos de imagenes de incendios historicos para investigacion.
- Integracion en pipelines de video con Ultralytics: el detector puede incrustarse en un bucle de lectura de video y guardar predicciones anotadas (`result.save`) para revision humana posterior.
- Filtrado previo en datasets de incendios: el modelo puede usarse para etiquetar o descartar imagenes candidatas en la construccion de nuevos datasets de llama y humo, reduciendo el coste de anotacion manual.
- Investigacion academica en deteccion de incendios: la evaluacion publicada sobre el subconjunto FASDD_CV V9 (13.789 imagenes tras excluir 2.095 IDs solapados) sirve como referencia reproducible para comparar detectores en el mismo test.
- Prototipado en entornos con recursos limitados: al ser un modelo YOLO de talla "s" y evaluarse en una NVIDIA L4, es adecuado para pruebas de concepto en estaciones de trabajo con GPU consumer o servidores de gama media.

## Benchmarks y rendimiento

Evaluacion publicada sobre el subconjunto de test FASDD_CV V9 filtrado por solapamientos conocidos (13.789 imagenes tras excluir 2.095 IDs), con Ultralytics 8.4.70, NVIDIA L4, FP32, `imgsz=928`, sin aumento de datos y modo end-to-end nativo.

| Metrica | Valor |
|---|---:|
| mAP50-95 | 43,58 % |
| Box recall (conf. 0.25 / IoU 0.50) | 64,14 % |
| Imagenes negativas con deteccion (conf. 0.25) | 211 / 4.863 (4,34 %) |

Notas de la evaluacion: el AP nativo usa un suelo de confianza de 0.001 y hasta 300 detecciones por imagen. El box recall agrega cajas emparejadas. La metrica de imagenes negativas cuenta imagenes con una o mas detecciones y, segun la model card, no equivale a una tasa de falsas alarmas de emergencia.

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la misma tabla de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la evaluacion publicada se ejecuto en una NVIDIA L4 (24 GB) en FP32 con `imgsz=928`. Por el tamano del repositorio (1,2 GB) y la talla "s" de YOLO26, es razonable esperar requisitos muy inferiores a los de un modelo de lenguaje, aunque no se publica una cifra concreta.
- GPU recomendadas: NVIDIA L4 es la GPU usada en la evaluacion oficial. No se documentan recomendaciones adicionales.
- Compatibilidad con GPU consumer: no se confirma en la model card, pero el tamano del modelo y la resolucion de entrada sugieren que puede ejecutarse en GPUs consumer modernas; no hay datos verificados en la informacion disponible.
- Opciones de despliegue: libreria `ultralytics` (version de evaluacion 8.4.70) con `YOLO(weights).predict(...)`, y descarga de pesos via `huggingface_hub`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector YOLO).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible no incluye una tabla comparativa con otros detectores de llama y humo. La model card enlaza a una pagina de comparacion del catalogo FireViewer, pero los datos de esa comparacion no estan incluidos en el material proporcionado.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fireviewer/yolo26s-flame-smoke-l4 | no disponible | no aplica | mAP50-95 43,58 % en FASDD_CV V9 filtrado | AGPL-3.0 | Hugging Face (repo publico) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso previsto: la model card indica explicitamente "for offline research, not for emergency decisions". No debe emplearse como sistema de alerta de emergencias en produccion.
- Tasa de activacion en imagenes negativas: el 4,34 % de imagenes negativas del test generaron al menos una deteccion a confianza 0.25; la model card advierte que esta metrica no equivale a una tasa de falsas alarmas de emergencia.
- Solapamientos en el test: la evaluacion excluye 2.095 IDs con solapamiento conocido, pero la propia model card advierte que pueden quedar solapamientos residuales, lo que podria inflar ligeramente las metricas.
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse sobre un dataset especifico de incendios, el rendimiento fuera de ese dominio (iluminacion, sensores, geografia) no esta garantizado.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y distribucion en red; es necesario revisar su compatibilidad con el uso comercial previsto.
- Derechos de las imagenes: la model card senala que las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen, distintos de la licencia del modelo.
- Ausencia de datos tecnicos: no se publican numero de parametros, detalles de arquitectura interna, composicion del dataset ni curvas de entrenamiento, lo que limita la reproducibilidad.
- Modelo de vision: no soporta texto, idiomas, tool calling ni agentes; cualquier uso que requiera esas capacidades debe combinarse con otros componentes.
- Umbral de confianza: el valor 0.25 usado en los ejemplos es ilustrativo y no una recomendacion de despliegue, segun la model card.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/fireviewer/yolo26s-flame-smoke-l4
- Checkpoint evaluado (`best.pt`, revision `0a34e74ba453952b253b8858d6e145884b674250`): https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px/blob/0a34e74ba453952b253b8858d6e145884b674250/best.pt
- Catalogo FireViewer (RESOURCE_INDEX): https://huggingface.co/spaces/fireviewer/README/blob/main/docs/RESOURCE_INDEX.md
- Pagina de comparacion de modelos FireViewer: https://huggingface.co/spaces/fireviewer/README/blob/main/README.md#model-comparison
- Dataset de entrenamiento: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Referencia del subconjunto FASDD_CV: https://doi.org/10.57760/sciencedb.j00104.00103
- Fotografia Wedge Fire (U.S. National Park Service, dominio publico): https://npgallery.nps.gov/AssetDetail/5b0434ca-0d09-42d9-b9a7-0b2a1371bfc2
- Fotografia KNP Complex (U.S. National Park Service, dominio publico): https://npgallery.nps.gov/AssetDetail/704a5870-6772-4288-82f1-f39628facab4
