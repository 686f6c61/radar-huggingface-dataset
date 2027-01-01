# fideus-labs/fidopt-segmentation

## Resumen

`fideus-labs/fidopt-segmentation` es un repositorio que empaqueta las líneas base de segmentación médica del benchmark fidopt como aplicaciones KonfAI, una carpeta por aplicación. No se trata de un único modelo entrenado por fideus-labs, sino de una colección de redes de segmentación de terceros (por ejemplo `CTFM_WholeBody`, `MONAI_BraTS`, `FastSurferVINN`, `Cellpose_cyto3`, `SAM2`, `MedSAM2`, `Lungmask`, `Prostate158` o `StarDist_HE`) reescritas en los términos de KonfAI: la red en `model.py` o en el catálogo de KonfAI, los pesos convertidos desde la publicación original mediante `convert.py` y verificados por SHA-256, y cada etapa previa y posterior implementada como transformación de KonfAI con los ajustes del autor como valores por defecto de `Prediction.yml`.

El conjunto cubre modalidades de imagen médica muy diversas —TC, RM, rayos X, microscopía y endoscopia— y tanto enfoques automáticos como con indicación (prompted). El repositorio ocupa 49,8 GB y se distribuye como paquete de aplicaciones para la librería `konfai` (instalable con `konfai-apps`), con soporte para ensambles, copias de test-time, evaluación (`Evaluation.yml`), incertidumbre (`Uncertainty.yml`) y ajuste fino (`Config.yml`).

Su relevancia actual radica en la estandarización: cada aplicación reproduce el caso de prueba de sus autores y documenta en su `REPORT.md` las diferencias residuales respecto de la implementación original, lo que facilita la reproducibilidad de resultados en la comparativa fidopt de registro, segmentación y síntesis de imagen médica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de redes de segmentación heterogéneas (una por aplicación, p. ej. U-Net/VINN, transformers tipo SAM, modelos de contorno y clasificación por píxel); implementadas sobre KonfAI |
| Parametros totales | No disponible (varía por aplicación; no se publica recuento por red) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelos de imagen); las aplicaciones con ejecución por ventanas procesan casos de cualquier tamaño |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica; entrada/salida de imagen) |
| Licencia | `other` / `per-app`: cada aplicación conserva la licencia de sus autores, indicada en su `app.json` y en su página; algunos pesos son solo de uso no comercial o investigación. Lo escrito por fidopt es Apache-2.0 |
| Formato de pesos | Repositorio de 49,8 GB con pesos convertidos para KonfAI; etiqueta `onnx` en el repositorio |

## Arquitectura y entrenamiento

No existe un entrenamiento único: cada aplicación es una reimplementación de un método publicado por otros autores dentro del marco KonfAI. La red se define en `model.py` o se toma del catálogo de KonfAI; los pesos se convierten con `convert.py` (o `tools/` para una familia de aplicaciones) a partir de los ficheros originales verificados por SHA-256 y se comparan frente a la red de los autores para validar equivalencia. Todas las etapas previas y posteriores a la red (preprocesado, reorientación, remuestreo, postprocesado, etiquetado) se expresan como transformaciones de KonfAI, con los ajustes publicados por los autores como valores por defecto en `Prediction.yml`.

El repositorio incluye aplicaciones muy dispares por familia: `CTFM_WholeBody`, `MONAI_WholeBody`, `MONAI_WholeBody_Lowres`, `MONAI_BraTS` y `Lungmask` para TC; `AURORA_T1c` y `AURORA_T1_T1c_T2_FLAIR` para RM cerebral; `Prostate158` y `FastSurferVINN` para RM de próstata y cerebral neonatal; `SAM2`, `SAMMed3D`, `MedSAM2` y `MedicalSAM3` como enfoques «prompted» o fundacionales; y `Cellpose_cyto3`, `StarDist_HE`, `InstanSeg`, `Otsu_Nuclei`, `FCBFormer` y `LWNet` para microscopía, endoscopia y retina. Las aplicaciones que procesan la red por ventanas pueden recibir un caso de tamaño arbitrario en una GPU de cualquier tamaño; aquellas cuyas etapas compilan completas son ejecutables en KonfAI Edge. Los detalles de datos de entrenamiento de cada red no se incluyen en la model card (no disponibles); las innovaciones propias del repo son la portabilidad a KonfAI, el soporte de ensambles y test-time augmentation, la estimación de incertidumbre y la evaluación configurable.

## Capacidades

- Segmentación semántica y de instancias sobre imagen médica en TC, RM, rayos X, microscopía y endoscopia.
- Segmentación automática y segmentación con indicación (prompted) en la familia SAM (`SAM2`, `SAMMed3D`, `MedSAM2`, `MedicalSAM3`).
- Salida de mapa de etiquetas en la rejilla de la imagen de entrada, con los identificadores propios de cada aplicación y la terminología declarada en `app.json` (`terminology`).
- Soporte de ensambles y copias de test-time augmentation.
- Evaluación integrada mediante `Evaluation.yml` y cuantificación de incertidumbre mediante `Uncertainty.yml`.
- Ajuste fino configurable (`Config.yml`) y sobreescritura de ajustes por línea de comandos (`--set`).
- Ejecución por ventanas que permite procesar volúmenes completos de tamaño arbitrario en GPU o CPU.
- Ejecución en CPU por defecto (omitiendo `--gpu`) y despliegue en KonfAI Edge en las aplicaciones totalmente compilables.
- No hay capacidades de generación de texto, razonamiento lingüístico, visión general ni tool calling: el pipeline es exclusivamente de imagen y no soporta agentes.

## Casos de uso

- **Segmentación corporotal de TC en investigación**: usar `CTFM_WholeBody`, `MONAI_WholeBody` o `Lungmask` para obtener mapas de órganos en estudios de TC de cuerpo completo, ejecutando `konfai-apps infer fideus-labs/fidopt-segmentation:CTFM_WholeBody -i ct.nii.gz -o out --gpu 0`, con evaluación posterior mediante `Evaluation.yml`.
- **Planificación de radioterapia torácica**: `Lungmask` segmenta órganos en riesgo en TC torácico (caso `LCTSC` del corpus fidopt), como paso de contorneado asistido antes de la revisión del oncólogo radioterápico.
- **Neurorradiología cerebral y glioma**: `MONAI_BraTS` sobre RM de glioma adulto (`UTSW-Glioma`) y `AURORA_T1_T1c_T2_FLAIR` o `AURORA_T1c` sobre RM de metástasis cerebrales, útil para cuantificación volumétrica de seguimiento entre estudios.
- **RM de próstata y cerebro neonatal**: `Prostate158` para segmentación de zonas prostáticas en RM 3T (`NCI-ISBI 2013`) y `FastSurferVINN` para parcellation cerebral neonatal de 94 regiones en `M-CRIB`.
- **Segmentación con indicación en imagen 3D**: `SAMMed3D`, `MedSAM2` o `SegVol` para segmentar estructuras indicadas por el usuario en TC, adecuado en flujos de cuantificación de lesiones donde el objeto de interés varía por caso.
- **Análisis histopatológico y de microscopía**: `Cellpose_cyto3`, `StarDist_HE`, `InstanSeg` u `Otsu_Nuclei` para recuento y morfología de núcleos en H&E (`NuInsSeg`, `BBBC038`), escalable por ventanas a secciones completas.
- **Detección de pólipos en colonoscopia**: `FCBFormer` sobre `Kvasir-SEG`/HyperKvasir como línea base o componente de herramientas de análisis de vídeo endoscópico en entorno de investigación.
- **Segmentación vascular en retina**: `LWNet` sobre el conjunto `FIVES` para extracción de vasos de fondo de ojo, como entrada de medidas de trazado vascular.
- **Cabecera fetal en ecografía**: `MedicalSAM3` sobre `HC18` para la medición del perímetro cefálico asistida, con evaluación frente a la medición del sonografista.
- **Validación comparativa de métodos**: aprovechar que todas las aplicaciones comparten interfaz KonfAI para evaluar varios modelos sobre el mismo corpus con una sola tubería (`Evaluation.yml`, `Uncertainty.yml`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que cada aplicación incluye un `REPORT.md` con los números del caso de prueba de sus autores, lo que se queda fuera de esta comparación por cuantificar caso a caso; además, el sitio `fidopt.io/methods` publica los resultados y el comando de ejecución de cada aplicación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de la aplicación concreta, del tamaño del caso y del modo de ejecución (por ventanas o volumen completo).
- GPU recomendadas: no disponibles en la información suministrada. Las aplicaciones con red ejecutada por ventanas pueden procesar un caso de cualquier tamaño en una GPU de cualquier tamaño; las aplicaciones totalmente compilables también ejecutan en KonfAI Edge.
- Ejecución en CPU: soportada por defecto (omitir `--gpu`).
- Consumer GPU: no confirmable con los datos disponibles; dependerá de la aplicación elegida.
- Opciones de despliegue: paquete `konfai-apps` (instalación con `pip install konfai-apps`) y KonfAI Edge. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de segmentación de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fidopt-segmentation (colección de aplicaciones) | No disponible (varía por aplicación) | No aplica; volúmenes arbitrarios por ventanas | No disponible en la info suministrada; reportes por caso en `REPORT.md` | `per-app`/`other`, mezcla de uso comercial, no comercial e investigación | Hugging Face: `fideus-labs/fidopt-segmentation` (64.973 descargas, 1 like) |
| TotalSegmentator | No disponible en la información suministrada | No aplica | No disponible | No disponible | Zenodo (`records/10047292`) |
| SAM2 / MedSAM2 / SAMMed3D / MedicalSAM3 | No disponible | No aplica | No disponible | Cada uno según su autor | Repositorios originales y códigos de integración en este repo |

No se dispone de datos de rendimiento ni de conteo de parámetros de los modelos comparables en la información suministrada, por lo que la comparativa se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- **Licencias heterogéneas**: cada aplicación mantiene la licencia de sus autores, indicada en `app.json` y en la página de cada aplicación. Algunos pesos son solo de uso no comercial o de investigación (`per-app`, `other`); no hay una licencia global permisiva para el uso comercial de todas las aplicaciones, aunque lo escrito por fidopt sea Apache-2.0.
- **Datos de entrenamiento no documentados**: la model card no detalla datasets, número de muestras, composición ni entrenamientos previos (no disponible); este dato debe consultarse en las publicaciones originales de cada método.
- **Sesgos de generalización**: cada red se validó con el caso de prueba de sus autores; no se ofrecen garantías de rendimiento fuera de la distribución de la modalidad y la anatomía para las que fue publicada. `REPORT.md` documenta explícitamente diferencias residuales frente a la implementación original.
- **Preprocesado sensible**: la reproducibilidad depende de los ajustes de `Prediction.yml`; cambiar resolución, reorientación o ventanas puede alterar los resultados.
- **Calidad de las imágenes de ejemplo**: los escaneos del corpus fidopt proceden de conjuntos con licencias mixtas (CC BY, CC0, CC BY-NC-SA), lo que condiciona la reutilización de las imágenes de demostración.
- **Riesgo clínico**: son modelos de investigación y líneas base; no se menciona validación regulatoria ni uso clínico autorizado.
- **Unidad de cómputo**: algunas aplicaciones no son totalmente compilables y no se ejecutan en KonfAI Edge; requieren entorno con GPU o CPU completa.
- **Repositorio de gran tamaño**: 49,8 GB, lo que exige planificar espacio en disco y red.
- **No idioma / no texto**: no soporta entradas en lenguaje natural ni salidas textuales; no está destinado a tareas de visión general.

## Enlaces

- Hugging Face: https://huggingface.co/fideus-labs/fidopt-segmentation
- Página de métodos y licencias de fidopt: https://fidopt.io/methods/
- Datasets de ejemplo citados en la model card:
  - Pretreat-MetsToBrain-Masks: https://doi.org/10.7937/6be1-r748
  - Brain-Mets-Lung-MRI-Path-Segs: https://doi.org/10.7937/k0sm-y874
  - TotalSegmentator CT: https://zenodo.org/records/10047292
  - NuInsSeg: https://zenodo.org/records/10518968
  - Kvasir-SEG: https://osf.io/mh9sj/
  - M-CRIB neonatal brain: https://osf.io/4vthr/
  - Data Science Bowl 2018 (BBBC038): https://bbbc.broadinstitute.org/BBBC038
  - FIVES: https://figshare.com/articles/figure/FIVES_A_Fundus_Image_Dataset_for_AI-based_Vessel_Segmentation/19688169
  - Medical Segmentation Decathlon: http://medicaldecathlon.com/
  - LCTSC: https://www.cancerimagingarchive.net/collection/lctsc/
  - UTSW-Glioma: https://www.cancerimagingarchive.net/collection/utsw-glioma/
  - Pediatric-CT-SEG: https://www.cancerimagingarchive.net/collection/pediatric-ct-seg/
  - HC18: https://zenodo.org/records/1327317
  - NCI-ISBI 2013 prostate: https://doi.org/10.7937/K9/TCIA.2015.zF0vlOPv
