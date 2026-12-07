# MIC-DKFZ/nnUNet_adrenal-acc-ki67

## Resumen

nnUNet_adrenal-acc-ki67 es un modelo de segmentación de imágenes médicas entrenado con el framework nnU-Net v2 sobre el conjunto de datos Adrenal-ACC-Ki67-Seg del TCIA. Su tarea es delimitar a nivel de vóxel el carcinoma adrenocortical (ACC) en tomografías computarizadas abdominales con contraste. Lo desarrolla el grupo MIC-DKFZ (División de Imágenes Médicas Computacionales del German Cancer Research Center), el mismo equipo que mantiene nnU-Net.

El modelo corresponde a la configuración `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` entrenada con las cinco particiones (fold_all) y test-time mirroring. Se distribuye como un repositorio de pesos nnU-Net listo para inferencia mediante la API `nnunetv2.hub`, con un tamaño de repositorio de 2,9 GB. Es relevante para investigadores que necesiten una línea base reproducible de segmentación tumoral en CT abdominal, ya que incluye las predicciones de validación cruzada y los ficheros de particiones junto a los pesos.

El conjunto de entrenamiento es pequeño (52 estudios, uno por paciente) y procede de una única institución (MD Anderson Cancer Center), lo que condiciona su generalización. La licencia CC-BY-4.0 permite uso comercial con atribución, tanto de los pesos como de los datos de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, variante ResEnc UNet (nnUNetResEncUNetLPlans), 3d_fullres |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación 3D por vóxeles, no lingüístico) |
| Tipos de cuantizacion | no disponible (pesos en precisión nativa del framework nnU-Net) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | checkpoint nativo nnU-Net v2 (repositorio de 2,9 GB); entrada en NIfTI `.nii.gz` |

## Arquitectura y entrenamiento

Se trata de una red neuronal convolucional 3D en configuración U-Net con bloques residuales (ResEnc UNet), generada automáticamente por el planificador de nnU-Net a partir de las propiedades del dataset (espaciado, tamaño de parche, normalización e intensidades). La inferencia se ejecuta en resolución completa 3D (`3d_fullres`) con espejo en tiempo de test (test-time mirroring) y agregación de las cinco particiones mediante `fold_all`.

El entrenamiento se realizó sobre 52 TC abdominales con contraste de pacientes con carcinoma adrenocortical confirmado patológicamente, procedentes de la colección TCIA Adrenal-ACC-Ki67-Seg (versión 1, actualizada el 15/05/2023). Se seleccionó un TC por paciente (el estudio con segmentación tumoral), se eliminaron componentes tumorales de menos de 30 vóxeles y se excluyó al paciente 014 por pérdida de la etiqueta en el preprocesado. No se menciona en la información disponible el uso de RLHF, DPO ni aumentos de datos específicos más allá del pipeline estándar de nnU-Net.

## Capacidades

- Segmentación binaria a nivel de vóxel de carcinoma adrenocortical en TC abdominal con contraste (etiqueta 1 = lesión, 0 = fondo).
- Procesamiento volumétrico 3D completo en formato NIfTI (`.nii.gz`), con un único canal de entrada (CT).
- Inferencia mediante CLI (`nnUNetv2_hub predict adrenal-acc-ki67 -i image.nii.gz -o seg.nii.gz`) o API Python (`from nnunetv2.hub import load`).
- Ejecución del mejor modelo del dataset en el hub o del repositorio concreto con `fold_all` y test-time mirroring.
- Salida como array NumPy con los valores de etiqueta definidos en `dataset.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión médica.

## Casos de uso

- Investigación en oncología radiómica: extraer la máscara tumoral de TC abdominales para calcular características de forma, textura e intensidad y correlacionarlas con la expresión de Ki-67 u otros marcadores.
- Línea base reproducible en benchmarks de segmentación 3D: el repositorio incluye predicciones de validación de las cinco particiones y `summary.json`, lo que permite comparar nuevos métodos contra un resultado publicado (CV Dice 0,8915).
- Preetiquetado asistido en flujos de anotación: usar las predicciones como inicialización que un radiólogo revise y corrija, reduciendo el tiempo de delineación manual en estudios de carcinoma adrenocortical.
- Seguimiento volumétrico de lesiones: aplicar el modelo a TC de distintos momentos temporales del mismo paciente para medir cambios de volumen tumoral, siempre que el dominio de imagen sea compatible con el de entrenamiento.
- Docencia y validación de pipelines: emplear el modelo como ejemplo funcional de despliegue de nnU-Net v2 vía hub en entornos clínicos de investigación.
- Evaluación de robustez ante cambios de dominio: comparar su rendimiento en TC de otras instituciones o protocolos frente al CV Dice reportado para cuantificar la degradación por dominio.

## Benchmarks y rendimiento

Resultados de validación cruzada publicados en la model card (CV Dice de nnU-Net, agrupando las predicciones de las cinco particiones):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,8915 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,8884 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,8697 | sí |

La métrica CV Dice de nnU-Net no es comparable con métricas de reto como el Dice por lesión. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,9 GB y la inferencia 3D completa requiere memoria proporcional al volumen y al tamaño de parche planificado por nnU-Net.
- GPU recomendadas: no especificadas en la información disponible; el pipeline nnU-Net estándar se ejecuta habitualmente en GPU con suficiente memoria para parches 3D (por ejemplo, A100, H100 o RTX 4090).
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; depende del tamaño de parche y del espaciado del volumen de entrada.
- Opciones de despliegue: CLI `nnUNetv2_hub predict` y API Python `nnunetv2.hub.load`, ambas del framework nnU-Net v2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Métrica reportada | Licencia |
|---|---|---|---|---|
| nnUNet_adrenal-acc-ki67 (este) | ResEnc UNet 3D, nnU-Net v2 | 52 TC, TCIA Adrenal-ACC-Ki67-Seg | CV Dice 0,8915 | CC-BY-4.0 |
| nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres | ResEnc UNet 3D, variante M | mismo dataset | CV Dice 0,8884 | CC-BY-4.0 |
| nnUNetTrainer__nnUNetPlans__3d_fullres | UNet 3D estándar nnU-Net | mismo dataset | CV Dice 0,8697 | CC-BY-4.0 |

No se dispone en la información proporcionada de comparaciones con otros modelos de segmentación de carcinoma adrenocortical de terceros; ese dato figura como no disponible.

## Limitaciones y advertencias

- Dataset muy pequeño (52 estudios de una sola institución), lo que limita la generalización a otros escáneres, protocolos de contraste y poblaciones.
- El CV Dice de nnU-Net no es directamente comparable con métricas de reto (por ejemplo, Dice por lesión); no debe presentarse como equivalente.
- Solo segmenta una clase tumoral (lesión) sobre TC; no detecta otros órganos ni patologías.
- Requiere entrada en NIfTI `.nii.gz` y un único canal de imagen CT; no acepta otras modalidades sin reentrenamiento.
- Riesgo de falsos positivos o negativos en lesiones pequeñas o de bajo contraste, dado que se eliminaron componentes de menos de 30 vóxeles durante el preprocesado.
- No es un dispositivo médico: no está validado para uso clínico diagnóstico y no sustituye la lectura de un radiólogo.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es obligatorio citar nnU-Net y el dataset según la model card.
- El paciente 014 no está incluido en el entrenamiento por pérdida de etiqueta, lo que puede introducir un sesgo de cobertura mínimo pero no cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_adrenal-acc-ki67
- Dataset en TCIA: https://www.cancerimagingarchive.net/collection/adrenal-acc-ki67-seg/
- DOI del dataset: https://doi.org/10.7937/1FPG-VM46
- Paper nnU-Net (Nature Methods, 2021): Isensee et al., https://doi.org/10.1038/s41592-020-01008-z
- Paper nnU-Net Revisited (MICCAI 2024): Isensee et al.
