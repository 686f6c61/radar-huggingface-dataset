# MIC-DKFZ/nnUNet_covid-19-20

## Resumen

nnU-Net_covid-19-20 es un modelo de segmentación semántica 3D entrenado con el framework nnU-Net v2 sobre el conjunto de datos COVID-19-20 Lung CT Lesion Segmentation Challenge (MICCAI 2020). Desarrollado por MIC-DKFZ (División de Imágenes Médicas Computacionales del Centro Alemán de Investigación del Cáncer), el modelo segmenta lesiones pulmonares compatibles con COVID-19 en TC de tórax sin contraste de pacientes con infección por SARS-CoV-2 confirmada por RT-PCR.

El repositorio incluye tres variantes de arquitectura (U-Net estándar de nnU-Net, ResEnc M y ResEnc L) entrenadas con validación cruzada de 5 folds. La variante por defecto es `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres`, con 101 millones de parámetros y un Dice de validación cruzada de 0,7461. El modelo opera sobre volúmenes NIfTI (`.nii.gz`) con un único canal de entrada (TC) y produce una máscara binaria (fondo / lesión COVID-19).

Es relevante como referencia reproducible para segmentación médica 3D: nnU-Net es el método de referencia en la literatura de segmentación biomédica y este repositorio publica los pesos, los splits y las predicciones de validación de cada fold, lo que facilita la comparación rigurosa con otros métodos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net v2); variantes ResEnc M y ResEnc L |
| Parametros totales | 45 M (U-Net por defecto), 101 M (ResEnc M), 141 M (ResEnc L) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen 3D) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 (pesos); datos de entrenamiento con licencia mixta |
| Formato de pesos | pesos nnU-Net (repositorio de 3,5 GB); entrada/salida en `.nii.gz` |

## Arquitectura y entrenamiento

El modelo sigue el paradigma nnU-Net: una U-Net 3D con encoder-decoder simétrico, normalización de instancia y convoluciones 3D, configurada automáticamente según las propiedades del dataset (espaciado, tamaño de parche, intensidades). La variante por defecto emplea el plan `nnUNetResEncUNetMPlans__3d_fullres` con parches de 28 × 224 × 224 vóxeles y reescalado a un espaciado de 5 × 0,743 × 0,743 mm. Las variantes ResEnc M y L sustituyen los bloques estándar por bloques residuales de mayor capacidad.

El entrenamiento se realizó sobre 199 casos etiquetados del conjunto de entrenamiento del challenge COVID-19-20 (los 50 casos de validación sin etiquetas no se usan). Las imágenes provienen de la colección TCIA "CT Images in COVID-19" (licencia CC-BY-4.0) y las máscaras fueron pre-segmentadas por un modelo NVIDIA/NIH y corregidas por radiólogos certificados (licencia CC0-1.0). Se empleó validación cruzada de 5 folds con `fold_all` para el modelo publicado. No se documenta uso de RLHF, DPO ni técnicas de aumento más allá del pipeline estándar de nnU-Net.

## Capacidades

- Segmentación binaria 3D de lesiones pulmonares COVID-19 en TC de tórax sin contraste.
- Entrada: volumen NIfTI de un solo canal (TC); salida: máscara con valores 0 (fondo) y 1 (lesión COVID-19).
- Predicción por parches con reconstrucción al espaciado original de la imagen de entrada.
- Test-time mirroring opcional (`--tta`) sobre los ejes 0, 1 y 2 (hasta 8 veces más lento, resultados ligeramente mejores).
- Tres variantes de arquitectura intercambiables (U-Net, ResEnc M, ResEnc L) con distintos compromisos de precisión y coste computacional.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Cuantificación de carga lesional en cohortes de investigación: el modelo genera máscaras volumétricas que permiten calcular el porcentaje de pulmón afectado por lesión COVID-19 en estudios retrospectivos, útil para correlacionar gravedad radiológica con desenlaces clínicos.
- Anonimización y control de calidad de datasets: al segmentar lesiones de forma automática se pueden auditar anotaciones existentes y detectar casos mal etiquetados antes de entrenar otros modelos.
- Preprocesado para pipelines de imagen médica: las máscaras sirven como entrada para modelos posteriores de clasificación de gravedad o predicción de pronóstico que operan sobre regiones de interés.
- Evaluación comparativa de métodos de segmentación: al publicar splits, predicciones por fold y `summary.json`, el repositorio permite reproducir la comparación frente a otros métodos en el mismo conjunto de datos.
- Docencia y validación de algoritmos: sirve como referencia reproducible en cursos de segmentación médica 3D, con una API de dos líneas (`nnUNetv2_hub predict` o `load('covid-19-20')`).
- Investigación en despliegue clínico: con la variante U-Net de 45 M de parámetros se puede ejecutar inferencia en GPU de gama media para estudios de viabilidad en entornos hospitalarios.
- Generación de datasets sintéticos etiquetados: las máscaras predichas sobre TC sin etiquetar pueden usarse como pseudoetiquetas para entrenamiento semi-supervisado.

## Benchmarks y rendimiento

Resultados de validación cruzada publicados en la model card (CV Dice, media por caso y por etiqueta, con predicciones de los 5 folds agrupadas):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (por defecto) | 0,7461 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,7450 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,7423 | sí |

La model card advierte de que esta métrica no es comparable con métricas de challenge como el Dice por lesión. No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Con parches de 28 × 224 × 224 vóxeles y 101 M de parámetros, la inferencia en fp32 requiere del orden de varios GB de VRAM; el repositorio ocupa 3,5 GB en disco.
- GPU recomendadas: no disponible. Por el tamaño de los parches 3D, se recomienda GPU con al menos 16 GB de VRAM para las variantes ResEnc; la U-Net de 45 M es la opción más ligera.
- GPU de consumo: no disponible de forma explícita; la variante U-Net de 45 M es la candidata más plausible para GPUs de consumo, pero no hay datos publicados de consumo de memoria.
- Opciones de despliegue: `nnUNetv2_hub` (CLI y API Python), pipeline estándar de nnU-Net v2; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles. La model card indica que `--tta` (test-time mirroring) es hasta 8 veces más lento que la inferencia sin TTA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnU-Net covid-19-20 (este) | 45–141 M | TC 3D, parches 28×224×224 a 40×320×320 | CV Dice 0,7423–0,7461 | CC-BY-4.0 (pesos) | Hugging Face (MIC-DKFZ) |
| nnU-Net genérico (dataset propio) | variable | configurable por dataset | depende del dataset | MIT (código) | GitHub MIC-DKFZ |
| Modelos del challenge COVID-19-20 | no disponible | TC 3D | no disponible en esta ficha | no disponible | grand-challenge.org |

No se dispone en la información proporcionada de resultados comparativos con otros modelos de segmentación de lesiones COVID-19 en el mismo conjunto de datos. La comparación con el nnU-Net genérico es cualitativa: este repositorio aporta pesos específicos entrenados y splits publicados, mientras que el framework genérico requiere entrenamiento propio.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó con datos de una cohorte concreta (TCIA "CT Images in COVID-19") y puede degradarse en equipos, protocolos de adquisición o poblaciones diferentes.
- Riesgo de alucinación: como todo modelo de segmentación, puede producir falsos positivos (marcar como lesión tejido sano) y falsos negativos (omitir lesiones pequeñas o de baja atenuación).
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: los pesos son CC-BY-4.0 (uso comercial permitido con atribución), pero los datos de entrenamiento tienen licencia mixta (imágenes CC-BY-4.0, etiquetas CC0-1.0); debe revisarse `license_per_data_source` antes de usos derivados.
- La métrica CV Dice no es comparable con el Dice por lesión del challenge; no debe usarse para afirmar superioridad frente a otros métodos del challenge.
- El modelo no está validado clínicamente: es una herramienta de investigación, no un dispositivo médico.
- La variante por defecto no incluye test-time mirroring; activarlo mejora ligeramente los resultados a costa de hasta 8 veces más tiempo de inferencia.
- El repositorio ocupa 3,5 GB e incluye predicciones y splits de todos los folds, lo que aumenta el espacio en disco necesario.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_covid-19-20
- Challenge COVID-19-20 (MICCAI 2020): https://covid-segmentation.grand-challenge.org/COVID-19-20/
- Dataset TCIA "CT Images in COVID-19": https://doi.org/10.7937/TCIA.2020.GQRY-NC81
- Paper nnU-Net (Nature Methods, 2021): Isensee et al., Nature Methods 18(2), 203-211
- Paper del challenge (Medical Image Analysis, 2022): https://doi.org/10.1016/j.media.2022.102605
- Preprint del challenge: https://doi.org/10.21203/rs.3.rs-571332/v1
- Paper nnU-Net Revisited (MICCAI 2024): Isensee et al., MICCAI 2024
- Repositorio nnU-Net: https://github.com/MIC-DKFZ/nnUNet
