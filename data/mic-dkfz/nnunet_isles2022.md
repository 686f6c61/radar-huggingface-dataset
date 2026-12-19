# MIC-DKFZ/nnUNet_isles2022

## Resumen

nnUNet_isles2022 es un modelo de segmentación de imágenes médicas publicado por MIC-DKFZ (División de Imágenes Médicas Computacionales del Centro Alemán de Investigación Oncológica, DKFZ). Implementa nnU-Net, el marco de auto-configuración para segmentación biomédica, entrenado sobre el conjunto de datos ISLES 2022 (MICCAI 2022) para la segmentación de lesiones de ictus isquémico en resonancia magnética cerebral multicéntrica.

El modelo toma como entrada dos canales de imagen en formato NIfTI: mapa ADC y DWI (b=1000) en espacio nativo, y produce una máscara de segmentación binaria (fondo frente a lesión). Se ofrecen tres variantes de red (U-Net por defecto con 17 millones de parámetros, y dos variantes ResEnc con 63 millones), todas operando sobre parches de 80 x 96 x 80 vóxeles remuestreados a 2 x 2 x 2 mm.

Es relevante porque demuestra el flujo de publicación de modelos nnU-Net en el Hub de Hugging Face, con resultados de validación cruzada reproducibles y pesos bajo licencia CC-BY-4.0, lo que facilita la reutilización en investigación clínica y pipelines de neuroimagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net) y variantes ResEnc M/L |
| Parametros totales | 17 M (variante por defecto) / 63 M (variantes ResEnc) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen; parche de entrada 80 x 96 x 80 vóxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos nnU-Net (repositorio de 1.7 GB; formato de checkpoint nnU-Net v2) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nnU-Net, un pipeline de segmentación biomédica que se auto-configura a partir de las propiedades del dataset (espaciado, intensidades, tamaño de parche). La variante principal es una U-Net 3D con 17 millones de parámetros; las variantes ResEnc M y L sustituyen el bloque estándar por bloques residuales y aumentan la capacidad a 63 millones de parámetros. Todas procesan parches de 80 x 96 x 80 vóxeles a un espaciado de 2 x 2 x 2 mm y escriben la segmentación en la geometría de la imagen de entrada.

El entrenamiento se realizó sobre el conjunto de entrenamiento de ISLES 2022: 250 casos de resonancia magnética cerebral de pacientes con ictus isquémico procedentes de tres centros, con equipos de 1.5T y 3T, y segmentación experta de la lesión. Solo se emplearon los canales ADC y DWI; las imágenes FLAIR del release se descartaron porque están en una rejilla de imagen distinta. Se publican los resultados de validación cruzada de 5 folds (Dice CV de 0.7817 para la variante por defecto, 0.7801 para ResEnc M y 0.7685 para ResEnc L) junto con las predicciones de validación de cada fold y los ficheros summary.json.

## Capacidades

- Segmentación binaria de lesiones de ictus isquémico en resonancia magnética cerebral (etiqueta 0: fondo; etiqueta 1: lesión).
- Procesamiento multimodal de dos canales de entrada: ADC y DWI (b=1000), en formato NIfTI (.nii.gz).
- Segmentación volumétrica 3D con remuestreo automático a 2 x 2 x 2 mm y escritura de la máscara en la geometría original de la entrada.
- Test-time mirroring opcional (ejes 0, 1 y 2) mediante el flag `--tta`, que mejora ligeramente los resultados a costa de hasta 8 veces más tiempo de inferencia.
- Ejecución mediante la librería nnunet v2 (`nnUNetv2_hub predict` o `nnunetv2.hub.load`).
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación en neuroimagen clínica: cuantificación automática del volumen de lesión en cohortes de ictus isquémico para estudios retrospectivos, usando el modelo con los canales ADC y DWI en espacio nativo.
- Apoyo a la lectura radiológica: generación de una máscara preliminar de lesión que el radiólogo revisa y corrige, reduciendo el tiempo de delineado manual en estudios multicéntricos.
- Pipelines de análisis poblacional: integración del modelo en flujos automatizados que procesan cientos de estudios de RM para extraer métricas de lesión y alimentar bases de datos de investigación.
- Validación de métodos de segmentación: uso del modelo como línea base reproducible (Dice CV 0.7817) frente a la que comparar nuevos algoritmos en el conjunto ISLES 2022.
- Desarrollo de software clínico: incorporación de la inferencia vía `nnunetv2.hub.load` en aplicaciones que reciben ficheros NIfTI y devuelven la segmentación como array de NumPy.
- Educación y formación: generación de ejemplos de segmentación de ictus para docencia en neurorradiología y en cursos de procesamiento de imagen médica.
- Evaluación de infraestructura de despliegue: comparación de las variantes (17 M frente a 63 M parámetros) para medir el equilibrio entre precisión y coste computacional en entornos con recursos limitados.

## Benchmarks y rendimiento

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (por defecto) | 0.7817 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0.7801 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0.7685 | sí |

El CV Dice de nnU-Net se calcula agrupando las predicciones de validación de los 5 folds (cada caso de entrenamiento cuenta una vez), promediando el Dice por caso y por etiqueta. No es comparable con métricas de challenge como el Dice por lesión. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con parches de 80 x 96 x 80 vóxeles y 17-63 M de parámetros, el consumo es moderado y cabe en GPUs de consumo, aunque el volumen completo de la RM se procesa por parches.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo, cabría esperar buen rendimiento en GPUs de gama media y alta (por ejemplo, RTX 3090/4090 o A100), pero el autor no publica cifras.
- Cabe en GPU de consumo: sí, previsiblemente, dado el reducido número de parámetros (17-63 M) y el tamaño de parche, aunque no se especifican requisitos exactos.
- Opciones de despliegue: librería nnunet v2 mediante `nnUNetv2_hub predict` o la API Python `nnunetv2.hub.load`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el único dato es que el test-time mirroring (`--tta`) puede ser hasta 8 veces más lento que la inferencia sin TTA.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nnUNet_isles2022 (por defecto) | U-Net 3D (nnU-Net) | 17 M | Parche 80 x 96 x 80 vóxeles, 2 canales (ADC, DWI) | CV Dice 0.7817 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNet_isles2022 ResEnc M | ResEnc M (nnU-Net) | 63 M | Parche 80 x 96 x 80 vóxeles, 2 canales | CV Dice 0.7801 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNet_isles2022 ResEnc L | ResEnc L (nnU-Net) | 63 M | Parche 80 x 96 x 80 vóxeles, 2 canales | CV Dice 0.7685 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |

No se dispone de información sobre otros modelos comparables externos (por ejemplo, otras arquitecturas de segmentación de ictus) en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico para segmentación de ictus isquémico en RM cerebral; no es un modelo de propósito general ni de lenguaje.
- Solo acepta dos canales (ADC y DWI); no utiliza FLAIR porque el release original está en otra rejilla de imagen, lo que puede limitar el rendimiento frente a métodos que sí lo aprovechan.
- El CV Dice de nnU-Net no es comparable con métricas de challenge como el Dice por lesión; hay que interpretarlo con cautela.
- Riesgo de sesgo por los datos de entrenamiento: 250 casos de tres centros y equipos de 1.5T y 3T; el rendimiento puede degradarse en poblaciones, protocolos o equipos distintos.
- No se han publicado análisis de sesgos demográficos ni de robustez fuera de distribución en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero se recomienda validar clínicamente antes de cualquier uso en producción sanitaria; no se indica certificación regulatoria.
- La inferencia con test-time mirroring (`--tta`) puede ser hasta 8 veces más lenta, lo que afecta a despliegues con requisitos de latencia estrictos.
- No se proporcionan requisitos de hardware ni cifras de latencia/throughput, por lo que el dimensionamiento debe medirse en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_isles2022
- Dataset ISLES 2022 (Zenodo, versión 2.3): https://zenodo.org/records/7153326
- Artículo ISLES 2022 (Scientific Data): https://doi.org/10.1038/s41597-022-01875-5
- Artículo nnU-Net (Nature Methods, 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation. Nature Methods, 18(2), 203-211.
- Artículo nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024). nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation. MICCAI 2024.
