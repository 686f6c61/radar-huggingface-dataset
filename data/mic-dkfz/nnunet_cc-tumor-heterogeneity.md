# MIC-DKFZ/nnUNet_cc-tumor-heterogeneity

## Resumen

nnU-Net: Dataset098_cc_tumor_heterogeneity es un modelo de segmentacion de imagenes medicas publicado por MIC-DKFZ (Division de Fisica Medica Computacional del Centro Aleman de Investigacion del Cancer, DKFZ) en el repositorio de modelos nnU-Net Hub. Segmenta imagenes de resonancia magnetica ponderada en T2 de la pelvis (probablemente sagital) de pacientes con cancer de cuello uterino avanzado, distinguiendo fondo, cuello uterino y tumor cervical. El modelo se entrena sobre la coleccion CC-Tumor-Heterogeneity del TCIA, con 63 casos procedentes de 23 pacientes y hasta tres puntos temporales por paciente durante el curso de radioterapia.

Tecnicamente es una U-Net 3D completamente convolucional de 45 millones de parametros (variante por defecto `nnUNetTrainer__nnUNetPlans__3d_fullres`), con dos variantes adicionales basadas en ResEnc M (102 M) y ResEnc L (141 M). No es un modelo de lenguaje ni multimodal: es un segmentador volumetrico especializado que opera sobre ficheros NIfTI (`.nii.gz`) y devuelve mascaras con tres etiquetas. Su relevancia radica en que permite reproducir una linea base de segmentacion de tumor cervical con pesos abiertos bajo licencia CC-BY-4.0 y con resultados de validacion cruzada publicados por fold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net por defecto); variantes ResEnc M y ResEnc L |
| Parametros totales | 45 M (por defecto); 102 M (ResEnc M); 141 M (ResEnc L) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada volumetrica en parches de 28 x 256 x 256 voxeles (por defecto), 28 x 224 x 256 (ResEnc M) o 40 x 320 x 320 (ResEnc L) |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | CC-BY-4.0 (pesos y datos de entrenamiento) |
| Formato de pesos | pesos nnU-Net (repositorio de 3,5 GB); entrada y salida en `.nii.gz` |

## Arquitectura y entrenamiento

El modelo sigue el paradigma nnU-Net, una U-Net 3D con encoder-decoder y conexiones de salto, configurada automaticamente segun las propiedades del dataset. La variante por defecto usa un espaciado de red de 4 x 1,042 x 1,042 mm y parches de 28 x 256 x 256 voxeles. Las variantes ResEnc M y ResEnc L sustituyen los bloques estandar por bloques residuales de mayor capacidad (102 M y 141 M de parametros respectivamente), con parches de 28 x 224 x 256 y 40 x 320 x 320. La salida se reescribe a la geometria de la imagen de entrada.

Los datos provienen de la coleccion CC-Tumor-Heterogeneity del TCIA (version 2, actualizada el 23/02/2023), con 63 casos de 23 pacientes y hasta tres puntos temporales por paciente (tp1 pretratamiento, tp2 tras 2-2,5 semanas / 20-25 Gy, tp3 tras 4-5 semanas / 45-50 Gy). Las mascaras se convirtieron desde los contornos RTSTRUCT de la coleccion mediante `dcmrtstruct2nii`, asignando en orden el primer ROI a cuello uterino y el segundo a tumor. El split es 5-fold agrupado por paciente, de modo que los puntos temporales de un mismo paciente permanecen en el mismo fold. No se documenta uso de RLHF, DPO ni tecnicas de refinamiento posteriores; el entrenamiento es supervisado con la funcion de perdida estandar de nnU-Net. El repositorio incluye las predicciones de validacion de cada fold y los ficheros `summary.json` con metricas por etiqueta y por caso.

## Capacidades

- Segmentacion volumetrica 3D de imagenes de resonancia magnetica ponderada en T2 de pelvis.
- Tres clases de salida: 0 (fondo), 1 (cuello uterino) y 2 (tumor cervical).
- Entrada en un unico canal (MRI) en formato `.nii.gz`.
- Rejilla de reescalado fija a 4 x 1,042 x 1,042 mm y reconstruccion a la geometria original de la imagen.
- Test-time mirroring opcional (`--tta`) sobre los ejes 0, 1 y 2, con mejora ligera de resultados y hasta 8 veces mas tiempo de inferencia.
- Ejecucion mediante CLI (`nnUNetv2_hub predict`) y API Python (`nnunetv2.hub.load`).
- No soporta tool calling, agentes, razonamiento multi-paso, texto, vision general ni audio: es exclusivamente un modelo de segmentacion de imagen medica.

## Casos de uso

- Delimitacion automatica del tumor cervical en planificacion de radioterapia: el modelo genera una mascara 3D del tumor y del cuello uterino sobre la MRI T2, util como punto de partida para el contorno del volumen tumoral bruto en el planificador.
- Seguimiento longitudinal durante el tratamiento: al estar entrenado con los tres puntos temporales (tp1, tp2, tp3), permite segmentar la misma paciente en distintas fases del curso radioterapico y comparar la evolucion del volumen tumoral.
- Investigacion en heterogeneidad tumoral: la segmentacion reproducible de cuello y tumor facilita extraer radiómicas y analizar cambios de intensidad a lo largo del tratamiento en cohortes retrospectivas.
- Generacion de datos etiquetados a escala: el modelo puede preanotar series de MRI de pelvis para revision manual posterior, reduciendo el coste de anotacion en estudios multicentricos.
- Control de calidad de contornos existentes: comparar la prediccion del modelo con contornos RTSTRUCT previos para detectar discrepancias o errores de delineacion.
- Linea base en competiciones y validaciones: al publicar CV Dice por fold y `summary.json` por caso, sirve como referencia reproducible frente a nuevos metodos de segmentacion 3D.
- Integracion en pipelines de investigacion: la API Python (`nnunetv2.hub.load`) permite incorporar la segmentacion en cuadernos de analisis o en flujos de procesado por lotes de NIfTI.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de validacion cruzada (CV Dice) de nnU-Net, con las predicciones de los 5 folds agrupadas y promediadas por etiqueta y caso. No se han publicado resultados de benchmarks de imagen como desafios externos (por ejemplo, metrica lesional) en la informacion disponible.

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (por defecto) | 0,6865 | si |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,6785 | si |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,6612 | si |

Nota: el CV Dice de nnU-Net no es comparable con metricas de desafio como el Dice lesional; las etiquetas pequenas y raras ponderan igual que las grandes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, los parches de 28 x 256 x 256 voxeles con una U-Net de 45 M de parametros suelen requerir del orden de 4-8 GB de VRAM en precision de entrenamiento, pero este dato no esta confirmado por el autor.
- GPU recomendadas: no disponible. El modelo no especifica GPU objetivo; por tamano de parche y parametros, cabe en GPUs de consumo de gama alta (por ejemplo, RTX 3090/4090) y en GPUs de centro de datos (A100, H100) sin necesidad de paralelismo.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con al menos 8 GB de VRAM, aunque el dato no esta confirmado.
- Opciones de despliegue: CLI `nnUNetv2_hub predict` y API Python `nnunetv2.hub.load`; el repositorio usa la libreria `nnunet`. No se documentan exportaciones a ONNX, TensorRT ni otros formatos.
- Latencia y throughput: no disponibles. El autor indica que la opcion `--tta` (test-time mirroring en los ejes 0, 1 y 2) es hasta 8 veces mas lenta que la inferencia sin TTA.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia interna, las tres variantes del propio repositorio se comparan entre si:

| Variante | Parametros | Patch size (voxeles) | CV Dice | Licencia |
|---|---|---|---|---|
| nnUNetPlans 3d_fullres (por defecto) | 45 M | 28 x 256 x 256 | 0,6865 | CC-BY-4.0 |
| ResEnc M 3d_fullres | 102 M | 28 x 224 x 256 | 0,6785 | CC-BY-4.0 |
| ResEnc L 3d_fullres | 141 M | 40 x 320 x 320 | 0,6612 | CC-BY-4.0 |

No hay datos de modelos alternativos de segmentacion de tumor cervical en la informacion proporcionada.

## Limitaciones y advertencias

- El CV Dice de 0,6865 es moderado; la segmentacion de tumor cervical en MRI T2 es una tarea dificil y el modelo no debe usarse como unico criterio en decision clinica.
- El CV Dice de nnU-Net no es comparable con metricas de desafio como el Dice lesional; conviene no extrapolar el rendimiento a otros conjuntos de datos.
- Entrenado con solo 63 casos de 23 pacientes de una unica coleccion (TCIA CC-Tumor-Heterogeneity): riesgo de sobreajuste al dominio y baja generalizacion a otros escaneres, protocolos o centros.
- Entrada restringida a MRI T2 de pelvis en `.nii.gz` con un unico canal; no acepta otras modalidades ni formatos.
- La rejilla de reescalado fija (4 x 1,042 x 1,042 mm) puede degradar la segmentacion en imagenes con resolucion o grosor de corte muy distintos.
- El test-time mirroring mejora ligeramente los resultados pero es hasta 8 veces mas lento; hay que valorar el compromiso en produccion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es obligatorio citar nnU-Net y el dataset CC-Tumor-Heterogeneity.
- No se documentan sesgos demograficos ni analisis de subgrupos; la coleccion proviene de un numero reducido de pacientes.
- No es un dispositivo medico ni esta validado clinicamente; cualquier uso en contexto asistencial requiere validacion local y supervision profesional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_cc-tumor-heterogeneity
- Coleccion CC-Tumor-Heterogeneity en TCIA: https://www.cancerimagingarchive.net/collection/cc-tumor-heterogeneity/
- DOI del dataset: https://doi.org/10.7937/ERZ5-QZ59
- Paper nnU-Net (Nature Methods, 2021): Isensee et al., 18(2), 203-211
- Paper nnU-Net Revisited (MICCAI 2024): Isensee et al.
