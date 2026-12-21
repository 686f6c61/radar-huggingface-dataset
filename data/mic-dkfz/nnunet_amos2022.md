# MIC-DKFZ/nnUNet_amos2022

## Resumen

nnUNet_amos2022 es un modelo de segmentación semántica 3D de órganos abdominales publicado por el grupo MIC-DKFZ (División de Computación Médica del Centro Alemán de Investigación del Cáncer). No es un modelo de lenguaje: es una red neuronal convolucional de tipo U-Net entrenada con el framework nnU-Net v2 sobre el conjunto de datos AMOS 2022 (Multi-Modality Abdominal Multi-Organ Segmentation Challenge, MICCAI 2022), que incluye tomografías computarizadas (TC) y resonancias magnéticas (RM) abdominales.

El modelo segmenta 15 estructuras anatómicas (bazo, riñones, vesícula biliar, esófago, hígado, estómago, aorta, vena cava inferior, páncreas, glándulas suprarrenales, duodeno, vejiga y próstata/útero) en un único canal de entrada que mezcla TC y RM. El repositorio contiene tres variantes entrenadas con validación cruzada de 5 folds agrupada por paciente, siendo la variante ResEnc L (`nnUNetTrainer_onlyMirror01__nnUNetResEncUNetLPlans__3d_fullres`) la de mejor rendimiento con un Dice de validación cruzada de 0,8945.

Su relevancia radica en que ofrece pesos listos para usar con el comando `nnUNetv2_hub predict`, con licencia CC-BY-4.0 tanto para pesos como para datos, y con resultados de validación cruzada reproducibles (predicciones por fold y `summary.json` incluidos en el repositorio). Es un ejemplo de modelo médico de código abierto con trazabilidad completa del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D convolucional (nnU-Net v2); variantes ResEnc L, ResEnc M y U-Net por defecto |
| Parametros totales | 102 M (ResEnc L y ResEnc M); 31 M (U-Net por defecto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; parche de entrada 96 x 224 x 224 voxeles en ResEnc L, 64 x 160 x 160 en ResEnc M, 64 x 160 x 192 en U-Net por defecto) |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de imagen médica) |
| Licencia | CC-BY-4.0 (pesos y datos de entrenamiento) |
| Formato de pesos | checkpoints de nnU-Net v2 (repositorio de 3,0 GB); entrada/salida en `.nii.gz` |

## Arquitectura y entrenamiento

La arquitectura es una U-Net 3D convolucional con codificador-decodificador y conexiones de salto, configurada automáticamente por nnU-Net v2. El repositorio incluye tres variantes: la U-Net por defecto (31 M de parámetros, parche 64 x 160 x 192), ResEnc M (102 M, parche 64 x 160 x 160) y ResEnc L (102 M, parche 96 x 224 x 224). Todas usan un espaciado de rejilla de 2 x 0,7129 x 0,7129 mm y se entrenan con el entrenador `onlyMirror01`, que aplica aumento de datos por espejo en los ejes 0 y 1. La segmentación se escribe en la geometría del volumen de entrada original.

Los datos de entrenamiento provienen de Dataset223_AMOS2022postChallenge (versión 1.0, 01/05/2022): 360 casos etiquetados (300 TC y 60 RM) fusionados de los conjuntos oficiales de entrenamiento y validación, más 240 imágenes de test sin etiquetar. TC y RM se combinan en un único canal de entrada. Se corrigieron las etiquetas de glándulas suprarrenales del caso `amos_0156` (intercambiadas en la publicación original). Los 5 folds de validación cruzada están agrupados por paciente, identificando pacientes mediante fecha de nacimiento y sexo de los metadatos. Las tres variantes se entrenaron con `fold_all` (todos los datos de entrenamiento) y sin test-time mirroring por defecto; la opción `--tta` añade espejo en inferencia con resultados ligeramente mejores pero hasta 8 veces más lento.

## Capacidades

- Segmentación semántica 3D de 15 estructuras abdominales en TC y RM (bazo, riñón derecho, riñón izquierdo, vesícula biliar, esófago, hígado, estómago, aorta, vena cava inferior, páncreas, glándula suprarrenal derecha, glándula suprarrenal izquierda, duodeno, vejiga y próstata/útero).
- Entrada multimodal en un solo canal (`nonCT`), que acepta tanto TC como RM sin indicar la modalidad.
- Inferencia sobre volúmenes NIfTI (`.nii.gz`) con rejilla de muestreo fija y salida en la geometría del volumen original.
- Ejecución mediante CLI (`nnUNetv2_hub predict`) y API de Python (`from nnunetv2.hub import load`).
- Test-time mirroring opcional (`--tta`) en los ejes 0 y 1.
- Validación cruzada reproducible: predicciones de los 5 folds y `summary.json` con métricas por etiqueta y por caso incluidos en el repositorio.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Segmentación automática de órganos en estudios de TC abdominal: el modelo procesa volúmenes `.nii.gz` y devuelve una máscara con 15 etiquetas, útil como paso previo a planificación quirúrgica o radioterápica. La variante ResEnc L (Dice CV 0,8945) es la opción por defecto.
- Cuantificación de volumen hepático o renal en seguimiento clínico: al segmentar hígado, riñones y bazo de forma consistente entre estudios, permite calcular volúmenes y comparar evolución longitudinal del paciente.
- Investigación en imagen médica con datos abiertos: los pesos y los datos son CC-BY-4.0, lo que facilita reproducir experimentos, comparar métodos de segmentación 3D o usar el modelo como línea base en publicaciones.
- Generación de máscaras para entrenamiento de otros modelos: las predicciones del modelo pueden servir como pseudoetiquetas en conjuntos sin anotar (por ejemplo, las 240 imágenes de test de AMOS sin etiquetas) para entrenar o afinar otros segmentadores.
- Integración en pipelines de análisis radiológico: el comando `nnUNetv2_hub predict` y la API Python permiten encadenar la segmentación con extracción de características radiómicas o registro de imágenes en un flujo automatizado.
- Segmentación de órganos en RM abdominal: aunque con limitaciones (ver más abajo), el modelo acepta RM en el mismo canal que TC y puede segmentar la mayoría de órganos en estudios de resonancia.
- Evaluación comparativa de arquitecturas de segmentación: el repositorio incluye tres variantes (U-Net, ResEnc M, ResEnc L) con métricas por fold, lo que permite estudiar el compromiso entre tamaño de parche, parámetros y Dice.

## Benchmarks y rendimiento

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer_onlyMirror01__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,8945 | sí |
| `nnUNetTrainer_onlyMirror01__nnUNetResEncUNetMPlans__3d_fullres` | 0,8908 | sí |
| `nnUNetTrainer_onlyMirror01__nnUNetPlans__3d_fullres` | 0,8872 | sí |

El CV Dice de nnU-Net se calcula agrupando las predicciones de validación de los 5 folds (cada caso de entrenamiento cuenta una vez), promediando el Dice por etiqueta y por caso. No es comparable con métricas de challenge como el Dice por lesión. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, los parches de entrada son de 96 x 224 x 224 voxeles (ResEnc L) y 64 x 160 x 160 (ResEnc M), lo que condiciona el consumo de memoria; el repositorio ocupa 3,0 GB.
- GPU recomendadas: no disponible. El modelo es una U-Net 3D de 31 a 102 M de parámetros, por lo que previsiblemente cabe en GPU de consumo, pero no se documentan requisitos concretos.
- Cabe en GPU de consumo: no disponible (no se especifica).
- Opciones de despliegue: nnU-Net v2 mediante `nnUNetv2_hub` (CLI y API Python); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. Se indica que `--tta` puede ser hasta 8 veces más lento que la inferencia sin test-time mirroring.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_amos2022 (ResEnc L) | 102 M | Parche 96 x 224 x 224 voxeles | CV Dice 0,8945 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNet_amos2022 (ResEnc M) | 102 M | Parche 64 x 160 x 160 voxeles | CV Dice 0,8908 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNet_amos2022 (U-Net) | 31 M | Parche 64 x 160 x 192 voxeles | CV Dice 0,8872 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |

No se dispone de datos de otros modelos comparables (por ejemplo, segmentadores abdominales alternativos sobre AMOS) en la información proporcionada.

## Limitaciones y advertencias

- En los casos de RM, la vejiga y la próstata/útero solo están anotadas en `amos_0518` y `amos_0596`; por tanto, el modelo no está entrenado para segmentar estos dos órganos en RM.
- El CV Dice de nnU-Net no es comparable con métricas de challenge como el Dice por lesión; los valores publicados no deben usarse para comparaciones directas con resultados de AMOS.
- El modelo mezcla TC y RM en un único canal de entrada, por lo que no aprovecha la modalidad como información explícita.
- El repositorio indica 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de validación externa más allá de la validación cruzada del autor.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar nnU-Net y el dataset AMOS; no se documentan restricciones adicionales.
- No se han publicado requisitos de hardware, latencias ni curvas de rendimiento por órgano en la información disponible.
- Riesgo de alucinación: no aplica (modelo de segmentación, no generativo); el riesgo relevante es la segmentación errónea en anatomías atípicas o modalidades no representadas en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_amos2022
- Dataset AMOS 2022: https://amos22.grand-challenge.org/
- Paper nnU-Net (Nature Methods, 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation. Nature Methods, 18(2), 203-211.
- Paper AMOS (NeurIPS 2022, Datasets and Benchmarks Track): Ji Y, Bai H, Ge C, Yang J, Zhu Y, Zhang R, Li Z, Zhang L, Ma W, Wan X, Luo P (2022). AMOS: A Large-Scale Abdominal Multi-Organ Benchmark for Versatile Medical Image Segmentation. Advances in Neural Information Processing Systems 35, 36722-36732. https://doi.org/10.52202/068431-2661
- Paper nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024). nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation. MICCAI 2024.
