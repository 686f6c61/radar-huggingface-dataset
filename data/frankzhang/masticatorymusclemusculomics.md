# frankzhang/MasticatoryMuscleMusculomics

## Resumen

MasticatoryMuscleMusculomics es un modelo de segmentación de imagen médica desarrollado por frankzhang, basado en nnU-Net v2 y empaquetado como modelo adicional de TotalSegmentator. Su tarea concreta es la segmentación en cuatro etiquetas de las subestructuras del músculo pterigoideo lateral (cabeza superior e inferior, derecha e izquierda) sobre tomografía computarizada (TC) de cabeza sin contraste. El modelo resuelve un problema de cuantificación morfológica y densitométrica de la musculatura masticatoria, un área conocida como musculomics, que hasta ahora requería delineación manual experta.

El interés actual del modelo reside en su aplicabilidad sobre TC rutinaria: al no requerir contraste ni protocolos específicos, permite extraer biomarcadores musculares de estudios ya adquiridos en cohortes multicéntricas. El modelo se distribuye con pesos ya entrenados (checkpoint_best.pth de fold_0) y con un módulo de extracción de características morfológicas y de textura (`musc_geometry/`) que acompaña al estudio original.

Se trata de un modelo de segmentación, no de un modelo generativo de lenguaje: no procesa texto ni mantiene conversaciones. Su relevancia es clínica y de investigación, orientada a reproducibilidad multicéntrica y a la asociación de estas medidas con clasificación de ictus y escala mRS al alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2 ResidualEncoderUNet-L (`nnUNetResEncUNetLPlans_torchres`, configuración 3d_fullres) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes) |
| Tipos de cuantizacion | no disponible (pesos PyTorch de precisión completa; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`.pth`) empaquetado en zip con estructura de pesos de TotalSegmentator |
| Entrenador personalizado | `nnUNetTrainerLRSwapMirrorNoRotation300` (mirroring con conciencia de etiqueta izquierda/derecha, sin rotación, 300 épocas) |
| Entrada | TC de cabeza sin contraste, campo de visión completo, sin recorte previo |
| Etiquetas de salida | 4 (1: pterigoideo lateral superior derecho, 2: inferior derecho, 3: superior izquierdo, 4: inferior izquierdo) |
| Fold | fold_0, `checkpoint_best.pth` publicado como `checkpoint_final.pth` |
| Datos de entrenamiento | 264 TC de cabeza sin contraste, cohorte multicéntrica (train/val/test = 185/26/53, semilla 42) |
| Tamaño del repositorio | 0,8 GB |
| SHA256 del zip de pesos | `03f6d6dc796ea2a6d74af625ecde04ed5fbc4d3a5a00b3b3183b3305e784bdbc` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ResidualEncoderUNet-L de nnU-Net v2 en su configuración 3d_fullres, una red convolucional 3D con encoder residual y conexiones de salto, diseñada para segmentación volumétrica de imágenes médicas. Sobre la configuración estándar de nnU-Net, el autor introduce un entrenador personalizado (`nnUNetTrainerLRSwapMirrorNoRotation300`) que aplica aumento de datos con espejado consciente de la etiqueta izquierda/derecha, elimina la augmentación por rotación y extiende el entrenamiento a 300 épocas. En inferencia, el test-time augmentation excluye el eje izquierda-derecha, coherente con la asimetría anatómica que se pretende preservar entre las cabezas derecha e izquierda.

El conjunto de entrenamiento comprende 264 TC de cabeza sin contraste procedentes de una cohorte multicéntrica, divididas en 185 casos de entrenamiento, 26 de validación y 53 de test con semilla fija 42. No se documenta en la información disponible el número de tokens ni composición de dataset en el sentido de los modelos de lenguaje, ni el uso de RLHF/DPO, que no aplican a este tipo de modelo. La innovación técnica destacable es la preservación de la lateralidad mediante espejado con etiquetas y la exclusión de la rotación y del TTA en el eje transversal, además del empaquetado como modelo adicional de TotalSegmentator para integrarse en un flujo de segmentación corporal ya existente.

## Capacidades

- Segmentación volumétrica 3D de cuatro subestructuras del músculo pterigoideo lateral (superior e inferior, derecha e izquierda) en TC de cabeza sin contraste.
- Procesamiento de estudios de campo de visión completo sin necesidad de recorte previo.
- Integración como modelo adicional dentro de TotalSegmentator, reutilizando su infraestructura de inferencia y pesos.
- Extracción de características de musculomics mediante el módulo `musc_geometry/`: rasgos morfológicos y de densidad/textura derivados de la segmentación.
- Preservación de la lateralidad anatómica (derecha frente a izquierda) gracias al entrenamiento con espejado consciente de etiqueta.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Análisis de sarcopenia y fragilidad muscular: la segmentación permite calcular volumen y densidad del pterigoideo lateral en TC de cabeza rutinaria, biomarcadores asociados a pérdida de masa muscular en pacientes oncológicos o ancianos.
- Investigación en ictus: el modelo permite medir de forma reproducible la musculatura masticatoria y correlacionarla con clasificación de ictus y escala mRS al alta, tal como plantea el estudio acompañante.
- Estudios multicéntricos retrospectivos: al funcionar sobre TC sin contraste, puede aplicarse a cohortes ya adquiridas sin necesidad de reescanear pacientes, facilitando análisis de reproducibilidad entre centros.
- Fenotipado de pacientes en neurología: la cuantificación de las subestructuras del pterigoideo lateral permite estudiar asimetrías y cambios morfológicos en patologías neuromusculares o de la articulación temporomandibular.
- Planificación quirúrgica y maxilofacial: la delineación automática de las cabezas superior e inferior aporta información anatómica previa a cirugía de la región pterigoidea o de la articulación temporomandibular.
- Construcción de datasets de referencia: el modelo puede usarse para preanotar grandes volúmenes de TC y reducir el trabajo de delineación manual en la creación de conjuntos etiquetados para investigación.
- Extracción automatizada de features de musculomics: el módulo `musc_geometry/` permite generar variables morfológicas y de textura listas para modelos estadísticos o de aprendizaje automático en estudios poblacionales.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test interno congelado de 53 casos (media a nivel de caso sobre las 4 etiquetas, intervalo de confianza bootstrap del 95 %):

| Metrica | Valor |
|---|---|
| Dice | 0,952 (IC 95 %: 0,945–0,958) |
| NSD@1mm | 0,971 |
| HD95 | 0,836 mm |

No se han publicado en la información disponible comparaciones con otros modelos en forma de tabla de benchmarks frente a alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repo (0,8 GB) y la arquitectura ResidualEncoderUNet-L en 3d_fullres, se requiere una GPU con memoria suficiente para volúmenes 3D completos, habitualmente en el rango de 8–16 GB según el tamaño del estudio y el modo de inferencia.
- GPU recomendadas: no especificadas por el autor; por la naturaleza de nnU-Net 3D, son adecuadas GPU con al menos 8 GB de VRAM, como RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: previsiblemente sí en modelos con 8 GB o más de VRAM (RTX 3070/3080/4070/4080/4090), aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: TotalSegmentator con el comando `totalseg-masticatory`, sobre nnU-Net v2; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Contexto de uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MasticatoryMuscleMusculomics | nnU-Net v2, 4 etiquetas | Pterigoideo lateral (4 subestructuras) | TC de cabeza sin contraste | MIT | Hugging Face |
| TotalSegmentator (modelo base) | nnU-Net | Múltiples órganos y músculos corporales | TC de cuerpo completo | Apache 2.0 (según su repositorio) | GitHub / pesos públicos |
| Modelos de segmentación de musculatura masticatoria genéricos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros modelos especializados en las subestructuras del pterigoideo lateral con los que establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- El modelo está declarado por el autor como de uso exclusivamente de investigación; no es un dispositivo médico ni ha sido aprobado para uso clínico.
- Entrenado únicamente con TC de cabeza sin contraste; su comportamiento con TC con contraste, otras modalidades (RM, CBCT) o protocolos muy distintos no está validado.
- Cohorte de entrenamiento limitada a 264 estudios y evaluación sobre un test interno de 53 casos; la generalización a poblaciones y equipos no representados requiere validación externa.
- La licencia MIT permite uso comercial del software, pero no sustituye la validación regulatoria necesaria para cualquier aplicación clínica.
- Riesgo de degradación en casos con artefactos metálicos, movimiento o anatomía atípica, no cuantificado en la información disponible.
- No se documentan análisis de sesgo por edad, sexo, etnia o centro; la reproducibilidad multicéntrica es un objetivo del estudio acompañante, aún en revisión por pares.
- El modelo se publica como fold_0 con `checkpoint_best.pth` renombrado a `checkpoint_final.pth`, por lo que no se ofrecen pesos de ensemble de múltiples folds.
- No aplican limitaciones de contexto o idioma propias de modelos de lenguaje, pero tampoco ofrece ninguna capacidad de ese tipo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frankzhang/MasticatoryMuscleMusculomics
- TotalSegmentator (repositorio): https://github.com/wasserth/TotalSegmentator
- Repositorio companion `MasticatoryMuscleMusculomics` en GitHub: mencionado en la model card, URL no disponible en la información proporcionada
- Artículo companion: *Automated Masticatory Muscle Musculomics on Routine Head CT: multicenter reproducibility, stroke classification, and discharge mRS association* (en revisión por pares, información de autoría anonimizada; enlace no disponible)
