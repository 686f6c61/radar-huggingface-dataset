# earthmapps/dl-workflow-cs2-crop-fm

## Resumen

Crop-FM es una cabeza de segmentación semántica (ASPP) de 0,39 M de parámetros entrenada sobre los embeddings anuales congelados de AlphaEarth Foundations para cartografiar tipos de cultivo y coberturas del suelo a 10 m en una región de Suiza de 52,48 × 52,48 km. Lo desarrolla el autor `earthmapps` (equipo Earth Observation, vinculado al dataset SwissCrop25) y se publica como parte del caso de estudio de cultivos del preprint *From Application to Evidence: A Decision Workflow for Deep Learning in Remote Sensing*.

El modelo no modifica ni reentrena el modelo de embeddings: recibe el embedding anual de AlphaEarth con forma (B, 64, H, W) y devuelve logits (B, 22, H, W) para 20 clases efectivas de `Crop_Label_lv2` de SwissCrop25 (el id 0 es fondo y nunca es una predicción correcta; el id 4, Rice, se excluyó del entrenamiento). Es relevante ahora porque demuestra una alternativa ligera y reproducible al entrenamiento desde cero de modelos como TSViT sobre series temporales de Sentinel-2, con un backbone congelado y una cabeza entrenable de menos de 400 000 parámetros.

Para 2025 obtiene un macro F1 de 66,8 % ± 0,6 y una exactitud global de 82,4 % ± 0,1 en el año de test (media sobre tres semillas). El repositorio ocupa 0,0 GB y acumula 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de segmentacion semantica ASPP sobre embeddings congelados de AlphaEarth Foundations (modelo base tipo embedding geoespacial) |
| Parametros totales | 0,39 M (solo la cabeza ASPP; el modelo de embeddings no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana espacial de 128 × 128 px (1,28 km) en entrenamiento, convolucional con relleno cero (solo probada a 128 px) |
| Tipos de cuantizacion | Embeddings de entrada almacenados como int8 y deconvolucionados con `dequantize_torch`; pesos de la cabeza en safetensors (cuantizacion adicional no disponible) |
| Idiomas soportados | No disponible (modelo de vision/segmentacion, no de texto) |
| Licencia | CC BY 4.0 para los pesos; MIT para el codigo |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`, `metrics.json` y `classes.json` por run |
| Entrada | Embedding anual AlphaEarth, forma (B, 64, H, W), 10 m/pixel |
| Salida | Logits (B, 22, H, W), 20 clases efectivas + fondo/no etiquetado (id 0) y Rice excluida (id 4) |
| Checkpoints | 15 checkpoints (5 folds leave-one-year-out × 3 semillas: 7777, 7778, 7779) |
| Datos de entrenamiento | SwissCrop25 (`EOA-team/SwissCrop25`, revision `5e68643e...`) y AlphaEarth Foundations Satellite Embedding V1, anual, version 2.1 |
| Region y periodo | Una region suiza de 52,48 × 52,48 km (1 681 tiles), anos 2021-2025 |
| Libreria / pipeline | PyTorch, `image-segmentation` |

## Arquitectura y entrenamiento

La cabeza es un bloque ASPP (Atrous Spatial Pyramid Pooling) de 128 canales que combina una rama 1 × 1 con cuatro ramas 3 × 3 de tasas de dilatacion 1, 2, 4 y 8, lo que da un campo receptivo maximo de 17 × 17 px (170 m). Es completamente convolucional con relleno cero, por lo que admite tamaños distintos de 128 px, aunque solo se ha probado con tiles de 128 px. El modelo de embeddings AlphaEarth Foundations (version 2.1, Earth Engine `GOOGLE/SATELLITE_EMBEDDING/V1/ANNUAL`) se mantiene congelado durante todo el entrenamiento.

El entrenamiento usa AdamW con tasa de aprendizaje 0,001 y weight decay 0,01, batch de 16 tiles, perdida de entropia cruzada balanceada por clase con beta = 0,99999, sin aumentos de datos, programador ReduceLROnPlateau (paciencia 3, factor 0,1), hasta 200 epocas con parada temprana tras 10 epocas sin mejora y seleccion del checkpoint con mejor macro IoU de validacion. La validacion sigue un esquema leave-one-year-out: para `test_<ano>` se entrena con los otros tres anos y se valida con el ano anterior (2022 para `test_2021`). Las etiquetas provienen de declaraciones de agricultores mas cinco clases de cobertura swissTLM3D rasterizadas a 10 m por cobertura fraccional. No se documenta RLHF, DPO ni ningun otro paso de ajuste por preferencias.

## Capacidades

- Clasificacion de tipos de cultivo y coberturas del suelo a 10 m de resolucion, con 20 clases de `Crop_Label_lv2` (SwissCrop25).
- Segmentacion semantica densa por pixel a partir de un embedding anual de 64 canales.
- Referencia concreta de 10 m/pixel y campo receptivo de hasta 170 m, adecuada para parcelas agricolas de escala de decenas a cientos de metros.
- Evaluacion estandarizada con macro F1 y exactitud global por pixel e intervalos derivados de tres semillas.
- Integrable en flujos de teledeteccion en Python con PyTorch, safetensors y huggingface_hub.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni vision en el sentido de VLM: es un modelo puramente de segmentacion sobre embeddings precalculados.

## Casos de uso

- Cartografiado anual de cultivos en Suiza: dado el embedding anual de AlphaEarth de un ano, la cabeza produce un mapa de 20 clases a 10 m para la region de estudio de 52,48 km de lado, con macro F1 de referencia del 65-67 % y exactitud global del 80-82 % en anos no vistos.
- Monitorizacion de rotaciones de cultivo: ejecutando el modelo ano a ano sobre la misma region se obtienen series de mapas alineados que permiten detectar cambios de uso y rotaciones, ya que el modelo se valida precisamente en regimen leave-one-year-out.
- Prototipado rapido de pipelines de teledeteccion: al congelar el modelo de embeddings y entrenar solo 0,39 M de parametros, un equipo puede reproducir el experimento con recursos de GPU muy modestos antes de invertir en un modelo desde cero como Crop-Task.
- Comparacion metodologica de foundation models frente a entrenamiento desde cero: sirve como brazo de referencia frente a `earthmapps/dl-workflow-cs2-crop-task` (TSViT sobre series temporales de Sentinel-2) en el mismo caso de estudio.
- Analisis de cultivos permanentes y horticultura: es posible evaluar el comportamiento del modelo sobre clases poco frecuentes, aunque el autor advierte de que sus puntuaciones son inestables por el bajo numero de pixeles.
- Generacion de mapas tematicos para investigacion agroambiental: el checkpoint `test_2025/seed7779` es el que produce el mapa de 2025 del preprint, por lo que permite replicar exactamente esa figura.
- Uso como componente intermedio en un sistema mayor de observacion de la Tierra: la salida de logits puede combinarse con reglas zonales, estadisticas parcelarias o postprocesado para informes de cobertura del suelo.

## Benchmarks y rendimiento

Resultados publicados en la model card (macro F1 y exactitud global por pixel en el ano de test, media ± desviacion tipica sobre tres semillas, unidad fraccion convertida a porcentaje):

| Modelo | Ano de test | Macro F1 (%) | Exactitud global (%) | Semilla usada para el mapa |
|---|---|---|---|---|
| aspp_head | 2021 | 65,5 ± 0,3 | 81,1 ± 0,1 | 7779 |
| aspp_head | 2022 | 66,3 ± 0,5 | 82,3 ± 0,2 | 7778 |
| aspp_head | 2023 | 65,3 ± 0,8 | 82,3 ± 0,2 | 7778 |
| aspp_head | 2024 | 64,7 ± 0,3 | 80,6 ± 0,2 | 7779 |
| aspp_head | 2025 | 66,8 ± 0,6 | 82,4 ± 0,1 | 7779 |
| aspp_head | todos | 65,7 | 81,8 | - |

Las metricas son acuerdo con las etiquetas de SwissCrop25 y provienen de `metrics.json`. La comparacion con intervalos de confianza sobre los folds frente a Crop-Task se remite al preprint, que no esta enlazado en la informacion proporcionada.

## Requisitos de hardware

- VRAM para la cabeza: al tratarse de una ASPP de 0,39 M de parametros, el consumo de memoria es marginal (del orden de unos pocos MB en float32), pero la mayoria del coste lo impone el embedding de entrada (B, 64, H, W) y el tamano del mosaico procesado.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA soportada por PyTorch; no hay requisitos especificos documentados. Es viable incluso en CPU para tiles de 128 × 128 px.
- GPU de consumo: cabe en cualquier GPU de consumo actual y en CPU; no es comparable a un LLM de miles de millones de parametros.
- Despliegue: inferencia directa en PyTorch con `safetensors.torch.load_file` y la clase `ASPPHead` del repositorio (`case study 3/case study 3.2/src/models.py`). No se ha documentado integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crop-FM (este modelo) | 0,39 M (cabeza; embeddings congelados) | Embedding anual 64 canales a 10 m, tiles 128 px | Macro F1 65,7 % (media), exactitud global 81,8 % en el ano de test | CC BY 4.0 (pesos), MIT (codigo) | Hugging Face |
| Crop-Task (`earthmapps/dl-workflow-cs2-crop-task`) | No disponible | Series temporales de Sentinel-2 | Entrenado desde cero; comparacion detallada en el preprint (no disponible en la informacion proporcionada) | No disponible | Hugging Face |
| AlphaEarth Foundations Satellite Embedding V1 | No disponible | Embeddings anuales geoespaciales | No es un modelo de clasificacion directa; se usa como backbone congelado | Uso via Earth Engine; terminos no disponibles | Earth Engine, `GOOGLE/SATELLITE_EMBEDDING/V1/ANNUAL` |

No se dispone de datos comparativos adicionales con otras cabezas de segmentacion sobre Sentinel-2 en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance geografico estrecho: entrenado y probado en una unica region de Suiza de 52,48 × 52,48 km; el autor indica que no se ha probado en otras regiones, por lo que extrapolar fuera de ella no es fiable.
- Evaluacion solo en anos nuevos dentro de la misma region; no hay validacion espacial (leave-one-region-out).
- Tamano de entrada: solo se probaron tiles de 128 × 128 px; otros tamanos funcionan por ser convolucional con relleno cero, pero no estan validados.
- Clases de fondo y exclusion: el id 0 es fondo y nunca es una prediccion correcta; el id 4 (Rice) nunca se entreno.
- Clases con muy pocos pixeles (Perennial Horticulture, Greenhouses) presentan puntuaciones inestables.
- El etiquetado de referencia son declaraciones de agricultores, con errores propios, de modo que el techo de rendimiento esta acotado por esas etiquetas.
- Dependencia de version: debe usarse AlphaEarth model version 2.1; embeddings de otras versiones pueden producir resultados distintos.
- Los embeddings de AlphaEarth no se redistribuyen en el repositorio; hay que exportarlos con el notebook `scripts/01_data_collection/collect_ae_embeddings.ipynb`.
- Licencia CC BY 4.0 en los pesos: permite uso comercial con atribucion; el codigo es MIT. Es necesario citar el preprint, SwissCrop25 y AlphaEarth Foundations.
- El repositorio aparece con 0 GB de tamano y 0 descargas, y el preprint aun figuran como TODO en la model card; conviene comprobar la disponibilidad final de los enlaces antes de citarlo.
- Riesgo de error en produccion por cambios en la disponibilidad de AlphaEarth en Earth Engine o por revisiones del dataset SwissCrop25.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/earthmapps/dl-workflow-cs2-crop-fm
- Dataset de etiquetas SwissCrop25: https://huggingface.co/datasets/EOA-team/SwissCrop25
- Modelo comparativo Crop-Task: https://huggingface.co/earthmapps/dl-workflow-cs2-crop-task
- Preprint *From Application to Evidence: A Decision Workflow for Deep Learning in Remote Sensing*: enlace no disponible (figura como TODO en la model card)
- Repositorio de codigo (GitHub): enlace no disponible (figura como TODO en la model card)
- AlphaEarth Foundations: referenciado como Brown et al., 2025, sin URL en la informacion proporcionada.
