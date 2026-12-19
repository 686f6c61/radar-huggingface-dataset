# MIC-DKFZ/nnUNet_cirrmri600

## Resumen

nnUNet_cirrmri600 es un modelo de segmentacion de imagen medica publicado por MIC-DKFZ (Division of Medical Image Computing del German Cancer Research Center, DKFZ) en Hugging Face. Se trata de una instancia de nnU-Net v2 entrenada sobre el conjunto de datos CirrMRI600+, que agrupa resonancias magneticas abdominales ponderadas en T1 y T2 de pacientes con cirrosis hepatica y controles sanos, con el objetivo de segmentar el higado completo.

El modelo resuelve una tarea concreta de segmentacion volumetrica 3D: dado un volumen NIfTI (`.nii.gz`) de RM abdominal en T1 o T2, devuelve una mascara con dos etiquetas (fondo e higado). La relevancia practica reside en que la cirrosis altera la morfologia hepatica y complica la delineacion, y un modelo reproducible y de codigo abierto con licencia CC-BY-4.0 permite estandarizar la cuantificacion de volumen hepatico en investigacion clinica.

El repositorio pesa 3,4 GB e incluye tres variantes de red (U-Net estandar, ResEnc M y ResEnc L) con pesos, predicciones de validacion cruzada y `summary.json` por fold. La variante por defecto en el hub es `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` con 141 M de parametros y un Dice de validacion cruzada de 0,9633.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, U-Net 3D convolucional (variantes U-Net estandar, ResEnc M y ResEnc L) |
| Parametros totales | 141 M (ResEnc L, por defecto); 102 M (ResEnc M); 31 M (U-Net estandar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; parche 3D de 112 x 256 x 256 voxeles (ResEnc L) a espaciado 2,2 x 1,125 x 1,125 mm |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos nnU-Net v2 (checkpoints PyTorch, libreria `nnunet`); entrada y salida en NIfTI `.nii.gz` |

## Arquitectura y entrenamiento

El modelo sigue el pipeline de nnU-Net v2, un metodo auto-configurado de segmentacion biomedica que fija heuristicamente preprocesado, espaciado de reescalado, tamano de parche y esquema de entrenamiento. La red es una U-Net 3D completamente convolucional; la variante por defecto es ResEnc L, una U-Net con bloques residuales y mayor capacidad (141 M de parametros) que la U-Net estandar de nnU-Net (31 M). La inferencia se realiza por ventana deslizante sobre parches de 112 x 256 x 256 voxeles y la segmentacion se reescribe en la geometria del volumen de entrada.

Los datos de entrenamiento provienen de CirrMRI600+ (OSF, version 1, CC-BY-4.0): 676 casos que mezclan secuencias T1 y T2 en un unico canal, incluyendo los conjuntos oficiales de train y validacion de ambas secuencias (T1 248+31, T2 256+31) mas 55 controles sanos T1 y 55 T2. Los conjuntos de test oficiales no se usaron. Los folds de validacion cruzada estan agrupados por paciente para evitar fuga de datos entre la RM T1 y T2 del mismo sujeto. El entrenamiento emplea el esquema estandar de nnU-Net (perdida Dice + entropia cruzada, aumento de datos, 5 folds) y el repositorio publica el modelo `fold_all` entrenado con todos los datos, sin test-time mirroring por defecto (`--tta` lo activa, con mejora leve y hasta 8 veces mas lento).

## Capacidades

- Segmentacion volumetrica 3D del higado completo en RM abdominal T1 y T2, en un unico canal de entrada.
- Salida con dos etiquetas: 0 (fondo) y 1 (higado).
- Manejo de pacientes cirroticos y controles sanos en el mismo modelo.
- Inferencia por ventana deslizante con reconstruccion en la geometria original del estudio.
- Test-time mirroring opcional sobre los ejes 0, 1 y 2 para mejorar ligeramente los resultados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision medica.
- No dispone de modo de vision general, audio ni generacion de texto.

## Casos de uso

- Cuantificacion de volumen hepatico en estudios de cirrosis: el modelo segmenta el higado en RM T1/T2 y permite calcular el volumen en mililitros a partir de la mascara y el espaciado del NIfTI, util para seguimiento longitudinal de pacientes.
- Investigacion clinica retrospectiva: procesar cohortes de CirrMRI600+ o estudios similares para extraer biomarcadores morfologicos (volumen, forma) de forma reproducible con un Dice de validacion cruzada de 0,9633.
- Preprocesado para modelos posteriores: generar mascaras hepaticas que sirvan de region de interes para tareas de deteccion de lesiones o clasificacion de fibrosis.
- Control de calidad de segmentaciones manuales: comparar la prediccion del modelo con delineaciones de radiologos para detectar errores de contorno en estudios de gran volumen.
- Pipelines de investigacion con nnU-Net: integrar el modelo via `nnunetv2.hub` en scripts de Python o en flujos CLI (`nnUNetv2_hub predict cirrmri600 -i image.nii.gz -o seg.nii.gz`) para procesado por lotes.
- Evaluacion comparativa de metodos de segmentacion: usar las predicciones de los 5 folds y los `summary.json` publicados como referencia reproducible frente a otros metodos.
- Formacion y validacion de algoritmos: emplear el modelo como baseline en retos de segmentacion hepatica en RM, dado que el codigo y los pesos son abiertos.

## Benchmarks y rendimiento

Resultados de validacion cruzada publicados en la model card (CV Dice de nnU-Net, media por etiqueta sobre los 5 folds agrupados por paciente):

| Variante | Parametros | CV Dice | fold_all |
|---|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 141 M | 0,9633 | si |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 102 M | 0,9606 | si |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 31 M | 0,9585 | si |

No se han publicado resultados de benchmarks adicionales (por ejemplo, metricas de retos o Dice por lesion) en la informacion disponible. La propia model card advierte que el CV Dice de nnU-Net no es comparable con metricas de reto como el Dice por lesion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el parche de entrada de 112 x 256 x 256 voxeles en la variante ResEnc L implica un uso de memoria considerable, pero no se publica una cifra concreta.
- GPU recomendadas: no disponible; por el tamano de parche y la naturaleza 3D, se espera que requiera GPU con memoria amplia (clase A100/H100 o RTX 4090), aunque no hay datos confirmados en la ficha.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: libreria `nnunet` (nnU-Net v2) mediante `nnunetv2.hub` en Python o CLI `nnUNetv2_hub predict`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible; la model card indica que `--tta` (test-time mirroring) es hasta 8 veces mas lento que la inferencia por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / parche | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_cirrmri600 (ResEnc L) | 141 M | 112 x 256 x 256 | CV Dice 0,9633 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNet_cirrmri600 (ResEnc M) | 102 M | 80 x 160 x 192 | CV Dice 0,9606 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNet_cirrmri600 (U-Net estandar) | 31 M | 80 x 160 x 192 | CV Dice 0,9585 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |

No se dispone de datos de modelos externos comparables (otras implementaciones de segmentacion hepatica en RM) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para segmentar higado en RM abdominal T1/T2; no detecta lesiones ni otras estructuras.
- Mezcla secuencias T1 y T2 en un unico canal, por lo que no distingue la ponderacion de la imagen de entrada.
- Los conjuntos de test oficiales de CirrMRI600+ no se usaron en entrenamiento ni validacion; el rendimiento en esos datos no esta medido.
- El CV Dice publicado es una metrica agregada de nnU-Net y no es directamente comparable con metricas de reto como el Dice por lesion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de segmentaciones incorrectas en casos fuera de distribucion (otras secuencias, otros campos de vision, artefactos).
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar nnU-Net y CirrMRI600+ segun indica la model card.
- No se publican datos de sesgo, robustez multi-centro ni evaluacion en poblaciones distintas a la del dataset original (Istanbul University, equipos Philips/Siemens 1.5T/3T).
- El repositorio no indica cuantizaciones soportadas ni requisitos de hardware concretos, lo que dificulta planificar el despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_cirrmri600
- Dataset CirrMRI600+ (OSF): https://doi.org/10.17605/OSF.IO/CUK24
- Articulo del dataset (Scientific Data, 2025): https://doi.org/10.1038/s41597-025-05201-7
- nnU-Net (Nature Methods, 2021): Isensee et al., Nature Methods 18(2), 203-211
- nnU-Net Revisited (MICCAI 2024): Isensee et al., MICCAI 2024
