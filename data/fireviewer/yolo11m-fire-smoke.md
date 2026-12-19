# fireviewer/yolo11m-fire-smoke

## Resumen

Fire Viewer · YOLO11M Historical es un modelo de deteccion de objetos basado en YOLO11M, desarrollado por fireviewer y publicado en Hugging Face. Su tarea es detectar fuego y humo visibles en imagenes RGB, devolviendo cajas delimitadoras con puntuaciones de confianza para dos clases: `fire` (fuego) y `smoke` (humo). El modelo se distribuye como un checkpoint `best.pt` compatible con la libreria Ultralytics y esta orientado a investigacion offline, no a decisiones de emergencia.

El modelo se entrena sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native` y se evalua en un subconjunto de FASDD_CV V9 filtrado por solapamientos conocidos (13.789 imagenes tras excluir 2.095 IDs solapados). En esa evaluacion obtiene un mAP50-95 del 46,79 %, una recall de cajas del 69,15 % con confianza 0,25 e IoU 0,50, y dispara deteccion en el 5,98 % de las imagenes negativas (291 de 4.863).

Es relevante para desarrolladores e investigadores que necesitan un detector especializado de fuego y humo con pesos abiertos, entrenado sobre datos de incendios forestales, y con una evaluacion publicada que incluye metricas de falsos positivos sobre imagenes sin fuego. El repositorio ocupa 0,2 GB y acumula 874 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11M (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint FP32 en la evaluacion; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) |
| Entrada | Imagen RGB, letterbox Ultralytics, `imgsz=928` |
| Clases | `0 = fire`, `1 = smoke` |
| Libreria | Ultralytics (version recomendada `8.4.210`) |
| Dataset de entrenamiento | `fireviewer/fireviewer_fire_smoke_flame_v3_native` |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11M de Ultralytics, un detector de objetos de una etapa que predice cajas delimitadoras y clases directamente sobre la imagen de entrada. La inferencia documentada usa `imgsz=928`, letterbox de Ultralytics, NMS consciente de clase con IoU 0,70, sin aumento de datos, y hasta 300 detecciones por imagen. La evaluacion se realizo con Ultralytics `8.4.210` sobre una NVIDIA L4 en FP32.

El entrenamiento se realizo sobre el dataset `fireviewer/fireviewer_fire_smoke_flame_v3_native`. La model card no detalla el numero de imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino o aumento de datos durante el entrenamiento. La evaluacion publicada se hizo sobre un subconjunto de FASDD_CV V9 con 13.789 imagenes tras excluir 2.095 IDs con solapamientos conocidos, y la propia model card advierte de que pueden quedar solapamientos adicionales. La etiqueta original `fire` se mapea a `flame` unicamente para efectos del benchmark.

## Capacidades

- Deteccion de fuego y humo visibles en imagenes RGB, con dos clases (`fire` y `smoke`).
- Devuelve cajas delimitadoras (`xyxy`), clase y puntuacion de confianza por deteccion.
- Inferencia por imagen individual mediante la API `YOLO.predict` de Ultralytics.
- Parametros de inferencia configurables: `imgsz`, `conf`, `max_det`, `iou`, `augment`.
- Guardado de imagenes anotadas con las predicciones (`result.save`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues, al ser un modelo de vision puro.
- No se documentan capacidades de vision multimodal, audio ni modo de razonamiento.

## Casos de uso

- Investigacion offline sobre deteccion de incendios forestales: el modelo permite reproducir la evaluacion publicada sobre FASDD_CV V9 y comparar resultados con otros checkpoints del catalogo FireViewer mediante la configuracion documentada (`imgsz=928`, `conf=0.25`, `iou=0.70`, `max_det=300`).
- Analisis retrospectivo de imagenes de archivo: procesar fotografias historicas de incendios (por ejemplo, Wedge Fire o KNP Complex) para localizar y cuantificar visualmente la presencia de fuego y humo, con las cajas y puntuaciones como salida revisable por un analista.
- Etiquetado asistido de datasets: usar las predicciones como propuestas iniciales de cajas para acelerar la anotacion manual de imagenes de incendios, siempre con revision humana posterior.
- Sistemas de monitorizacion de camaras con revision humana: integrar el detector en un pipeline que marque imagenes candidatas para que un operador las revise, teniendo en cuenta que el 5,98 % de imagenes negativas dispara deteccion a confianza 0,25 y que el modelo no esta pensado para decisiones de emergencia.
- Evaluacion de falsos positivos en escenarios con imagenes sin fuego: la metrica publicada de imagenes negativas con deteccion permite caracterizar el comportamiento del modelo antes de desplegarlo en un contexto concreto.
- Prototipado de aplicaciones de vision con Ultralytics: al ser un checkpoint `best.pt` estandar, puede cargarse con `YOLO(weights)` y servir como base para experimentos de deteccion de fuego y humo en entornos de investigacion.
- Comparativa de modelos del catalogo FireViewer: la model card enlaza a una pagina de comparacion de modelos sobre el mismo test, lo que permite usar este checkpoint como referencia en estudios comparativos de detectores de incendios.

## Benchmarks y rendimiento

Evaluacion sobre FASDD_CV V9, subconjunto filtrado por solapamientos conocidos (13.789 imagenes tras excluir 2.095 IDs). Ultralytics `8.4.210`, NVIDIA L4, FP32, NMS consciente de clase con IoU 0,70, sin aumento de datos, piso de confianza 0,001 y hasta 300 detecciones por imagen para AP nativo.

| Metrica | Valor |
|---|---:|
| mAP50-95 | 46,79 % |
| Recall de cajas (conf. 0,25 / IoU 0,50) | 69,15 % |
| Imagenes negativas con deteccion (conf. 0,25) | 291 / 4.863 (5,98 %) |

La model card advierte de que los disparos sobre imagenes negativas no equivalen a tasas de falsas alertas de emergencia. No se publican resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la informacion disponible, al no ser aplicables a un modelo de deteccion de objetos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; la evaluacion se realizo en una NVIDIA L4 en FP32.
- GPU recomendadas: NVIDIA L4 es la GPU documentada en la evaluacion. No se especifican otras GPU recomendadas.
- Cabe en GPU de consumo: no disponible; no se documenta el comportamiento en GPU de consumo como RTX 4090.
- Opciones de despliegue: Ultralytics `8.4.210` con `YOLO(weights)` y `predict`; descarga del checkpoint mediante `huggingface_hub.hf_hub_download`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card enlaza a una pagina de comparacion de modelos del catalogo FireViewer sobre el mismo test de FASDD_CV V9, pero no se proporcionan en la informacion disponible los datos concretos de esos modelos comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fireviewer/yolo11m-fire-smoke | no disponible | no aplica | mAP50-95 46,79 %; recall 69,15 %; 5,98 % de negativas con deteccion | AGPL-3.0 | Hugging Face |
| Otros modelos del catalogo FireViewer | no disponible | no aplica | no disponible | no disponible | enlazados desde la model card |

## Limitaciones y advertencias

- El modelo esta declarado para investigacion offline y no para decisiones de emergencia; no debe usarse como sistema de alerta temprana sin validacion adicional.
- El 5,98 % de imagenes negativas del test dispara al menos una deteccion a confianza 0,25, lo que implica un riesgo de falsos positivos en escenarios reales; la model card aclara que esta metrica no equivale a una tasa de falsas alertas de emergencia.
- La evaluacion se realizo sobre un subconjunto de FASDD_CV V9 tras excluir 2.095 IDs con solapamientos conocidos, pero la model card advierte de que pueden quedar solapamientos adicionales, lo que podria inflar ligeramente las metricas.
- La licencia es AGPL-3.0, con implicaciones para uso comercial y distribucion de software derivado; las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen.
- No se documentan sesgos conocidos, limitaciones de idioma (no aplica) ni restricciones adicionales de uso comercial mas alla de la licencia AGPL-3.0.
- No se documentan cuantizaciones ni requisitos de hardware detallados, lo que limita la planificacion de despliegues en produccion.
- El umbral de confianza 0,25 usado en los ejemplos es ilustrativo y no una recomendacion de despliegue, segun la propia model card.
- La model card esta redactada parcialmente en frances e ingles; la informacion tecnica disponible es limitada en cuanto a datos de entrenamiento y parametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo11m-fire-smoke
- Checkpoint evaluado (`best.pt`): https://huggingface.co/fireviewer/yolo11m-fire-smoke-histrical-first/blob/96c02e0404ff47db85b0aca2b66046d3564bb8b9/best.pt
- Catalogo FireViewer: https://huggingface.co/spaces/fireviewer/README/blob/main/docs/RESOURCE_INDEX.md
- Comparacion de modelos: https://huggingface.co/spaces/fireviewer/README/blob/main/README.md#model-comparison
- Dataset FASDD_CV (DOI): https://doi.org/10.57760/sciencedb.j00104.00103
- Dataset de entrenamiento: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Imagen Wedge Fire (U.S. National Park Service): https://npgallery.nps.gov/AssetDetail/5b0434ca-0d09-42d9-b9a7-0b2a1371bfc2
- Imagen KNP Complex (U.S. National Park Service): https://npgallery.nps.gov/AssetDetail/704a5870-6772-4288-82f1-f39628facab4
