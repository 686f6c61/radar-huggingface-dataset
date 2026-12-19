# MIC-DKFZ/nnUNet_msd-prostate

## Resumen

nnU-Net msd-prostate es un modelo de segmentación semántica 3D para resonancia magnética multiparamétrica de próstata, publicado por MIC-DKFZ (División de Imagen Médica Computacional del Centro Alemán de Investigación del Cáncer, DKFZ). Segmenta dos regiones anatómicas: la zona periférica (PZ) y la zona de transición (TZ), a partir de dos canales de entrada: imagen T2 transversal y mapa ADC.

El repositorio corresponde a la tarea Task05_Prostate del Medical Segmentation Decathlon (MSD), convertida 1:1 al formato de nnU-Net: 32 casos etiquetados de entrenamiento y 16 casos de test sin etiquetar, con dos canales cada uno. La variante por defecto es `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres`, una red U-Net residual con planes de entrenamiento ResEnc M de 140 M de parámetros, entrenada con fold_all y sin test-time mirroring por defecto.

Es relevante porque ofrece una línea base reproducible y bien documentada para segmentación de próstata en 3D, con resultados de validación cruzada publicados por variante (CV Dice de 0,7600 para la variante por defecto) y artefactos completos (predicciones de validación, `summary.json` y splits) en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net); variante por defecto ResEnc M (U-Net residual) |
| Parametros totales | 140 M (variante por defecto ResEnc M); 45 M (nnUNetPlans 3d_fullres); 140 M (ResEnc L) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de inferencia en parches de 20 x 256 x 256 voxeles (ResEnc M) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de imagen médica) |
| Licencia | CC-BY-SA-4.0 (pesos y datos de entrenamiento) |
| Formato de pesos | Pesos nnU-Net (repositorio de 3,9 GB); entrada y salida en NIfTI `.nii.gz` |

## Arquitectura y entrenamiento

El modelo sigue la metodología nnU-Net: una U-Net 3D con configuración automática de preprocesado, espaciado de rejilla, tamaño de parche y aumentación de datos. La variante por defecto es `nnUNetResEncUNetMPlans__3d_fullres`, una U-Net residual (ResEnc M) que procesa la imagen reescalada a un espaciado de 3,6 x 0,625 x 0,625 mm en parches de 20 x 256 x 256 voxeles. El repositorio incluye además dos variantes alternativas: la U-Net estándar de nnU-Net (45 M de parámetros, parches de 20 x 320 x 256) y ResEnc L (140 M de parámetros, parches de 20 x 320 x 320).

El entrenamiento se realizó sobre los 32 casos etiquetados de Task05_Prostate del MSD (Radboud University Medical Center, Nimega), con dos canales de entrada (T2 y ADC) y etiquetas de zona periférica y zona de transición. La variante por defecto se entrenó con fold_all y sin test-time mirroring; la opción `--tta` añade mirroring en los ejes 0, 1 y 2, con resultados ligeramente mejores pero hasta 8 veces más lenta. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias, algo esperable en un modelo de segmentación.

## Capacidades

- Segmentación semántica 3D de resonancia magnética multiparamétrica de próstata en dos clases: zona periférica (PZ, etiqueta 1) y zona de transición (TZ, etiqueta 2), con fondo como etiqueta 0.
- Procesamiento de entrada multicanal: un fichero NIfTI `.nii.gz` por canal, en orden T2 y ADC.
- Predicción en la geometría del volumen de entrada, independientemente del espaciado original, gracias al reescalado interno a 3,6 x 0,625 x 0,625 mm.
- Inferencia mediante CLI (`nnUNetv2_hub predict`) y API de Python (`nnunetv2.hub.load`).
- Soporte opcional de test-time mirroring (`--tta`) para mejorar ligeramente los resultados a costa de hasta 8 veces más tiempo de inferencia.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni multilingüismo; es un modelo exclusivamente de visión médica.

## Casos de uso

- Segmentación automática de zonas prostáticas en estudios de RM multiparamétrica: el modelo recibe T2 y ADC y devuelve una máscara NIfTI con PZ y TZ, útil como paso previo a la medición de volúmenes por zona en flujos clínicos o de investigación.
- Preprocesado para biopsias dirigidas y planificación: la segmentación de PZ y TZ permite definir regiones de interés para fusionar con imágenes de biopsia o planificar trayectorias, reduciendo el trabajo manual de delineado.
- Control de calidad y cuantificación de volumen: al escribir la segmentación en la geometría del input, los volúmenes calculados son directamente comparables con mediciones manuales del mismo estudio.
- Investigación en imagen médica y reproducibilidad: el repositorio incluye predicciones de validación de los 5 folds, `summary.json` por etiqueta y por caso, y los splits, lo que permite reproducir el CV Dice de 0,7600 sin reentrenar.
- Integración en pipelines de nnU-Net Hub: la llamada `nnUNetv2_hub predict msd-prostate` facilita incorporar el modelo a scripts de procesado por lotes de estudios DICOM convertidos a NIfTI.
- Comparación de variantes arquitectónicas: el repositorio ofrece tres variantes (U-Net estándar, ResEnc M y ResEnc L) con CV Dice de 0,7562, 0,7600 y 0,7561 respectivamente, lo que permite elegir el compromiso entre coste computacional y precisión.
- Docencia y validación de métodos de segmentación 3D: al ser una tarea del Medical Segmentation Decathlon con licencia CC-BY-SA-4.0, es adecuado como caso de estudio para evaluar técnicas de segmentación volumétrica.

## Benchmarks y rendimiento

Resultados de validación cruzada publicados en el repositorio (CV Dice de nnU-Net, media por etiqueta sobre los 5 folds agrupados; no comparable con métricas de challenge como Dice por lesión):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (por defecto) | 0,7600 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,7562 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,7561 | sí |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, Dice por clase PZ/TZ desglosado, métricas por caso o comparación con métodos externos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, el parche de entrada de la variante por defecto es de 20 x 256 x 256 voxeles con 2 canales, lo que implica volúmenes de activación considerables; se recomienda GPU con al menos 16-24 GB para inferencia en 3D fullres, aunque el dato exacto no está publicado.
- GPU recomendadas: no disponible. Por el tamaño del parche y el número de parámetros (140 M), se espera que funcione en GPUs de gama alta (A100, H100) y probablemente en RTX 4090; no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: nnU-Net v2 Hub (`nnUNetv2_hub predict` y `nnunetv2.hub.load`), con soporte de `--tta` para test-time mirroring. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. El repositorio indica únicamente que `--tta` puede ser hasta 8 veces más lento que la inferencia sin mirroring.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / parche | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnU-Net msd-prostate (ResEnc M, por defecto) | 140 M | Parche 20 x 256 x 256, espaciado 3,6 x 0,625 x 0,625 mm | CV Dice 0,7600 | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ/nnUNet_msd-prostate) |
| nnU-Net msd-prostate (U-Net estándar) | 45 M | Parche 20 x 320 x 256, mismo espaciado | CV Dice 0,7562 | CC-BY-SA-4.0 | Misma familia, variante del repositorio |
| nnU-Net msd-prostate (ResEnc L) | 140 M | Parche 20 x 320 x 320, mismo espaciado | CV Dice 0,7561 | CC-BY-SA-4.0 | Misma familia, variante del repositorio |

No se dispone en la información proporcionada de comparativas con modelos externos de segmentación de próstata (por ejemplo, otros métodos del MSD Task05 o modelos de la literatura). Los datos de CV Dice de las tres variantes son los únicos disponibles y no son directamente comparables con métricas de challenge como Dice por lesión.

## Limitaciones y advertencias

- El CV Dice de 0,7600 es una media por etiqueta sobre validación cruzada; no es comparable con métricas de challenge como Dice por lesión, y no se publica el desglose por clase (PZ y TZ) en la información disponible.
- El entrenamiento se realizó con solo 32 casos etiquetados, lo que limita la generalización a distribuciones de imagen distintas de las del MSD (otros escáneres, protocolos o poblaciones).
- El modelo espera exactamente dos canales en orden T2 y ADC y ficheros `.nii.gz`; no se documenta manejo de entradas con otros canales o formatos.
- La licencia CC-BY-SA-4.0 es copyleft y exige compartir igual las obras derivadas, además de atribución; conviene revisar las implicaciones para uso comercial y para la redistribución de pesos o predicciones.
- Los datos de entrenamiento también tienen licencia CC-BY-SA-4.0, por lo que las obligaciones de atribución y compartición se aplican igualmente.
- No se documentan sesgos demográficos ni de adquisición, pero al proceder de un único centro (Radboud University Medical Center) es esperable un sesgo hacia su protocolo de RM.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de segmentaciones incorrectas en casos fuera de distribución; no se documentan umbrales de confianza ni mecanismos de abstención.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción sin pruebas propias.
- El uso clínico no está validado en la información disponible; debe tratarse como herramienta de investigación hasta contar con validación regulatoria.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-prostate
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Paper nnU-Net (Nature Methods 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation. Nature Methods, 18(2), 203-211.
- Paper del dataset MSD (arXiv:1902.09063): https://doi.org/10.48550/arXiv.1902.09063
- Paper The Medical Segmentation Decathlon (Nature Communications 2022): https://doi.org/10.1038/s41467-022-30695-9
- Paper nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024). nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation. MICCAI 2024.
