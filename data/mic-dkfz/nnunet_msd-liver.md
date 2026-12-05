# MIC-DKFZ/nnUNet_msd-liver

## Resumen

nnU-Net para segmentación hepática (Task03_Liver del Medical Segmentation Decathlon) es un modelo de segmentación semántica 3D entrenado sobre tomografías abdominales con contraste, orientado a delimitar el hígado y los tumores hepáticos. Lo desarrolla el equipo MIC-DKFZ (División de Computing in Medicine del German Cancer Research Center, DKFZ), autores del framework nnU-Net, y se publica como un checkpoint reproducible del trainer `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` con validación cruzada de 5 folds.

El modelo no es un LLM ni un modelo generativo: es una red convolucional 3D (variante ResEnc UNet de nnU-Net) que recibe un volumen CT en formato NIfTI y devuelve una máscara de segmentación con tres clases (fondo, hígado, tumor hepático). Su relevancia actual radica en que representa el estado del arte reproducible en segmentación médica 3D y en que se distribuye con todos los artefactos de validación (predicciones por fold, `summary.json`, splits) en el propio repositorio, lo que facilita la auditoría y la comparación.

El repositorio ocupa 2,9 GB e incluye los pesos, las predicciones de validación cruzada y los metadatos del dataset. La licencia es CC-BY-SA-4.0 tanto para los pesos como para los datos de entrenamiento, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 3D tipo U-Net con bloques residuales (nnU-Net ResEnc UNet, planes `nnUNetResEncUNetLPlans`, configuración `3d_fullres`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada volumétrica 3D; tamaño de parche definido por los planes de nnU-Net, no especificado en la información disponible) |
| Tipos de cuantizacion | no disponible (inferencia en precisión nativa, típicamente FP16/FP32; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de imagen médica; sin capacidades lingüísticas) |
| Licencia | CC-BY-SA-4.0 (pesos y datos de entrenamiento) |
| Formato de pesos | checkpoint nativo de nnU-Net v2 (no safetensors ni GGUF); entrada/salida en `.nii.gz` |
| Modalidad de entrada | CT abdominal con contraste (mayoritariamente fase portal venosa), 1 canal |
| Etiquetas de salida | 0 = background, 1 = liver, 2 = liver tumor (`cancer`) |
| Tarea / dataset | MSD Task03_Liver (LiTS), 131 casos etiquetados en `imagesTr`/`labelsTr`, 70 casos sin etiquetar en `imagesTs` |
| Folds / validación | 5 folds, `fold_all`; test-time mirroring activado |
| Tamaño del repositorio | 2,9 GB |

## Arquitectura y entrenamiento

La arquitectura es la variante ResEnc UNet de nnU-Net en configuración `3d_fullres`: una U-Net 3D con conexiones residuales en el encoder/decoder, entrenada de extremo a extremo sobre parches volumétricos. nnU-Net es un método auto-configurable: dado un dataset, deriva automáticamente el preprocesado (normalización, reorientación, resampling a espaciado objetivo), la topología de red, el tamaño de parche, el batch size y el schedule de entrenamiento. El checkpoint publicado corresponde a los planes `nnUNetResEncUNetLPlans` (variante grande), que obtiene el mejor CV Dice de las tres variantes comparadas en la model card.

Los datos de entrenamiento son los 131 casos etiquetados de MSD Task03_Liver, procedentes de siete centros clínicos y publicados originalmente en el LiTS challenge. No hay cambios respecto a la release de MSD. El entrenamiento se realiza con la receta estándar de nnU-Net (pérdida Dice + cross-entropy, augmentación de datos, entrenamiento por folds) sin RLHF ni etapas de ajuste por preferencias, dado que no es un modelo de lenguaje. La inferencia aplica test-time mirroring, una innovación propia del framework que promedia predicciones sobre el volumen y su versión reflejada para reducir varianza.

## Capacidades

- Segmentación semántica 3D de hígado y tumores hepáticos en CT abdominal con contraste.
- Salida volumétrica etiquetada en formato NIfTI (`.nii.gz`) con tres valores de etiqueta.
- Inferencia por volumen completo, no por slice, preservando coherencia anatómica en el eje axial.
- Test-time mirroring integrado en el pipeline de predicción.
- Ejecución mediante CLI (`nnUNetv2_hub predict`) o API Python (`nnunetv2.hub.load`).
- Reproducibilidad completa: predicciones de validación de los 5 folds y `summary.json` incluidos en el repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni capacidades multilingües; su dominio es exclusivamente imagen médica volumétrica.

## Casos de uso

- Investigación en segmentación hepática: servir como baseline reproducible frente al que comparar nuevos métodos, ya que el repositorio incluye predicciones de validación cruzada y métricas por caso y por etiqueta.
- Preprocesado de pipelines de radiómica: generar máscaras de hígado y tumor para extraer features radiómicas (volumen, textura, forma) en estudios retrospectivos de cáncer hepático.
- Cuantificación de carga tumoral: calcular volumen hepático total y volumen tumoral a partir de la segmentación para estudios de respuesta a tratamiento, usando la salida etiquetada como base de la medición.
- Auditoría y validación de modelos: al publicar los splits y las predicciones de cada fold, permite reproducir el CV Dice reportado y verificar la metodología de evaluación de nnU-Net.
- Docencia y formación en imagen médica: ejemplo canónico de pipeline completo (preprocesado, entrenamiento, inferencia, evaluación) sobre un dataset público de referencia.
- Prototipado de herramientas de anotación asistida: usar el modelo como preanotador para reducir el tiempo de delineación manual de hígado y tumor en nuevos estudios, con revisión humana posterior.
- Benchmarking de infraestructura: evaluar el rendimiento de GPUs y frameworks de inferencia 3D sobre un modelo de tamaño conocido y salida determinista.

## Benchmarks y rendimiento

Resultados de validación cruzada reportados en la model card (CV Dice, predicciones de los 5 folds agrupadas, `fold_all`):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (default, este repo) | 0.8178 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0.8167 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0.7940 | sí |

El CV Dice de nnU-Net se calcula por etiqueta y por caso, promediando después sobre los casos; los casos en los que la etiqueta no aparece ni en referencia ni en predicción se excluyen, y los casos con predicción pero sin referencia cuentan como 0. La propia model card advierte que esta métrica no es comparable con métricas de challenge como el Dice por lesión. No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, Dice por lesión o comparación con otros métodos en el conjunto de test de MSD).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de una U-Net 3D en `3d_fullres` sobre parches volumétricos, el consumo depende del tamaño de parche derivado por los planes y del volumen de entrada. Como referencia cualitativa, los checkpoints de nnU-Net en `3d_fullres` suelen requerir GPUs con al menos 8-16 GB de VRAM para inferencia, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no especificadas en la model card. Por el tamaño del repositorio (2,9 GB) y la naturaleza de la tarea, cabría esperar GPUs de gama media-alta (RTX 3090/4090, A100, H100), pero no se documenta.
- ¿Cabe en GPU consumer? No confirmado en la información disponible.
- Opciones de despliegue: CLI `nnUNetv2_hub predict msd-liver -i image.nii.gz -o seg.nii.gz` y API Python `from nnunetv2.hub import load`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | CV Dice (MSD Liver) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MIC-DKFZ/nnUNet_msd-liver` (este repo) | Segmentación hígado + tumor | ResEnc UNet 3D (`nnUNetResEncUNetLPlans`, `3d_fullres`) | 0.8178 | CC-BY-SA-4.0 | Hugging Face |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | Segmentación hígado + tumor | ResEnc UNet 3D (planes M) | 0.8167 | CC-BY-SA-4.0 | Incluido en el mismo repo |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | Segmentación hígado + tumor | U-Net 3D estándar (planes base) | 0.7940 | CC-BY-SA-4.0 | Incluido en el mismo repo |

No se dispone en la información proporcionada de comparaciones con otros métodos externos (por ejemplo, Swin UNETR, nnFormer o variantes de LiTS) sobre el mismo conjunto de validación con la misma métrica. Cualquier comparación con métricas de challenge requeriría datos adicionales no disponibles.

## Limitaciones y advertencias

- Dominio restringido: solo CT abdominal con contraste (mayoritariamente fase portal venosa); el rendimiento puede degradarse con otras modalidades (RM, ecografía), sin contraste o con protocolos de adquisición distintos a los siete centros de LiTS.
- Sesgo de población y adquisición: los datos provienen de siete centros clínicos y de pacientes con cáncer hepático primario o metástasis; la generalización a otras poblaciones o equipos no está garantizada.
- Riesgo de error clínico: es un modelo de investigación, no un dispositivo médico validado; no debe usarse para diagnóstico o decisión terapéutica sin validación local y supervisión facultativa.
- La métrica CV Dice no es comparable con el Dice por lesión de los challenges; los valores reportados no deben interpretarse como rendimiento clínico directo.
- Tumores pequeños o de bajo contraste pueden segmentarse de forma incompleta; la clase 2 (`cancer`) es minoritaria frente a la clase 1 (`liver`), lo que puede sesgar el rendimiento hacia el hígado sano.
- Licencia CC-BY-SA-4.0: permite uso comercial pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir; conviene revisar las implicaciones para productos propietarios.
- Los pesos dependen de la librería `nnunetv2`; no hay formatos alternativos (ONNX, TorchScript) documentados en la información disponible, lo que limita el despliegue fuera del ecosistema nnU-Net.
- No hay información sobre cuantización ni optimizaciones de inferencia; el rendimiento en producción no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-liver
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Paper nnU-Net (Nature Methods, 2021): Isensee et al., https://doi.org/10.1038/s41592-020-01008-z
- Paper MSD dataset (arXiv:1902.09063): https://doi.org/10.48550/arXiv.1902.09063
- Paper Medical Segmentation Decathlon (Nature Communications, 2022): https://doi.org/10.1038/s41467-022-30695-9
- Paper nnU-Net Revisited (MICCAI 2024): Isensee et al.
- Repositorio oficial de nnU-Net: https://github.com/MIC-DKFZ/nnUNet
