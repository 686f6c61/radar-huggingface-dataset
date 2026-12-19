# fireviewer/yolo11m-fire-smoke-histrical-first

## Resumen

YOLO11M Historical es un modelo de deteccion de objetos basado en la arquitectura YOLO11 en su variante mediana (M), desarrollado por el proyecto FireViewer y publicado en Hugging Face. Su proposito es detectar fuego y humo visibles en imagenes RGB, devolviendo cajas delimitadoras y puntuaciones de confianza. Resuelve el problema de la deteccion temprana de incendios forestales mediante vision por computador, un caso de uso critico para vigilancia ambiental y sistemas de alerta temprana.

El modelo se distribuye como un checkpoint de Ultralytics (`best.pt`) entrenado sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`, con dos clases: `0 = fire` y `1 = smoke`. La inferencia se realiza con la libreria Ultralytics a `imgsz=928`, un tamano de entrada superior al estandar de 640 que favorece la deteccion de objetos pequenos como columnas de humo lejanas. El repositorio ocupa 0,2 GB y acumula 874 descargas.

Su relevancia actual radica en que ofrece un punto de partida reproducible y evaluado publicamente sobre el subconjunto FASDD_CV, con metricas detalladas y un checkpoint fijado por revision, lo que facilita la comparacion con otros detectores de incendios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante M, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint FP32 evaluado; cuantizaciones no documentadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, formato Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en variante mediana, un detector de objetos de una sola etapa que combina un backbone de extraccion de caracteristicas con un cuello de agregacion multiescala y una cabeza de prediccion densa. La entrada se procesa a `imgsz=928` mediante letterbox RGB de Ultralytics, y la salida son cajas delimitadoras con clase y confianza para las dos clases definidas (`fire` y `smoke`).

El entrenamiento se realizo sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`. No se documentan en la informacion disponible el numero de imagenes de entrenamiento, la composicion exacta del dataset, el numero de epocas ni si se aplicaron tecnicas de aumento de datos durante el entrenamiento. La evaluacion publicada se ejecuto con Ultralytics `8.4.210` sobre una NVIDIA L4 en FP32, con NMS consciente de clase a IoU 0,70, sin aumento, suelo de confianza de 0,001 y hasta 300 detecciones por imagen. La etiqueta original `fire` se mapea a `flame` unicamente para el benchmark.

## Capacidades

- Deteccion de fuego y humo visibles en imagenes RGB, con salida de cajas delimitadoras y puntuaciones de confianza.
- Dos clases: `0 = fire` y `1 = smoke`.
- Inferencia a resolucion `imgsz=928`, adecuada para objetos pequenos o lejanos.
- Procesamiento de imagenes individuales mediante la API de Ultralytics (`YOLO.predict`).
- Salida visual con cajas y puntuaciones superpuestas (`result.save`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo de vision puro.
- No dispone de modo de razonamiento ni capacidades de audio o video nativas.

## Casos de uso

- Vigilancia forestal con camaras fijas: el modelo puede procesar fotogramas periodicos de torres de vigilancia y emitir detecciones de humo o fuego con su confianza asociada, gracias a la resolucion de entrada de 928 px que mejora la deteccion de columnas de humo lejanas.
- Analisis offline de imagenes historicas de incendios: util para investigacion y catalogacion de fotografias de archivo, como demuestran los ejemplos de inferencia sobre imagenes del Wedge Fire y el KNP Complex del Servicio de Parques Nacionales de EE. UU.
- Prototipado de sistemas de alerta temprana en entornos de investigacion: sirve como linea base reproducible para comparar detectores sobre el subconjunto FASDD_CV antes de escalar a produccion.
- Monitorizacion de zonas industriales o rurales con camaras IP: integrable en pipelines de vision que capturan imagenes y ejecutan el detector para generar alertas revisables por operadores humanos.
- Etiquetado asistido de datasets: el modelo puede preanotar imagenes con cajas de fuego y humo para acelerar la creacion de nuevos conjuntos de datos, que luego se corrigen manualmente.
- Evaluacion comparativa de detectores: su checkpoint fijado por revision y sus metricas publicadas permiten reproducir el benchmark y comparar con otros modelos del catalogo FireViewer.

## Benchmarks y rendimiento

Evaluacion sobre el subconjunto FASDD_CV V9 test, filtrado para solapamientos conocidos (13.789 imagenes tras excluir 2.095 IDs con solapamiento conocido; pueden quedar solapamientos adicionales). Fecha de evaluacion: 9 de diciembre de 2026.

| Metrica | Valor |
|---|---:|
| mAP50-95 | 46,79 % |
| Recall de cajas a conf. 0,25 / IoU 0,50 | 69,15 % |
| Imagenes negativas con deteccion a conf. 0,25 | 291 / 4.863 (5,98 %) |

Condiciones: Ultralytics 8.4.210, NVIDIA L4, FP32, NMS consciente de clase (IoU 0,70), sin aumento, suelo de confianza 0,001 y hasta 300 detecciones por imagen. El autor advierte que los disparos sobre imagenes negativas no equivalen a tasas de falsas alarmas de emergencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un detector YOLO11M a 928 px suele requerir del orden de 1-2 GB en FP32 y menos en FP16, pero el dato no esta publicado.
- GPU recomendadas: la evaluacion se realizo en NVIDIA L4; por tamano del modelo, tambien es viable en GPU consumer de gama media y alta.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 4 GB o mas de VRAM (dato no confirmado en la informacion disponible).
- Opciones de despliegue: Ultralytics (libreria oficial, version evaluada 8.4.210), exportacion a formatos soportados por Ultralytics (no documentada en la ficha); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos comparativos con otros modelos concretos. El autor enlaza a una pagina de comparacion de modelos del catalogo FireViewer, pero los resultados de esa comparacion no estan incluidos en la informacion proporcionada. Como referencia de categoria, los detectores YOLO de una etapa (YOLOv8, YOLO11 en variantes S/M/L) son los comparables naturales, pero no se dispone de sus metricas sobre este mismo benchmark en la informacion disponible.

## Limitaciones y advertencias

- Uso previsto por el autor: investigacion offline, no para decisiones de emergencia.
- Riesgo de falsos positivos: un 5,98 % de imagenes negativas generaron al menos una deteccion a confianza 0,25; el autor advierte que esta metrica no equivale a una tasa de falsas alarmas en produccion.
- Solapamientos residuales en el conjunto de test: tras excluir 2.095 IDs conocidos, pueden permanecer solapamientos que afecten a las metricas.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red; las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen.
- El umbral de confianza 0,25 del ejemplo es ilustrativo y no una recomendacion de despliegue.
- No se documentan sesgos especificos, pero el rendimiento puede degradarse en condiciones de iluminacion, clima o vegetacion distintas a las del dataset de entrenamiento.
- Modelo de vision puro: no procesa texto ni mantiene contexto conversacional.
- No se dispone de informacion sobre cuantizaciones, latencias ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/fireviewer/yolo11m-fire-smoke-histrical-first
- Checkpoint evaluado (`best.pt`, revision fijada): https://huggingface.co/fireviewer/yolo11m-fire-smoke-histrical-first/blob/96c02e0404ff47db85b0aca2b66046d3564bb8b9/best.pt
- Catalogo FireViewer: https://huggingface.co/spaces/fireviewer/README/blob/main/docs/RESOURCE_INDEX.md
- Comparacion de modelos FireViewer: https://huggingface.co/spaces/fireviewer/README/blob/main/README.md#model-comparison
- Dataset FASDD_CV (DOI): https://doi.org/10.57760/sciencedb.j00104.00103
- Imagen de ejemplo Wedge Fire (NPS): https://npgallery.nps.gov/AssetDetail/5b0434ca-0d09-42d9-b9a7-0b2a1371bfc2
- Imagen de ejemplo KNP Complex (NPS): https://npgallery.nps.gov/AssetDetail/704a5870-6772-4288-82f1-f39628facab4
