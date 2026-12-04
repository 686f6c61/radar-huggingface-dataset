# MIC-DKFZ/nnUNet_lidc-idri

## Resumen

nnU-Net_lidc-idri es un modelo de segmentación semántica 3D de nódulos pulmonares en tomografías computarizadas (TC) torácicas, publicado por el equipo MIC-DKFZ (División de Computing de Imágenes Médicas del German Cancer Research Center, DKFZ). Se distribuye como un modelo entrenado del framework nnU-Net v2, concretamente la configuración `nnUNetTrainerDiceCELoss_noSmooth__nnUNetResEncUNetLPlans__3d_fullres` con entrenamiento sobre todos los pliegues (fold_all) y test-time mirroring. El modelo toma un volumen CT en formato NIfTI (`.nii.gz`) de un solo canal y devuelve una máscara de segmentación con dos clases: fondo y nódulo pulmonar.

El modelo se entrena sobre el dataset Dataset237_LIDC, derivado de la colección pública LIDC-IDRI de TCIA (1010 pacientes, una TC por paciente). Las etiquetas se regeneran a partir de las anotaciones de los cuatro radiólogos originales: se considera nódulo todo vóxel incluido en el contorno de "nódulo >= 3 mm" de al menos dos de los cuatro lectores, mientras que los nódulos marcados por un solo lector y los nódulos menores de 3 mm se tratan como región ignorada durante entrenamiento y evaluación. Este dataset sustituye al anterior Dataset022_LIDC, cuyas máscaras se generaron con un procedimiento no documentado.

Su relevancia radica en que proporciona una línea base reproducible y rigurosa para la detección y segmentación de nódulos pulmonares, una tarea central en el cribado del cáncer de pulmón. Al estar empaquetado como modelo de nnU-Net Hub, se puede ejecutar con una sola llamada (`nnUNetv2_hub predict lidc-idri` o `load('lidc-idri')`) sin necesidad de reentrenar ni configurar pipelines de preprocesado. El repositorio ocupa 3,0 GB e incluye las predicciones de validación de cada pliegue y los ficheros `summary.json` con métricas por caso y por etiqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, variante ResEnc UNet (nnUNetResEncUNetLPlans), 3d_fullres |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada volumétrica 3D; tamaño de parche definido por los planes ResEnc L, no disponible en la información) |
| Tipos de cuantizacion | no disponible (pesos en precisión nativa de PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen médica, sin capacidades lingüísticas) |
| Licencia | CC-BY-3.0 (pesos y datos de entrenamiento) |
| Formato de pesos | checkpoint de nnU-Net v2 (PyTorch); entrada/salida en `.nii.gz`; no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es una U-Net 3D con codificador y decodificador convolucionales, configurada automáticamente por el framework nnU-Net v2 según las propiedades del dataset (espaciado, tamaño de los volúmenes, intensidades). En concreto se emplea la variante ResEnc UNet con planes L, que sustituye los bloques convolucionales estándar por bloques residuales y ajusta la profundidad y el número de canales. La función de pérdida es una combinación de Dice y entropía cruzada sin suavizado (`DiceCELoss_noSmooth`), y la inferencia aplica test-time mirroring. El entrenamiento se realiza en resolución completa 3D (`3d_fullres`) sobre todos los pliegues (fold_all), de modo que el modelo final ha visto los 1010 casos del dataset.

Los datos de entrenamiento provienen de LIDC-IDRI versión 4 (TCIA, 2020/09/21), con las anotaciones originales de LIDC-XML-only.zip. El proceso de etiquetado combina los contornos de cuatro radiólogos: nódulo si al menos dos lo delinean, ignorado si solo uno lo marca o si el nódulo mide menos de 3 mm, y fondo para el resto (incluidas marcas no nodulares). Para los pacientes con dos TC se usa una sola. No se documenta en la información disponible el número de tokens ni composición de dataset en el sentido de modelos de lenguaje, ni el uso de RLHF/DPO (no aplica a este tipo de modelo). La innovación técnica destacable es la configuración automática de nnU-Net y la variante ResEnc, que mejora la capacidad del codificador sin intervención manual.

## Capacidades

- Segmentación semántica 3D de nódulos pulmonares en TC torácicas, con una única clase positiva (nódulo >= 3 mm consensuado por al menos dos radiólogos).
- Procesamiento de volúmenes CT completos en formato NIfTI (`.nii.gz`) con un solo canal de entrada.
- Inferencia con test-time mirroring para robustez frente a orientaciones del volumen.
- Ejecución mediante CLI (`nnUNetv2_hub predict`) y API de Python (`nnunetv2.hub.load`).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (no procesa texto).
- Sin modo de razonamiento (thinking mode), visión natural, audio ni otras modalidades fuera de imagen médica 3D.

## Casos de uso

- Cribado de cáncer de pulmón en programas poblacionales: el modelo segmenta nódulos >= 3 mm en TC de baja dosis, permitiendo priorizar casos sospechosos para revisión radiológica y reducir el tiempo de lectura.
- Segunda lectura asistida en radiología: se ejecuta sobre la TC del paciente y se superpone la máscara al volumen original para que el radiólogo confirme o descarte la detección, aprovechando el consenso de cuatro lectores en el entrenamiento.
- Investigación en imagen médica: sirve como línea base reproducible para comparar nuevos métodos de segmentación de nódulos, ya que incluye predicciones de validación por pliegue y `summary.json` con métricas por caso.
- Seguimiento longitudinal de nódulos: al producir máscaras volumétricas, permite medir volumen y crecimiento de nódulos entre estudios sucesivos del mismo paciente en estudios de cohorte.
- Generación de datasets anotados: se puede usar para preanotar grandes colecciones de TC y acelerar el etiquetado manual posterior por radiólogos.
- Docencia y validación de pipelines: al ejecutarse con una sola llamada, es adecuado para entornos de formación y para verificar la integración de nnU-Net v2 en infraestructuras hospitalarias antes de desplegar modelos propios.
- Preprocesado en pipelines de IA clínica: la salida NIfTI con etiquetas discretas se integra directamente en sistemas de planificación o en visores DICOM tras la conversión correspondiente.

## Benchmarks y rendimiento

Los resultados publicados en la model card son de validación cruzada interna de nnU-Net (CV Dice), con las predicciones de los cinco pliegues agrupadas. No son comparables con métricas de reto como Dice por lesión.

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainerDiceCELoss_noSmooth__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,6004 | sí |
| `nnUNetTrainerDiceCELoss_noSmooth__nnUNetResEncUNetMPlans__3d_fullres` | 0,5167 | sí |
| `nnUNetTrainerDiceCELoss_noSmooth__nnUNetPlans__3d_fullres` | 0,4941 | sí |

No se han publicado en la información disponible resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño de parche de los planes ResEnc L y del volumen de entrada. Un checkpoint de 3,0 GB en el repositorio sugiere que la inferencia requiere una GPU con memoria dedicada sustancial, pero no se documenta la cifra exacta.
- GPU recomendadas: no disponible. Por el tipo de tarea (U-Net 3D en resolución completa) es habitual el uso de GPU de datacenter como A100 o H100, pero la model card no especifica requisitos.
- ¿Cabe en GPU de consumo? No disponible; no se documenta si cabe en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: nnU-Net v2 Hub (`nnUNetv2_hub predict lidc-idri`), API de Python `nnunetv2.hub.load`, y el ecosistema nnU-Net v2 estándar. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nnU-Net_lidc-idri (este) | Segmentación de nódulos pulmonares en TC 3D | ResEnc UNet 3D (nnU-Net v2) | Volumen CT NIfTI | CV Dice 0,6004 | CC-BY-3.0 | Hugging Face (MIC-DKFZ) |
| nnU-Net Dataset022_LIDC (predecesor) | Segmentación de nódulos pulmonares en TC 3D | nnU-Net (procedimiento de máscaras no documentado) | Volumen CT NIfTI | no disponible | no disponible | Referenciado en la model card |
| Variante ResEnc M del mismo dataset | Segmentación de nódulos pulmonares en TC 3D | ResEnc UNet 3D (planes M) | Volumen CT NIfTI | CV Dice 0,5167 | CC-BY-3.0 | Incluida en el repositorio |
| Variante nnUNetPlans estándar del mismo dataset | Segmentación de nódulos pulmonares en TC 3D | UNet 3D estándar (nnU-Net) | Volumen CT NIfTI | CV Dice 0,4941 | CC-BY-3.0 | Incluida en el repositorio |

No se dispone de datos en la información proporcionada para comparar con modelos de terceros de la misma categoría (por ejemplo, otros segmentadores de nódulos pulmonares); se indica "no disponible".

## Limitaciones y advertencias

- El CV Dice de 0,6004 es una métrica interna de validación cruzada y no es comparable con métricas de reto como Dice por lesión; no debe presentarse como rendimiento clínico.
- El modelo solo detecta nódulos >= 3 mm consensuados por al menos dos de los cuatro radiólogos; los nódulos pequeños o marcados por un único lector se ignoran y no se predicen.
- Riesgo de falsos positivos y negativos en nódulos de morfología atípica, adheridos a estructuras o con bajo contraste; la validación se limita al dataset LIDC-IDRI.
- No es un dispositivo médico: no dispone de marcado CE ni aprobación regulatoria; su uso en decisiones clínicas requiere validación local y supervisión profesional.
- La licencia CC-BY-3.0 permite uso comercial con atribución, pero debe verificarse el cumplimiento de las condiciones de TCIA para los datos de origen.
- El modelo no procesa texto ni otros idiomas; no aplica la cláusula de idiomas.
- Los pesos se distribuyen como checkpoint de nnU-Net v2; no hay versiones cuantizadas documentadas, lo que limita el despliegue en entornos con poca memoria.
- El repositorio ocupa 3,0 GB e incluye predicciones de validación y splits; debe gestionarse el almacenamiento en producción.
- La fecha de creación del repositorio (2026-11-30) es posterior a la información disponible; conviene verificar la vigencia de los enlaces y de las versiones del framework.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_lidc-idri
- Colección LIDC-IDRI en TCIA: https://www.cancerimagingarchive.net/collection/lidc-idri/
- Paper de nnU-Net (Nature Methods, 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation. Nature Methods, 18(2), 203-211.
- Paper de nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024). nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation.
- Dataset LIDC-IDRI (TCIA, 2015): Armato SG 3rd et al. https://doi.org/10.7937/K9/TCIA.2015.LO9QL9SX
- Paper LIDC-IDRI (Medical Physics, 2011): Armato SG 3rd et al. https://doi.org/10.1118/1.3528204
