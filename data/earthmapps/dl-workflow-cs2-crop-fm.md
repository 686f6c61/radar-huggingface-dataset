# earthmapps/dl-workflow-cs2-crop-fm

## Resumen

Crop-FM es una cabeza de segmentación semántica ligera (ASPP, 0,39 M de parámetros) entrenada sobre embeddings anuales congelados de AlphaEarth Foundations para cartografiar tipos de cultivo y cobertura del suelo a 10 m de resolución en una región de Suiza. Lo desarrolla el autor earthmapps como parte del caso de estudio de cultivos del preprint *From Application to Evidence: A Decision Workflow for Deep Learning in Remote Sensing*, y se publica como alternativa de enfoque "foundation model" frente a un TSViT entrenado desde cero sobre series temporales de Sentinel-2.

El modelo no genera texto ni es un modelo de lenguaje: es un segmentador de imágenes de teledetección. Recibe un tensor de embeddings AlphaEarth de forma (B, 64, H, W) correspondiente a un año y devuelve logits (B, 22, H, W) para 22 identificadores de clase, de los cuales 20 son clases efectivas de cultivo (la clase 0 es fondo y la clase 4, arroz, se excluyó del entrenamiento).

Su relevancia es metodológica: demuestra que una cabeza muy pequeña sobre embeddings precalculados de un modelo fundacional geoespacial puede alcanzar un macro F1 en torno al 65-67 % y una exactitud global del 81-82 % en años no vistos de la misma región, con un coste de entrenamiento mínimo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de segmentación ASPP (1 × 1 más ramas 3 × 3 con dilataciones 1, 2, 4, 8; 128 canales) sobre embeddings AlphaEarth congelados |
| Parametros totales | 0,39 M (solo la cabeza; el modelo de embeddings no se modifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de tiles de 128 × 128 px (1,28 km) a 10 m, 64 bandas de embedding |
| Tipos de cuantizacion | no disponible (los embeddings de entrada se almacenan como int8 y se desquantizan con `dequantize_torch`) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | CC BY 4.0 para los pesos; código MIT |
| Formato de pesos | safetensors (más `config.json`, `metrics.json` y `classes.json`) |

## Arquitectura y entrenamiento

La arquitectura es una cabeza de segmentación semántica de tipo ASPP (Atrous Spatial Pyramid Pooling) totalmente convolucional con padding cero: una rama 1 × 1 más ramas 3 × 3 con tasas de dilatación 1, 2, 4 y 8, lo que da un campo receptivo máximo de 17 × 17 px (170 m). La entrada son los embeddings anuales AlphaEarth Foundations Satellite Embedding V1, versión 2.1 (Earth Engine `GOOGLE/SATELLITE_EMBEDDING/V1/ANNUAL`), con 64 bandas, almacenados como int8 y desquantizados. El modelo de embeddings permanece congelado; solo se entrena la cabeza.

El entrenamiento usa validación cruzada leave-one-year-out sobre los años 2021-2025 en una región de 52,48 × 52,48 km (1.681 tiles): cada fold se entrena con tres años, valida con el año anterior al de test y prueba con el año restante. Se usan tres semillas (7777-7779), lo que da 15 checkpoints. La configuración es AdamW con learning rate 0,001 y weight decay 0,01, batch de 16 tiles, pérdida de entropía cruzada balanceada por clase (β = 0,99999), scheduler ReduceLROnPlateau (paciencia 3, factor 0,1), hasta 200 épocas con early stopping tras 10 épocas sin mejora y sin aumentación de datos. Se conserva la época con mejor macro IoU de validación. Las etiquetas son SwissCrop25 (declaraciones de agricultores más cinco clases de cobertura swissTLM3D rasterizadas a 10 m).

## Capacidades

- Segmentación semántica de tipos de cultivo y cobertura del suelo a 10 m a partir de embeddings anuales AlphaEarth.
- Clasificación en 20 clases efectivas (identificadores 0-21, con 0 como fondo y 4, arroz, excluida).
- Entrada de 64 bandas de embedding y salida de logits por píxel; la clase predicha es el argmax.
- Funciona con tamaños de tile distintos de 128 × 128 px por ser totalmente convolucional, aunque solo se probaron tiles de 128 px.
- Generalización a años no vistos dentro de la misma región (evaluada en 2021-2025).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión por satélite.

## Casos de uso

- Cartografía anual de cultivos a escala regional: aplicar la cabeza sobre los embeddings AlphaEarth de un año concreto para generar un mapa de clases de cultivo a 10 m, aprovechando que el embedding ya está precalculado y el coste de inferencia es mínimo (0,39 M de parámetros).
- Monitorización de cambios de cobertura del suelo entre años: ejecutar el modelo sobre embeddings de años sucesivos y comparar las máscaras resultantes para detectar rotaciones de cultivo o cambios de uso, dentro de la misma región suiza validada.
- Prototipado rápido de pipelines de teledetección: servir como baseline "foundation model" frente a modelos entrenados desde cero (como el TSViT del mismo autor) para comparar coste y rendimiento en un flujo de trabajo de deep learning.
- Investigación metodológica en remote sensing: replicar el caso de estudio del preprint para evaluar la transferibilidad de embeddings fundacionales congelados a tareas de segmentación supervisada con pocas etiquetas.
- Generación de capas auxiliares para análisis agrario: producir mapas de cultivo que alimenten estudios de superficie sembrada o estadísticas agrícolas, siempre con validación local por las limitaciones de la referencia.
- Docencia y experimentación: por su tamaño reducido y su licencia permisiva, sirve para enseñar segmentación semántica sobre embeddings precalculados y para experimentar con cabezas ASPP sin grandes recursos de cómputo.

## Benchmarks y rendimiento

Resultados publicados en la model card (macro F1 y exactitud global a nivel de píxel, media ± desviación típica sobre tres semillas):

| Modelo | Año de test | Macro F1 (%) | Exactitud global (%) | Semilla del mapa |
|---|---|---|---|---|
| aspp_head | 2021 | 65,5 ± 0,3 | 81,1 ± 0,1 | 7779 |
| aspp_head | 2022 | 66,3 ± 0,5 | 82,3 ± 0,2 | 7778 |
| aspp_head | 2023 | 65,3 ± 0,8 | 82,3 ± 0,2 | 7778 |
| aspp_head | 2024 | 64,7 ± 0,3 | 80,6 ± 0,2 | 7779 |
| aspp_head | 2025 | 66,8 ± 0,6 | 82,4 ± 0,1 | 7779 |
| aspp_head | todos | 65,7 | 81,8 | — |

La comparación con el modelo Crop-Task (TSViT), con intervalos de confianza sobre los folds, se remite al preprint, cuyo enlace figura como pendiente (TODO) en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; la cabeza tiene 0,39 M de parámetros y la entrada es un tensor de 64 × 128 × 128 por tile, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con suficiente memoria para el tensor de entrada; no se requieren A100 ni H100. Una RTX 4090 o incluso GPUs de gama media son suficientes.
- Cabe en GPU consumer: sí, sin restricciones prácticas por tamaño de modelo.
- Opciones de despliegue: PyTorch con safetensors y el código de `src/models.py` del repositorio GitHub (carpeta `case study 3/case study 3.2/`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el cuello de botella real será la obtención y el almacenamiento de los embeddings AlphaEarth, no la inferencia de la cabeza.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crop-FM (este modelo) | 0,39 M (cabeza) | Embeddings AlphaEarth 64 bandas, tiles 128 × 128 px | Macro F1 65,7 %, exactitud 81,8 % (media) | CC BY 4.0 (pesos), MIT (código) | Hugging Face, 0 descargas |
| dl-workflow-cs2-crop-task (TSViT, mismo autor) | no disponible | Series temporales Sentinel-2 | Comparación en el preprint (no disponible aquí) | no disponible | Hugging Face |
| Otros modelos de segmentación de cultivos | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa comparable documentada es el TSViT entrenado desde cero del mismo autor; el resto de la comparativa no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y probado en una única región de Suiza y solo en años nuevos de esa misma región; no se ha evaluado en otras zonas geográficas.
- La referencia son declaraciones de agricultores, que contienen errores propios, por lo que las métricas miden acuerdo con esas etiquetas, no verdad terreno perfecta.
- Clases con pocos píxeles (por ejemplo, horticultura perenne e invernaderos) tienen puntuaciones inestables.
- Debe usarse la versión 2.1 de AlphaEarth; embeddings de otras versiones pueden diferir y degradar el rendimiento.
- La clase 0 es fondo y nunca es una predicción correcta; la clase 4 (arroz) se excluyó y nunca se entrenó.
- Solo se probaron tiles de 128 × 128 px; otros tamaños funcionan por la convolución con padding cero, pero no están validados.
- Riesgo de alucinación en el sentido de predicciones erróneas de clase en píxeles ambiguos; no hay evaluación de calibración ni de incertidumbre por píxel.
- Licencia CC BY 4.0 en los pesos permite uso comercial con atribución; el código es MIT. Es obligatorio citar el preprint, SwissCrop25 y AlphaEarth Foundations.
- El repositorio está prácticamente vacío en descargas y los enlaces al preprint y al código GitHub figuran como pendientes (TODO) en la model card, lo que dificulta la reproducibilidad inmediata.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/earthmapps/dl-workflow-cs2-crop-fm
- Modelo comparable (TSViT del mismo autor): https://huggingface.co/earthmapps/dl-workflow-cs2-crop-task
- Dataset SwissCrop25: https://huggingface.co/datasets/EOA-team/SwissCrop25
- Preprint *From Application to Evidence: A Decision Workflow for Deep Learning in Remote Sensing*: enlace pendiente (TODO) en la model card, no disponible
- Repositorio de código GitHub: enlace pendiente (TODO) en la model card, no disponible
- AlphaEarth Foundations Satellite Embedding V1 (Earth Engine): `GOOGLE/SATELLITE_EMBEDDING/V1/ANNUAL`, sin URL directa en la información proporcionada
