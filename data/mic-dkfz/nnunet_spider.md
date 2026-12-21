# MIC-DKFZ/nnUNet_spider

## Resumen

`MIC-DKFZ/nnUNet_spider` es un modelo de segmentación de imagen médica basado en nnU-Net v2, entrenado sobre el conjunto de datos SPIDER de resonancia magnética sagital de la columna lumbar (series T1, T2 y T2-SPACE de 218 pacientes con dolor lumbar procedentes de cuatro hospitales neerlandeses). El modelo segmenta vértebras, discos intervertebrales y canal espinal en volúmenes 3D, y se distribuye como repositorio de pesos de nnU-Net listo para inferencia mediante la librería `nnunetv2.hub`.

Lo desarrolla MIC-DKFZ (División de Informática Médica del Centro Alemán de Investigación del Cáncer) y es relevante porque ofrece un pipeline de segmentación automática reproducible y validado con validación cruzada de 5 folds agrupada por paciente, lo que evita fugas de datos entre series del mismo paciente. No es un modelo de lenguaje: es una red convolucional 3D (U-Net o ResEnc U-Net) especializada en una única tarea de segmentación anatómica.

El repositorio ocupa 3,4 GB e incluye tres variantes de arquitectura (U-Net por defecto de 31 M de parámetros, ResEnc M de 102 M y ResEnc L de 141 M), junto con las predicciones de validación de cada fold y los ficheros `summary.json` con métricas por etiqueta y por caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D / ResEnc U-Net 3D (nnU-Net v2) |
| Parametros totales | 31 M (nnUNetPlans), 102 M (ResEnc M), 141 M (ResEnc L) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen; parche de entrada 64x192x192 o 80x256x320 vóxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos nnU-Net (repositorio de la librería `nnunet`); entrada y salida en `.nii.gz` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura nnU-Net v2 en configuración `3d_fullres`. La variante por defecto (`nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres`) es una ResEnc U-Net 3D de 141 M de parámetros con parche de entrada de 80 x 256 x 320 vóxeles y reescalado a un espaciado de 0,6628 x 0,6628 x 0,625 mm. Las alternativas son ResEnc M (102 M, parche 64 x 192 x 192) y la U-Net estándar de nnU-Net (31 M, parche 64 x 192 x 192). La red recibe la imagen remuestreada al espaciado indicado y la segmentación se escribe en la geometría del volumen de entrada.

El entrenamiento se realizó sobre las 447 series del dataset SPIDER (218 pacientes, cada serie como caso independiente con identificador `SPIDER_<paciente>_<t1|t2|t2SPACE>`). Se aplicó una división en 5 folds agrupada por paciente, de modo que todas las series de un mismo paciente permanecen en el mismo fold. Las etiquetas originales de SPIDER (vértebras 1-n, canal espinal 100, discos 201-209) se remapearon a 1-9, 10 y 11-19. El modelo publicado usa `fold_all` (entrenamiento con todos los datos) y, por defecto, sin test-time mirroring; la opción `--tta` activa el mirroring en los ejes 0, 1 y 2 con resultados ligeramente mejores pero hasta 8 veces más lento.

## Capacidades

- Segmentación 3D de vértebras lumbares (etiquetas 1 a 9, numeradas desde la vértebra más caudal, normalmente L5).
- Segmentación del canal espinal (etiqueta 10).
- Segmentación de discos intervertebrales (etiquetas 11 a 19, disco bajo cada vértebra).
- Procesamiento de series de RM sagital lumbar en T1, T2 y T2-SPACE.
- Inferencia sobre volúmenes NIfTI (`.nii.gz`) con un único canal de entrada (MR).
- Salida en la geometría original del volumen de entrada.
- Soporte de test-time mirroring opcional (`--tta`) para mejorar ligeramente la precisión.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión médica.

## Casos de uso

- Segmentación automática en estudios de dolor lumbar: el modelo etiqueta vértebras, discos y canal espinal en series T1, T2 y T2-SPACE, lo que permite cuantificar alturas discales y diámetros del canal sin delineado manual.
- Preprocesado para pipelines de imagen médica: la salida NIfTI con etiquetas 1-19 puede alimentar cálculos posteriores de morfometría (altura de disco, área del canal, ángulos) en herramientas de análisis clínico o de investigación.
- Anonimización y control de calidad de datasets: la segmentación permite verificar la cobertura anatómica de una serie y detectar volúmenes mal orientados o truncados antes de incluirlos en un estudio.
- Investigación epidemiológica a gran escala: con 141 M de parámetros y parches de 80x256x320, el modelo puede procesar cohortes de cientos de pacientes en GPU única, facilitando estudios retrospectivos sobre degeneración discal.
- Apoyo a la planificación quirúrgica: la identificación consistente de vértebras numeradas desde la más caudal (L5) y de los discos asociados sirve como base para localizar niveles de interés antes de cirugía.
- Docencia y validación de algoritmos: el repositorio incluye las predicciones de validación de los 5 folds y los `summary.json`, lo que permite reproducir la comparativa entre las tres variantes y usar el modelo como referencia en benchmarks internos.
- Integración en servicios de imagen: mediante `nnUNetv2_hub predict spider -i image.nii.gz -o seg.nii.gz` o la API Python `load('spider')`, se puede desplegar como paso de un pipeline DICOM/NIfTI en un servidor con GPU.

## Benchmarks y rendimiento

Métricas de validación cruzada (CV Dice de nnU-Net, media por etiqueta sobre los 5 folds agrupados por paciente):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,7594 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,7568 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,7554 | sí |

El CV Dice de nnU-Net promedia por etiqueta y por caso, de modo que las etiquetas pequeñas o raras pesan igual que las grandes; no es comparable con métricas de challenge como el Dice por lesión. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa, los parches de 80x256x320 vóxeles en float32 con una ResEnc U-Net de 141 M de parámetros requieren del orden de varios GB de VRAM; se recomienda al menos 8-16 GB para las variantes ResEnc y algo menos para la U-Net de 31 M.
- GPU recomendadas: no disponibles en la información. Por tamaño de modelo y parche, caben en GPU de consumo como RTX 3090/4090 (24 GB) y en GPU de datacenter (A100, H100) para procesar lotes o volúmenes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: `nnunetv2.hub` (`load('spider')`), CLI `nnUNetv2_hub predict spider`, y el flujo estándar de nnU-Net v2 para ejecutar los planes y pesos del repositorio.
- Latencia y throughput estimados: no disponibles. La model card indica que activar `--tta` (mirroring en ejes 0, 1 y 2) es hasta 8 veces más lento que la inferencia por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MIC-DKFZ/nnUNet_spider` (ResEnc L) | 141 M | Parche 80x256x320 vóxeles, espaciado 0,6628x0,6628x0,625 mm | CV Dice 0,7594 | CC-BY-4.0 | Hugging Face, librería nnunet |
| `MIC-DKFZ/nnUNet_spider` (ResEnc M) | 102 M | Parche 64x192x192 vóxeles | CV Dice 0,7568 | CC-BY-4.0 | Hugging Face, librería nnunet |
| `MIC-DKFZ/nnUNet_spider` (U-Net nnU-Net) | 31 M | Parche 64x192x192 vóxeles | CV Dice 0,7554 | CC-BY-4.0 | Hugging Face, librería nnunet |

No se dispone en la información proporcionada de otros modelos comparables de segmentación de columna lumbar (por ejemplo, soluciones de challenge SPIDER o modelos TotalSegmentator) con métricas verificables, por lo que la comparativa se limita a las tres variantes del propio repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento procede de 218 pacientes de cuatro hospitales neerlandeses; la generalización a otras poblaciones, fabricantes de RM o protocolos de adquisición no está garantizada.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de segmentaciones erróneas en anatomías atípicas, artefactos o series con cobertura incompleta.
- Limitaciones de contexto o idioma: no aplica; la limitación es de modalidad (solo RM sagital lumbar T1/T2/T2-SPACE) y de resolución de entrada (reescalado a 0,6628x0,6628x0,625 mm).
- Restricciones de licencia: los pesos y los datos de entrenamiento están bajo CC-BY-4.0, que permite uso comercial con atribución; es necesario citar nnU-Net y el dataset SPIDER.
- Caveats para producción: el CV Dice de nnU-Net no es comparable con métricas de challenge; la numeración de vértebras es relativa (desde la vértebra más caudal, normalmente L5) y puede desplazarse si falta la vértebra de referencia; las series de un mismo paciente no están registradas entre sí; el modelo no debe usarse como dispositivo médico sin validación clínica adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_spider
- Challenge SPIDER: https://spider.grand-challenge.org/
- Dataset SPIDER en Zenodo (registro 10159290): https://zenodo.org/records/10159290
- Artículo del dataset: https://doi.org/10.1038/s41597-024-03090-w
- Artículo nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Artículo nnU-Net Revisited (MICCAI 2024): no disponible como enlace directo en la información proporcionada
