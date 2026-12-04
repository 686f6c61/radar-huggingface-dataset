# MIC-DKFZ/nnUNet_cc-tumor-heterogeneity

## Resumen

nnU-Net_cc-tumor-heterogeneity es un modelo de segmentación de imágenes médicas entrenado con el framework nnU-Net v2 sobre la colección CC-Tumor-Heterogeneity de TCIA. Segmenta en resonancia magnética pélvica T2 (presumiblemente sagital) el cuello uterino y el tumor cervical en pacientes con cáncer de cérvix avanzado. Lo publica MIC-DKFZ (División de Computing de Imágenes Médicas del Centro Alemán de Investigación del Cáncer, Heidelberg), el mismo grupo que desarrolló nnU-Net.

El modelo resuelve una tarea muy concreta: dado un volumen NIfTI de una exploración, devuelve una máscara con tres etiquetas (fondo, cuello uterino y tumor). Se distribuye como un modelo nnU-Net empaquetado para el hub, con el trainer `nnUNetTrainer__nnUNetPlans__3d_fullres` en configuración fold_all y test-time mirroring. El repositorio ocupa 3,5 GB, coherente con los pesos de un U-Net 3D completo.

Es relevante por su carácter de modelo de referencia reproducible: incluye las predicciones de validación cruzada de las cinco particiones, el `summary.json` con métricas por etiqueta y por caso, y los splits agrupados por paciente. Está pensado para investigación en imagen médica, no para uso clínico directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, configuración `3d_fullres` (U-Net 3D entrenado automáticamente por el framework) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en precisión nativa del framework) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos nnU-Net (checkpoint del framework); entrada y salida en `.nii.gz` |

## Arquitectura y entrenamiento

El modelo sigue la receta automática de nnU-Net: un U-Net 3D completo (`3d_fullres`) con configuración de parche, normalización y aumento de datos derivada automáticamente de las propiedades del dataset. Se entrenó sobre 63 casos correspondientes a 23 pacientes de la colección CC-Tumor-Heterogeneity, con hasta tres puntos temporales por paciente (tp1 pretratamiento, tp2 tras 2-2,5 semanas o 20-25 Gy, tp3 tras 4-5 semanas o 45-50 Gy). Las máscaras se convirtieron desde los contornos RTSTRUCT de la colección mediante `dcmrtstruct2nii`, asignando en orden las dos regiones de interés de cada punto temporal: primero cuello uterino, después tumor.

La partición de validación cruzada es de 5 folds agrupados por paciente, de modo que todos los puntos temporales de un mismo paciente quedan en el mismo fold. La variante publicada usa fold_all (entrenamiento con todos los datos) y test-time mirroring. El repositorio incluye también las variantes `nnUNetResEncUNetMPlans` y `nnUNetResEncUNetLPlans`, con métricas ligeramente inferiores. No se documenta en la información disponible el número de épocas, la composición exacta del aumento de datos ni si hubo ajuste fino posterior.

## Capacidades

- Segmentación semántica 3D de resonancia magnética pélvica T2 en una sola modalidad (canal 0: MRI).
- Etiquetado de tres clases: fondo (0), cuello uterino (1) y tumor cervical (2).
- Predicción sobre volúmenes completos en formato `.nii.gz` mediante la CLI `nnUNetv2_hub` o la API Python `nnunetv2.hub.load`.
- Test-time mirroring activado en la inferencia del modelo publicado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión médica.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Investigación en radiómica y heterogeneidad tumoral: el modelo proporciona máscaras reproducibles de cuello uterino y tumor a lo largo del curso de radioterapia, lo que permite extraer características radiómicas por punto temporal y estudiar su evolución.
- Control de calidad de contornos en radioterapia: comparar la segmentación automática con los contornos RTSTRUCT originales para detectar desviaciones en la delineación manual.
- Preprocesado de pipelines de imagen médica: generar máscaras de región de interés antes de análisis posteriores (registro, análisis de textura, dosimetría).
- Estudio longitudinal de respuesta al tratamiento: al mantener todos los puntos temporales de un paciente en el mismo fold, permite evaluaciones honestas de la evolución del volumen tumoral entre tp1, tp2 y tp3.
- Docencia y validación metodológica: sirve como ejemplo reproducible de nnU-Net con métricas por fold y por caso incluidas en el repositorio.
- Benchmarking de frameworks de segmentación: al publicar CV Dice de tres variantes de trainer, permite comparar el rendimiento de configuraciones alternativas sobre el mismo dataset.

## Benchmarks y rendimiento

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (por defecto) | 0,6865 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,6785 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,6612 | sí |

El CV Dice de nnU-Net agrupa las predicciones de validación de los cinco folds y calcula la métrica por etiqueta y caso, promediando después; las etiquetas pequeñas o raras pesan igual que las grandes. No es comparable con métricas de reto como el Dice por lesión. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño de parche configurado por nnU-Net para este dataset y del volumen de entrada.
- GPU recomendadas: no disponible de forma explícita; nnU-Net 3D fullres requiere GPU con memoria suficiente para el parche 3D, habitualmente en el rango de 16-24 GB o superior.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; el tamaño del repositorio (3,5 GB) sugiere pesos manejables, pero el consumo de memoria depende del parche y del volumen.
- Opciones de despliegue: CLI `nnUNetv2_hub predict` y API Python `nnunetv2.hub.load`; el framework nnU-Net v2 es el único soportado oficialmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto | CV Dice | Licencia |
|---|---|---|---|---|---|
| nnU-Net_cc-tumor-heterogeneity (este) | Segmentación cuello uterino y tumor en MRI pélvica T2 | no disponible | no aplica | 0,6865 | CC-BY-4.0 |
| nnUNetResEncUNetMPlans (misma familia) | Igual | no disponible | no aplica | 0,6785 | CC-BY-4.0 |
| nnUNetResEncUNetLPlans (misma familia) | Igual | no disponible | no aplica | 0,6612 | CC-BY-4.0 |

No se dispone en la información proporcionada de comparativas con modelos de otros autores sobre el mismo dataset. Las tres variantes comparadas son configuraciones del propio framework nnU-Net sobre el mismo conjunto de datos.

## Limitaciones y advertencias

- Modelo de investigación: no está validado para uso clínico ni diagnóstico; no debe emplearse como dispositivo médico sin validación regulatoria.
- Rendimiento moderado: CV Dice de 0,6865 indica margen de mejora, especialmente en la clase tumor, que suele ser más difícil que el cuello uterino.
- Sesgo de población: entrenado con 23 pacientes de una única colección (CC-Tumor-Heterogeneity) y una sola modalidad (MRI T2 pélvica), por lo que la generalización a otros escáneres, protocolos o poblaciones no está garantizada.
- Dependencia de la conversión de contornos: las máscaras se derivaron de RTSTRUCT con `dcmrtstruct2nii` asignando las regiones en orden fijo (primero cuello uterino, segundo tumor); errores en esa asignación afectan a las etiquetas.
- Sin capacidades de lenguaje ni de razonamiento: no debe confundirse con un modelo generativo.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero la licencia de los datos de origen también es CC-BY-4.0, por lo que conviene revisar los términos de TCIA para usos derivados.
- Riesgo de alucinación no aplica; el riesgo equivalente es la sobre-segmentación o infra-segmentación en casos fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_cc-tumor-heterogeneity
- Dataset CC-Tumor-Heterogeneity (TCIA v2): https://www.cancerimagingarchive.net/collection/cc-tumor-heterogeneity/
- DOI del dataset: https://doi.org/10.7937/ERZ5-QZ59
- Paper nnU-Net (Nature Methods, 2021): Isensee et al., Nature Methods 18(2), 203-211
- Paper nnU-Net Revisited (MICCAI 2024): Isensee et al.
