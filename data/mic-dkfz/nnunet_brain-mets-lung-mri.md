# MIC-DKFZ/nnUNet_brain-mets-lung-mri

## Resumen

nnUNet_brain-mets-lung-mri es un modelo de segmentación de imágenes médicas 3D publicado por MIC-DKFZ (División de Imágenes Médicas Computacionales del Centro Alemán de Investigación del Cáncer). Implementa nnU-Net v2, un framework de segmentación biomédica auto-configurable, entrenado específicamente sobre el dataset TCIA Brain-Mets-Lung-MRI-Path-Segs (Yale) para delimitar metástasis cerebrales de cáncer de pulmón a partir de resonancias magnéticas preoperatorias T1CE y FLAIR.

El modelo produce una segmentación voxel a voxel con tres etiquetas: fondo, tumor completo sin núcleo y núcleo tumoral. La variante por defecto emplea una arquitectura ResEnc L (U-Net residual con encoder grande) de 102 millones de parámetros que procesa parches de 128 x 256 x 224 vóxeles a un espaciado de 0,9 x 0,4785 x 0,4785 mm. El repositorio (2,9 GB) incluye las predicciones de validación cruzada de los 5 folds junto con sus ficheros `summary.json`.

Es relevante porque demuestra el flujo actual de publicación de modelos nnU-Net en el Hub de Hugging Face mediante `nnunetv2.hub`, con inferencia directa desde línea de comandos o Python, y porque ofrece métricas de validación cruzada reproducibles (Dice CV de 0,7703) sobre un dataset clínico abierto con licencia CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, U-Net 3D residual (variante por defecto: ResEnc L) |
| Parámetros totales | 102 M (ResEnc L y ResEnc M); 31 M (nnUNetPlans por defecto) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantización | no disponible (pesos en precisión completa; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (entrada de imagen médica) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos nnU-Net (checkpoints del framework, repo de 2,9 GB); entrada/salida en NIfTI `.nii.gz` |

## Arquitectura y entrenamiento

La variante por defecto, `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres`, es una U-Net 3D con bloques residuales y encoder de gran capacidad (ResEnc L), 102 M de parámetros y parche de 128 x 256 x 224 vóxeles. Se ofrecen dos alternativas: `nnUNetTrainer__nnUNetPlans__3d_fullres` (U-Net estándar de nnU-Net, 31 M de parámetros, parche 80 x 192 x 160) y `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (ResEnc M, 102 M, parche 80 x 192 x 160). Todas trabajan a un espaciado de 0,9 x 0,4785 x 0,4785 mm y usan test-time mirroring en los ejes 0, 1 y 2 (desactivado por defecto en el repo, activable con `--tta`, hasta 8 veces más lento).

El entrenamiento usa 99 estudios de 91 pacientes del dataset TCIA Brain-Mets-Lung-MRI-Path-Segs (versión 2, 2025-11-13), con dos canales de entrada (T1CE y FLAIR). El FLAIR se remuestreó a la rejilla del T1CE sin registro; se excluyó un estudio cuya segmentación caía en la zona anonimizada (defaced). Los folds de validación cruzada están agrupados por paciente para evitar fuga de datos. El modelo publicado usa `fold_all` (entrenado con todos los datos) y no aplica TTA por defecto.

## Capacidades

- Segmentación semántica 3D de metástasis cerebrales de cáncer de pulmón en MRI (T1CE + FLAIR).
- Salida con tres etiquetas: 0 = fondo, 1 = tumor completo sin núcleo, 2 = núcleo tumoral.
- Procesamiento de volúmenes NIfTI (`.nii.gz`) con un fichero por canal, en orden T1CE, FLAIR.
- Escritura de la segmentación en la geometría del volumen de entrada (remuestreo interno a 0,9 x 0,4785 x 0,4785 mm).
- Inferencia por parches con agregación deslizante (sliding window) propia de nnU-Net.
- Test-time mirroring opcional (`--tta`) sobre los ejes 0, 1 y 2.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni otros idiomas: es exclusivamente un modelo de imagen médica.

## Casos de uso

- Delimitación preoperatoria de metástasis cerebrales: el modelo segmenta tumor completo y núcleo tumoral a partir de T1CE y FLAIR, lo que ayuda a planificar la resección o la radioterapia estereotáctica.
- Investigación en neuro-oncología: permite generar máscaras automáticas sobre cohortes del TCIA para estudios de volumen tumoral, respuesta al tratamiento o correlación con biopsias.
- Volumetría automatizada de lesiones: al producir etiquetas voxel a voxel, se puede calcular el volumen del tumor completo y del núcleo en cada estudio sin anotación manual.
- Control de calidad de segmentaciones manuales: las predicciones del modelo pueden compararse con anotaciones de radiólogos para detectar omisiones o discrepancias.
- Reentrenamiento y ajuste fino: el repo incluye los splits y las predicciones de los 5 folds, lo que facilita reproducir la validación cruzada o adaptar el modelo a otros datasets de metástasis.
- Integración en pipelines de imagen médica: mediante `nnunetv2.hub.load` o la CLI `nnUNetv2_hub predict`, el modelo se puede encadenar en flujos de preprocesado y análisis de MRI.
- Docencia y benchmarking de métodos de segmentación: sirve como referencia nnU-Net sobre un dataset clínico abierto con licencia CC-BY-4.0.

## Benchmarks y rendimiento

Métricas de validación cruzada publicadas por el autor (CV Dice de nnU-Net, media por etiqueta de los 5 folds agrupados por paciente):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,7703 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,7694 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,7682 | sí |

El autor advierte de que esta métrica no es comparable con métricas de challenge como el Dice por lesión. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU o HumanEval, no aplicables a este tipo de modelo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con parches de 128 x 256 x 224 vóxeles y 102 M de parámetros, se espera consumo de varios GB de VRAM, pero el autor no publica cifras.
- GPU recomendadas: no disponible; por el tamaño de los parches 3D se recomienda GPU con al menos 16-24 GB de VRAM (por ejemplo, RTX 4090, A100, H100), aunque no hay confirmación del autor.
- ¿Cabe en GPU de consumo? No disponible; el modelo es de 102 M de parámetros, pero el coste dominante es la memoria de activaciones por el parche 3D.
- Opciones de despliegue: `nnunetv2.hub` (CLI `nnUNetv2_hub predict` y API `nnunetv2.hub.load`), framework nnU-Net v2; no se documentan exportaciones a ONNX, TensorRT ni otros runtimes.
- Latencia y throughput: no disponibles; el autor solo indica que `--tta` es hasta 8 veces más lento que la inferencia sin mirroring.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nnUNet_brain-mets-lung-mri (ResEnc L, por defecto) | U-Net 3D residual | 102 M | MRI T1CE + FLAIR, parche 128 x 256 x 224 | CV Dice 0,7703 | CC-BY-4.0 | Hugging Face (nnunetv2.hub) |
| nnUNet_brain-mets-lung-mri (nnUNetPlans) | U-Net 3D estándar | 31 M | MRI T1CE + FLAIR, parche 80 x 192 x 160 | CV Dice 0,7694 | CC-BY-4.0 | Hugging Face (nnunetv2.hub) |
| nnUNet_brain-mets-lung-mri (ResEnc M) | U-Net 3D residual | 102 M | MRI T1CE + FLAIR, parche 80 x 192 x 160 | CV Dice 0,7682 | CC-BY-4.0 | Hugging Face (nnunetv2.hub) |

No se dispone de información sobre modelos comparables de terceros entrenados sobre el mismo dataset en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado con 99 estudios de 91 pacientes de una única fuente (TCIA, Yale); puede generalizar peor a otros escáneres, protocolos o poblaciones.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de falsos positivos y negativos en la segmentación, especialmente en lesiones pequeñas o de bajo contraste.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada debe ser exactamente dos volúmenes NIfTI (T1CE y FLAIR) en el orden indicado y con el mismo espacio de imagen.
- Restricciones de licencia: pesos y datos bajo CC-BY-4.0; el uso comercial está permitido con atribución, pero debe citarse nnU-Net y el dataset.
- Caveats para producción: el modelo no es un dispositivo médico aprobado; no debe usarse como única base para decisiones clínicas. La métrica CV Dice no es comparable con métricas de challenge por lesión. El FLAIR se remuestreó sin registro, lo que puede introducir desalineaciones. Un estudio fue excluido por caer en zona anonimizada, lo que indica sensibilidad a la presencia de datos defaced. El TTA está desactivado por defecto y su activación multiplica el coste hasta 8 veces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_brain-mets-lung-mri
- Dataset TCIA Brain-Mets-Lung-MRI-Path-Segs: https://www.cancerimagingarchive.net/collection/brain-mets-lung-mri-path-segs/
- DOI del dataset: https://doi.org/10.7937/k0sm-y874
- Paper nnU-Net (Nature Methods, 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation. Nature Methods, 18(2), 203-211.
- Paper nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024). nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation.
