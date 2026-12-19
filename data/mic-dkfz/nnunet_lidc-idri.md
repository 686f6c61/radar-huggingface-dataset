# MIC-DKFZ/nnUNet_lidc-idri

## Resumen

nnUNet_lidc-idri es un modelo de segmentación de imágenes médicas en 3D publicado por MIC-DKFZ (División de Computing in Medicine del German Cancer Research Center, DKFZ) en el hub de nnU-Net. Se trata de una red U-Net entrenada con el framework nnU-Net sobre la colección LIDC-IDRI de TCIA, compuesta por 1010 exploraciones de TC torácico con anotaciones de nódulos pulmonares realizadas por cuatro radiólogos. El modelo resuelve la tarea de segmentar automáticamente nódulos pulmonares de 3 mm o más en TC de tórax.

El repositorio corresponde al dataset Dataset237_LIDC, que sustituye al anterior Dataset022_LIDC (cuyas máscaras se generaron con un procedimiento no documentado). Las etiquetas se regeneraron a partir de los contornos XML originales: un vóxel se etiqueta como nódulo si al menos dos de los cuatro lectores lo incluyen en un contorno de nódulo de 3 mm o más; los nódulos anotados por un solo lector y los nódulos menores de 3 mm se marcan como ignorados durante entrenamiento y evaluación.

El repositorio ocupa 3,0 GB e incluye tres variantes de red (U-Net por defecto, ResEnc M y ResEnc L) con 31 M y 102 M de parámetros, además de las predicciones de validación cruzada de los cinco folds. La variante por defecto (ResEnc L, 102 M parámetros) obtiene un Dice de validación cruzada de 0,6004.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net); variantes ResEnc M y ResEnc L |
| Parametros totales | 31 M (nnUNetPlans) / 102 M (ResEnc M y ResEnc L) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada de imagen médica) |
| Licencia | CC-BY-3.0 |
| Formato de pesos | no disponible (repositorio nnU-Net, 3,0 GB) |

## Arquitectura y entrenamiento

El modelo es una U-Net 3D entrenada con nnU-Net v2, un framework de autoconfiguración para segmentación biomédica. El repositorio incluye tres variantes: `nnUNetTrainerDiceCELoss_noSmooth__nnUNetPlans__3d_fullres` (U-Net por defecto, 31 M parámetros, parche de 96 x 160 x 160 vóxeles), `..._nnUNetResEncUNetMPlans__3d_fullres` (ResEnc M, 102 M parámetros, parche de 96 x 160 x 160) y `..._nnUNetResEncUNetLPlans__3d_fullres` (ResEnc L, 102 M parámetros, parche de 128 x 256 x 224). Todas trabajan con un espaciado de 1,25 x 0,7016 x 0,7016 mm y un único canal de entrada (TC).

El entrenamiento utiliza pérdida combinada Dice + Cross-Entropy sin suavizado (`DiceCELoss_noSmooth`) y validación cruzada de 5 folds, con la variante `fold_all` entrenada sobre todos los casos. Los datos provienen de TCIA LIDC-IDRI versión 4 (2020/09/21), con 1010 casos (una exploración por paciente) y anotaciones regeneradas desde `LIDC-XML-only.zip`. Los nódulos anotados por un solo lector y los menores de 3 mm se ignoran en entrenamiento y evaluación. La variante por defecto admite test-time mirroring (ejes 0, 1 y 2) mediante `--tta`, que mejora ligeramente los resultados a costa de hasta 8 veces más tiempo de inferencia.

## Capacidades

- Segmentación 3D de nódulos pulmonares en TC de tórax (etiqueta 1: nódulo de 3 mm o más anotado por al menos 2 de 4 radiólogos; etiqueta 0: fondo).
- Inferencia sobre ficheros NIfTI (`.nii.gz`) mediante la API de nnU-Net Hub (`nnUNetv2_hub predict lidc-idri -i image.nii.gz -o seg.nii.gz`) o Python (`from nnunetv2.hub import load`).
- Rejilla de reescalado automático a 1,25 x 0,7016 x 0,7016 mm y escritura de la segmentación en la geometría de la imagen de entrada.
- Test-time mirroring opcional (`--tta`) sobre los ejes 0, 1 y 2.
- Validación cruzada de 5 folds con predicciones y `summary.json` por fold incluidos en el repositorio.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingües.

## Casos de uso

- **Detección asistida de nódulos pulmonares en TC de tórax**: el modelo segmenta automáticamente nódulos de 3 mm o más en exploraciones LIDC-IDRI o compatibles, sirviendo como segunda lectura para el radiólogo y reduciendo el tiempo de revisión manual.
- **Cuantificación volumétrica de nódulos**: al producir máscaras en la geometría original de la imagen, permite medir volumen y diámetro de cada nódulo para seguimiento longitudinal de pacientes.
- **Preprocesado de pipelines de imagen médica**: la salida NIfTI con etiquetas 0/1 se integra directamente en pipelines de análisis, extracción de radiomics o entrenamiento de modelos posteriores.
- **Investigación en segmentación médica**: el repositorio incluye las predicciones de validación cruzada de los cinco folds y los `summary.json`, lo que permite reproducir el Dice de validación cruzada (0,6004 para la variante por defecto) y comparar variantes de red.
- **Evaluación comparativa de arquitecturas**: las tres variantes (U-Net por defecto, ResEnc M, ResEnc L) permiten estudiar el impacto de la arquitectura y del tamaño de parche en el rendimiento sobre un mismo dataset.
- **Despliegue en entornos clínicos o de investigación con nnU-Net Hub**: la carga mediante `load('lidc-idri')` o la CLI `nnUNetv2_hub predict` facilita la integración en servidores de imagen médica sin reentrenamiento.
- **Generación de etiquetas de referencia para nuevos datasets**: las máscaras predichas pueden usarse como preanotación en la construcción de conjuntos de datos de nódulos pulmonares.

## Benchmarks y rendimiento

Resultados de validación cruzada publicados en la model card (Dice de validación cruzada de nnU-Net, con las predicciones de los 5 folds agrupadas; no comparable con métricas de reto como Dice por lesión):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainerDiceCELoss_noSmooth__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,6004 | sí |
| `nnUNetTrainerDiceCELoss_noSmooth__nnUNetResEncUNetMPlans__3d_fullres` | 0,5167 | sí |
| `nnUNetTrainerDiceCELoss_noSmooth__nnUNetPlans__3d_fullres` | 0,4941 | sí |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de segmentación de imagen.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. Con 31 M y 102 M de parámetros, el modelo es pequeño en número de pesos, pero la inferencia 3D sobre parches de hasta 128 x 256 x 224 vóxeles requiere memoria proporcional al volumen del parche y al tamaño de la imagen de entrada.
- **GPU recomendadas**: no disponible en la información proporcionada.
- **Compatibilidad con GPU de consumo**: no disponible en la información proporcionada; debe validarse empíricamente según el tamaño de la imagen y el parche.
- **Opciones de despliegue**: nnU-Net Hub (`nnUNetv2_hub predict lidc-idri`, API Python `nnunetv2.hub.load`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: no disponible; la model card indica únicamente que `--tta` (test-time mirroring en los ejes 0, 1 y 2) puede ser hasta 8 veces más lento que la inferencia sin TTA.

## Comparativa con modelos similares

No se han publicado datos comparativos con otros modelos en la información disponible. Como referencia interna del propio repositorio, las tres variantes de nnU-Net incluidas se comparan entre sí:

| Variante | Red | Parámetros | Parche (vóxeles) | CV Dice |
|---|---|---|---|---|
| ResEnc L (por defecto) | ResEnc L | 102 M | 128 x 256 x 224 | 0,6004 |
| ResEnc M | ResEnc M | 102 M | 96 x 160 x 160 | 0,5167 |
| nnUNetPlans | U-Net por defecto | 31 M | 96 x 160 x 160 | 0,4941 |

## Limitaciones y advertencias

- **Sesgos del dataset**: el modelo se entrenó exclusivamente con la colección LIDC-IDRI (1010 casos de TC de tórax), por lo que su generalización a otras poblaciones, equipos o protocolos de adquisición no está garantizada.
- **Definición de nódulo**: solo se etiquetan nódulos de 3 mm o más anotados por al menos 2 de los 4 radiólogos; los nódulos anotados por un solo lector y los menores de 3 mm se ignoran, por lo que el modelo no está diseñado para detectar nódulos pequeños o de consenso débil.
- **Riesgo de falsos positivos y negativos**: el CV Dice de 0,6004 para la variante por defecto indica un rendimiento moderado; no debe usarse como diagnóstico autónomo sin revisión profesional.
- **Métrica no comparable**: el CV Dice de nnU-Net no es comparable con métricas de reto como el Dice por lesión; no debe interpretarse como rendimiento clínico directo.
- **Restricciones de licencia**: pesos y datos bajo CC-BY-3.0, que permite uso comercial con atribución; es obligatorio citar nnU-Net y el dataset LIDC-IDRI según las referencias de la model card.
- **Dependencia de Dataset022_LIDC**: las imágenes se referencian desde Dataset022_LIDC mediante una clave de dataset; solo las etiquetas se almacenan en este repositorio, salvo los casos LIDC-IDRI-0085 y 0672, cuyas imágenes se convirtieron desde DICOM.
- **Uso clínico**: no se indica validación regulatoria ni clínica; cualquier uso en producción sanitaria requiere validación local y cumplimiento normativo.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_lidc-idri
- Dataset LIDC-IDRI (TCIA): https://www.cancerimagingarchive.net/collection/lidc-idri/
- DOI del dataset LIDC-IDRI: https://doi.org/10.7937/K9/TCIA.2015.LO9QL9SX
- Artículo LIDC-IDRI (Medical Physics, 2011): https://doi.org/10.1118/1.3528204
- Artículo nnU-Net (Nature Methods, 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation. Nature Methods, 18(2), 203-211.
- Artículo nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024). nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation. MICCAI 2024.
