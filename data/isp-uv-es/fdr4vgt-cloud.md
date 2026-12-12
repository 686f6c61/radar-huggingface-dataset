# isp-uv-es/FDR4VGT-CLOUD

## Resumen

FDR4VGT-CLOUD es un modelo de segmentacion semantica binaria especializado en la deteccion de nubes sobre imagenes de satelite de resolucion de 1 km. Lo desarrolla el Image Processing Laboratory (IPL) de la Universitat de Valencia en el marco del proyecto FDR4VGT de la Agencia Espacial Europea (ESA), liderado por VITO. El modelo produce una mascara de nubosidad (probabilidad de nube por pixel) para el registro FDR4VGT, que es el reprocesamiento de los archivos SPOT-VGT y Proba-V.

La relevancia del modelo reside en que un unico checkpoint cubre tres sensores distintos (VGT-1, VGT-2 y Proba-V) a 1 km, lo que simplifica el pipeline operativo de enmascaramiento de nubes en series temporales largas de observacion de la Tierra. La arquitectura es una DeepLabV3 con encoder MobileNetV2 complementada con una rama MLP pixel a pixel, con 12,65 millones de parametros. La entrada son cuatro bandas de reflectancia en el techo de la atmosfera (azul, rojo, NIR y SWIR) en teselas de 512 x 512.

El modelo se publica con pesos en formato torch.export (no safetensors de pesos completos, aunque el ejemplo de datos usa safetensors) bajo licencia CC0-1.0, y va acompanado de un articulo enviado a IEEE Geoscience and Remote Sensing Letters en 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3 con encoder MobileNetV2 + rama MLP pixel a pixel (1x1); fusion con convolucion 1x1 |
| Parametros totales | 12,65 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 512 x 512 pixeles, 4 bandas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | CC0-1.0 |
| Formato de pesos | torch.export (torch 2.7.0 para modelo operativo y ensemble; torch 2.5.x para los 19 checkpoints de ablacion); ejemplo de datos en safetensors |

## Arquitectura y entrenamiento

El modelo combina dos ramas: una DeepLabV3 con encoder MobileNetV2 y una MLP pixel a pixel (1x1). Una convolucion 1x1 fusiona ambas ramas y la salida es una probabilidad de nube por pixel, con la sigmoide incluida dentro del grafo exportado. La entrada son cuatro reflectancias TOA (azul, rojo, NIR, SWIR) en rango nominal 0 a 2,05, no niveles digitales. El modelo opera sobre teselas de 512 x 512 con batch entre 1 y 256.

El entrenamiento parte de una etapa de preentrenamiento debil y despues se afina sobre escenas anotadas manualmente: 78 escenas anotadas (66 de entrenamiento y 12 de validacion), con 31 escenas reservadas que nunca entraron en entrenamiento. Las mascaras se dibujaron con la herramienta IRIS. El conjunto de test tiene 81 escenas: 24 escenas pixel de Proba-V, 8 escenas pixel de SPOT-VGT y 49 escenas Proba-V anotadas con puntos. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset de preentrenamiento debil, ni si hubo RLHF o DPO (no aplica en un modelo de segmentacion).

## Capacidades

- Segmentacion semantica binaria de nubes sobre imagenes de satelite de 1 km (probabilidad por pixel).
- Cobertura multisensor: un unico modelo para VGT-1, VGT-2 y Proba-V.
- Procesamiento de escenas completas mediante `predict_large` con teselado interno y batch configurable.
- Manejo de valores nodata (parametro `nodata` en la prediccion).
- Salida de probabilidad calibrada con umbral recomendado de 0,5.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingues ni de generacion de texto.
- Capacidad especial: exportacion con torch.export y carga via mlstac; ensemble de 6 miembros disponible ademas del modelo unico.

## Casos de uso

- Enmascaramiento operativo de nubes en el registro FDR4VGT: aplicar el modelo a cada escena del archivo reprocesado de SPOT-VGT y Proba-V para generar mascaras de nubosidad coherentes entre sensores, evitando mantener un modelo distinto por sensor.
- Generacion de series temporales limpias de reflectancia: usar la mascara para filtrar pixeles contaminados antes de calcular indices de vegetacion (NDVI, etc.) en estudios de cambio climatico y fenologia.
- Control de calidad en pipelines de ingestion: descartar o marcar escenas con alta cobertura nubosa antes de almacenarlas en un catalogo de datos de observacion de la Tierra.
- Preprocesado para modelos aguas abajo: alimentar modelos de clasificacion de cobertura del suelo o de deteccion de cambios con imagenes en las que las nubes ya estan enmascaradas.
- Validacion y calibracion de productos de nubosidad existentes: comparar la mascara del modelo con las bandas de calidad oficiales de Proba-V y SPOT-VGT para detectar discrepancias.
- Investigacion en segmentacion multisensor: usar los 19 checkpoints de ablacion (7 globales, 6 Proba-V, 6 SPOT-VGT) para estudiar el efecto de entrenar por sensor frente a entrenar de forma global.
- Despliegue en entornos con GPU modesta: al tener solo 12,65 M de parametros, cabe en GPUs de consumo para procesar lotes de teselas de 512 x 512.

## Benchmarks y rendimiento

Resultados sobre escenas de test no usadas en entrenamiento, con umbral 0,5:

| Conjunto de test | Escenas | Anotacion | F2 | IoU | Kappa |
|---|---|---|---|---|---|
| Proba-V | 49 | puntos | 0,889 | 0,840 | 0,806 |
| SPOT-VGT | 8 | pixeles | 0,929 | 0,849 | 0,819 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos de deteccion de nubes (por ejemplo, modelos especificos de Proba-V o de Sentinel-2).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 12,65 M de parametros en fp32 el modelo ocupa del orden de decenas de MB, y el cuello de botella es el tamano de las teselas y el batch, no los pesos.
- GPU recomendadas: cualquier GPU con CUDA; el ejemplo oficial usa `device="cuda"` si esta disponible y cae a CPU en caso contrario.
- Cabe en GPU de consumo: si, por el reducido numero de parametros; no se especifican modelos concretos.
- Opciones de despliegue: carga via `mlstac` (version 0.4.9) con `torch==2.7.0` y `rasterio`; el modelo se exporta con torch.export, por lo que no es compatible con llama.cpp, Ollama, vLLM ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de deteccion de nubes (por ejemplo, modelos especificos de Sentinel-2 o de Proba-V de otros autores), ni datos de parametros, contexto o licencia de alternativas.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en nubosidad sobre imagenes de satelite de 1 km; no sirve para otras tareas de vision ni de texto.
- La entrada debe ser reflectancia TOA en rango 0 a 2,05, no niveles digitales; pasar DN produce resultados invalidos.
- El modelo fue entrenado y evaluado solo sobre SPOT-VGT y Proba-V; su generalizacion a otros sensores no esta documentada.
- El conjunto de test de SPOT-VGT tiene solo 8 escenas, por lo que las metricas de ese sensor tienen alta incertidumbre estadistica.
- El conjunto de test de Proba-V de 49 escenas usa anotacion por puntos, no por pixeles, lo que limita la comparabilidad con metricas pixel a pixel.
- Riesgo de sesgo: la distribucion de escenas anotadas (78 escenas) puede no cubrir todas las condiciones atmosfericas, latitudes o estaciones; no se documenta analisis de sesgo.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero el modelo puede producir falsos positivos o negativos en bordes de nube, sombras o superficies brillantes (nieve, desiertos).
- Restricciones de licencia: los pesos son CC0-1.0, pero las imagenes SPOT-VGT y Proba-V usadas para entrenar y evaluar siguen los terminos del archivo FDR4VGT; los datos de anotacion no se redistribuyen y estan disponibles solo bajo peticion.
- Compatibilidad estricta de version: torch.export rechaza cargar archivos escritos por otra version de torch; el modelo operativo y el ensemble requieren torch 2.7.0 y los checkpoints de ablacion requieren torch 2.5.x.
- No se redistribuyen los datos de entrenamiento; solo se publican pesos, configuracion y el ejemplo de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isp-uv-es/FDR4VGT-CLOUD
- Codigo en GitHub: https://github.com/IPL-UV/fdr4vgt-cloud
- Notebook quickstart en GitHub: https://github.com/IPL-UV/fdr4vgt-cloud/blob/main/notebooks/01_quickstart.ipynb
- Notebook quickstart en Colab: https://colab.research.google.com/github/IPL-UV/fdr4vgt-cloud/blob/main/notebooks/01_quickstart.ipynb
- Dataset de ejemplo ProbaV-SPOT: https://huggingface.co/datasets/isp-uv-es/ProbaV-SPOT
- Terrascope (VITO), proveedor de reflectancia Proba-V / SPOT-VGT: https://terrascope.be
- Articulo: Contreras, Aybar, Gomez-Chova, "A multisensor deep learning framework for robust cloud segmentation in SPOT-VGT and Proba-V", IEEE Geoscience and Remote Sensing Letters, enviado 2026 (sin enlace directo disponible)
- Licencia CC0-1.0: https://creativecommons.org/publicdomain/zero/1.0/
