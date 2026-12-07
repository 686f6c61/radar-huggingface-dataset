# MIC-DKFZ/nnUNet_cirrmri600

## Resumen

nnU-Net_cirrmri600 es un modelo de segmentación de imágenes médicas publicado por el grupo MIC-DKFZ (División de Computación Médica del Centro Alemán de Investigación del Cáncer, DKFZ) en Hugging Face. Se trata de una instancia concreta de nnU-Net, el framework de auto-configuración para segmentación biomédica, entrenada específicamente sobre el dataset CirrMRI600+ para delimitar el hígado completo en resonancias magnéticas abdominales de pacientes cirróticos y controles sanos.

El modelo resuelve una tarea de segmentación binaria (fondo frente a hígado) sobre imágenes de resonancia magnética potenciadas en T1 y T2, mezcladas en un único canal. El repositorio ocupa 3,4 GB e incluye los pesos del mejor modelo del dataset, las predicciones de validación cruzada de los cinco folds y los ficheros de partición, lo que facilita la reproducibilidad y la auditoría de resultados.

Es relevante porque demuestra el flujo de trabajo actual de nnU-Net v2 con su integración en el hub (`nnUNetv2_hub`), que permite cargar y ejecutar el modelo con una sola línea de código. La configuración desplegada es `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` con `fold_all` y *test-time mirroring*, la variante de mayor rendimiento de las tres evaluadas, con un Dice de validación cruzada de 0,9633.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, variante ResEnc U-Net 3D full-resolution (`nnUNetResEncUNetLPlans`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precisión nativa de entrenamiento) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos nativos de nnU-Net v2 (checkpoint PyTorch); entrada y salida en `.nii.gz` |

## Arquitectura y entrenamiento

La arquitectura es una U-Net 3D en resolución completa con encoder residual (ResEnc), configurada automáticamente por el planificador de nnU-Net según las propiedades del dataset (espaciado, tamaño de parche, intensidades). El entrenamiento se realizó sobre 676 casos del dataset CirrMRI600+: los conjuntos oficiales de entrenamiento y validación de ambas secuencias (T1: 248 + 31; T2: 256 + 31) más 55 controles sanos en T1 y 55 en T2. Las secuencias T1 y T2 se mezclan en un único canal de entrada, y los folds de validación cruzada se agrupan por paciente, de modo que las imágenes T1 y T2 de un mismo paciente permanecen juntas y no se filtran entre entrenamiento y validación.

Los conjuntos de test oficiales del dataset no se utilizaron. La evaluación se basa en validación cruzada de cinco folds con agregación de predicciones (pooled), calculando Dice por caso y promediando. El repositorio incluye las predicciones de validación de cada fold y los `summary.json` con valores por etiqueta y por caso. No se documentan en la información disponible detalles sobre aumentación de datos, número de épocas, función de pérdida ni estrategias de regularización más allá de lo que aplica por defecto nnU-Net.

## Capacidades

- Segmentación binaria de hígado completo (etiqueta 1) frente a fondo (etiqueta 0) en resonancias magnéticas abdominales.
- Procesamiento de imágenes MRI potenciadas en T1 y T2 en un mismo modelo de un solo canal.
- Manejo de volúmenes 3D completos en formato NIfTI (`.nii.gz`).
- Inferencia con *test-time mirroring* para mejorar la robustez de la predicción.
- Ejecución mediante CLI (`nnUNetv2_hub predict`) o API de Python (`nnunetv2.hub.load`).
- Aplicable a pacientes cirróticos y controles sanos, según la composición del dataset de entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión médica.

## Casos de uso

- Cuantificación de volumen hepático en estudios de cirrosis: el modelo delimita el hígado completo en MRI T1/T2, lo que permite calcular volúmenes y ratios de forma automatizada en cohortes longitudinales.
- Investigación clínica sobre CirrMRI600+: al estar entrenado sobre este dataset público y liberar las predicciones de validación cruzada, sirve como línea base reproducible para comparar nuevos métodos de segmentación hepática.
- Preprocesado en pipelines de radiómica: la máscara hepática generada puede alimentar la extracción de características radiómicas o el análisis de textura en estudios de fibrosis y cirrosis.
- Planificación de tratamientos y seguimiento: la segmentación automática reduce el tiempo de delineación manual en flujos de trabajo de radioterapia o cirugía hepática.
- Evaluación de la calidad del etiquetado: comparar la predicción del modelo con la segmentación de referencia permite detectar casos mal anotados o difíciles en un conjunto de datos.
- Docencia y formación: el modelo permite generar máscaras de referencia rápida para enseñar anatomía hepática en imágenes de resonancia.
- Integración en herramientas de anotación: la API de Python permite incorporar la predicción como propuesta inicial en plataformas de etiquetado interactivo.

## Benchmarks y rendimiento

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,9633 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,9606 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,9585 | sí |

El CV Dice de nnU-Net agrega las predicciones de validación de los cinco folds y calcula el Dice por caso antes de promediar; no es directamente comparable con métricas de desafío como el Dice por lesión. No se han publicado otros resultados de benchmarks (por ejemplo, comparativas con modelos externos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de una U-Net 3D en resolución completa sobre volúmenes abdominales, el consumo depende del tamaño del parche y del espaciado de la imagen; se recomienda una GPU con al menos 16-24 GB para volúmenes completos, aunque este dato no está confirmado por el autor.
- GPU recomendadas: no disponible. Por la naturaleza del modelo, GPUs de datacenter como A100 o H100 son adecuadas; tarjetas de consumo como RTX 4090 (24 GB) podrían ser suficientes con parches reducidos, pero no hay confirmación oficial.
- Cabe en GPU de consumo: no disponible con certeza; probablemente sí en RTX 3090/4090 con ajuste de parche, pero sin datos del autor.
- Opciones de despliegue: CLI `nnUNetv2_hub predict`, API de Python `nnunetv2.hub.load`, y el ecosistema nnU-Net v2 (entrenamiento e inferencia nativos). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Contexto/entrada | CV Dice | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnU-Net_cirrmri600 (este) | Segmentación hepática MRI T1/T2 | Volumen 3D NIfTI | 0,9633 | CC-BY-4.0 | Hugging Face |
| nnU-Net (configuración por defecto, `nnUNetPlans`) | Segmentación biomédica general | Volumen 3D | 0,9585 en este dataset | Apache-2.0 (código) | GitHub / PyPI |
| Otros modelos de segmentación hepática en CirrMRI600+ | Segmentación hepática | Variable | no disponible | variable | no disponible |

No se dispone en la información proporcionada de comparativas con modelos externos al ecosistema nnU-Net sobre este mismo dataset.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre CirrMRI600+ (adultos cirróticos y controles sanos, equipos Philips/Siemens de 1,5 T y 3 T); su generalización a otras poblaciones, patologías, fabricantes o protocolos de adquisición no está validada.
- Solo segmenta hígado completo; no distingue lóbulos, lesiones ni segmentos vasculares.
- La mezcla de T1 y T2 en un único canal implica que el modelo no recibe información explícita de la secuencia; podría comportarse de forma distinta ante secuencias atípicas.
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas en casos límite (artefactos, movimiento, contraste pobre); no debe usarse como única fuente en decisiones clínicas sin revisión experta.
- El CV Dice reportado es una métrica de validación cruzada interna y no equivale a un rendimiento clínico validado externamente.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige citar nnU-Net y el dataset CirrMRI600+ según las referencias indicadas.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y las etiquetas de idioma no aplican.
- El repositorio no documenta cuantizaciones ni requisitos de hardware, lo que dificulta el despliegue en entornos con recursos limitados sin pruebas previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_cirrmri600
- Dataset CirrMRI600+ (OSF): https://doi.org/10.17605/OSF.IO/CUK24
- Artículo del dataset (Scientific Data, 2025): https://doi.org/10.1038/s41597-025-05201-7
- nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- nnU-Net Revisited (MICCAI 2024): no disponible como URL directa en la información proporcionada
- Repositorio de nnU-Net: no disponible en la información proporcionada
