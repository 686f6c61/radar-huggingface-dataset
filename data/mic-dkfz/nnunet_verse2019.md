# MIC-DKFZ/nnUNet_verse2019

## Resumen

nnUNet_verse2019 es un modelo de segmentación de vértebras en TC (tomografía computarizada) publicado por MIC-DKFZ (División de Imágenes Médicas del Centro Alemán de Investigación del Cáncer, DKFZ) bajo el identificador `MIC-DKFZ/nnUNet_verse2019`. Se trata de un modelo nnU-Net v2 entrenado sobre el dataset VerSe 2019 (MICCAI 2019), que resuelve la tarea de segmentación y etiquetado automático de vértebras cervicales, torácicas y lumbares (C1-L6) en series de TC multidetector.

El modelo emplea la configuración `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres`, es decir, un U-Net residual 3D de tipo "full resolution" con planes de preprocesamiento de nnU-Net, entrenado con validación cruzada agrupada por paciente (fold_all) y test-time mirroring. No es un modelo de lenguaje: es un modelo de visión 3D especializado en imagen médica estructural, con una única modalidad de entrada (TC) y 25 clases de salida (fondo más 24 vértebras, incluyendo la variante anatómica L6).

Su relevancia radica en que ofrece un pipeline reproducible y listo para usar vía `nnunetv2.hub`, con pesos y predicciones de validación cruzada publicados en el repositorio, lo que facilita su evaluación rigurosa y su uso en investigación clínica y pipelines de radiómica o planificación quirúrgica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, U-Net residual 3D (`nnUNetResEncUNetLPlans`, `3d_fullres`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes 3D) |
| Tipos de cuantizacion | no disponible (pesos en precisión nativa; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (entrada de imagen médica, no texto) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | checkpoints de nnU-Net v2 (repositorio de 2,9 GB); entrada/salida en `.nii.gz` |

## Arquitectura y entrenamiento

El modelo sigue la metodología nnU-Net v2: un U-Net 3D con bloques residuales en la configuración `ResEncUNetLPlans` a resolución completa (`3d_fullres`). nnU-Net se caracteriza por autoconfigurar el preprocesamiento (normalización, rejilla de parche, aumento de datos) y el entrenamiento a partir de las propiedades del dataset, sin ajuste manual de hiperparámetros. La inferencia aplicada incluye test-time mirroring y agregación de predicciones.

El entrenamiento se realizó sobre las 80 series de `imagesTr` del dataset VerSe 2019 (estructura basada en sujetos, BIDS), con una partición de validación cruzada de 5 folds agrupada por paciente: todas las series de un mismo sujeto permanecen en el mismo fold. Las series de `imagesVal` (40) y `imagesTs` (40) no se usan para entrenar. El modelo final es `fold_all`, entrenado con todos los datos. No se documentan en la información disponible detalles sobre número de épocas, composición exacta de aumentos ni uso de RLHF/DPO (no aplica en segmentación).

## Capacidades

- Segmentación 3D voxel a voxel de vértebras en TC, con etiquetado anatómico de C1 a L6 (24 clases más fondo).
- Manejo de variantes anatómicas, incluida la vértebra L6.
- Procesamiento de series de TC multidetector en formato NIfTI (`.nii.gz`), con una única modalidad de entrada (canal CT).
- Inferencia mediante CLI (`nnUNetv2_hub predict verse2019`) y API Python (`nnunetv2.hub.load`).
- Salida como array NumPy con los valores de etiqueta definidos en `dataset.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión médica 3D.

## Casos de uso

- Segmentación automática de vértebras en estudios de TC de columna: el modelo etiqueta cada vértebra de C1 a L6 en una sola pasada, lo que acelera la lectura radiológica y reduce la variabilidad entre observadores.
- Radiómica y análisis cuantitativo: las máscaras por vértebra permiten extraer métricas de volumen, densidad ósea (HU) y forma por nivel vertebral para estudios de osteoporosis o fracturas.
- Planificación quirúrgica y de radioterapia: la segmentación vertebral precisa sirve para definir volúmenes de tratamiento y referencias anatómicas en cirugía de columna.
- Detección y gradación de fracturas vertebrales: al aislar cada vértebra, se facilita el análisis morfométrico (altura, deformación) y la clasificación de fracturas.
- Investigación clínica multicéntrica: el pipeline nnU-Net reproducible y la licencia CC-BY-SA-4.0 permiten reutilizar el modelo en cohortes externas con TC de distintos fabricantes.
- Docencia y validación de algoritmos: el repositorio incluye predicciones de validación cruzada y `summary.json` por fold, útil para comparar nuevos métodos de segmentación contra una línea base sólida.
- Integración en pipelines de imagen médica: la API Python permite encadenar la segmentación con herramientas de registro, visualización o extracción de características en flujos automatizados.

## Benchmarks y rendimiento

Resultados de validación cruzada publicados en la model card (CV Dice de nnU-Net, media por etiqueta):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,7652 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,7368 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,7331 | sí |

Nota: la CV Dice de nnU-Net no es comparable con métricas de reto como Dice por lesión; se computa por etiqueta y caso, promediando etiquetas pequeñas y raras con el mismo peso que las grandes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al ser un U-Net 3D `3d_fullres` sobre parches, el consumo depende del tamaño de parche configurado en los planes; se recomienda GPU con al menos 16-24 GB para operar con comodidad.
- GPU recomendadas: A100, H100 o RTX 4090 para volúmenes grandes; GPUs consumer de gama alta (RTX 3090, 4080) pueden ser suficientes con parches moderados.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3090/4090 y similares, aunque el dato exacto no está documentado.
- Opciones de despliegue: `nnunetv2.hub` (CLI y Python), pipeline estándar de nnU-Net v2; no se documentan exportaciones a ONNX, TensorRT, vLLM ni llama.cpp (no aplica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_verse2019 (este) | nnU-Net v2 ResEnc 3D | 24 vértebras + fondo | TC 3D, `.nii.gz` | CC-BY-SA-4.0 | Hugging Face (`MIC-DKFZ/nnUNet_verse2019`) |
| nnU-Net baseline (`nnUNetPlans`) | nnU-Net v2 estándar | mismas | TC 3D | CC-BY-SA-4.0 | Incluido como variante en el mismo repo |
| TotalSegmentator | nnU-Net multiorgánico | múltiples órganos (incluye vértebras) | TC 3D | según versión | Disponible públicamente |
| VerSe challenge baselines | diversos (U-Net, nnU-Net) | 24 vértebras + fondo | TC 3D | variable | Resultados publicados en el reto MICCAI 2019 |

No se dispone de datos comparativos de rendimiento frente a TotalSegmentator u otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de TC: no acepta RM, ecografía ni otras modalidades; la entrada debe ser TC en NIfTI.
- Entrenado solo con las 80 series de `imagesTr`; el rendimiento en cohortes externas con protocolos o fabricantes distintos puede degradarse.
- La CV Dice de 0,7652 es una media por etiqueta que penaliza fuertemente etiquetas raras (p. ej., L6); no debe interpretarse como precisión clínica global.
- Riesgo de errores en casos con anatomía atípica, artefactos metálicos, campos de visión parciales o fracturas severas; no se documentan análisis de sesgo por subgrupo.
- No es un dispositivo médico: no está validado para uso clínico diagnóstico y requiere supervisión de un profesional.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y compartir-al-igual; las obras derivadas deben distribuirse bajo la misma licencia, lo que puede ser restrictivo en productos propietarios.
- El dataset de entrenamiento también es CC-BY-SA-4.0; conviene revisar obligaciones de atribución en despliegues.
- No hay información sobre calibración de incertidumbre ni sobre umbrales de confianza por voxel.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_verse2019
- Dataset VerSe 2019 (OSF): https://osf.io/jtfa5/
- Paper nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Paper nnU-Net Revisited (MICCAI 2024): https://doi.org/10.1007/978-3-031-72120-5_18
- Paper VerSe benchmark (Medical Image Analysis, 2021): https://doi.org/10.1016/j.media.2021.102166
- Paper dataset vertebral con gradación de fracturas (Radiology AI, 2020): https://doi.org/10.1148/ryai.2020190138
- Paper dataset vertebral con variaciones anatómicas (Scientific Data, 2021): https://doi.org/10.1038/s41597-021-01060-0
