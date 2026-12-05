# MIC-DKFZ/nnUNet_msd-pancreas

## Resumen

nnU-Net es un framework de segmentación de imágenes biomédicas que se autoconfigura en función del dataset de entrada, eliminando la necesidad de diseñar arquitecturas a medida. Este repositorio, `MIC-DKFZ/nnUNet_msd-pancreas`, contiene los pesos entrenados para la tarea Task07_Pancreas del Medical Segmentation Decathlon (MSD), que consiste en segmentar el páncreas y la masa pancreática (quiste o tumor) en CT de fase venosa portal.

El modelo lo desarrolla el grupo MIC-DKFZ (División de Computación Médica del German Cancer Research Center, Heidelberg). Resuelve un problema clínico concreto: la delineación automática del páncreas y de lesiones pancreáticas en estudios de TC, una tarea relevante en oncología por la dificultad anatómica del órgano y la variabilidad de las lesiones. Es relevante ahora porque forma parte del ecosistema `nnunetv2.hub`, que permite cargar pesos preentrenados con una sola llamada y ejecutar inferencia directamente.

El repositorio ocupa 3,3 GB e incluye el modelo principal (`nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` con fold_all y test-time mirroring), las predicciones de validación de las cinco particiones y los ficheros `summary.json` con métricas por etiqueta y por caso. La arquitectura es una U-Net 3D con codificador residual (ResEnc) y planes M, configurada automáticamente por nnU-Net para este dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D con codificador residual (nnUNetResEncUNetMPlans), configuracion automatica de nnU-Net |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagenes 3D) |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (entrada de imagen, sin procesamiento de lenguaje) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | pesos nativos de nnU-Net (checkpoint `.pth`); entrada y salida en `.nii.gz` |

## Arquitectura y entrenamiento

El modelo sigue el paradigma nnU-Net, que deriva automáticamente la arquitectura, el preprocesado, la estrategia de aumento de datos y el esquema de entrenamiento a partir de las propiedades del dataset (espaciado, tamaño de las imágenes, distribución de las etiquetas). La variante concreta es `nnUNetResEncUNetMPlans`, una U-Net 3D con bloques residuales en el codificador y planes de tamaño M. La inferencia se ejecuta con fold_all y test-time mirroring, es decir, se combinan los cinco modelos de validación cruzada y se promedian predicciones con espejado de la imagen.

Los datos de entrenamiento son los 281 casos etiquetados de Task07_Pancreas del Medical Segmentation Decathlon (imágenes `imagesTr` y `labelsTr`), más 139 casos de test sin etiquetar en `imagesTs`. La conversión desde la publicación original del MSD es 1:1, sin modificaciones. No se documenta en la model card el número de épocas, la composición exacta del dataset más allá del origen, ni el uso de RLHF/DPO (no aplicable a un modelo de segmentación). La innovación técnica principal es la autoconfiguración del pipeline y el uso de un codificador residual dentro del esquema nnU-Net.

## Capacidades

- Segmentacion semantica 3D de CT abdominal en fase venosa portal.
- Delineacion del pancreas (etiqueta 1) y de la masa pancreatica, quiste o tumor (etiqueta 2).
- Procesamiento de volumenes completos en formato NIfTI (`.nii.gz`) con un unico canal de entrada (CT).
- Inferencia mediante CLI (`nnUNetv2_hub predict`) y API de Python (`nnunetv2.hub.load`).
- Ensemble de los cinco modelos de validacion cruzada con test-time mirroring.
- Salida como array NumPy con los valores de etiqueta 0, 1 y 2.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo especializado de vision medica.

## Casos de uso

- Delineacion preoperatoria de pancreas y lesion: el modelo genera una mascara 3D de referencia que el radiologo puede revisar y corregir, reduciendo el tiempo de contorneo manual en planificacion quirurgica de resecciones pancreaticas.
- Cuantificacion volumetrica de tumores pancreaticos: la segmentacion permite medir el volumen de la masa y del pancreas a lo largo del tiempo para evaluar respuesta a tratamiento, ya que la salida distingue explicitamente ambas estructuras.
- Triaje y priorizacion en radiologia: al detectar y localizar la masa pancreatica, la salida puede alimentar sistemas de priorizacion de estudios con sospecha de lesion, usando la etiqueta 2 como senal de interes.
- Investigacion en imagen medica: el repositorio incluye predicciones de validacion y `summary.json` por fold, lo que facilita la reproducibilidad y la comparacion con nuevas propuestas sobre el mismo split del MSD.
- Generacion de datasets anotados a escala: el modelo puede preanotar grandes cohortes de CT para su posterior revision, acelerando la creacion de conjuntos etiquetados en estudios multicentricos.
- Integracion en pipelines clinicos de posprocesado: la API de Python permite encadenar la segmentacion con herramientas de analisis radiomico o de registro, usando la mascara como region de interes.
- Control de calidad de segmentaciones existentes: comparar la salida del modelo con mascaras manuales para detectar casos anomalos o errores de contorneo en bases de datos historicas.

## Benchmarks y rendimiento

Resultados de validacion cruzada publicados en la model card (CV Dice de nnU-Net, media de las metricas por etiqueta sobre las predicciones agrupadas de los cinco folds):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (por defecto) | 0,6746 | si |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,6735 | si |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,6663 | si |

La model card advierte de que este CV Dice no es comparable con metricas de challenge como el Dice por lesion. No se proporcionan resultados desagregados por etiqueta en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al tratarse de una U-Net 3D con planes M sobre volumenes CT completos, el consumo depende del tamano del parche y del volumen de entrada.
- GPU recomendadas: no especificadas; por el perfil de nnU-Net en 3D se suele emplear GPU con memoria amplia (A100, H100 o RTX 4090), aunque no se confirma en la informacion disponible.
- Compatibilidad con GPU de consumo: no confirmada; no se documenta si cabe en GPUs consumer concretas.
- Opciones de despliegue: CLI `nnUNetv2_hub predict` y API `nnunetv2.hub.load`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MIC-DKFZ/nnUNet_msd-pancreas` (este) | no disponible | no aplica | CV Dice 0,6746 (ResEnc M) | CC-BY-SA-4.0 | Hugging Face, via nnunetv2.hub |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (misma familia) | no disponible | no aplica | CV Dice 0,6735 | CC-BY-SA-4.0 | Incluido en el repo como variante |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (misma familia) | no disponible | no aplica | CV Dice 0,6663 | CC-BY-SA-4.0 | Incluido en el repo como variante |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada; la comparativa se limita a las variantes de la propia familia nnU-Net incluidas en el repositorio.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente con CT de fase venosa portal de pacientes sometidos a reseccion de masas pancreaticas en el Memorial Sloan Kettering Cancer Center; su generalizacion a otras fases, protocolos o poblaciones no esta documentada.
- El CV Dice de 0,6746 es una media que pondera por igual etiquetas grandes y raras; no debe interpretarse como rendimiento por lesion ni compararse con metricas de challenge.
- La etiqueta 2 agrupa quistes y tumores bajo la denominacion "cancer"; el modelo no distingue subtipos histologicos.
- Riesgo de falsos negativos en lesiones pequenas o de bajo contraste, dado que las etiquetas raras penalizan fuertemente la metrica.
- No se documentan sesgos demograficos ni analisis de equidad; el dataset de origen procede de una unica institucion.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.
- Para uso clinico real requiere validacion local y supervision de personal facultativo; no es un dispositivo medico certificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-pancreas
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Paper nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Paper del dataset MSD (arXiv:1902.09063): https://doi.org/10.48550/arXiv.1902.09063
- Paper del challenge MSD (Nature Communications, 2022): https://doi.org/10.1038/s41467-022-30695-9
- nnU-Net Revisited (MICCAI 2024): https://doi.org/10.1007/978-3-031-72114-4_44
