# MIC-DKFZ/nnUNet_mre-bowel

## Resumen

nnU-Net MRE-Bowel es un modelo de segmentación semántica 3D de imágenes médicas entrenado para delimitar diez segmentos intestinales en resonancia magnética de enterografía (MR enterography). Lo desarrolla el grupo MIC-DKFZ (División de Computing de Imágenes Médicas del German Cancer Research Center, DKFZ) y se distribuye como un modelo preentrenado del framework nnU-Net, empaquetado para su uso directo mediante la librería `nnunetv2.hub`.

El modelo resuelve una tarea concreta: dada una imagen volumétrica de RM en formato NIfTI (`.nii.gz`), devuelve una máscara de segmentación con etiquetas para estómago, duodeno, intestino delgado, apéndice, ciego, colon ascendente, transverso, descendente, sigmoide y recto. Es relevante para investigación en enfermedad inflamatoria intestinal (EII), donde la delineación manual de segmentos intestinales es lenta y variable entre observadores.

Técnicamente es una red convolucional 3D del tipo residual encoder U-Net configurada automáticamente por nnU-Net (variante `nnUNetTrainer_onlyMirror01__nnUNetResEncUNetMPlans__3d_fullres`), entrenada sobre el dataset público de Zhong et al. (114 pacientes) con validación cruzada de 5 folds. El repositorio pesa 3,9 GB e incluye pesos, predicciones de validación y `summary.json` por fold.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN 3D tipo residual encoder U-Net (nnU-Net ResEncUNetM, configuración `3d_fullres`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de lenguaje) |
| Tipos de cuantización | no disponible; se distribuyen pesos en precisión de entrenamiento (PyTorch) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | checkpoint PyTorch de nnU-Net (no safetensors ni GGUF); entrada/salida en `.nii.gz` |

## Arquitectura y entrenamiento

La arquitectura es una U-Net 3D con bloques residuales (ResEncUNetM), una de las configuraciones propuestas en "nnU-Net Revisited" (Isensee et al., MICCAI 2024). nnU-Net determina automáticamente el preprocesado, la resolución de parche, la profundidad de la red y los hiperparámetros de entrenamiento a partir de las estadísticas del dataset. El entrenamiento usa el trainer `onlyMirror01`, es decir, aumentación de datos limitada a volteo especular en un solo eje, y se ejecuta en modalidad `3d_fullres` sobre el volumen completo a resolución nativa.

Los datos de entrenamiento proceden íntegramente del dataset público de Zhong et al. (Zenodo, registro 13839321, publicado el 25 de septiembre de 2024): 114 pacientes con EII, imágenes coronales HASTE (T2) de enterografía por RM y anotaciones radiológicas de diez segmentos intestinales. No se aplicaron modificaciones al dataset. El modelo final se entrena con `fold_all` (todos los casos) y aplica test-time mirroring en inferencia. No se reporta uso de RLHF, DPO ni técnicas de destilación, por tratarse de una tarea supervisada de segmentación.

## Capacidades

- Segmentación semántica 3D de diez estructuras anatómicas en RM de enterografía: estómago, duodeno, intestino delgado, apéndice, ciego, colon ascendente, transverso, descendente y sigmoide, y recto.
- Procesamiento de volúmenes NIfTI (`.nii.gz`) con un único canal de entrada (MRE).
- Inferencia end-to-end mediante CLI (`nnUNetv2_hub predict`) o API Python (`nnunetv2.hub.load`).
- Test-time mirroring integrado para mejorar la robustez de la predicción.
- Salida como array NumPy con valores de etiqueta enteros del 0 (fondo) al 10.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües; no es un modelo generativo de texto.

## Casos de uso

- Investigación en enfermedad inflamatoria intestinal: cuantificar volumen y morfología de cada segmento intestinal en cohortes de RM para estudiar correlaciones con actividad de la enfermedad, aprovechando la anotación estandarizada de diez segmentos.
- Análisis retrospectivo de cohortes: procesar de forma automatizada estudios de RM enterografía ya adquiridos y obtener segmentaciones consistentes para estudios poblacionales o metaanálisis de imagen.
- Herramienta de preanotación para radiólogos: generar una primera segmentación que el especialista revisa y corrige, reduciendo el tiempo de delineación manual en flujos de anotación de datasets.
- Control de calidad y armonización de datos: comparar segmentaciones automáticas entre centros o protocolos para detectar anomalías de adquisición o diferencias en la anatomía segmentada.
- Extracción de biomarcadores radiómicos: usar las máscaras por segmento como base para calcular características de textura, grosor de pared o intensidad en regiones intestinales concretas.
- Docencia y validación metodológica: emplear el modelo como referencia reproducible en cursos de imagen médica o como baseline en comparaciones de nuevos métodos de segmentación 3D.

## Benchmarks y rendimiento

Resultados de validación cruzada publicados en la model card (CV Dice de nnU-Net, media por etiqueta sobre los 5 folds con predicciones agrupadas):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer_onlyMirror01__nnUNetResEncUNetMPlans__3d_fullres` (por defecto) | 0,7888 | sí |
| `nnUNetTrainer_onlyMirror01__nnUNetResEncUNetLPlans__3d_fullres` | 0,7875 | sí |
| `nnUNetTrainer_onlyMirror01__nnUNetPlans__3d_fullres` | 0,7865 | sí |

El CV Dice se calcula por etiqueta y caso, promediando después entre etiquetas, de modo que las estructuras pequeñas o raras pesan igual que las grandes. No es directamente comparable con métricas de reto tipo lesion-wise Dice. No se han publicado resultados de benchmarks adicionales (por ejemplo, comparación con otros métodos en el mismo dataset) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,9 GB e incluye pesos y predicciones de validación. Para un U-Net 3D `3d_fullres` en RM abdominal se recomienda al menos 8-16 GB de VRAM, aunque el valor exacto depende del tamaño de parche y del volumen de entrada.
- GPU recomendadas: no especificadas por el autor. Por el perfil típico de nnU-Net 3D, son adecuadas GPU con 16 GB o más (A100, H100, RTX 4090, RTX A6000). GPU consumer de 8-12 GB pueden funcionar con parches reducidos o inferencia por deslizamiento.
- Cabe en GPU consumer: probablemente sí en modelos con 12 GB o más, aunque no está confirmado en la información disponible.
- Opciones de despliegue: CLI `nnUNetv2_hub predict`, API Python `nnunetv2.hub.load`, y el ecosistema nnU-Net v2 estándar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Modalidad | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnU-Net MRE-Bowel (este modelo) | Segmentación de 10 segmentos intestinales | RM T2 (HASTE) | Volumen NIfTI 3D | CC-BY-4.0 | Hugging Face (`MIC-DKFZ/nnUNet_mre-bowel`) |
| nnU-Net (configuración base) | Segmentación biomédica genérica | Múltiples | Volumen 3D | Apache-2.0 (código) | Repositorio oficial MIC-DKFZ |
| Otros modelos del hub MIC-DKFZ | Segmentación de órganos/lesiones específicas | TC/RM | Volumen 3D | Según dataset | Hugging Face |

No se dispone de comparaciones cuantitativas con otros modelos de segmentación de intestino en RM enterografía en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de una única modalidad y protocolo (RM coronal HASTE T2, enterografía); su rendimiento puede degradarse con otras secuencias, orientaciones o parámetros de adquisición.
- Entrenado con 114 pacientes de un único dataset público; la generalización a poblaciones, equipos o centros distintos no está validada.
- El CV Dice de 0,7888 es una media por etiqueta; estructuras pequeñas o poco frecuentes (apéndice, duodeno) pueden tener un rendimiento notablemente inferior al global.
- Riesgo de falsos positivos y negativos en estructuras de pequeño tamaño o con poco contraste; requiere revisión por personal cualificado antes de cualquier uso clínico.
- No es un dispositivo médico ni está validado para diagnóstico; su uso previsto es la investigación.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero obliga a citar el modelo, nnU-Net y el dataset de Zhong et al.
- No se documentan sesgos demográficos, pero la composición del dataset (pacientes con EII) limita la validez fuera de esa población.
- No aplica sesgo lingüístico ni de alucinación en el sentido de modelos de lenguaje; el riesgo análogo es la segmentación incorrecta silenciosa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_mre-bowel
- Dataset de origen (Zenodo, registro 13839321): https://zenodo.org/records/13839321
- Artículo del dataset: Zhong Z, Huang L, Feng ST, Lin H, Wang X, Lu B, Cao K, Li X, Huang B (2025). A comprehensive dataset of magnetic resonance enterography images with intestinal segment annotations. Scientific Data 12, 425. https://doi.org/10.1038/s41597-025-04760-z
- Artículo nnU-Net original: Isensee et al. (2021). Nature Methods 18(2), 203-211.
- Artículo nnU-Net Revisited: Isensee et al. (2024). MICCAI 2024.
- Repositorio oficial de nnU-Net: no disponible en la información proporcionada.
