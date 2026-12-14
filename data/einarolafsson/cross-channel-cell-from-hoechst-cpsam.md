# einarolafsson/cross-channel-cell-from-hoechst-cpsam

## Resumen

Cross-channel cell from hoechst (Cellpose-SAM) es un modelo de segmentación de imágenes de microscopía desarrollado por Einar Olafsson y publicado en Hugging Face. Se trata de un ajuste fino del modelo base `cpsam_v2` de CellposeSAM, entrenado durante 100 épocas en modo fichero, cuyo objetivo es predecir el contorno completo de células hospedadoras a partir únicamente del canal nuclear de Hoechst. El modelo resuelve un problema recurrente en cribados de alto contenido: la ausencia de una tinción de membrana o citoplasma que permita delimitar la célula, de modo que el contorno debe inferirse desde la morfología nuclear.

El modelo está diseñado para integrarse en spaCR, una herramienta de análisis espacial de fenotipos en cribados de microscopía de alto contenido, y se distribuye con licencia CC-BY-4.0. El repositorio ocupa 12,2 GB e incluye pesos finales y óptimos, checkpoints por época, métricas de control de calidad y los ficheros de partición de entrenamiento y test. No se dispone de información sobre arquitectura interna, número de parámetros, longitud de contexto ni idiomas, ya que no son magnitudes aplicables a un modelo de segmentación de imágenes.

La relevancia del modelo reside en la mejora cuantitativa reportada sobre el modelo base: un incremento de F1 de 0,5685 (de 0,3012 a 0,8697) sobre un conjunto de test retenido y particionado por pocillo, lo que evita fugas de información entre entrenamiento y evaluación. Es un ejemplo de especialización vertical de un modelo fundacional de segmentación mediante ajuste fino supervisado con máscaras generadas automáticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de CellposeSAM, `cpsam_v2`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de segmentacion de imagenes) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | fichero de pesos Cellpose en `weights/cell_from_hoechst` (final y best) y snapshots por época en `checkpoints/` |
| Pipeline | image-segmentation |
| Entrada | canal nuclear Hoechst (imagen 2D de microscopía) |
| Salida | máscara de célula hospedadora |
| Versión de cellpose (entrenamiento y puntuación) | 4.0.9 |
| GPU de entrenamiento | NVIDIA GeForce RTX 3090 Ti |
| Pesos base | cpsam_v2 |
| Épocas de entrenamiento | 100 (mejor época: 70) |
| Tamaño del repositorio | 12,2 GB |

## Arquitectura y entrenamiento

No se proporciona detalle explícito sobre la arquitectura interna en la información disponible. El modelo deriva de CellposeSAM, el modelo base `cpsam_v2` de la familia Cellpose, y se ha obtenido mediante ajuste fino supervisado durante 100 épocas en modo fichero. El entrenamiento se ejecutó en una GPU NVIDIA GeForce RTX 3090 Ti con cellpose 4.0.9, versión empleada tanto para el entrenamiento como para la puntuación de resultados.

El conjunto de datos comprende 2578 campos de entrenamiento con 237 957 objetos anotados y 451 campos de test retenidos con 45 098 objetos. La partición se realizó por pocillo, de modo que ningún pocillo aparece simultáneamente en entrenamiento y test, lo que constituye una salvaguarda metodológica relevante frente a la evaluación inflada. Las dianas de entrenamiento son máscaras automáticas de células hospedadoras generadas por spaCR, no curadas manualmente: el modelo aprende a predecir el contorno celular a partir exclusivamente del canal nuclear de Hoechst. El repositorio incluye `training/fields.csv` con la partición y los recuentos por campo, `loss_per_epoch.csv` con las pérdidas de entrenamiento y validación por época, y `report.json`.

## Capacidades

- Segmentación de células hospedadoras completas a partir del canal nuclear de Hoechst, infiriendo el contorno citoplasmático que no está teñido en la imagen.
- Segmentación de imágenes de microscopía de alto contenido en formato de campo 2D, orientada a cribados con múltiples pocillos.
- Integración con spaCR mediante el parámetro `custom_model`, que acepta una ruta a un modelo Cellpose personalizado.
- Uso directo con la librería Cellpose a través de `models.CellposeModel(gpu=True, pretrained_model=w)`.
- Evaluación de instancias con métricas de coincidencia a IoU 0,50-0,95 en pasos de 0,05 (F1, precisión, recall, mAP, AJI, Dice).
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni generación de texto: es un modelo puramente de visión por computador para segmentación de instancias.
- No dispone de modo de razonamiento, visión general, audio ni otras modalidades fuera de la imagen de microscopía.

## Casos de uso

- Cribados de alto contenido sin tinción de membrana: el modelo permite obtener máscaras celulares cuando solo se dispone de Hoechst, sustituyendo la necesidad de un canal citoplasmático o de membrana y reduciendo el coste de reactivos y de adquisición.
- Análisis espacial de fenotipos con spaCR: se configura `custom_model` con la ruta descargada desde Hugging Face y se ejecuta `preprocess_generate_masks` con `cell_channel` y `nucleus_channel` definidos, generando máscaras listas para el análisis fenotípico posterior.
- Estudios de infección por Toxoplasma: el modelo se enmarca en un flujo con modelos de patógeno (`toxo_pv_lumen`, `toxo_cyto`) validados por spaCR, lo que permite analizar la relación espacial entre células hospedadoras y parásitos.
- Cuantificación de confluencia y morfología celular: al predecir el contorno completo desde el núcleo, permite estimar área celular, relación núcleo-citoplasma y densidad celular por campo en placas multipocillo.
- Reprocesado retrospectivo de imágenes de archivo: para experimentos antiguos en los que solo se conservó el canal Hoechst, el modelo posibilita recuperar máscaras celulares que de otro modo requerirían repetir la adquisición.
- Segmentación por lotes en pipelines de investigación: al funcionar con Cellpose 4.0.9 y aceptar rutas de pesos, puede integrarse en scripts de procesamiento por lotes sobre directorios de placas, con GPU de consumo como la RTX 3090 Ti empleada en el entrenamiento.
- Control de calidad y comparación de segmentadores: el repositorio incluye métricas por imagen, por rango de IoU y `comparison_vs_stock.csv`, lo que facilita usar el modelo como referencia en la validación de otros segmentadores sobre el mismo conjunto retenido.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test retenido (451 campos, partición por pocillo), mejor época 70, métricas a IoU 0,50-0,95 en pasos de 0,05:

| Modelo | F1 | Precisión | Recall | mAP | AJI | Dice |
|---|---|---|---|---|---|---|
| stock cpsam_v2 | 0,3012 | 0,3086 | 0,2942 | 0,0575 | 0,3506 | 0,5235 |
| best (época 70) | 0,8697 | 0,9437 | 0,8064 | 0,5591 | 0,7991 | 0,8948 |
| final | 0,8667 | 0,9429 | 0,8018 | 0,5520 | 0,7929 | 0,8904 |

La mejora en F1 es de 0,5685 sobre el modelo base (2,89 veces). El autor advierte que la ratio de mAP está inflada por un denominador casi nulo del modelo base (0,0575) y recomienda citar la diferencia absoluta, no la ratio. Todos los modelos se puntúan contra el stock `cpsam_v2` sobre el mismo conjunto retenido, de modo que la comparación es directamente respondible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se realizó en una NVIDIA GeForce RTX 3090 Ti (24 GB), lo que sugiere que la inferencia cabe holgadamente en GPUs de consumo de gama alta.
- GPU recomendadas: RTX 3090 Ti (usada en entrenamiento), y por extensión GPUs con VRAM comparable o superior; no se especifican requisitos para A100 o H100.
- Cabe en GPU de consumo: sí, según la GPU empleada en el entrenamiento; no se detallan modelos de gama media o baja.
- Opciones de despliegue: Cellpose 4.0.9 (API `models.CellposeModel` con `pretrained_model` apuntando a la ruta de pesos) y spaCR mediante `custom_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Advertencia de uso: debe pasarse siempre una ruta real al fichero de pesos; Cellpose sustituye silenciosamente por su modelo por defecto un nombre no reconocido, lo que devolvería pesos incorrectos sin error visible.

## Comparativa con modelos similares

| Modelo | Base | Entrada | F1 (test retenido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cross-channel cell from hoechst (Cellpose-SAM) | cpsam_v2 | Hoechst | 0,8697 | CC-BY-4.0 | Hugging Face |
| stock cpsam_v2 | CellposeSAM | multicanal genérico | 0,3012 | según Cellpose | Cellpose |
| Otros segmentadores de células desde núcleo | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo base `cpsam_v2`, evaluado sobre el mismo conjunto retenido. No se han publicado en la información disponible comparaciones con Cellpose 3, StarDist, Cellpose-SAM genérico ni otros ajustes finos especializados en inferencia de contorno celular desde núcleo.

## Limitaciones y advertencias

- Las dianas de entrenamiento son máscaras automáticas generadas por spaCR, no curadas manualmente; el modelo hereda los sesgos y errores sistemáticos de ese generador de máscaras.
- El modelo está especializado en la tarea concreta de predecir contorno celular desde Hoechst en el dominio de los datos de entrenamiento (cribados con Toxoplasma); su generalización a otras líneas celulares, aumentos, modalidades o protocolos de tinción no está documentada.
- El rendimiento cae fuera del dominio: el propio modelo base obtiene F1 de 0,3012 en esta tarea, lo que ilustra la sensibilidad al tipo de entrada y la necesidad de validar antes de usar en producción.
- No se dispone de información sobre sesgos demográficos o biológicos más allá del dominio experimental descrito.
- Riesgo de alucinación en sentido figurado: puede generar contornos plausibles pero incorrectos en células mal segmentadas o en imágenes con baja relación señal-ruido, sin señal de incertidumbre explícita.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar adecuadamente al autor y el modelo; conviene revisar las condiciones de los pesos base `cpsam_v2` y de Cellpose.
- En spaCR, `pathogen_model` no acepta rutas libres: se valida contra una lista fija (`toxo_pv_lumen`, `toxo_cyto`), por lo que un modelo personalizado debe pasarse por `custom_model`, no por `pathogen_model`.
- No hay resultados publicados sobre latencia, throughput ni consumo de VRAM en inferencia, lo que dificulta el dimensionamiento de despliegues.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/einarolafsson/cross-channel-cell-from-hoechst-cpsam
- Dataset de entrenamiento: https://huggingface.co/datasets/einarolafsson/cross-channel-cell-from-hoechst
- Repositorio spaCR: https://github.com/EinarOlafsson/spacr
- Paquete PyPI de spaCR: https://pypi.org/project/spacr/
- Paquete conda-forge de spaCR: https://anaconda.org/conda-forge/spacr
- Cellpose (librería base): no disponible en la información proporcionada
