# MIC-DKFZ/nnUNet_msd-hippocampus

## Resumen

nnU-Net para el dataset Hippocampus (Task04) del Medical Segmentation Decathlon es un modelo de segmentación semántica 3D de imágenes médicas, desarrollado por el equipo MIC-DKFZ (División de Computación Médica del Centro Alemán de Investigación del Cáncer, DKFZ). Resuelve la segmentación automática del hipocampo en resonancias magnéticas cerebrales T1-weighted MPRAGE, distinguiendo entre la cabeza (anterior) y el cuerpo y cola (posterior) del hipocampo. Es relevante porque el hipocampo es una estructura clave en el estudio de trastornos psiquiátricos y neurodegenerativos como el Alzheimer, y la segmentación manual es costosa y propensa a variabilidad interobservador.

El modelo se distribuye como un artefacto del framework nnU-Net v2, concretamente el entrenador `nnUNetTrainer__nnUNetPlans__3d_fullres` con validación cruzada de 5 folds y test-time mirroring como aumento en inferencia. No es un modelo de lenguaje: es un modelo de segmentación de imágenes médicas en 3D, sin capacidades de generación de texto, razonamiento o tool calling. Su tamaño de repo es de 0,7 GB, coherente con un U-Net 3D de tamaño moderado.

La arquitectura subyacente es la U-Net 3D con el preprocesamiento y la configuración de entrenamiento autoconfigurados por nnU-Net (normalización Z-score, parche de 3D full resolution, aumento de datos específico para imagen médica). El modelo se entrenó sobre 260 casos etiquetados del MSD y se evaluó con validación cruzada de 5 folds, obteniendo un Dice de validación cruzada de 0,8896.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net, `nnUNetTrainer__nnUNetPlans__3d_fullres`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precisión de entrenamiento, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de imagen médica) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | no disponible (artefacto nnU-Net v2, pesos PyTorch del framework) |

## Arquitectura y entrenamiento

El modelo es una U-Net 3D configurada automáticamente por nnU-Net v2. La entrada es un único canal de RM T1-weighted MPRAGE recortada alrededor del hipocampo (aproximadamente 35x50x35 vóxeles a 1 mm de resolución). La red opera en resolución completa 3D (`3d_fullres`) con parches 3D, normalización Z-score y el esquema de aumento de datos estándar de nnU-Net para imagen médica. La inferencia aplica test-time mirroring como aumento en predicción.

Los datos de entrenamiento provienen del Medical Segmentation Decathlon, Task04_Hippocampus, convertidos 1:1 sin modificaciones: 260 casos etiquetados en `imagesTr`/`labelsTr` y 130 casos sin etiquetar en `imagesTs`. Las imágenes corresponden a adultos sanos y adultos con trastornos psicóticos no afectivos del Psychiatric Genotype/Phenotype Project del Vanderbilt University Medical Center, con segmentaciones del hipocampo anterior (cabeza) y posterior (cuerpo y cola). El modelo se entrenó con validación cruzada de 5 folds y se reportan las predicciones de validación de cada fold junto con `summary.json` en el repositorio. No se documenta en la información disponible el uso de RLHF, DPO ni innovaciones de decodificación especulativa, ya que no aplican a este tipo de modelo.

## Capacidades

- Segmentación semántica 3D de RM cerebral T1-weighted MPRAGE en la región del hipocampo.
- Clasificación de vóxeles en tres etiquetas: 0 = fondo, 1 = hipocampo anterior (cabeza), 2 = hipocampo posterior (cuerpo y cola).
- Inferencia sobre volúmenes NIfTI (`.nii.gz`) de un solo canal.
- Ejecución mediante el hub de nnU-Net v2 (`nnUNetv2_hub predict`) o la API de Python (`nnunetv2.hub.load`).
- Validación cruzada de 5 folds con predicciones y métricas por caso y por etiqueta disponibles en el repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es un modelo puramente de visión/segmentación.

## Casos de uso

- Investigación en neuroimagen psiquiátrica: cuantificación volumétrica del hipocampo anterior y posterior en cohortes de pacientes con trastornos psicóticos, usando el modelo para generar segmentaciones automáticas sobre las que calcular volúmenes por sujeto.
- Estudios longitudinales de neurodegeneración: seguimiento de la atrofia del hipocampo en series temporales de RM, donde la segmentación automática reduce el coste frente a la delineación manual y permite procesar cohortes grandes.
- Preprocesamiento en pipelines de análisis morfométrico: integración del modelo como paso de segmentación de estructuras profundas antes de análisis de forma, grosor cortical o registro.
- Biomarcadores de imagen en ensayos clínicos: generación reproducible de volúmenes hipocampales como variable de imagen en estudios de Alzheimer y deterioro cognitivo leve, aprovechando la validación cruzada reportada (Dice 0,8896).
- Docencia y validación de métodos: uso del modelo como referencia de segmentación automática frente a anotaciones manuales de estudiantes o radiólogos en formación, con las predicciones de validación por fold disponibles para comparación.
- Benchmarking de segmentadores: comparación de nuevos modelos de segmentación de hipocampo contra este artefacto nnU-Net sobre el mismo conjunto de datos MSD Task04, dado que el repositorio incluye predicciones de validación y `summary.json` por fold.

## Benchmarks y rendimiento

Resultados de validación cruzada reportados en la model card (Dice de validación cruzada de nnU-Net, con las predicciones de los 5 folds agrupadas; cada caso de entrenamiento cuenta una vez; Dice calculado por etiqueta y promediado por caso, y luego media entre etiquetas):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (por defecto) | 0,8896 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,8862 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,8826 | sí |

La model card advierte que esta métrica de validación cruzada no es comparable con métricas de challenge como el Dice por lesión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (0,7 GB) sugiere pesos moderados, pero no se documenta el consumo de memoria en inferencia.
- GPU recomendadas: no disponible. Al ser un U-Net 3D en resolución completa, se espera que funcione en GPU de consumo, pero no se confirma en la información disponible.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible.
- Opciones de despliegue: hub de nnU-Net v2 (`nnUNetv2_hub predict`), API de Python (`nnunetv2.hub.load`) y el propio framework nnU-Net v2. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Dataset | Contexto / entrada | CV Dice | Licencia |
|---|---|---|---|---|---|
| nnU-Net `3d_fullres` (este modelo) | U-Net 3D | MSD Task04 Hippocampus | RM T1 3D, 1 canal | 0,8896 | CC-BY-SA-4.0 |
| nnU-Net ResEncUNetM `3d_fullres` | U-Net 3D con encoder residual | MSD Task04 Hippocampus | RM T1 3D, 1 canal | 0,8862 | CC-BY-SA-4.0 |
| nnU-Net ResEncUNetL `3d_fullres` | U-Net 3D con encoder residual | MSD Task04 Hippocampus | RM T1 3D, 1 canal | 0,8826 | CC-BY-SA-4.0 |

Las tres variantes pertenecen al mismo framework nnU-Net y se entrenaron sobre el mismo dataset; las variantes con encoder residual no superan al entrenador por defecto en este dataset según la validación cruzada reportada. No se dispone en la información proporcionada de comparaciones con otros segmentadores de hipocampo (por ejemplo, FreeSurfer, SynthSeg u otros) ni de sus métricas en este mismo conjunto.

## Limitaciones y advertencias

- Modelo específico de dominio: solo segmenta hipocampo en RM T1-weighted MPRAGE recortada alrededor de la estructura; no es un modelo de propósito general ni de lenguaje.
- Rendimiento dependiente del preprocesamiento: la entrada debe ser un volumen NIfTI (`.nii.gz`) de un canal y respetar el esquema de preprocesamiento de nnU-Net; desviaciones en la resolución, orientación o intensidad pueden degradar la segmentación.
- Métrica de validación cruzada no comparable con métricas de challenge: la propia model card advierte que el CV Dice no equivale a métricas como el Dice por lesión.
- Datos de entrenamiento limitados y sesgados: 260 casos de adultos sanos y con trastornos psicóticos no afectivos de un único centro (Vanderbilt University Medical Center); la generalización a otras poblaciones, escáneres o protocolos no está garantizada.
- Riesgo de alucinación en el sentido de falsos positivos/negativos de segmentación: el modelo puede predecir etiquetas en regiones sin estructura real o omitir estructuras atípicas; se recomienda revisión cualitativa en uso clínico.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y compartir bajo la misma licencia (copyleft); hay que revisar las obligaciones de compartir adaptaciones.
- No apto como dispositivo médico: no se documenta validación regulatoria ni uso clínico aprobado; cualquier aplicación diagnóstica requiere validación local y cumplimiento normativo.
- Sin datos publicados de latencia, throughput ni requisitos de VRAM en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-hippocampus
- nnU-Net (paper Nature Methods): https://doi.org/10.1038/s41592-020-01008-z
- nnU-Net Revisited (MICCAI 2024): https://doi.org/10.1007/978-3-031-72114-4_42
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Paper del dataset MSD (arXiv:1902.09063): https://doi.org/10.48550/arXiv.1902.09063
- The Medical Segmentation Decathlon (Nature Communications): https://doi.org/10.1038/s41467-022-30695-9
- Repositorio nnU-Net: https://github.com/MIC-DKFZ/nnUNet
