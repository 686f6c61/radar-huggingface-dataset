# MIC-DKFZ/nnUNet_nci-isbi2013

## Resumen

nnU-Net para el conjunto de datos NCI-ISBI 2013 es un modelo de segmentación semántica 3D de imágenes médicas, publicado por MIC-DKFZ (División de Imágenes Médicas y Computación del German Cancer Research Center, DKFZ). Concretamente, segmenta imágenes de resonancia magnética (MRI) axial T2 de próstata en dos estructuras anatomicas: la zona periferica y la glandula central (que agrupa la zona de transicion y la zona central). El modelo no es un LLM ni un transformer generativo: es una red convolucional 3D entrenada con el framework nnU-Net v2, un metodo de auto-configuracion que ajusta automaticamente el preprocesamiento, la arquitectura y el entrenamiento al dataset concreto.

El modelo resuelve un problema recurrente en radiologia: la delimitacion reproducible de las zonas prostaticas en estudios de cancer de prostata, tarea que consume tiempo y tiene alta variabilidad interobservador. Se distribuye como un repositorio de pesos listo para inferencia mediante la libreria `nnunetv2.hub`, con un unico canal de entrada (T2) y una salida de segmentacion con tres valores de etiqueta (fondo, zona periferica y glandula central).

Es relevante porque ilustra el estado del arte en segmentacion medica 3D con una receta reproducible y una validacion cruzada publicada (CV Dice de 0,8289 para la variante por defecto). El repositorio ocupa 3,9 GB e incluye pesos, predicciones de validacion de los cinco folds, splits y ficheros `summary.json` por fold, lo que permite auditar los resultados sin reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2 con planes `nnUNetResEncUNetMPlans__3d_fullres` (U-Net 3D con encoder residual, configuracion automatica de nnU-Net) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada volumetrica 3D; tamano de parche definido por los planes, no disponible en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | CC-BY-3.0 |
| Formato de pesos | no disponible de forma explicita; repositorio de 3,9 GB con pesos y predicciones de validacion en formato nnU-Net (NIfTI `.nii.gz` para imagenes y etiquetas) |

## Arquitectura y entrenamiento

El modelo sigue la metodologia nnU-Net, que fija la arquitectura y el pipeline a partir de las propiedades estadisticas del dataset (espaciado, intensidades, tamano de imagen) y entrena una U-Net 3D con conexiones residuales en el encoder (`nnUNetResEncUNetMPlans`, variante de tamano medio). La inferencia se ejecuta con `fold_all` y test-time mirroring, es decir, con los cinco modelos de validacion cruzada agregados y aumentacion por espejo en el momento de la prediccion.

Los datos de entrenamiento provienen del NCI-ISBI 2013 Prostate Challenge (TCIA), con imagenes de las colecciones Prostate-3T (3T, Radboud Nijmegen, antena de superficie) y PROSTATE-DIAGNOSIS (1,5T, Boston Medical Center, antena endorrectal). El conjunto contiene 60 casos de entrenamiento, 10 de leaderboard y 10 de test, todos con etiquetas. Se excluyo el caso ProstateDx-01-0055 porque la imagen y la segmentacion difieren en numero de cortes, quedando 59 casos de entrenamiento. La geometria de las segmentaciones se copio de la serie DICOM y los valores de etiqueta no se modificaron. No se documentan en la informacion proporcionada detalles sobre numero de tokens, composicion exacta del dataset ni uso de RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Segmentacion semantica 3D de MRI prostatica axial T2 en dos clases anatomicas: zona periferica (valor 1) y glandula central (valor 2), con fondo como valor 0.
- Procesamiento de volumenes completos en formato NIfTI (`.nii.gz`), con un unico canal de entrada (T2).
- Inferencia lista para usar mediante CLI (`nnUNetv2_hub predict`) y API de Python (`nnunetv2.hub.load`).
- Agregacion de los cinco folds (`fold_all`) y test-time mirroring para mejorar la robustez de la prediccion.
- Incluye predicciones de validacion y `summary.json` por fold, lo que permite reproducir y auditar las metricas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues: es un modelo especializado de segmentacion.

## Casos de uso

- Segmentacion automatizada en ensayos clinicos de cancer de prostata: el modelo genera mascaras de zona periferica y glandula central sobre estudios T2, reduciendo el tiempo de delineado manual y la variabilidad interobservador en cohortes grandes.
- Preprocesamiento para radiomica: las mascaras permiten extraer caracteristicas por region anatomica (intensidad, textura, forma) de forma consistente antes de entrenar modelos predictivos de agresividad.
- Control de calidad de segmentaciones manuales: comparar la prediccion del modelo con la delineacion del radiologo y marcar discrepancias para revision, gracias a que el repositorio incluye predicciones de validacion por fold.
- Investigacion en segmentacion medica 3D: usar el modelo como linea base reproducible (CV Dice 0,8289) para comparar nuevas arquitecturas o estrategias de aumento de datos sobre el mismo split.
- Docencia y formacion en imagen medica: generar ejemplos de segmentacion prostatica anotados para practicas, dado que los datos y los pesos son de acceso abierto bajo CC-BY-3.0.
- Integracion en pipelines de investigacion con NIfTI: el CLI y la API de Python permiten encadenar la inferencia con herramientas de neuroimagen/radiologia (por ejemplo, conversores DICOM a NIfTI y visores) sin reentrenar el modelo.
- Analisis retrospectivo de cohortes TCIA: aplicar el modelo a las colecciones Prostate-3T y PROSTATE-DIAGNOSIS para estudiar la variabilidad entre centros y protocolos (3T con antena de superficie frente a 1,5T con antena endorrectal).

## Benchmarks y rendimiento

Resultados de validacion cruzada publicados en la model card (CV Dice de nnU-Net, media de los valores por etiqueta con los cinco folds agrupados):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (por defecto) | 0,8289 | si |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,8249 | si |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,8196 | si |

Nota: la propia model card advierte de que esta metrica no es comparable con metricas de challenge como el Dice por lesion. No se han publicado en la informacion disponible resultados de benchmarks tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del tamano de parche de los planes y del volumen de entrada. Como referencia cualitativa, una U-Net 3D de tamano medio suele requerir entre 8 y 24 GB de VRAM para inferencia en sliding window, pero este dato no esta confirmado por el autor.
- GPU recomendadas: no especificadas por el autor. Por el tipo de carga (convoluciones 3D sobre volumenes), se recomiendan GPU con al menos 16-24 GB de memoria (por ejemplo, A100, H100, RTX 4090, RTX A6000); la idoneidad exacta no esta documentada.
- Cabe en GPU de consumo: no confirmado; probablemente en tarjetas con 16 GB o mas, pero no hay dato oficial.
- Opciones de despliegue: `nnunetv2.hub` (CLI y API de Python), que es el mecanismo documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nnU-Net NCI-ISBI 2013 (este) | U-Net 3D (nnU-Net v2) | no disponible | no aplica | CV Dice 0,8289 | CC-BY-3.0 | Hugging Face (`MIC-DKFZ/nnUNet_nci-isbi2013`) |
| nnU-Net NCI-ISBI 2013 variante L | U-Net 3D (nnU-Net v2) | no disponible | no aplica | CV Dice 0,8249 | CC-BY-3.0 | Mismo repositorio (variante incluida) |
| nnU-Net NCI-ISBI 2013 variante base | U-Net 3D (nnU-Net v2) | no disponible | no aplica | CV Dice 0,8196 | CC-BY-3.0 | Mismo repositorio (variante incluida) |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de segmentacion prostatica (por ejemplo, MONAI, Swin UNETR o MedNeXt) sobre este mismo dataset, por lo que no se incluyen cifras que no esten documentadas.

## Limitaciones y advertencias

- Modelo especializado: solo segmenta MRI prostatica axial T2; no procesa otras modalidades (difusion, dinamico con contraste) ni otras regiones anatomicas.
- Entrenado con 59 casos: el conjunto es pequeno y proviene de dos centros y dos protocolos (3T con antena de superficie y 1,5T con antena endorrectal), lo que puede limitar la generalizacion a otros escaneres, fabricantes o protocolos.
- La metrica CV Dice no es comparable con metricas de challenge (por ejemplo, Dice por lesion); no debe usarse para afirmar superioridad frente a metodos evaluados con otras metricas.
- Riesgo de alucinacion en sentido figurado: el modelo puede generar mascaras plausibles pero incorrectas en casos atipicos (prostatas con hiperplasia marcada, artefactos, cambios postratamiento); requiere revision por un especialista.
- No se documentan sesgos demograficos ni analisis de subgrupos en la informacion disponible.
- Licencia CC-BY-3.0: permite uso comercial con atribucion, pero obliga a citar el modelo y el dataset; conviene revisar los terminos de la licencia de los datos originales de TCIA antes de un uso clinico.
- No es un dispositivo medico: no ha pasado validacion regulatoria; su uso en decision clinica requiere validacion local y supervision profesional.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar el despliegue sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_nci-isbi2013
- Dataset NCI-ISBI 2013 Prostate Challenge (TCIA): https://www.cancerimagingarchive.net/analysis-result/isbi-mr-prostate-2013/
- DOI del challenge: https://doi.org/10.7937/K9/TCIA.2015.zF0vlOPv
- Coleccion Prostate-3T (TCIA): https://doi.org/10.7937/K9/TCIA.2015.QJTV5IL5
- Coleccion PROSTATE-DIAGNOSIS (TCIA): https://doi.org/10.7937/K9/TCIA.2015.FOQEUJVT
- Articulo nnU-Net (Nature Methods, 2021): Isensee et al., https://doi.org/10.1038/s41592-020-01008-z
- Articulo nnU-Net Revisited (MICCAI 2024): Isensee et al.
