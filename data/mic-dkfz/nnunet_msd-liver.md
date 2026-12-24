# MIC-DKFZ/nnUNet_msd-liver

## Resumen

nnU-Net msd-liver es un modelo de segmentación semántica 3D de imágenes médicas entrenado sobre la tarea Task03_Liver del Medical Segmentation Decathlon (MSD), equivalente a los datos del reto LiTS (Liver Tumor Segmentation) procedentes de siete centros clínicos. Lo desarrolla el grupo MIC-DKFZ (División de Imagen Médica Computacional del DKFZ alemán) y se distribuye a través del hub de nnU-Net v2 con el identificador `MIC-DKFZ/nnUNet_msd-liver`.

El modelo recibe tomografías computarizadas (CT) abdominales con contraste (mayoritariamente en fase portal) y produce una segmentación voxel a voxel en tres clases: fondo (0), hígado (1) y tumor hepático (2). Resuelve un problema clínico concreto: la delimitación automática del hígado y de las lesiones tumorales, tarea que en la práctica se realiza de forma manual y consume tiempo de radiólogos y oncólogos.

Es relevante porque constituye una implementación de referencia reproducible y verificable de nnU-Net v2 sobre un dataset público estandarizado: incluye tres variantes entrenadas (U-Net por defecto, ResEnc M y ResEnc L), predicciones de validación de los 5 folds y métricas por caso, todo con pesos bajo licencia CC-BY-SA-4.0. El repositorio ocupa 2,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net v2); variantes ResEnc M y ResEnc L con bloques residuales |
| Parametros totales | 102 M (ResEnc L y ResEnc M); 31 M (U-Net por defecto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de parche de 192 x 192 x 192 voxeles (ResEnc L) o 128 x 128 x 128 (U-Net y ResEnc M) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada de imagen medica, no texto) |
| Licencia | CC-BY-SA-4.0 (pesos y datos de entrenamiento) |
| Formato de pesos | no disponible explicitamente; el repo contiene checkpoints de nnU-Net v2 (2,9 GB) |

Datos adicionales de entrenamiento e inferencia: espaciado de resolución 1 x 0,7676 x 0,7676 mm, un único canal de entrada (CT en `.nii.gz`), y mirroring en los ejes 0, 1 y 2 como test-time augmentation opcional.

## Arquitectura y entrenamiento

El modelo es una U-Net 3D completamente convolucional configurada automáticamente por el pipeline de nnU-Net v2. La variante por defecto (`nnUNetTrainer__nnUNetPlans__3d_fullres`) usa una U-Net 3D con 31 M de parámetros y parches de 128 x 128 x 128 voxeles; las variantes ResEnc M y ResEnc L incorporan bloques residuales en el encoder/decoder y 102 M de parámetros, con parches de 128 x 128 x 128 y 192 x 192 x 192 respectivamente. Todas trabajan a un espaciado objetivo de 1 x 0,7676 x 0,7676 mm y escriben la segmentación en la geometría del volumen de entrada.

Los datos de entrenamiento son 131 casos etiquetados de Task03_Liver del MSD (imágenes en `imagesTr`, etiquetas en `labelsTr`), más 70 casos de test sin etiquetar en `imagesTs`, convertidos 1:1 desde la distribución oficial del MSD sin modificaciones. Cada variante se entrenó en validación cruzada de 5 folds y se publica refinada con `fold_all` (reentrenamiento con los 5 folds). El repositorio incluye las predicciones de validación de cada fold y los `summary.json` con métricas por etiqueta y por caso. No se documenta en la información disponible el uso de RLHF, DPO u otras técnicas de ajuste por preferencias, que además no aplican a segmentación supervisada.

## Capacidades

- Segmentación semántica 3D de CT abdominal en tres clases: fondo, hígado y tumor hepático.
- Predicción a nivel de voxel con remuestreo automático a la geometría del volumen de entrada.
- Tres variantes entrenadas seleccionables: U-Net por defecto (31 M), ResEnc M (102 M) y ResEnc L (102 M).
- Inferencia mediante CLI (`nnUNetv2_hub predict msd-liver -i image.nii.gz -o seg.nii.gz`) y API Python (`nnunetv2.hub.load('msd-liver')`).
- Test-time mirroring opcional (`--tta`) en los ejes 0, 1 y 2; mejora ligeramente los resultados a costa de hasta 8 veces más tiempo de inferencia.
- Resultados de validación cruzada de 5 folds publicados junto a los pesos (`summary.json`, predicciones por fold).
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo: es exclusivamente un modelo de imagen médica.

## Casos de uso

- Segmentación automática de hígado en estudios de CT abdominal: el modelo recibe el volumen en `.nii.gz` y devuelve la máscara de hígado y tumor en la misma geometría, lo que permite integrarlo en un flujo de lectura sin preprocesado manual.
- Delimitación de lesiones tumorales hepáticas para planificación quirúrgica o radioterapia: la variante ResEnc L con 192 x 192 x 192 voxeles de parche y CV Dice 0,8178 es la opción por defecto sugerida para precisión máxima.
- Cuantificación de carga tumoral: a partir de la máscara de tumor (clase 2) se puede calcular el volumen y el número de lesiones por paciente para seguimiento longitudinal.
- Investigación en imagen médica reproducible: el repo publica predicciones de validación de los 5 folds y `summary.json` por caso, útil para comparar pipelines de segmentación o reproducir experimentos del MSD.
- Integración en pipelines de despliegue con nnU-Net hub: la CLI y la API Python permiten ejecutar la segmentación en lotes dentro de un servicio o un flujo de datos hospitalario.
- Evaluación de algoritmos de segmentación sobre el reto LiTS/MSD: como implementación de referencia de nnU-Net v2 sobre Task03_Liver, sirve de baseline para comparar nuevos modelos.
- Preetiquetado semiautomático en anotación de datasets clínicos: las máscaras generadas por el modelo pueden revisarse y corregirse por un radiólogo, reduciendo el coste de anotación manual.

## Benchmarks y rendimiento

Las métricas publicadas en la información disponible son los CV Dice de validación cruzada de 5 folds (Dice medio por etiqueta y por caso, pooling de las predicciones de validación de los 5 folds):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,8178 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,8167 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,7940 | sí |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, por no ser aplicables a un modelo de segmentación de imagen médica. La model card advierte que estas cifras no son comparables con métricas de competición como el Dice lesion-wise.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño del volumen CT, del parche (128^3 o 192^3) y de la política de deslizamiento de ventana de nnU-Net v2.
- GPU recomendadas: no disponible en la información proporcionada; nnU-Net v2 es compatible con GPUs NVIDIA en entorno PyTorch/CUDA.
- Capacidad en GPU consumer: no disponible explícitamente; el tamaño de los parches 3D (hasta 192 x 192 x 192 voxeles) hace previsible que las variantes más grandes requieran GPUs con VRAM considerable, pero la información no lo concreta.
- Opciones de despliegue: nnU-Net v2 hub, con CLI (`nnUNetv2_hub predict`) y API Python (`nnunetv2.hub.load`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; la model card solo indica que el test-time mirroring (`--tta`) puede ser hasta 8 veces más lento que la inferencia sin TTA.

## Comparativa con modelos similares

La información disponible solo proporciona comparación interna entre las tres variantes entrenadas del propio repo. No se han encontrado datos de modelos externos comparables en la información proporcionada.

| Modelo | Parametros | Parche (voxeles) | CV Dice | Licencia |
|---|---|---|---|---|
| nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres | 102 M | 192 x 192 x 192 | 0,8178 | CC-BY-SA-4.0 |
| nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres | 102 M | 128 x 128 x 128 | 0,8167 | CC-BY-SA-4.0 |
| nnUNetTrainer__nnUNetPlans__3d_fullres | 31 M | 128 x 128 x 128 | 0,7940 | CC-BY-SA-4.0 |

Alternativas externas: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo solo segmenta CT abdominal con contraste (mayoritariamente fase portal) de hígado y tumor hepático; no es válido para otras modalidades (RM, ecografía) ni otras localizaciones anatómicas.
- Datos limitados: entrenado con 131 casos etiquetados de un único dataset (MSD Task03_Liver); el rendimiento puede degradarse en distribuciones de escáneres, protocolos o poblaciones distintas a las siete instituciones de origen.
- CV Dice no comparable con métricas de competición: la model card advierte explícitamente que el CV Dice no es comparable con métricas como el Dice lesion-wise de retos clínicos; la métrica asignada a etiquetas pequeñas o raras tiene el mismo peso que la de las grandes.
- Riesgo de errores de segmentación: como todo modelo de segmentación, puede subsegmentar lesiones pequeñas o incluir falsos positivos; no sustituye la lectura de un radiólogo.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obliga a que las obras derivadas se distribuyan bajo la misma licencia (share-alike); tanto los pesos como los datos de entrenamiento están bajo esta licencia.
- TTA más lenta: activar `--tta` mejora ligeramente los resultados pero puede multiplicar por 8 el tiempo de inferencia.
- Sin cuantizaciones ni formatos de peso alternativos documentados: no se describe soporte de cuantización ni conversión a otros formatos diferentes de los checkpoints de nnU-Net v2.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-liver
- nnU-Net (paper Nature Methods 2021): https://doi.org/10.1038/s41592-020-01008-z (citado en la model card como Isensee et al., 2021)
- nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024). nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation.
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Dataset MSD (paper): arXiv:1902.09063 — https://doi.org/10.48550/arXiv.1902.09063
- Medical Segmentation Decathlon (Nature Communications 2022): https://doi.org/10.1038/s41467-022-30695-9
- Nota: el repo incluye `preview.png` con un caso de validación `liver_101` (fold 0).
