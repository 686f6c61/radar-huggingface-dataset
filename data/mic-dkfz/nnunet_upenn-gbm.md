# MIC-DKFZ/nnUNet_upenn-gbm

## Resumen

nnUNet_upenn-gbm es un modelo de segmentacion de imagenes medicas 3D publicado por MIC-DKFZ (Division of Medical Image Computing del German Cancer Research Center, DKFZ) en Hugging Face. Se trata de una implementacion de nnU-Net entrenada sobre la coleccion UPENN-GBM de The Cancer Imaging Archive (TCIA) para segmentar glioblastoma multiforme (GBM) a partir de resonancia magnetica cerebral multiparametrica: FLAIR, T1 nativo, T1 con gadolinio (T1GD) y T2.

El modelo predice tres estructuras tumorales (nucleo necrotico, edema peritumoral y tumor realzado) sobre volumenes de RM co-registrados al atlas SRI con resolucion de 1 mm y dimensiones 240x240x155. El repositorio incluye tres variantes de red (U-Net por defecto de 31 M de parametros, y dos variantes ResEnc M y L de 102 M), con resultados de validacion cruzada de 5 folds y Dice CV en torno a 0,80.

Es relevante porque ofrece un modelo de segmentacion de GBM reproducible, con pesos abiertos bajo CC-BY-4.0 y un flujo de inferencia directo mediante la libreria nnunetv2, util para investigacion en neurooncologia, pipelines de radiomica y validacion de metodos de segmentacion 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net por defecto); variantes ResEnc M y ResEnc L |
| Parametros totales | 31 M (U-Net por defecto); 102 M (ResEnc M y ResEnc L) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen medica) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos nnU-Net (repositorio de 2,9 GB; formato no especificado en la informacion disponible) |

## Arquitectura y entrenamiento

El modelo sigue la metodologia nnU-Net, un framework de segmentacion biomedica auto-configurado basado en una U-Net 3D. La variante por defecto (`nnUNetTrainer__nnUNetPlans__3d_fullres`) usa una U-Net 3D con parches de 112x160x128 voxeles a espaciado isotropico de 1 mm y 31 M de parametros. El repositorio incluye ademas dos variantes con bloques residuales de mayor capacidad (`nnUNetResEncUNetMPlans` y `nnUNetResEncUNetLPlans`), ambas de 102 M de parametros, con parches de 112x160x128 y 160x256x192 respectivamente.

El entrenamiento se realizo sobre la coleccion UPENN-GBM_unstripped (version 2 de TCIA, 24/10/2022), que contiene 147 sujetos con segmentaciones tumorales corregidas por expertos. Se usaron cuatro canales de entrada (FLAIR, T1, T1GD y T2), descartando los derivados de DTI y perfusion DSC. La etiqueta de tumor realzado se reetiqueto de 4 a 3. El modelo se entreno con validacion cruzada de 5 folds y se publica la variante fold_all (entrenada con todos los casos). La inferencia aplica opcionalmente test-time mirroring sobre los ejes 0, 1 y 2, que mejora ligeramente los resultados a costa de hasta 8 veces mas tiempo de computo.

## Capacidades

- Segmentacion 3D de glioblastoma en RM cerebral multiparametrica (FLAIR, T1, T1GD, T2).
- Prediccion de tres clases tumorales: nucleo necrotico (label 1), edema peritumoral (label 2) y tumor realzado (label 3), mas fondo (label 0).
- Procesamiento de volumenes NIfTI (`.nii.gz`) con reescalado interno a 1 mm y escritura de la segmentacion en la geometria del volumen de entrada.
- Inferencia por linea de comandos (`nnUNetv2_hub predict`) y por API Python (`nnunetv2.hub.load`).
- Soporte opcional de test-time mirroring (`--tta`) para mejorar la precision.
- Tres variantes de red seleccionables segun compromiso precision/coste computacional.
- No dispone de capacidades de lenguaje, vision general, tool calling ni agentes.

## Casos de uso

- Investigacion en neurooncologia: segmentacion automatica de subregiones tumorales en cohortes de GBM para cuantificar volumen de nucleo necrotico, edema y tumor realzado y correlacionarlos con supervivencia o respuesta al tratamiento.
- Pipelines de radiomica: extraccion de caracteristicas morfologicas e intensidad a partir de las mascaras generadas, alimentando modelos predictivos aguas abajo.
- Validacion de metodos de segmentacion: el repositorio publica predicciones de validacion por fold y `summary.json`, lo que permite comparar nuevas propuestas contra una linea base reproducible.
- Preprocesado en estudios clinicos retrospectivos: generacion de mascaras de referencia para revision manual por radiologos, reduciendo el tiempo de delineado.
- Control de calidad de adquisiciones: detectar volumenes con segmentaciones anomalas (por ejemplo, edema ausente o tumor realzado no detectado) como indicador de problemas en la RM.
- Educacion y formacion: uso de las predicciones y visualizaciones del repositorio para ensenar anatomia patologica tumoral en RM multiparametrica.
- Integracion en flujos nnU-Net: al cargarse con `nnunetv2.hub.load`, puede encadenarse con otros modelos nnU-Net del hub para tareas de segmentacion complementarias.

## Benchmarks y rendimiento

Resultados de validacion cruzada publicados en la model card (Dice CV, media por etiqueta sobre los 5 folds):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (por defecto) | 0,8039 | si |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,8009 | si |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,7963 | si |

Nota de la model card: el Dice CV de nnU-Net no es comparable con metricas de challenge como el Dice por lesion. Las predicciones de validacion de cada fold y el `summary.json` con valores por etiqueta y por caso estan en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, una U-Net 3D de 31 M de parametros con parches de 112x160x128 y 4 canales suele requerir del orden de varios GB de VRAM, pero no se ha publicado una cifra concreta.
- GPU recomendadas: no disponible. El modelo se ejecuta con nnU-Net sobre GPU CUDA; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: `nnUNetv2_hub predict` (CLI) y `nnunetv2.hub.load` (API Python). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La model card indica que `--tta` (test-time mirroring) es hasta 8 veces mas lento que la inferencia sin TTA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_upenn-gbm (este) | 31 M / 102 M | RM 3D multiparametrica, 4 canales, 1 mm | CV Dice 0,7963-0,8039 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |
| nnU-Net generico (Isensee et al., 2021) | variable | depende del dataset | depende del dataset | MIT (codigo) | GitHub MIC-DKFZ |
| Otros modelos de segmentacion de GBM en TCIA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de comparativas cuantitativas con modelos alternativos especificos para segmentacion de GBM.

## Limitaciones y advertencias

- Entrenado exclusivamente con 147 sujetos de UPENN-GBM; el rendimiento en otras poblaciones, escaneres o protocolos de adquisicion puede degradarse.
- Requiere exactamente los cuatro canales en el orden FLAIR, T1, T1GD, T2 en formato `.nii.gz`; entradas incompletas o con otro orden produciran resultados incorrectos.
- La metrica CV Dice no es comparable con metricas de challenge (Dice por lesion); no debe usarse para afirmar superioridad frente a metodos evaluados con otras metricas.
- Las imagenes de entrada son "unstripped" (con craneo visible, aunque defaced); el modelo asume ese preprocesado y co-registro al atlas SRI a 1 mm.
- Riesgo de falsos negativos en tumores pequenos o con realce atipico; se recomienda revision por un especialista antes de cualquier uso clinico.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero los datos de entrenamiento tambien son CC-BY-4.0 y deben citarse.
- No es un dispositivo medico; no se ha validado para uso clinico regulatorio.
- El repositorio no incluye informacion sobre sesgos demograficos ni sobre el rango de edad de los sujetos.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_upenn-gbm
- Coleccion UPENN-GBM en TCIA: https://www.cancerimagingarchive.net/collection/upenn-gbm/
- DOI del dataset: https://doi.org/10.7937/TCIA.709X-DN49
- Paper nnU-Net (Nature Methods, 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation. Nature Methods, 18(2), 203-211.
- Paper nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024).
- Repositorio de codigo nnU-Net: https://github.com/MIC-DKFZ/nnUNet
