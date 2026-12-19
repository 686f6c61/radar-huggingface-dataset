# MIC-DKFZ/nnUNet_soft-tissue-sarcoma

## Resumen

`MIC-DKFZ/nnUNet_soft-tissue-sarcoma` es un modelo de segmentación semántica 3D de imágenes médicas publicado por el grupo MIC-DKFZ (División de Computing in Medicine del German Cancer Research Center, DKFZ). Se trata de una red U-Net configurada con el framework nnU-Net v2 y entrenada sobre el dataset `Dataset115_soft-tissue-sarcoma-mr`, que contiene resonancias magnéticas de 51 pacientes con sarcomas de tejidos blandos de las extremidades procedentes de la colección Soft-tissue-Sarcoma de The Cancer Imaging Archive (TCIA, McGill University).

El modelo segmenta dos estructuras en cada volumen de RM: masa tumoral (etiqueta 2) y edema peritumoral (etiqueta 1), derivadas de los contornos RTSTRUCT `GTV_Mass` y `GTV_Edema`. El repositorio incluye tres variantes entrenadas con planes distintos (`nnUNetPlans` por defecto, `nnUNetResEncUNetMPlans` y `nnUNetResEncUNetLPlans`), con 31 M y 102 M de parámetros respectivamente, y un tamaño total de repositorio de 2,9 GB.

Su relevancia radica en que ejemplifica el flujo actual de publicación de modelos médicos reproducibles: pesos bajo licencia CC-BY-3.0, predicciones de validación cruzada por fold incluidas en el repositorio y una interfaz de inferencia directa mediante `nnunetv2.hub`. No es un modelo de lenguaje: es un modelo de visión 3D especializado, por lo que las secciones de esta ficha se adaptan a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net v2); variantes ResEnc M y ResEnc L con bloques residuales |
| Parametros totales | 31 M (`nnUNetPlans`); 102 M (`ResEnc M` y `ResEnc L`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada en parches de 64 x 160 x 192, 56 x 160 x 192 u 80 x 192 x 224 voxeles segun variante |
| Tipos de cuantizacion | no disponible (pesos en precision completa de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | CC-BY-3.0 (pesos y datos de entrenamiento) |
| Formato de pesos | pesos nnU-Net (checkpoint de PyTorch gestionado por `nnunetv2`); entradas y salidas en NIfTI `.nii.gz` |
| Espaciado de red | 3.27 x 0.9766 x 0.9766 mm |
| Canales de entrada | 1 (MR) |
| Etiquetas de salida | 0 background, 1 peritumoral edema, 2 tumor mass |
| Libreria | nnunet |

## Arquitectura y entrenamiento

El modelo sigue la metodología nnU-Net, que configura automáticamente el preprocesado, el espaciado de reentrenamiento, el tamaño de parche y la arquitectura U-Net 3D a partir de las propiedades del dataset. La variante por defecto (`nnUNetTrainer__nnUNetPlans__3d_fullres`) es una U-Net 3D estándar de 31 M de parámetros con parches de 64 x 160 x 192 voxeles; las variantes `ResEnc M` y `ResEnc L` sustituyen los bloques del encoder por bloques residuales y elevan el cómputo a 102 M de parámetros con parches mayores (56 x 160 x 192 y 80 x 192 x 224). Todas operan sobre la imagen reescalada a un espaciado de 3.27 x 0.9766 x 0.9766 mm y escriben la segmentación en la geometría original de la entrada.

Los datos de entrenamiento proceden de la colección Soft-tissue-Sarcoma de TCIA (versión 1, actualizada el 1 de junio de 2015), con licencia CC-BY-3.0. Comprende 51 pacientes con sarcoma de tejidos blandos de las extremidades confirmado histológicamente, lo que da 102 casos monocanal: presumiblemente la secuencia T1 y la T2 fat-sat o STIR de cada paciente, con los mismos contornos. Las etiquetas se obtuvieron convirtiendo los RTSTRUCT: `mass` = `GTV_Mass` y `edema` = `GTV_Edema` sin la masa, presente solo en los 32 pacientes con edema visible. El split agrupa por paciente, de modo que ambos estudios de un mismo paciente caen en el mismo fold. No se documenta uso de RLHF, DPO ni técnicas de aumento más allá del pipeline estándar de nnU-Net.

## Capacidades

- Segmentación semántica 3D de RM de extremidades con dos clases diana: masa tumoral y edema peritumoral.
- Inferencia sobre volúmenes NIfTI completos con reconstrucción en la geometría original de la entrada.
- Predicción por parches deslizantes con agregación de solapamiento, propia de nnU-Net.
- Test-time mirroring opcional (`--tta`) sobre los ejes 0, 1 y 2, con mejora ligera de resultados a costa de hasta 8x más tiempo de inferencia.
- Ejecución mediante CLI (`nnUNetv2_hub predict`) y API de Python (`nnunetv2.hub.load`).
- Tres variantes seleccionables según compromiso entre coste computacional y precisión.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Delimitación preoperatoria de la masa tumoral: el modelo genera una máscara 3D de `GTV_Mass` a partir de la RM, utilizable como punto de partida para planificación quirúrgica o radioterápica.
- Volumetría tumoral automatizada: al producir etiquetas voxel a voxel en la geometría original, permite calcular volúmenes de masa y edema de forma reproducible en series de pacientes.
- Cuantificación del edema peritumoral: la clase 1 aísla el edema respecto a la masa, lo que facilita estudios de extensión peritumoral y su evolución.
- Radiómica a escala: la segmentación sirve de entrada a pipelines de extracción de características (por ejemplo, los trabajos de Vallières et al. sobre predicción de metástasis pulmonares en sarcomas).
- Control de calidad y revisión asistida: las máscaras predichas pueden precargarse en un visor para que el radiólogo corrija, reduciendo el tiempo de delineado manual.
- Investigación multicéntrica: al estar los pesos y los datos bajo CC-BY-3.0, el modelo puede redistribuirse y evaluarse en cohortes externas sin restricciones adicionales.
- Integración en pipelines de imagen médica: la API de Python permite encadenar la inferencia con herramientas de NIfTI (nibabel, SimpleITK) en flujos de procesado por lotes.

## Benchmarks y rendimiento

Los resultados publicados son de validación cruzada de 5 folds con las predicciones de validación agregadas (cada caso de entrenamiento cuenta una vez). El Dice se calcula por caso y por etiqueta, se promedia por etiqueta y luego entre etiquetas; las etiquetas ausentes en referencia pero predichas cuentan como 0. No es comparable con métricas de reto como el Dice por lesión.

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (por defecto) | 0.4548 | si |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0.4316 | si |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0.4208 | si |

Las predicciones de validación de cada fold y el `summary.json` con valores por etiqueta y por caso están incluidos en el repositorio, junto con los splits. No se han publicado resultados de benchmarks adicionales (por ejemplo, Dice por lesión o métricas de reto) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con parches de 64 x 160 x 192 y 31 M de parámetros, la huella es moderada, pero el pipeline de parches deslizantes sobre volúmenes 3D completos requiere memoria adicional; las variantes ResEnc con parches de hasta 80 x 192 x 224 y 102 M de parámetros elevan el consumo.
- GPU recomendadas: no se especifican. Por el tamaño de parche y el número de parámetros, caben en GPUs de gama alta de consumo (por ejemplo, RTX 3090/4090 con 24 GB) y en GPUs de datacenter (A100, H100) para procesado por lotes.
- Cabe en GPU de consumo: previsiblemente sí para la variante por defecto; no confirmado para las variantes ResEnc con parches mayores.
- Opciones de despliegue: `nnunetv2` (CLI `nnUNetv2_hub` y API `nnunetv2.hub`), con soporte de `--tta`; no se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El único dato de coste es que `--tta` puede ser hasta 8x más lento que la inferencia sin mirroring.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MIC-DKFZ/nnUNet_soft-tissue-sarcoma` (este) | 31 M / 102 M | parches 3D de 64 x 160 x 192 a 80 x 192 x 224 | CV Dice 0.4548 (por defecto) | CC-BY-3.0 | Hugging Face, libreria nnunet |
| nnU-Net v2 (modelo generico, sin entrenamiento especifico) | variable | configurable | no disponible | Apache-2.0 (codigo) | GitHub MIC-DKFZ |
| Otros modelos de segmentacion de sarcomas en TCIA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma tarea.

## Limitaciones y advertencias

- El CV Dice de 0.4548 es bajo en terminos absolutos; refleja en parte la definicion de la metrica (etiquetas raras cuentan igual que las grandes) y la dificultad del edema, pero debe tenerse en cuenta antes de usar las predicciones sin revision.
- El edema solo esta anotado en 32 de los 51 pacientes, por lo que la clase 1 tiene menos ejemplos y probablemente peor generalizacion.
- Entrenado con 51 pacientes de un unico centro (McGill University) y dos secuencias por paciente; la generalizacion a otros escáneres, protocolos o poblaciones no esta validada.
- Solo cubre RM monocanal (T1 y T2 fat-sat/STIR); no incluye la FDG-PET/CT de la coleccion ni otras modalidades.
- La salida es una segmentacion por voxel; no proporciona diagnostico, estadificacion ni interpretacion clinica. Cualquier uso clinico exige validacion externa y supervision profesional.
- La licencia CC-BY-3.0 permite uso comercial con atribucion, pero obliga a citar adecuadamente el modelo, nnU-Net y el dataset.
- El modelo no es un LLM: no tiene capacidades de texto, razonamiento, tool calling ni multilingues.
- El repositorio ocupa 2,9 GB por incluir las tres variantes y las predicciones de validacion; el despliegue en produccion puede requerir seleccionar una sola variante.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_soft-tissue-sarcoma
- Dataset en TCIA: https://www.cancerimagingarchive.net/collection/soft-tissue-sarcoma/
- DOI del dataset: https://doi.org/10.7937/K9/TCIA.2015.7GO2GSKS
- Paper nnU-Net (Nature Methods, 2021): Isensee et al., https://doi.org/10.1038/s41592-020-01008-z
- Paper nnU-Net Revisited (MICCAI 2024): Isensee et al.
- Repositorio nnU-Net v2: https://github.com/MIC-DKFZ/nnUNet
