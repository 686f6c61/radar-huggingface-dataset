# MIC-DKFZ/nnUNet_soft-tissue-sarcoma

## Resumen

nnU-Net_soft-tissue-sarcoma es un modelo de segmentación semántica 3D de imágenes médicas publicado por el equipo MIC-DKFZ (División de Computing in Medicine del German Cancer Research Center, DKFZ) en Hugging Face. No es un modelo de lenguaje: es un checkpoint de nnU-Net v2 entrenado sobre el dataset115_soft-tissue-sarcoma-mr, que segmenta resonancias magnéticas de sarcomas de tejidos blandos de las extremidades en dos estructuras: masa tumoral y edema peritumoral.

El modelo se construye sobre el framework nnU-Net, un método de auto-configuración para segmentación biomédica que ajusta automáticamente la arquitectura, el preprocesado y el entrenamiento a las características del dataset. En este caso se emplea la configuración `nnUNetTrainer__nnUNetPlans__3d_fullres`, que opera sobre volúmenes 3D completos con una única modalidad de entrada (MR).

Es relevante porque demuestra el flujo de publicación de modelos nnU-Net en el hub de Hugging Face con resultados de validación cruzada reproducibles, e incluye las predicciones de validación de los 5 folds junto con los splits, lo que facilita la auditoría y la comparación. El repositorio ocupa 2,9 GB y se distribuye bajo licencia CC-BY-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, configuración `nnUNetPlans` 3d_fullres (U-Net 3D con auto-configuración) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (entrada de imagen médica, no texto) |
| Licencia | CC-BY-3.0 |
| Formato de pesos | checkpoint nativo de nnU-Net v2 (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura U-Net 3D de nnU-Net en su configuración `3d_fullres`, que procesa el volumen completo a resolución nativa. nnU-Net determina automáticamente el parche de entrada, la profundidad de la red, el número de canales por nivel, la estrategia de aumento de datos y el esquema de entrenamiento a partir de las propiedades estadísticas del dataset (espaciado, intensidades, tamaño de las estructuras). Se entrena con validación cruzada de 5 folds y se publica el modelo con `fold_all` y test-time mirroring como estrategia de inferencia.

Los datos de entrenamiento proceden de la colección Soft-tissue-Sarcoma de TCIA (McGill University), con 51 pacientes con sarcoma de tejidos blandos de las extremidades confirmado histológicamente. El dataset final contiene 102 casos monocanal: la imagen T1 y la T2 con supresión grasa (T2 fat-sat o STIR) de cada paciente, manteniendo los mismos contornos en ambas. Las etiquetas se derivan de los RTSTRUCT: masa = GTV_Mass, edema = GTV_Edema sin la masa (solo en los 32 pacientes con edema visible). El split agrupa por paciente para evitar fuga de información entre folds. No se documenta uso de RLHF, DPO ni técnicas de alineación, por tratarse de un modelo de segmentación supervisada.

## Capacidades

- Segmentación semántica 3D de RM de sarcomas de tejidos blandos de las extremidades.
- Identificación de dos estructuras: masa tumoral (etiqueta 2) y edema peritumoral (etiqueta 1), con fondo como etiqueta 0.
- Procesamiento de volúmenes completos en formato NIfTI (`.nii.gz`) con una única modalidad de entrada.
- Inferencia con test-time mirroring para mejorar la robustez de la predicción.
- Ejecución mediante CLI (`nnUNetv2_hub predict`) o API de Python (`nnunetv2.hub.load`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo generativo de texto.

## Casos de uso

- Delineación automática de contornos tumorales en planificación de radioterapia: el modelo genera máscaras de masa y edema sobre RM T1 y T2 fat-sat, que el oncólogo radioterapeuta puede revisar y corregir, reduciendo el tiempo de contorneado manual.
- Cuantificación volumétrica de la carga tumoral: a partir de las segmentaciones se pueden calcular volúmenes de masa y edema para monitorizar la respuesta al tratamiento entre estudios sucesivos.
- Extracción de características radiómicas: las máscaras sirven como región de interés para pipelines de radiómica orientados a predecir metástasis pulmonares, línea de trabajo del dataset original de Vallières et al.
- Investigación en segmentación médica 3D: el repositorio incluye predicciones de validación de los 5 folds y los splits, lo que permite reproducir y comparar variantes de nnU-Net sobre el mismo dataset.
- Docencia y validación de metodologías: sirve como caso de referencia para ilustrar el flujo de publicación de modelos nnU-Net en el hub y la evaluación mediante Dice de validación cruzada.
- Preprocesado para modelos aguas abajo: las segmentaciones pueden alimentar clasificadores de grado histológico o modelos de predicción de supervivencia que requieran localización precisa del tumor y del edema.

## Benchmarks y rendimiento

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (por defecto) | 0.4548 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0.4316 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0.4208 | sí |

El CV Dice es la métrica de validación cruzada de nnU-Net: se agrupan las predicciones de validación de los 5 folds, se calcula Dice por etiqueta y caso y se promedia; las etiquetas raras o pequeñas ponderan igual que las grandes. No es comparable con métricas de reto como Dice a nivel de lesión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño de parche configurado por nnU-Net para este dataset y del volumen de entrada.
- GPU recomendadas: no disponible. Por el tamaño del repositorio (2,9 GB) y la naturaleza 3D del modelo, se requiere una GPU con memoria suficiente para el parche 3D completo; no se documentan modelos concretos.
- Viabilidad en GPU de consumo: no confirmada en la documentación; conviene verificar la VRAM necesaria según el parche configurado antes de asumir que cabe en GPUs de gama consumer.
- Opciones de despliegue: nnU-Net v2 mediante `nnUNetv2_hub` (CLI o API de Python); no se documentan exportaciones a ONNX, TensorRT ni otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dataset | CV Dice | Licencia |
|---|---|---|---|---|
| nnU-Net soft-tissue-sarcoma (este) | nnU-Net 3d_fullres | 102 casos RM, 51 pacientes | 0.4548 | CC-BY-3.0 |
| nnU-Net ResEncUNetM soft-tissue-sarcoma | nnU-Net ResEnc M | mismo dataset | 0.4316 | CC-BY-3.0 |
| nnU-Net ResEncUNetL soft-tissue-sarcoma | nnU-Net ResEnc L | mismo dataset | 0.4208 | CC-BY-3.0 |

Las tres variantes pertenecen al mismo repositorio y comparten datos y particiones; la comparación con modelos externos de segmentación de sarcomas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El CV Dice global de 0.4548 es moderado; el rendimiento por etiqueta puede variar y el edema solo está anotado en 32 de los 51 pacientes, lo que condiciona su evaluación.
- El modelo está entrenado exclusivamente con RM T1 y T2 fat-sat/STIR; no procesa FDG-PET/CT ni otras modalidades.
- La segmentación se limita a sarcomas de tejidos blandos de las extremidades; no debe aplicarse a otras localizaciones anatómicas ni a otros tipos tumorales sin validación específica.
- El CV Dice de nnU-Net no es comparable con métricas de reto (por ejemplo, Dice a nivel de lesión); no debe interpretarse como rendimiento clínico.
- No es un dispositivo médico; su uso en contexto clínico requiere validación local, revisión por especialistas y cumplimiento regulatorio.
- Riesgo de sesgo por la composición del dataset (una única institución de origen, McGill University) y por el reducido número de pacientes.
- Licencia CC-BY-3.0: permite uso comercial con atribución; es necesario citar nnU-Net y el dataset según la model card.
- El repositorio no documenta cuantizaciones ni requisitos de hardware, lo que dificulta estimar el coste de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_soft-tissue-sarcoma
- Dataset original en TCIA: https://www.cancerimagingarchive.net/collection/soft-tissue-sarcoma/
- DOI del dataset: https://doi.org/10.7937/K9/TCIA.2015.7GO2GSKS
- Artículo nnU-Net (Nature Methods, 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation. Nature Methods, 18(2), 203-211.
- Artículo nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024). nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation.
- Referencia del dataset: Vallières M, Freeman CR, Skamene SR, El Naqa I (2015). A radiomics model from joint FDG-PET and MRI texture features for the prediction of lung metastases in soft-tissue sarcomas of the extremities.
