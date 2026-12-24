# earthmapps/dl-workflow-cs2-crop-task

## Resumen

Crop-Task es un paquete de dos modelos de segmentacion semantica orientados a la cartografia de tipos de cultivo y coberturas del suelo a 10 m de resolucion a partir de imagenes Sentinel-2. Lo publica el usuario earthmapps dentro del caso de estudio de un preprint sobre flujos de trabajo de aprendizaje profundo en teledeteccion, y contiene un TSViT (modelo temporal-espacial de vision) entrenado sobre series de 24 fechas por ano y un U-Net 2D como linea base de fecha unica.

Ambos modelos se entrenaron desde cero sobre el dataset SwissCrop25 y predicen 22 puntuaciones de clase por pixel (20 clases efectivas de `Crop_Label_lv2`). El TSViT alcanza un macro F1 medio del 74,7 % y una exactitud global del 85,3 % en validacion cruzada leave-one-year-out, frente al 57,6 % y 78,2 % del U-Net. La relevancia actual reside en que sirve como referencia reproducible de un modelo especifico de tarea frente a enfoques basados en embeddings de modelos fundacionales (Crop-FM) en el mismo caso de estudio.

El tamano del repositorio es de 0,2 GB e incluye 15 checkpoints por modelo (5 folds x 3 semillas) en formato safetensors, con configuracion, estadisticas de normalizacion y metricas por checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TSViT (AlignedTSViT) y U-Net 2D (UNet2D) |
| Parametros totales | 1,60 M (TSViT) y 1,86 M (U-Net) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 128 x 128 px a 10 m, serie de 24 fechas (TSViT) o 1 fecha de agosto (U-Net) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo principal es un TSViT (`AlignedTSViT`) con dimension 128, 4 capas temporales y 4 capas espaciales, 4 cabezas de atencion y tamano de parche de 2 px; procesa cada tile como ventanas de 16 x 16 px y anade el dia del ano como canal extra por fecha. La entrada son 10 bandas de Sentinel-2 en cubos de 128 x 128 px a 10 m, con 24 fechas por ano obtenidas agrupando las adquisiciones en 24 grupos de fechas consecutivas y conservando de cada grupo la de mayor fraccion libre de nubes (adquisiciones individuales, no composites). La normalizacion es por banda con media y desviacion tipica calculadas sobre todos los pixeles de los anos de entrenamiento del fold, nubes incluidas (`norm_stats.json`). El U-Net 2D usa 16 caracteristicas base y una unica adquisicion de agosto, mes elegido sobre el ano de validacion 2024.

El entrenamiento se realizo desde cero con el codigo de SwissCrop25 (MIT) mediante `train_tsvit.py` y `train_utae.py`. Ambos usan AdamW con schedule de warm-up y coseno, perdida de entropia cruzada balanceada por clase (beta = 0,99999), hasta 50 epocas con parada temprana tras 10 sin mejora y seleccion del checkpoint por mejor mIoU de validacion. El TSViT emplea lr pico 0,003 y weight decay 0,01 con batch de 2 tiles y 32 pasos de acumulacion; el U-Net, lr pico 0,001 y weight decay 0,05 con batch de 16 tiles y 4 pasos de acumulacion. La validacion cruzada es leave-one-year-out sobre anos 2021-2025 (3 semillas: 7777-7779), con validacion en el ano anterior al de test.

## Capacidades

- Segmentacion semantica por pixel de 22 puntuaciones de clase (ids 0-21); la clase predicha es el argmax.
- Cartografia de tipos de cultivo y coberturas del suelo a 10 m en una region de 52,48 x 52,48 km de Suiza (1.681 tiles).
- Modelado de series temporales de Sentinel-2 con 24 fechas por ano (TSViT) y linea base de fecha unica (U-Net).
- Exclusion explicita de la clase 4 (Rice), nunca entrenada; la clase 0 es fondo sin etiqueta y nunca cuenta como acierto.
- Salida limitada a 20 clases efectivas de `Crop_Label_lv2`.
- Sin soporte de tool calling, agentes, texto ni otros idiomas: es un modelo puramente de vision por satelite.

## Casos de uso

- Inventario agricola anual a escala regional: el TSViT genera mapas de tipos de cultivo a 10 m sobre tiles de 128 x 128 px, explotando la fenologia de 24 fechas para separar cultivos con firmas temporales parecidas.
- Monitorizacion de rotaciones de cultivos: al existir checkpoints por ano (2021-2025) con la misma configuracion, se pueden encadenar mapas anuales y comparar clases pixel a pixel para detectar cambios de uso.
- Control de subvenciones agrarias: la salida por pixel y la exactitud global del 85,3 % permiten priorizar parcelas declaradas como sospechosas para inspeccion, usando el mapa como evidencia indiciaria.
- Linea base en investigacion de teledeteccion: el U-Net de fecha unica y el TSViT forman un par controlado (mismos datos, misma perdida, mismos folds) para cuantificar la ganancia de usar series temporales frente a una sola imagen.
- Evaluacion de modelos fundacionales: el caso de estudio compara estas predicciones con Crop-FM (cabeza sobre embeddings AlphaEarth), por lo que sirve como referencia para validar si un modelo fundacional supera a un modelo especifico de tarea.
- Prototipado de pipelines de observacion de la Tierra: los pesos pequenos (menos de 2 M de parametros) y el formato safetensors permiten ejecutar inferencia en CPU o en GPUs modestas para pruebas de integracion.
- Analisis de resiliencia interanual: las metricas por ano de test (macro F1 entre 71,8 % y 76,5 %) permiten estimar la variabilidad del rendimiento antes de comprometerse con un despliegue operativo.

## Benchmarks y rendimiento

Resultados del caso de estudio 2, media y desviacion tipica sobre tres semillas, en porcentaje:

| Modelo | Ano test | Macro F1 (%) | Exactitud global (%) | Semilla del mapa |
|---|---|---|---|---|
| tsvit | 2021 | 74,3 ± 0,4 | 85,7 ± 0,2 | 7779 |
| tsvit | 2022 | 75,5 ± 0,1 | 85,5 ± 0,2 | 7778 |
| tsvit | 2023 | 75,2 ± 0,4 | 85,9 ± 0,0 | 7779 |
| tsvit | 2024 | 71,8 ± 0,1 | 83,2 ± 0,3 | 7779 |
| tsvit | 2025 | 76,5 ± 0,7 | 86,0 ± 0,4 | 7778 |
| tsvit | todos | 74,7 | 85,3 | no disponible |
| unet2d | 2021 | 59,0 ± 0,2 | 78,8 ± 0,2 | no aplica |
| unet2d | 2022 | 57,0 ± 0,3 | 77,4 ± 0,3 | no aplica |
| unet2d | 2023 | 55,4 ± 1,0 | 78,5 ± 0,7 | no aplica |
| unet2d | 2024 | 58,4 ± 0,5 | 77,5 ± 0,2 | no aplica |
| unet2d | 2025 | 58,0 ± 0,3 | 78,6 ± 0,3 | no aplica |
| unet2d | todos | 57,6 | 78,2 | no disponible |

Para 2025, la evaluacion del caso de estudio excluye los 8 tiles cuya serie Sentinel-2 termina en julio. En el preprint, la comparacion con Crop-FM re-puntua las mismas predicciones del TSViT sobre todos los tiles, lo que modifica ligeramente las cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 1,60 M y 1,86 M de parametros, los pesos ocupan del orden de unos pocos megabytes en float32, y el cuello de botella es la activacion sobre tiles de 128 x 128 px con 10 bandas (y 24 fechas en TSViT).
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente por tamano de modelo; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, por el numero de parametros; no hay datos de consumo de memoria medido que lo confirmen.
- Opciones de despliegue: PyTorch (libreria declarada) con pesos safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crop-Task TSViT | 1,60 M | 128 x 128 px, 24 fechas | Macro F1 74,7 %, exactitud 85,3 % | CC BY 4.0 | Hugging Face (este repo) |
| Crop-Task U-Net 2D | 1,86 M | 128 x 128 px, 1 fecha | Macro F1 57,6 %, exactitud 78,2 % | CC BY 4.0 | Hugging Face (este repo) |
| Crop-FM (dl-workflow-cs2-crop-fm) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de cartografia de cultivos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenados para una unica region de 52,48 x 52,48 km en Suiza y probados solo en anos nuevos de esa misma region; la transferencia a otras zonas no esta evaluada.
- La model card se interrumpe en la seccion de limitaciones, por lo que solo consta que "se entrenaron" sin detallar el resto.
- La clase 0 (fondo) nunca es una prediccion correcta y la clase 4 (Rice) se excluyo del entrenamiento; el modelo no puede predecir arroz.
- El macro F1 por debajo del 77 % en todos los folds indica confusion entre clases con firmas fenologicas proximas.
- El U-Net se eligio con una sola fecha de agosto seleccionada sobre el ano de validacion 2024, lo que puede introducir sesgo estacional.
- Los tiles cuya serie Sentinel-2 termina en julio quedan fuera de la evaluacion de 2025, de modo que las metricas no cubren anos incompletos.
- La comparacion con Crop-FM en el preprint se realizo con otra metodologia de evaluacion, por lo que las cifras no son directamente equivalentes.
- Licencia CC BY 4.0: permite uso comercial con atribucion; los datos SwissCrop25 no se redistribuyen aqui y tienen su propia licencia CC BY 4.0.
- Riesgo de alucinacion en el sentido habitual no aplica (modelo de segmentacion, no generativo), pero si existe riesgo de asignaciones erroneas de clase pixel a pixel.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/earthmapps/dl-workflow-cs2-crop-task
- Modelo comparativo Crop-FM: https://huggingface.co/earthmapps/dl-workflow-cs2-crop-fm
- Dataset SwissCrop25: https://huggingface.co/datasets/EOA-team/SwissCrop25 (revision `5e68643e82aecd5716c2eab69fcf8b5f87d44c78`, consultado el 2026-10-30)
- Codigo de entrenamiento SwissCrop25: https://github.com/thomaslauber/SwissCrop25
- Preprint: *From Application to Evidence: A Decision Workflow for Deep Learning in Remote Sensing* (enlace TODO en la model card)
- Repositorio de codigo del caso de estudio: TODO(GitHub URL) en la model card, carpeta `case_study_2/`
- Referencias de arquitectura: TSViT (Tarasiou et al., 2023); U-Net 2D (Rustowicz et al., 2019); SwissCrop25 (Lauber et al., 2026)
