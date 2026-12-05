# MIC-DKFZ/nnUNet_msd-braintumour

## Resumen

nnU-Net para segmentación de tumores cerebrales (Dataset001_BrainTumour) es un modelo de segmentación semántica 3D entrenado sobre la tarea Task01_BrainTumour del Medical Segmentation Decathlon (MSD). Lo desarrolla el grupo MIC-DKFZ (División de Computación Médica del German Cancer Research Center, DKFZ) y se distribuye como pesos preentrenados del framework nnU-Net v2. El modelo recibe cuatro modalidades de resonancia magnética multiparamétrica (FLAIR, T1w nativa, T1w post-gadolinio y T2w) y produce una segmentación voxel a voxel en tres clases tumorales: edema peritumoral, tumor no realzante y tumor realzante, además del fondo.

El problema que resuelve es la delineación automática de glioblastoma y glioma de bajo grado en imágenes de RM, una tarea crítica en neurooncología para el seguimiento de volumen tumoral, la planificación de radioterapia y la evaluación de respuesta a tratamiento. El modelo forma parte del ecosistema nnU-Net, un método auto-configurable que ha sido referencia en segmentación biomédica 3D desde su publicación en Nature Methods en 2021.

Es relevante ahora porque el repositorio incluye los resultados de validación cruzada de los cinco folds, las predicciones de validación por fold y los splits, lo que permite reproducibilidad completa y comparación rigurosa con otras variantes de nnU-Net (ResEnc M y L). El checkpoint principal es `nnUNetTrainer__nnUNetPlans__3d_fullres` con entrenamiento fold_all y test-time mirroring, con un CV Dice de 0,7384.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, variante 3d_fullres (U-Net 3D auto-configurada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precisión nativa del framework; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen médica) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | pesos nativos de nnU-Net v2 (checkpoint del framework, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nnU-Net, un pipeline auto-configurable que deriva automáticamente la topología de red, el preprocesamiento y el esquema de entrenamiento a partir de las propiedades del dataset. La variante `3d_fullres` opera sobre volúmenes 3D completos con parches de tamaño derivado de la mediana de las dimensiones del dataset, normalización por modalidad y aumento de datos estándar de nnU-Net. El entrenamiento usa el plan `nnUNetPlans` por defecto, con pérdida compuesta Dice + entropía cruzada y validación cruzada de 5 folds.

Los datos de entrenamiento son 484 casos etiquetados del subconjunto BraTS 2016/2017 incluido en el MSD, co-registrados al atlas SRI24, remuestreados a 1 mm isotrópico y con cráneo eliminado. Los 266 casos de test del MSD sin etiquetas están en `imagesTs`. No se documentan innovaciones específicas más allá del pipeline estándar de nnU-Net; el checkpoint principal se entrena con fold_all (todos los datos de entrenamiento) y aplica test-time mirroring en inferencia. El repositorio incluye además las variantes `nnUNetResEncUNetMPlans` y `nnUNetResEncUNetLPlans`, que obtienen CV Dice de 0,7360 y 0,7355 respectivamente, ligeramente por debajo del plan por defecto.

## Capacidades

- Segmentación semántica 3D de tumores cerebrales en cuatro modalidades de RM (FLAIR, T1w, t1gd, T2w), con salida voxel a voxel.
- Clasificación de tres clases tumorales: edema peritumoral, tumor no realzante y tumor realzante, además del fondo.
- Inferencia sobre volúmenes NIfTI (`.nii.gz`), un archivo por canal en el orden FLAIR, T1w, t1gd, T2w.
- Integración con el hub de nnU-Net v2 mediante `nnUNetv2_hub predict` y la API Python `nnunetv2.hub.load`.
- Test-time mirroring activado en el checkpoint principal.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente de visión médica.

## Casos de uso

- Seguimiento de volumen tumoral en neurooncología: el modelo segmenta edema y componentes tumorales en estudios seriados de RM, permitiendo cuantificar cambios de volumen entre visitas con una métrica objetiva y reproducible.
- Planificación de radioterapia: la delineación automática de tumor realzante y edema sirve como punto de partida para los volúmenes de tratamiento, reduciendo el tiempo de contorneo manual por parte del oncólogo radioterápico.
- Evaluación de respuesta a tratamiento (criterios RANO): la segmentación voxel a voxel permite calcular volúmenes tumorales comparables entre estudios y modalidades, útil en ensayos clínicos.
- Investigación en imagen médica: el repositorio incluye predicciones de validación por fold y `summary.json` con valores por etiqueta y por caso, lo que facilita la reproducibilidad y la comparación con nuevas arquitecturas.
- Preprocesamiento en pipelines de radiómica: las máscaras generadas pueden alimentar la extracción de características radiómicas restringidas a la región tumoral, mejorando la especificidad de los análisis.
- Docencia y validación de algoritmos: al ser un checkpoint público con validación cruzada documentada, sirve como línea base para comparar métodos de segmentación 3D en tumores cerebrales.
- Despliegue en entornos clínicos de investigación: la licencia CC-BY-SA-4.0 permite uso y adaptación con atribución y compartir igual, adecuada para proyectos académicos y de investigación traslacional.

## Benchmarks y rendimiento

Resultados de validación cruzada publicados en la model card:

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (por defecto) | 0,7384 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,7360 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,7355 | sí |

El CV Dice de nnU-Net agrupa las predicciones de validación de los cinco folds, de modo que cada caso de entrenamiento cuenta una vez. Se calcula por etiqueta y se promedia sobre los casos; las etiquetas ausentes en referencia y predicción se excluyen, y las predichas pero ausentes en referencia cuentan como 0. No es comparable con métricas de challenge como Dice por lesión. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del tamaño de parche derivado por nnU-Net y del volumen de entrada. El repositorio ocupa 2,9 GB, lo que da una idea del orden de magnitud de los pesos y checkpoints.
- GPU recomendadas: no se especifican en la información disponible. Por el tamaño del repositorio y la naturaleza 3D del modelo, se requiere una GPU con memoria suficiente para parches 3D completos; no se documentan modelos concretos.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada.
- Opciones de despliegue: nnU-Net v2 mediante `nnUNetv2_hub predict` (CLI) o `nnunetv2.hub.load` (API Python). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnU-Net 3d_fullres (este modelo) | U-Net 3D auto-configurada | Volumen 3D, 4 canales RM | CV Dice 0,7384 | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ) |
| nnU-Net ResEnc M 3d_fullres | U-Net 3D con encoder residual | Volumen 3D, 4 canales RM | CV Dice 0,7360 | CC-BY-SA-4.0 | Incluido en el mismo repo |
| nnU-Net ResEnc L 3d_fullres | U-Net 3D con encoder residual grande | Volumen 3D, 4 canales RM | CV Dice 0,7355 | CC-BY-SA-4.0 | Incluido en el mismo repo |
| BraTS challenge baselines | Varias (U-Net, nnU-Net, transformers 3D) | Volumen 3D, 4 canales RM | Métricas de challenge no comparables con CV Dice | Variable | Varios repositorios |

Las tres variantes incluidas en el repositorio son directamente comparables entre sí porque comparten splits, preprocesamiento y métrica. La comparación con métodos externos de BraTS no es directa, ya que el CV Dice de nnU-Net no equivale a las métricas por lesión de los challenges.

## Limitaciones y advertencias

- El CV Dice de 0,7384 no es comparable con métricas de challenge como Dice por lesión; no debe usarse para afirmar superioridad frente a métodos evaluados con otras métricas.
- El modelo está entrenado exclusivamente con datos de BraTS 2016/2017 (glioblastoma y glioma de bajo grado); su generalización a otras patologías, secuencias o protocolos de adquisición no está documentada.
- Requiere exactamente cuatro canales de entrada (FLAIR, T1w, t1gd, T2w) en el orden especificado y en formato `.nii.gz`; entradas distintas pueden producir resultados inválidos.
- No se documentan sesgos demográficos ni análisis de subgrupos; el dataset MSD no incluye metadatos clínicos detallados en la model card.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de falsos positivos y negativos en la segmentación, especialmente en tumores pequeños o de bajo contraste.
- La licencia CC-BY-SA-4.0 exige atribución y compartir igual; para uso comercial conviene revisar las implicaciones de la cláusula share-alike sobre obras derivadas.
- No se documentan requisitos de hardware ni latencias, lo que dificulta la planificación de despliegues en producción.
- El modelo no sustituye la revisión de un especialista; cualquier uso clínico requiere validación local y supervisión médica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-braintumour
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Paper nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Paper nnU-Net Revisited (MICCAI 2024): https://doi.org/10.48550/arXiv.2403.17895
- Paper MSD (arXiv:1902.09063): https://doi.org/10.48550/arXiv.1902.09063
- Paper Medical Segmentation Decathlon (Nature Communications, 2022): https://doi.org/10.1038/s41467-022-30695-9
