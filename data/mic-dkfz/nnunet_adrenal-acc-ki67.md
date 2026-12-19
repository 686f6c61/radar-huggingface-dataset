# MIC-DKFZ/nnUNet_adrenal-acc-ki67

## Resumen

nnUNet_adrenal-acc-ki67 es un modelo de segmentación de imagen médica publicado por MIC-DKFZ (División de Imagen Médica Computarizada del Centro Alemán de Investigación del Cáncer, DKFZ). Concretamente, es un modelo nnU-Net entrenado sobre el dataset Dataset138_Adrenal-ACC-Ki67-Seg para segmentar carcinoma adrenocortical (ACC) en TC abdominal con contraste. No es un modelo de lenguaje: es una red neuronal convolucional 3D de la familia U-Net/ResEnc U-Net especializada en una única tarea de segmentación binaria (tumor frente a fondo).

El modelo se distribuye a través de la librería `nnunet` y del hub de nnU-Net v2, con tres variantes (U-Net por defecto, ResEnc M y ResEnc L), todas con planes 3D full-resolution y pesos entrenados con validación cruzada de 5 folds. El repositorio ocupa 2,9 GB e incluye los pesos, las predicciones de validación de cada fold, los splits y el `summary.json` con métricas por caso y por etiqueta.

Su relevancia radica en que proporciona una línea base reproducible y bien documentada para una tarea clínica concreta (segmentación de ACC adrenocortical), con métricas de validación cruzada publicadas (Dice CV de hasta 0,8915) y licencia CC-BY-4.0 tanto para pesos como para datos de entrenamiento, lo que facilita su reutilización en investigación y en pipelines de imagen médica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net 3D full-resolution (U-Net por defecto; variantes ResEnc M y ResEnc L) |
| Parametros totales | 31 M (U-Net por defecto) / 102 M (ResEnc M y ResEnc L) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de segmentación de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entrada de imagen, no texto) |
| Licencia | CC-BY-4.0 (pesos y datos de entrenamiento) |
| Formato de pesos | Pesos nnU-Net (checkpoint de la librería `nnunet`); entrada/salida en NIfTI `.nii.gz` |

Datos adicionales de las variantes:

| Variante | Red | Patch (vóxeles) | Espaciado (mm) | Parámetros | Mirroring en test |
|---|---|---|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | U-Net (por defecto) | 96 x 160 x 160 | 1.25 x 0.7598 x 0.7598 | 31 M | ejes 0, 1, 2 |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | ResEnc L | 128 x 256 x 224 | 1.25 x 0.7598 x 0.7598 | 102 M | ejes 0, 1, 2 |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | ResEnc M | 96 x 160 x 160 | 1.25 x 0.7598 x 0.7598 | 102 M | ejes 0, 1, 2 |

## Arquitectura y entrenamiento

El modelo sigue la metodología nnU-Net, un framework de segmentación biomédica auto-configurable. La red es una U-Net 3D que procesa parches volumétricos de 96 x 160 x 160 o 128 x 256 x 224 vóxeles, con la imagen reescalada a un espaciado de 1,25 x 0,7598 x 0,7598 mm. Las variantes ResEnc M y ResEnc L sustituyen el bloque U-Net clásico por bloques residuales con encoder de mayor capacidad (102 M de parámetros frente a 31 M del U-Net por defecto). La salida se escribe en la geometría del volumen de entrada.

El entrenamiento se realizó sobre 52 TC (una por paciente) procedentes de la colección TCIA Adrenal-ACC-Ki67-Seg (versión 1, actualizada el 15/05/2023), con segmentación del tumor adrenocortical (una lesión por estudio). Se eliminaron componentes tumorales menores de 30 vóxeles y se excluyó al paciente 014 porque su etiqueta no pudo convertirse. La validación es cruzada de 5 folds; las predicciones de validación de todos los folds se agregan y se reportan en el repositorio junto con los splits y el `summary.json`. El modelo por defecto (`ResEnc L`) se ejecuta con `fold_all` y sin test-time mirroring; la opción `--tta` añade mirroring en los ejes 0, 1 y 2, con resultados ligeramente mejores pero hasta 8 veces más lento.

No se dispone de información sobre número de tokens (no aplica), composición detallada del dataset más allá de lo indicado, ni sobre uso de RLHF/DPO (no aplica a un modelo de segmentación).

## Capacidades

- Segmentación binaria de carcinoma adrenocortical (etiqueta 1 = lesión, etiqueta 0 = fondo) en TC abdominal con contraste.
- Procesamiento de volúmenes 3D en formato NIfTI (`.nii.gz`) con un único canal de entrada (TC).
- Predicción a nivel de vóxel con salida en la geometría del volumen de entrada.
- Tres variantes de red intercambiables (U-Net, ResEnc M, ResEnc L) con distintos compromisos de precisión y coste computacional.
- Test-time mirroring opcional (`--tta`) en los ejes 0, 1 y 2.
- Inferencia mediante CLI (`nnUNetv2_hub predict`) y API de Python (`nnunetv2.hub.load`).
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento (no aplica a este tipo de modelo).

## Casos de uso

- Segmentación automática de tumores adrenocorticales en TC abdominal: el modelo delimita la lesión (etiqueta 1) en volúmenes NIfTI, lo que permite cuantificar volumen tumoral y servir de apoyo a la planificación quirúrgica o al seguimiento en investigación oncológica.
- Línea base para benchmarks de segmentación médica 3D: al publicarse las predicciones de validación de los 5 folds, los splits y el `summary.json`, el modelo sirve como referencia reproducible para comparar nuevos métodos de segmentación en el dataset Adrenal-ACC-Ki67-Seg.
- Preprocesado en pipelines de imagen médica: la salida puede alimentar etapas posteriores de análisis (extracción de radiómica, cálculo de volúmenes, registro con otras modalidades) al escribir la segmentación en la geometría del volumen de entrada.
- Evaluación de métodos de segmentación interactiva: el dataset se seleccionó según el benchmark RadioActive de segmentación interactiva, por lo que el modelo puede usarse como referencia automática frente a métodos que incorporan correcciones del usuario.
- Investigación en cuantificación de Ki-67 y caracterización de ACC: la segmentación del tumor permite aislar la región de interés para estudios de expresión de Ki-67 y análisis de imagen asociados a la colección TCIA.
- Despliegue en entornos de investigación con GPU modesta: la variante U-Net por defecto (31 M de parámetros) ofrece un compromiso razonable para inferencia en estaciones de trabajo con GPU de gama media, mientras que ResEnc L se reserva para cuando se prioriza precisión.

## Benchmarks y rendimiento

Resultados de validación cruzada publicados en la model card (CV Dice de nnU-Net; las predicciones de validación de los 5 folds se agregan, cada caso de entrenamiento cuenta una vez; el Dice se calcula por caso y se promedia; no es comparable con métricas de challenge como lesion-wise Dice):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0.8915 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0.8884 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0.8697 | sí |

No se han publicado en la información disponible resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) porque no aplican a un modelo de segmentación de imagen médica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, los parches de 96 x 160 x 160 o 128 x 256 x 224 vóxeles en 3D full-resolution implican volúmenes de activación considerables; se recomienda GPU con al menos 16-24 GB de VRAM para las variantes ResEnc, aunque el dato exacto no está publicado en la model card.
- GPU recomendadas: no disponible de forma explícita. Por el tamaño de los parches y el número de parámetros, GPUs de gama alta (A100, H100) son adecuadas para entrenamiento y para inferencia con TTA; GPUs de consumo como RTX 4090 pueden ser suficientes para inferencia de la variante U-Net por defecto.
- Cabe en GPU de consumo: no confirmado en la documentación; la variante U-Net (31 M) es la candidata más plausible para GPUs de consumo, pero no hay datos de VRAM publicados.
- Opciones de despliegue: `nnUNetv2_hub predict` (CLI), API de Python `nnunetv2.hub.load`, y la librería `nnunet` (nnU-Net v2). No se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card indica que `--tta` (test-time mirroring en los ejes 0, 1 y 2) es hasta 8 veces más lento que la inferencia sin TTA.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nnUNet_adrenal-acc-ki67 (ResEnc L, por defecto) | nnU-Net 3D (ResEnc L) | 102 M | Parche 128 x 256 x 224 vóxeles, TC 3D | CV Dice 0.8915 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNet_adrenal-acc-ki67 (ResEnc M) | nnU-Net 3D (ResEnc M) | 102 M | Parche 96 x 160 x 160 vóxeles, TC 3D | CV Dice 0.8884 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNet_adrenal-acc-ki67 (U-Net por defecto) | nnU-Net 3D (U-Net) | 31 M | Parche 96 x 160 x 160 vóxeles, TC 3D | CV Dice 0.8697 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |

No se dispone en la información proporcionada de modelos comparables de otros autores entrenados específicamente sobre el dataset Adrenal-ACC-Ki67-Seg, por lo que la comparativa se limita a las tres variantes del propio modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; el entrenamiento procede de una única institución (MD Anderson Cancer Center) y de una colección TCIA concreta, lo que puede limitar la generalización a otros escáneres, protocolos de contraste o poblaciones.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos y falsos negativos en la segmentación; el CV Dice de 0,89 no garantiza precisión clínica en casos fuera de distribución.
- Limitaciones de contexto o idioma: el modelo procesa un único canal de entrada (TC) y una única etiqueta (lesión); no soporta otras modalidades, múltiples lesiones por estudio ni texto.
- Restricciones de licencia para uso comercial: los pesos y los datos de entrenamiento están bajo CC-BY-4.0, que permite uso comercial con atribución; es necesario citar nnU-Net y el dataset según la model card. No se indica ninguna restricción adicional de uso clínico, pero el modelo no está declarado como dispositivo médico.
- Caveats para producción: el modelo se entrenó con 52 TC (una por paciente) y excluyó al paciente 014 por pérdida de etiqueta; el CV Dice no es comparable con métricas de challenge como lesion-wise Dice; la opción `--tta` mejora ligeramente los resultados pero es hasta 8 veces más lenta; el repositorio ocupa 2,9 GB y la inferencia requiere GPU con VRAM suficiente para parches 3D de gran tamaño (dato exacto de VRAM no publicado).

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_adrenal-acc-ki67
- Dataset TCIA Adrenal-ACC-Ki67-Seg: https://www.cancerimagingarchive.net/collection/adrenal-acc-ki67-seg/
- DOI del dataset: https://doi.org/10.7937/1FPG-VM46
- Paper nnU-Net (Nature Methods, 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation. Nature Methods, 18(2), 203-211.
- Paper nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024). nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation. MICCAI 2024.
- Cita del dataset: Moawad AW, Ahmed AA, ElMohr M, Eltaher M, Habra MA, Fisher S, Perrier N, Zhang M, Fuentes D, Elsayes K (2023). Voxel-level segmentation of pathologically-proven Adrenocortical carcinoma with Ki-67 expression (Adrenal-ACC-Ki67-Seg) [Data set]. The Cancer Imaging Archive.
