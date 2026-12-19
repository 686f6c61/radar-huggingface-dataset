# MIC-DKFZ/nnUNet_fedbca

## Resumen

`MIC-DKFZ/nnUNet_fedbca` es un modelo de segmentación semántica 3D de imágenes médicas publicado por el equipo MIC-DKFZ (División de Imágenes Médicas Computacionales del DKFZ, Heidelberg). Concretamente, se trata de un modelo nnU-Net entrenado sobre el dataset FedBCa (Dataset277_BladderCancerMRI_semantic): resonancias magnéticas pélvicas axiales T2 ponderadas a 3T de 221 pacientes con cáncer de vejiga, procedentes de cuatro hospitales chinos, con una etiqueta binaria de tumor.

El modelo resuelve la tarea de segmentar automáticamente el tumor vesical en volúmenes MRI 3D. Es relevante porque ofrece una línea base reproducible y con licencia permisiva (CC-BY-4.0) para un dataset multicéntrico de cáncer de vejiga, un dominio donde los modelos públicos de segmentación son escasos. La arquitectura es una U-Net 3D (variante por defecto de nnU-Net) con 45 millones de parámetros, o bien una ResEnc M/L con 140 millones de parámetros según la variante seleccionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net default) o ResEnc M/L (nnU-Net Revisited) |
| Parametros totales | 45 M (nnUNetPlans) / 140 M (ResEnc M y ResEnc L) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precisión nativa de entrenamiento, sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | nnU-Net (checkpoint de PyTorch dentro del formato de la librería `nnunet`); tamaño del repo 3,9 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura nnU-Net, una U-Net 3D con bloques residuales en las variantes ResEnc. La variante por defecto del hub es `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres`, con parches de 24 x 256 x 256 vóxeles y espaciado de 3,3 x 0,625 x 0,625 mm. Se ofrecen tres variantes: la U-Net clásica de nnU-Net (45 M de parámetros), ResEnc M (140 M) y ResEnc L (140 M). Todas se entrenan con `fold_all` sobre los 221 pacientes del dataset FedBCa.

Los datos provienen del dataset FedBCa (Zenodo, subida del 18 de agosto de 2024), con licencia CC-BY-4.0. Se realizó una modificación: los mapas de instancias de tumor se fusionaron en una única etiqueta binaria, y se corrigieron las cabeceras de 6 ficheros de etiquetas para igualarlas a las de sus imágenes (el espaciado de cortes difería por ruido de coma flotante). No se ha documentado el número de tokens ni el uso de RLHF/DPO, ya que no aplica a un modelo de segmentación de imagen.

## Capacidades

- Segmentación semántica binaria 3D de tumor vesical en MRI pélvica axial T2 3T.
- Entrada en formato NIfTI comprimido (`.nii.gz`), un único canal (MRI).
- Salida con valores de etiqueta 0 (fondo) y 1 (tumor), escrita en la geometría del volumen de entrada.
- Inferencia con o sin test-time mirroring (TTA en los ejes 0, 1 y 2); con TTA los resultados mejoran ligeramente a costa de hasta 8x más tiempo.
- Ejecución mediante `nnUNetv2_hub predict` (CLI) o `nnunetv2.hub.load` (API Python).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión médica.

## Casos de uso

- Segmentación automática de tumor vesical en estudios de cáncer de vejiga: el modelo produce una máscara binaria del tumor a partir de una MRI T2 3T, útil como preanotación para radiólogos o como entrada a pipelines de volumetría tumoral.
- Preanotación en ensayos clínicos multicéntricos: al estar entrenado sobre datos de cuatro hospitales chinos (FedBCa), es adecuado para protocolos con variabilidad entre centros y sirve como línea base antes de ajuste fino local.
- Investigación en aprendizaje federado: el dataset de origen se diseñó para evaluar federated learning, por lo que este modelo sirve como referencia centralizada frente a modelos federados.
- Control de calidad de anotaciones: comparar la predicción del modelo con la segmentación de referencia permite detectar casos con discrepancias (el repo incluye predicciones de validación de los 5 folds y `summary.json` con métricas por caso).
- Docencia y validación metodológica: al estar publicado con métricas de validación cruzada y código reproducible, es útil para enseñar segmentación 3D con nnU-Net.
- Integración en pipelines de imagen médica: mediante la API Python (`load('fedbca').predict(...)`) se puede encadenar con herramientas de volumetría o de planificación quirúrgica.

## Benchmarks y rendimiento

Resultados de validación cruzada (CV Dice de nnU-Net, media por etiqueta y por caso, con las predicciones de los 5 folds agrupadas):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (por defecto) | 0,7636 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,7613 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,7532 | sí |

La métrica CV Dice de nnU-Net no es comparable con métricas de challenge como lesion-wise Dice. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo de segmentación de imagen.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la model card. Con parches de 24 x 256 x 256 vóxeles y 140 M de parámetros, la inferencia 3D requiere del orden de varios GB de VRAM; una GPU con 16-24 GB es suficiente en la práctica, aunque el dato exacto no está publicado.
- GPU recomendadas: no disponible. Por el tamaño del modelo (45-140 M de parámetros) y el volumen de los parches 3D, se espera que funcione en GPUs de gama alta de consumo (RTX 3090/4090) y en GPUs de datacenter (A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 y superiores; no confirmado en la documentación.
- Opciones de despliegue: `nnUNetv2_hub` (CLI y API Python de la librería `nnunet`); el repo es compatible con el formato nnU-Net estándar, por lo que puede ejecutarse con el código de nnU-Net v2.
- Latencia y throughput: no disponibles. La model card indica que el test-time mirroring (`--tta`) es hasta 8x más lento que la inferencia sin TTA.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `MIC-DKFZ/nnUNet_fedbca` (ResEnc M) | U-Net 3D ResEnc | 140 M | MRI 3D, parche 24x256x256 | CV Dice 0,7636 | CC-BY-4.0 | Hugging Face |
| `MIC-DKFZ/nnUNet_fedbca` (nnUNetPlans) | U-Net 3D | 45 M | MRI 3D, parche 24x256x256 | CV Dice 0,7532 | CC-BY-4.0 | Hugging Face |
| `MIC-DKFZ/nnUNet_fedbca` (ResEnc L) | U-Net 3D ResEnc | 140 M | MRI 3D, parche 28x320x320 | CV Dice 0,7613 | CC-BY-4.0 | Hugging Face |

No se dispone de información sobre otros modelos públicos de segmentación de tumor vesical en MRI con los que comparar directamente; no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento procede de cuatro hospitales chinos con protocolo T2 3T; la generalización a otros escáneres, secuencias o poblaciones no está validada.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de falsos positivos o negativos en la segmentación tumoral, especialmente en lesiones pequeñas.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen); el modelo solo acepta MRI T2 axial 3T en NIfTI.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario citar nnU-Net y el dataset FedBCa.
- Caveats para producción: la métrica CV Dice (0,76) no es directamente comparable con métricas de challenge; el test-time mirroring mejora ligeramente los resultados pero es hasta 8x más lento; la salida se escribe en la geometría del volumen de entrada, por lo que hay que verificar el espaciado y la orientación.
- El modelo no está pensado para diagnóstico autónomo; debe usarse como apoyo o preanotación con revisión clínica.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_fedbca
- Dataset FedBCa (Zenodo): https://zenodo.org/records/13622759
- Paper nnU-Net (Nature Methods 2021): Isensee et al., https://doi.org/10.1038/s41592-020-01008-z
- Paper FedBCa (Scientific Data 2024): https://doi.org/10.1038/s41597-024-03971-0
- Paper nnU-Net Revisited (MICCAI 2024): Isensee et al.
