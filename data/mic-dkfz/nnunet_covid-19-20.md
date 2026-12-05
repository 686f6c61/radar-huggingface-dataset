# MIC-DKFZ/nnUNet_covid-19-20

## Resumen

nnUNet_covid-19-20 es un modelo de segmentación de imágenes médicas entrenado con el framework nnU-Net v2 para la detección y delineación de lesiones pulmonares de COVID-19 en tomografías computarizadas (TC) de tórax sin contraste. Lo desarrolla el grupo MIC-DKFZ (División de Computación Médica del German Cancer Research Center, DKFZ) y se distribuye a través de Hugging Face con la librería `nnunetv2`. El modelo resuelve la tarea de segmentación semántica 3D voxel a voxel: dado un volumen de TC, clasifica cada vóxel como fondo o como lesión pulmonar COVID-19.

El modelo se entrena sobre el dataset `Dataset054_Covid-19-20_v2`, procedente del COVID-19-20 Lung CT Lesion Segmentation Challenge (MICCAI 2020), con 199 casos etiquetados. La configuración desplegada es `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` con entrenamiento sobre todos los folds (`fold_all`) y test-time mirroring, lo que maximiza los datos de entrenamiento disponibles para inferencia.

Es relevante porque demuestra el flujo de publicación de modelos nnU-Net preentrenados como artefactos listos para usar vía `nnUNetv2_hub`, con resultados de validación cruzada reproducibles (CV Dice 0,7461) y pesos bajo licencia CC-BY-4.0, lo que facilita su reutilización en investigación clínica y pipelines de imagen médica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, variante ResEnc UNet (U-Net con bloques residuales), configuración 3d_fullres |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de texto) |
| Tipos de cuantización | no disponible (pesos en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen médica; metadatos de idioma no disponibles) |
| Licencia | CC-BY-4.0 (pesos); datos de entrenamiento con licencia mixta (imágenes CC-BY-4.0, etiquetas CC0-1.0) |
| Formato de pesos | checkpoint nativo de nnU-Net v2 (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ResEnc UNet de nnU-Net v2 en configuración `3d_fullres`: una U-Net 3D con bloques residuales en el encoder y decoder, que procesa volúmenes de TC completos a resolución nativa. nnU-Net es un método auto-configurable que deriva hiperparámetros (parche, batch size, profundidad, normalización, augmentación) a partir de las propiedades estadísticas del dataset, sin intervención manual. La variante ResEnc introduce bloques residuales que mejoran la propagación del gradiente en redes 3D profundas.

El entrenamiento usa los 199 casos etiquetados del challenge, con validación cruzada de 5 folds; el modelo publicado se entrena con `fold_all` (todos los casos) y aplica test-time mirroring en inferencia. La configuración por defecto alcanza un CV Dice de 0,7461, ligeramente superior a las variantes `nnUNetPlans` (0,7450) y `ResEncUNetLPlans` (0,7423). Las máscaras de referencia fueron pre-segmentadas por un modelo NVIDIA/NIH y corregidas por radiólogos certificados. No se documenta uso de RLHF ni técnicas de alineación (no aplica a segmentación).

## Capacidades

- Segmentación semántica 3D de lesiones pulmonares COVID-19 en TC de tórax sin contraste, con dos clases: fondo (0) y lesión COVID (1).
- Procesamiento de volúmenes completos en formato NIfTI (`.nii.gz`) con un único canal de entrada (TC).
- Inferencia mediante CLI (`nnUNetv2_hub predict`) o API Python (`nnunetv2.hub.load`), devolviendo arrays NumPy con los valores de etiqueta.
- Test-time mirroring para robustez en la predicción.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera de TC de tórax.

## Casos de uso

- Cuantificación de carga lesional en cohortes de investigación: el modelo segmenta lesiones pulmonares en TC, permitiendo calcular volumen y extensión de afectación por paciente para estudios retrospectivos sobre COVID-19.
- Triaje asistido en radiología: integrado en un pipeline DICOM-a-NIfTI, genera máscaras automáticas que el radiólogo revisa, reduciendo el tiempo de delineación manual en estudios con sospecha de neumonía COVID.
- Validación de modelos de segmentación: al publicar predicciones de validación cruzada y `summary.json` por fold, sirve como baseline reproducible para comparar nuevos algoritmos en el mismo dataset.
- Docencia y formación: permite generar ejemplos etiquetados de lesiones COVID en TC para entrenamiento de residentes, con la ventaja de que las máscaras de referencia fueron corregidas por radiólogos certificados.
- Investigación longitudinal: seguimiento de la evolución de lesiones entre TC sucesivos de un mismo paciente, usando la salida voxel a voxel como métrica objetiva de cambio.
- Desarrollo de pipelines de imagen médica: su API Python (`load` + `predict`) facilita la integración en frameworks de experimentación (MONAI, PyTorch) para prototipado rápido de flujos de segmentación 3D.

## Benchmarks y rendimiento

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (por defecto) | 0,7461 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,7450 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,7423 | sí |

El CV Dice de nnU-Net se calcula agrupando las predicciones de validación de los 5 folds (cada caso de entrenamiento cuenta una vez), con Dice por caso promediado y los casos sin la etiqueta en referencia excluidos. No es comparable con métricas del challenge como el Dice por lesión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; la configuración `3d_fullres` de nnU-Net suele requerir GPUs con memoria suficiente para parches 3D completos, típicamente 8-24 GB según el tamaño de parche derivado del dataset.
- GPU recomendadas: no especificadas por el autor; por la naturaleza de nnU-Net 3D, se recomiendan GPUs con al menos 16 GB de VRAM (RTX A4000, RTX 4090, A100, H100).
- ¿Cabe en GPU de consumo? No confirmado; probablemente sí en RTX 3090/4090 (24 GB) para inferencia, pero no hay datos oficiales.
- Opciones de despliegue: `nnUNetv2_hub` (CLI y API Python), librería `nnunetv2`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Dataset | CV Dice | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_covid-19-20 (este) | Segmentación lesiones COVID en TC | Dataset054_Covid-19-20_v2 | 0,7461 | CC-BY-4.0 | Hugging Face (`nnunetv2_hub`) |
| nnUNetTrainer__nnUNetPlans__3d_fullres | Segmentación lesiones COVID en TC | Dataset054_Covid-19-20_v2 | 0,7450 | CC-BY-4.0 | Incluido en el mismo repo |
| nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres | Segmentación lesiones COVID en TC | Dataset054_Covid-19-20_v2 | 0,7423 | CC-BY-4.0 | Incluido en el mismo repo |

No se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico para TC de tórax sin contraste de pacientes con infección SARS-CoV-2 confirmada por RT-PCR; no generaliza a otras modalidades ni a otras patologías pulmonares sin reentrenamiento.
- El CV Dice (0,7461) no es directamente comparable con métricas del challenge (Dice por lesión); puede sobreestimar el rendimiento en escenarios clínicos reales.
- Las máscaras de referencia fueron pre-segmentadas por un modelo NVIDIA/NIH y corregidas por radiólogos; pueden contener sesgos residuales del pre-segmentador.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí de falsos positivos/negativos en la segmentación, especialmente en lesiones pequeñas o de bajo contraste.
- Licencia CC-BY-4.0 en pesos permite uso comercial con atribución, pero los datos de entrenamiento tienen licencia mixta (imágenes CC-BY-4.0, etiquetas CC0-1.0); verificar `license_per_data_source` antes de redistribuir derivados.
- No se documentan sesgos demográficos ni de adquisición (fabricante de escáner, protocolo); la variabilidad entre centros puede degradar el rendimiento.
- Sin datos de latencia, throughput ni requisitos de VRAM oficiales; la planificación de despliegue en producción requiere validación empírica.
- No es un dispositivo médico; no debe usarse como única base para decisiones clínicas sin supervisión facultativa.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_covid-19-20
- Challenge COVID-19-20 (MICCAI 2020): https://covid-segmentation.grand-challenge.org/COVID-19-20/
- Paper nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Paper challenge (Medical Image Analysis, 2022): https://doi.org/10.1016/j.media.2022.102605
- Preprint challenge: https://doi.org/10.21203/rs.3.rs-571332/v1
- Dataset TCIA CT Images in COVID-19: https://doi.org/10.7937/TCIA.2020.GQRY-NC81
- Paper TCIA (Journal of Digital Imaging, 2013): https://doi.org/10.1007/s10278-013-9622-7
- Paper nnU-Net Revisited (MICCAI 2024): no disponible URL directa en la información proporcionada
