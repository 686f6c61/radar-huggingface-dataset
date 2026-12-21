# MIC-DKFZ/nnUNet_msd-braintumour

## Resumen

nnUNet_msd-braintumour es un modelo de segmentación de imágenes médicas publicado por el grupo MIC-DKFZ (División de Informática Médica del Centro Alemán de Investigación Oncológica, DKFZ). Se trata de una implementación concreta de nnU-Net, un framework auto-configurable para segmentación biomédica, entrenada sobre la tarea Task01_BrainTumour del Medical Segmentation Decathlon (MSD). El modelo segmenta resonancias magnéticas cerebrales multiparamétricas (FLAIR, T1w, T1w con gadolinio y T2w) en tres estructuras tumorales: edema peritumoral, tumor no realzado y tumor realzado, más el fondo.

El modelo resuelve el problema de la delineación automática de gliomas (glioblastoma y glioma de bajo grado) en volúmenes 3D, una tarea crítica en neurooncología para cuantificación de volumen tumoral, planificación de radioterapia y seguimiento. La relevancia actual radica en que es un baseline reproducible y bien documentado del estado del arte clásico en segmentación 3D, con pesos abiertos y resultados de validación cruzada publicados.

La arquitectura es una U-Net 3D con planes derivados automáticamente por nnU-Net, con 31 millones de parámetros en la variante por defecto y un tamaño de parche de 128x128x128 vóxeles a 1 mm isotrópico. El repositorio ocupa 2,9 GB e incluye predicciones de validación y ficheros de splits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net por defecto); variantes ResEnc M y ResEnc L disponibles |
| Parametros totales | 31 M (variante por defecto); 102 M (variantes ResEnc M y ResEnc L) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de segmentación de imagen; parche de 128x128x128 vóxeles a 1 mm isotrópico en la variante por defecto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | Pesos de nnU-Net (checkpoint de PyTorch gestionado por la librería nnunet); entrada y salida en NIfTI (.nii.gz) |

## Arquitectura y entrenamiento

El modelo es una U-Net 3D completamente convolucional configurada automáticamente por nnU-Net, que determina tamaño de parche, resolución de reentrenamiento, número de etapas del encoder/decoder y estrategia de aumento de datos a partir de las propiedades del dataset. La variante por defecto (`nnUNetTrainer__nnUNetPlans__3d_fullres`) opera con parches de 128x128x128 vóxeles a 1 mm isotrópico y 31 M de parámetros. Existen dos variantes adicionales con bloques residuales (ResEnc M y ResEnc L) de 102 M de parámetros, con parches de 128x128x128 y 160x192x160 respectivamente.

El entrenamiento se realizó sobre 484 casos etiquetados de la tarea Task01_BrainTumour del MSD (subconjunto de BraTS 2016/2017, co-registrado al atlas SRI24, remuestreado a 1 mm isotrópico y con skull-stripping). Los 266 casos de test del MSD sin etiquetar están en `imagesTs`. La conversión desde el release original del MSD es 1:1: un fichero por canal (`_0000` FLAIR, `_0001` T1w, `_0002` T1w post-gadolinio, `_0003` T2w), sin cambios en valores de vóxel, geometría ni etiquetas. Se entrenó con validación cruzada de 5 folds; el repositorio incluye `fold_all` y las predicciones de validación de cada fold. No se menciona RLHF, DPO ni técnicas de aprendizaje por refuerzo (no aplican a segmentación).

## Capacidades

- Segmentación semántica 3D de resonancia magnética cerebral multiparamétrica en cuatro canales (FLAIR, T1w, t1gd, T2w).
- Delineación de tres clases tumorales más fondo: edema peritumoral (etiqueta 1), tumor no realzado (etiqueta 2) y tumor realzado (etiqueta 3).
- Inferencia sobre volúmenes NIfTI con salida en la geometría del volumen de entrada.
- Soporte de test-time mirroring (TTA) opcional sobre los ejes 0, 1 y 2, con mejora ligera de resultados a costa de hasta 8 veces más tiempo de inferencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera de imagen médica 3D.

## Casos de uso

- Cuantificación de volumen tumoral en neurooncología: el modelo segmenta edema, tumor no realzado y tumor realzado en volúmenes 3D, permitiendo calcular volúmenes por clase para seguimiento longitudinal de gliomas.
- Planificación de radioterapia: la segmentación automática de las tres estructuras tumorales sirve como punto de partida para delimitación de volúmenes diana, reduciendo el tiempo de delineación manual.
- Investigación clínica retrospectiva: sobre cohortes de BraTS o datos propios con las cuatro secuencias requeridas, el modelo permite extraer biomarcadores volumétricos de forma reproducible.
- Segmentación en pipelines de imagen médica: integrable mediante la API de nnU-Net Hub (`nnUNetv2_hub predict` o `nnunetv2.hub.load`) en flujos de preprocesado que ya trabajen con NIfTI.
- Baseline para comparación de métodos: al estar publicados los splits, las predicciones de validación y el `summary.json` por fold, sirve como referencia reproducible en estudios de segmentación 3D.
- Docencia y validación metodológica: el modelo ilustra el flujo completo de nnU-Net (auto-configuración de planes, validación cruzada, TTA), útil para formación en segmentación médica.
- Evaluación de robustez: las variantes ResEnc M y ResEnc L permiten comparar el efecto de arquitecturas residuales frente a la U-Net por defecto con el mismo protocolo.

## Benchmarks y rendimiento

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (por defecto) | 0.7384 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0.7360 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0.7355 | sí |

El CV Dice es la métrica de validación cruzada de nnU-Net: se agrupan las predicciones de los 5 folds, se calcula Dice por caso y por etiqueta, y se promedia entre etiquetas (las etiquetas ausentes en la referencia se omiten; las predichas pero ausentes en la referencia cuentan como 0). No es comparable con métricas de challenge como Dice por lesión. Advertencia del autor: BRATS_001 a BRATS_020 y BRATS_275 a BRATS_294 son los mismos 20 escaneos con distinta escala de intensidad, y en 16 de ellos las dos copias están en folds distintos, por lo que las predicciones de validación de esos 32 casos provienen de modelos que vieron el mismo escaneo en entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con parches de 128x128x128 vóxeles y 4 canales de entrada en float32, el coste de activaciones y pesos es del orden de varios GB; las variantes ResEnc L (parche 160x192x160 y 102 M de parámetros) requieren más memoria.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de modelo (31 M a 102 M de parámetros) y tamaño de parche 3D, se espera que quepa en GPUs consumer de gama alta con suficiente VRAM, pero el dato no está confirmado en la model card.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: nnU-Net Hub (`nnUNetv2_hub predict` y `nnunetv2.hub.load`), librería `nnunet` (nnU-Net v2). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La model card indica únicamente que el test-time mirroring (`--tta`) es hasta 8 veces más lento que la inferencia sin TTA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / parche | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_msd-braintumour (por defecto) | 31 M | 128x128x128 vóxeles a 1 mm | CV Dice 0.7384 | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNet_msd-braintumour (ResEnc L) | 102 M | 160x192x160 vóxeles a 1 mm | CV Dice 0.7355 | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNet_msd-braintumour (ResEnc M) | 102 M | 128x128x128 vóxeles a 1 mm | CV Dice 0.7360 | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ) |

No se dispone en la información proporcionada de comparativas frente a otros modelos de segmentación de BraTS (por ejemplo, variantes de Swin UNETR, TransBTS o MedNeXt). Los datos de CV Dice no son directamente comparables con métricas de challenge, por lo que cualquier comparación externa debe hacerse con cautela.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada. El dataset proviene de BraTS 2016/2017 con co-registro al atlas SRI24 y skull-stripping, lo que condiciona la distribución de entrada esperada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; en segmentación el riesgo equivalente es la predicción de estructuras ausentes, que el propio protocolo de CV Dice penaliza contando como 0.
- Limitaciones de contexto o idioma: no aplica idioma. La entrada debe ser exactamente de cuatro canales en el orden FLAIR, T1w, t1gd, T2w, en ficheros `.nii.gz`; no se admiten otras secuencias ni otro orden sin reentrenamiento.
- Restricciones de licencia: pesos y datos bajo CC-BY-SA-4.0, lo que obliga a atribución y a compartir obras derivadas bajo la misma licencia; conviene revisar la compatibilidad con uso comercial antes de desplegar en producción.
- Caveat importante: BRATS_001 a BRATS_020 y BRATS_275 a BRATS_294 son los mismos 20 escaneos con distinta escala de intensidad, y en 16 de ellos las dos copias están en folds distintos, por lo que parte de las métricas de validación cruzada están infladas por fuga de datos.
- El CV Dice no es comparable con métricas de challenge como Dice por lesión.
- El test-time mirroring mejora ligeramente los resultados pero puede ser hasta 8 veces más lento.
- No se proporcionan datos de cuantización, VRAM ni latencia, lo que dificulta la planificación de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-braintumour
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Paper nnU-Net (Nature Methods 2021): Isensee et al., https://doi.org/10.1038/s41592-020-01008-z
- Paper MSD (arXiv:1902.09063): https://doi.org/10.48550/arXiv.1902.09063
- Paper Medical Segmentation Decathlon (Nature Communications 2022): https://doi.org/10.1038/s41467-022-30695-9
- Paper nnU-Net Revisited (MICCAI 2024): Isensee et al.
