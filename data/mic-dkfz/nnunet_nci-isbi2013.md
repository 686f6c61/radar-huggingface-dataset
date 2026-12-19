# MIC-DKFZ/nnUNet_nci-isbi2013

## Resumen

nnU-Net para el conjunto de datos NCI-ISBI 2013 de próstata es un modelo de segmentación médica 3D publicado por MIC-DKFZ (División de Imágenes Médicas Computacionales del Centro Alemán de Investigación Oncológica) en el hub de nnU-Net v2. Segmenta imágenes de resonancia magnética axial T2 de próstata en tres clases: fondo, zona periférica y glándula central (zona de transición y zona central).

El modelo se entrena con la metodología nnU-Net, una pipeline de auto-configuración para segmentación biomédica que ajusta automáticamente preprocesado, arquitectura y estrategia de entrenamiento al dataset. En este caso se emplea la variante ResEnc M (U-Net con bloques residuales), que alcanza un Dice de validación cruzada de 0,8289 con 140 millones de parámetros y parches de 24 x 256 x 256 vóxeles a un espaciado de 3 x 0,6 x 0,6 mm.

Es relevante para investigadores y desarrolladores que necesitan una línea base reproducible y lista para usar en segmentación de zonas prostáticas en MRI, con pesos abiertos bajo licencia CC-BY-3.0 y resultados de validación cruzada de los 5 folds incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D con bloques residuales (nnU-Net ResEnc M, `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres`) |
| Parametros totales | 140 M (variante por defecto); 141 M en ResEnc L; 45 M en nnU-Net por defecto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de segmentación de imagen; parche de entrada 24 x 256 x 256 vóxeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-3.0 (pesos y datos de entrenamiento) |
| Formato de pesos | Pesos de nnU-Net v2 (repositorio de 3,9 GB); entrada y salida en `.nii.gz` |

## Arquitectura y entrenamiento

La arquitectura es una U-Net 3D completamente convolucional con bloques residuales (ResEnc M), configurada automáticamente por nnU-Net v2. La red procesa la imagen remuestreada a un espaciado de 3 x 0,6 x 0,6 mm en parches de 24 x 256 x 256 vóxeles, con un único canal de entrada (T2). La segmentación se escribe en la geometría de la imagen original. El repositorio incluye tres variantes: nnU-Net por defecto (45 M de parámetros, parche 28 x 256 x 256), ResEnc M (140 M, parche 24 x 256 x 256) y ResEnc L (141 M, parche 32 x 320 x 320).

El entrenamiento se realizó sobre el NCI-ISBI 2013 Prostate Challenge (TCIA), con imágenes de las colecciones Prostate-3T (3T, Radboud Nijmegen, bobina de superficie) y PROSTATE-DIAGNOSIS (1,5T, Boston Medical Center, bobina endorrectal). Se usaron 59 de los 60 casos de entrenamiento (se excluyó ProstateDx-01-0055 por discrepancia en el número de cortes entre imagen y segmentación), más 10 casos de leaderboard y 10 de test, todos con etiquetas. No se emplearon técnicas de RLHF ni DPO (no aplica a segmentación). El modelo por defecto se entrena con fold_all y sin test-time mirroring; la opción `--tta` añade mirroring en los ejes 0, 1 y 2 con resultados ligeramente mejores y hasta 8 veces más lento.

## Capacidades

- Segmentación semántica 3D de MRI de próstata en tres clases: fondo (0), zona periférica (1) y glándula central (2).
- Entrada en formato NIfTI comprimido (`.nii.gz`) con un canal T2.
- Salida como array de etiquetas en la geometría de la imagen de entrada.
- Inferencia mediante CLI (`nnUNetv2_hub predict`) o API de Python (`nnunetv2.hub.load`).
- Soporte de test-time mirroring opcional (`--tta`) para mejorar ligeramente los resultados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni capacidades de visión general fuera de la segmentación de MRI.

## Casos de uso

- Segmentación automática de zonas prostáticas en estudios de MRI: el modelo genera máscaras de zona periférica y glándula central directamente desde el volumen T2, lo que acelera la planificación de biopsias y radioterapia.
- Investigación en cáncer de próstata: permite obtener volúmenes y métricas de las zonas de forma reproducible para estudios poblacionales o ensayos clínicos, con una línea base pública y licencia abierta.
- Validación de pipelines de imagen médica: al incluir predicciones de validación cruzada de los 5 folds y `summary.json` por caso y etiqueta, sirve para comparar implementaciones propias frente a una referencia conocida.
- Integración en flujos de anotación asistida: el modelo pre-segmenta los volúmenes y el radiólogo corrige, reduciendo el tiempo de etiquetado en la creación de nuevos datasets.
- Control de calidad de adquisiciones: la comparación entre la segmentación predicha y la referencia permite detectar volúmenes con artefactos o geometrías inconsistentes.
- Docencia y formación: el repositorio incluye un caso de validación con imagen, referencia y predicción superpuesta, útil para explicar segmentación 3D en MRI.
- Despliegue en entornos de investigación con GPU modesta: la variante por defecto de 45 M de parámetros y el modelo ResEnc M de 140 M caben en GPUs de consumo para inferencia por parches.

## Benchmarks y rendimiento

Resultados de validación cruzada (CV Dice de nnU-Net, media de los 5 folds con predicciones agrupadas):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (por defecto) | 0,8289 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,8249 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,8196 | sí |

El CV Dice se calcula por etiqueta y caso, promediando después entre etiquetas, por lo que las etiquetas pequeñas o raras pesan igual que las grandes. No es comparable con métricas de challenge como el Dice por lesión. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con parches de 24 x 256 x 256 vóxeles y 140 M de parámetros, la inferencia por parches es viable en GPUs de 8-16 GB, aunque el valor exacto no está publicado.
- GPU recomendadas: no disponible; por tamaño de parche y parámetros, caben en RTX 3090/4090 y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090 y modelos con 16 GB o más; no hay cifras oficiales.
- Opciones de despliegue: nnU-Net v2 (`nnUNetv2_hub predict` o `nnunetv2.hub.load`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput: no disponibles; el modo `--tta` es hasta 8 veces más lento que la inferencia sin mirroring.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnU-Net ResEnc M (este modelo) | 140 M | Parche 24 x 256 x 256 vóxeles | CV Dice 0,8289 | CC-BY-3.0 | Hub de nnU-Net v2 |
| nnU-Net ResEnc L (misma familia) | 141 M | Parche 32 x 320 x 320 vóxeles | CV Dice 0,8249 | CC-BY-3.0 | Hub de nnU-Net v2 |
| nnU-Net por defecto (misma familia) | 45 M | Parche 28 x 256 x 256 vóxeles | CV Dice 0,8196 | CC-BY-3.0 | Hub de nnU-Net v2 |

No se dispone de comparativas con otros modelos de segmentación de próstata (por ejemplo, variantes de Swin UNETR o MONAI) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento procede de dos colecciones concretas (Prostate-3T y PROSTATE-DIAGNOSIS) con equipos y protocolos específicos; el rendimiento puede degradarse en adquisiciones con otras intensidades de campo, bobinas o protocolos.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de segmentaciones erróneas en volúmenes con artefactos, baja relación señal-ruido o geometrías atípicas.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada debe ser MRI T2 axial en `.nii.gz` con la geometría correcta. El modelo no procesa otras modalidades (DWI, DCE) ni otras regiones anatómicas.
- Restricciones de licencia: CC-BY-3.0 permite uso comercial con atribución; es obligatorio citar nnU-Net y el dataset NCI-ISBI 2013.
- Caveats para producción: el CV Dice no es comparable con métricas de challenge como el Dice por lesión; el modo `--tta` mejora ligeramente los resultados pero es hasta 8 veces más lento; se excluyó un caso de entrenamiento (ProstateDx-01-0055) por inconsistencia en el número de cortes; no se han publicado cifras de VRAM ni de latencia.
- El modelo no es un dispositivo médico validado; su uso clínico requiere validación regulatoria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_nci-isbi2013
- Dataset NCI-ISBI 2013 Prostate Challenge (TCIA): https://www.cancerimagingarchive.net/analysis-result/isbi-mr-prostate-2013/
- DOI NCI-ISBI 2013 Challenge: https://doi.org/10.7937/K9/TCIA.2015.zF0vlOPv
- DOI Prostate-3T: https://doi.org/10.7937/K9/TCIA.2015.QJTV5IL5
- DOI PROSTATE-DIAGNOSIS: https://doi.org/10.7937/K9/TCIA.2015.FOQEUJVT
- Paper nnU-Net (Nature Methods, 2021): Isensee et al., Nature Methods 18(2), 203-211
- Paper nnU-Net Revisited (MICCAI 2024): Isensee et al., MICCAI 2024
