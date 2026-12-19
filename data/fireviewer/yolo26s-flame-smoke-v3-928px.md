# fireviewer/yolo26s-flame-smoke-V3-928px

## Resumen

Fire Viewer YOLO26S V3 es un detector de objetos especializado en la localizacion de llamas y humo en imagenes RGB, desarrollado por el proyecto FireViewer. Se trata de un modelo de la familia YOLO26 en su variante "s" (small), entrenado sobre el conjunto de datos nativo `fireviewer/fireviewer_fire_smoke_flame_v3_native` y distribuido a traves de la libreria Ultralytics.

El modelo resuelve la deteccion de dos clases concretas: llama (`0 = flame`) y humo (`1 = smoke`), con inferencia end-to-end nativa a una resolucion de entrada de 928 pixeles. Su relevancia radica en que ofrece un punto de partida abierto y reproducible para investigacion en deteccion temprana de incendios forestales, con un checkpoint evaluado publicamente sobre el subconjunto FASDD_CV V9.

El repositorio ocupa 1,2 GB y acumula 1080 descargas. No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica a un detector) ni los idiomas soportados, ya que no son magnitudes relevantes para este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), variante small ("s"), inferencia end-to-end |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de deteccion de objetos) |
| Tipos de cuantizacion | no disponible (checkpoint evaluado en FP32) |
| Idiomas soportados | no disponible (modelo visual, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) |
| Resolucion de entrada | 928 px (`imgsz=928`, letterbox de Ultralytics) |
| Clases | 0 = flame, 1 = smoke |
| Libreria | Ultralytics (version evaluada: 8.4.70; ejemplo de inferencia con 8.4.126) |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia YOLO26 de Ultralytics, una arquitectura de deteccion de objetos de una sola etapa (single-stage) con inferencia end-to-end nativa, lo que evita pasos post-procesado adicionales como NMS en el flujo evaluado. La variante "s" corresponde al escalado small de la familia. No se dispone de detalles publicados sobre el numero de capas, los canales internos ni el backbone concreto en la informacion proporcionada.

El entrenamiento se realizo sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`, con dos clases (llama y humo). La evaluacion publicada se llevo a cabo con Ultralytics 8.4.70 sobre una NVIDIA L4 en FP32, sin aumentacion de datos, usando una resolucion nativa de 928 px. No se especifica el numero de tokens (no aplica), la composicion exacta del dataset ni si se emplearon tecnicas de ajuste adicionales como RLHF o DPO (no aplicables a un detector).

## Capacidades

- Deteccion de objetos en imagenes RGB con dos clases: llama y humo.
- Inferencia end-to-end nativa (`end2end=True`) a resolucion 928 px.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por deteccion.
- Umbral de confianza configurable (ejemplo con `conf=0.25`) y limite de detecciones por imagen (`max_det=300`).
- Ajuste de IoU para NMS (`iou=0.70` en el ejemplo).
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, vision generativa, audio ni modo de pensamiento.
- No es un modelo multilingue: es un modelo puramente visual sin componente de lenguaje.

## Casos de uso

- Vigilancia de incendios forestales en camaras fijas: el modelo puede procesar fotogramas RGB de torres de vigilancia y emitir detecciones de llama y humo con cajas y puntuaciones, aprovechando su resolucion de 928 px para detectar columnas de humo lejanas.
- Analisis de imagenes satelitales o aereas de bajo coste: al ser un detector ligero de la variante "s", puede desplegarse en estaciones con GPU moderada para triaje automatico de imagenes de zonas forestales.
- Investigacion academica en deteccion temprana de incendios: el checkpoint evaluado y el protocolo de evaluacion publico (FASDD_CV V9 filtrado) permiten reproducir resultados y comparar variantes.
- Procesamiento por lotes de archivos historicos: el ejemplo de inferencia con `result.save()` permite anotar y revisar grandes volumenes de fotografias de incendios para construir conjuntos etiquetados o auditar detecciones.
- Integracion en pipelines de vision con Ultralytics: al cargarse con `YOLO(weights)` y `hf_hub_download`, se integra directamente en flujos Python existentes de deteccion de objetos.
- Prototipado de sistemas de alerta temprana en entornos controlados: util como componente de investigacion para medir tasas de deteccion en imagenes negativas (4,34% de imagenes negativas con deteccion a confianza 0,25 en el benchmark), aunque no debe usarse para decisiones de emergencia.

## Benchmarks y rendimiento

Evaluacion sobre FASDD_CV V9 test, filtrado para solapamientos conocidos (13.789 imagenes tras excluir 2.095 IDs con solapamiento conocido). Configuracion: Ultralytics 8.4.70, NVIDIA L4, FP32, inferencia end-to-end nativa, sin aumentacion. AP nativo con suelo de confianza 0.001 y hasta 300 detecciones por imagen.

| Metrica | Valor |
|---|---|
| mAP50-95 | 43,58% |
| Recall de cajas (conf. 0,25 / IoU 0,50) | 64,14% |
| Imagenes negativas con deteccion (conf. 0,25) | 211 / 4.863 (4,34%) |

Nota del autor: los disparos en imagenes negativas no equivalen a tasas de falsas alertas de emergencia. El autor advierte que puede quedar solapamiento residual en el subconjunto evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint se evaluo en una NVIDIA L4 en FP32. Al ser un detector de la variante "s" a 928 px, es esperable que quepa en GPU de consumo, pero no se publican cifras de memoria.
- GPU recomendadas: NVIDIA L4 (usada en la evaluacion). No se especifican otras.
- GPU de consumo: no se confirma explicitamente que quepa en RTX 4090 u otras, aunque el tamano del modelo (variante small) sugiere que es viable; no hay dato publicado.
- Opciones de despliegue: Ultralytics (`YOLO`), con `huggingface_hub` para descarga del checkpoint. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El autor enlaza a una pagina de comparacion de modelos del proyecto FireViewer, pero no se incluyen cifras de alternativas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fire Viewer YOLO26S V3 | no disponible | no aplica | mAP50-95 43,58% (FASDD_CV V9) | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso declarado por el autor: solo para investigacion offline, no para decisiones de emergencia.
- Riesgo de falsos positivos: 4,34% de imagenes negativas generaron al menos una deteccion a confianza 0,25 en el benchmark; el autor advierte que esto no equivale a tasa de falsas alertas de emergencia.
- Solapamiento residual en el conjunto de evaluacion: aunque se excluyeron 2.095 IDs con solapamiento conocido, el autor indica que puede quedar solapamiento.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red; las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no aplica (modelo visual); no se documentan limitaciones por condiciones de iluminacion, clima o tipo de vegetacion.
- El umbral de confianza del ejemplo (0,25) es ilustrativo y no una recomendacion de despliegue.
- No se publican datos de parametros, cuantizacion ni requisitos de memoria, lo que dificulta planificar el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px
- Checkpoint evaluado (`best.pt`, revision `0a34e74ba453952b253b8858d6e145884b674250`): https://huggingface.co/fireviewer/yolo26s-flame-smoke-V3-928px/blob/0a34e74ba453952b253b8858d6e145884b674250/best.pt
- Indice de recursos FireViewer: https://huggingface.co/spaces/fireviewer/README/blob/main/docs/RESOURCE_INDEX.md
- Comparativa de modelos FireViewer: https://huggingface.co/spaces/fireviewer/README/blob/main/README.md#model-comparison
- Dataset FASDD_CV (DOI): https://doi.org/10.57760/sciencedb.j00104.00103
- Dataset de entrenamiento: `fireviewer/fireviewer_fire_smoke_flame_v3_native`
- Fotografia Wedge Fire (NPS, dominio publico): https://npgallery.nps.gov/AssetDetail/5b0434ca-0d09-42d9-b9a7-0b2a1371bfc2
- Fotografia KNP Complex (NPS, dominio publico): https://npgallery.nps.gov/AssetDetail/704a5870-6772-4288-82f1-f39628facab4
