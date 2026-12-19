# MIC-DKFZ/nnUNet_msd-heart

## Resumen

nnU-Net msd-heart es un modelo de segmentación de imagen médica entrenado para la tarea Task02_Heart del Medical Segmentation Decathlon (MSD). Desarrollado por el equipo MIC-DKFZ (German Cancer Research Center), el modelo segmenta la aurícula izquierda en resonancias magnéticas cardíacas 3D mono-modales (MRI de 1,5 T, Philips Achieva, corazón completo, fase cardíaca única). El dataset original procede de King's College London y se publicó a través del Left Atrial Segmentation Challenge 2013 (LASC'13).

El modelo se distribuye como un repositorio de nnU-Net v2 con tres variantes de red (U-Net estándar, ResEnc M y ResEnc L), todas ellas con 31 M o 102 M de parámetros y volúmenes de parche 3D de hasta 112 x 288 x 224 vóxeles. La variante por defecto (`nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres`) alcanza un Dice de validación cruzada de 0,9332, un rendimiento muy alto para una tarea de segmentación cardíaca con solo 20 casos etiquetados de entrenamiento.

Su relevancia radica en que es un ejemplo canónico de la metodología nnU-Net, el estándar de facto en segmentación biomédica 3D, empaquetado para su uso directo mediante la librería `nnunetv2.hub` con una sola línea de código. El repositorio ocupa 2,8 GB e incluye los pesos de las tres variantes, las predicciones de validación de los 5 folds y los ficheros `summary.json` con métricas por caso y por etiqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net) y variantes ResEnc M / ResEnc L |
| Parametros totales | 31 M (U-Net por defecto); 102 M (ResEnc M y ResEnc L) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (segmentación de volúmenes 3D; parche de entrada hasta 112 x 288 x 224 vóxeles) |
| Tipos de cuantizacion | No disponible (pesos en precisión de entrenamiento, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | Pesos nnU-Net v2 (checkpoint `.pth`); entradas y salidas en NIfTI `.nii.gz` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura U-Net 3D de nnU-Net, con una variante por defecto y dos variantes con bloques residuales y de mayor capacidad (ResEnc M y ResEnc L). La red procesa parches 3D de la imagen resampleada a un espaciado de 1,37 x 1,25 x 1,25 mm; el parche es de 80 x 192 x 160 vóxeles para la U-Net y ResEnc M, y de 112 x 288 x 224 para ResEnc L. La segmentación se escribe en la geometría del volumen de entrada original. La variante por defecto ejecuta el entrenamiento con `fold_all` (todos los casos de entrenamiento) y sin test-time mirroring; la opción `--tta` añade mirroring en los ejes 0, 1 y 2, con resultados ligeramente mejores pero hasta 8 veces más lenta.

El entrenamiento se realizó sobre los 20 casos etiquetados de Task02_Heart del MSD (imágenes `imagesTr` y etiquetas `labelsTr`); los 10 casos de test del MSD sin etiquetar están en `imagesTs`. No se aplicaron cambios a los datos originales. La metodología nnU-Net se caracteriza por autoconfigurar el preprocesado, la arquitectura y el entrenamiento a partir de las propiedades del dataset, sin ajuste manual de hiperparámetros. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de refinamiento posteriores, algo esperable en un modelo de segmentación.

## Capacidades

- Segmentación semántica 3D de la aurícula izquierda en MRI cardíaca mono-modal.
- Salida con dos etiquetas: 0 = background, 1 = left atrium.
- Procesamiento de volúmenes NIfTI (`.nii.gz`) completos, con resampleado interno al espaciado de la red y reescritura de la segmentación en la geometría original.
- Tres variantes seleccionables con distinto equilibrio entre capacidad y coste computacional (U-Net 31 M, ResEnc M 102 M, ResEnc L 102 M).
- Test-time mirroring opcional (`--tta`) para mejorar ligeramente la precisión a costa de hasta 8x más tiempo de inferencia.
- Integración directa con la librería `nnunetv2.hub` mediante API de Python (`load`, `predict`) y línea de comandos (`nnUNetv2_hub predict`).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni soporte multilingüe, al no ser un modelo de lenguaje.

## Casos de uso

- Segmentación automática de aurícula izquierda en estudios de fibrilación auricular: el modelo genera la máscara 3D de la aurícula a partir de una MRI cardíaca en formato NIfTI, reduciendo el tiempo de delineado manual en planificación de ablación.
- Preprocesado para cuantificación de volumen auricular: la segmentación resultante se usa para calcular volúmenes y métricas morfológicas en estudios de investigación cardiovascular, aprovechando el Dice de 0,9332 en validación cruzada.
- Integración en pipelines de investigación con nnU-Net v2: mediante `nnunetv2.hub.load('msd-heart')` se puede incorporar la inferencia en scripts de Python o en flujos DICOM-a-NIfTI existentes.
- Validación de metodologías de segmentación: al incluir predicciones de los 5 folds y `summary.json` por caso y etiqueta, sirve como referencia reproducible para comparar nuevos métodos de segmentación cardíaca 3D.
- Docencia y benchmarking en imagen médica: el repositorio permite reproducir el flujo completo de nnU-Net sobre un dataset pequeño (20 casos) y bien documentado, útil para formación en segmentación biomédica.
- Prototipado de herramientas de ayuda al diagnóstico: la variante U-Net de 31 M parámetros ofrece un coste de inferencia menor y puede desplegarse en entornos con GPU modesta para generar borradores de segmentación que un especialista revisa.
- Generación de datasets derivados: las máscaras producidas pueden alimentar estudios de segmentación multi-clase o de registro de imagen, siempre respetando la licencia CC-BY-SA-4.0.

## Benchmarks y rendimiento

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (por defecto) | 0,9332 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,9330 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,9311 | sí |

El CV Dice es la métrica de validación cruzada de nnU-Net: se agrupan las predicciones de validación de los 5 folds, se calcula el Dice por caso y etiqueta y se promedia. No es comparable con métricas de challenge como el Dice lesion-wise. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con parches 3D de hasta 112 x 288 x 224 vóxeles y redes de 31 M a 102 M parámetros, se espera un consumo de VRAM moderado (del orden de varios GB), pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible. El tamaño de los parches 3D y el coste de las convoluciones 3D hacen recomendable una GPU con al menos 16 GB de VRAM, aunque no se especifica en la información proporcionada.
- Cabe en GPU consumer: no disponible de forma explícita; la variante U-Net de 31 M con parche 80 x 192 x 160 es la más ligera y la candidata más razonable para GPU consumer, pero no hay confirmación en la documentación.
- Opciones de despliegue: `nnunetv2.hub` (API Python y CLI `nnUNetv2_hub predict`), con soporte de `--tta` para test-time mirroring. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. La documentación solo indica que `--tta` puede ser hasta 8 veces más lento que la inferencia sin mirroring.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnU-Net msd-heart (este modelo) | 31 M (U-Net) / 102 M (ResEnc M y L) | Parche 3D hasta 112 x 288 x 224 vóxeles | CV Dice 0,9311–0,9332 | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ/nnUNet_msd-heart) |
| nnU-Net Task02_Heart original (repositorio MSD) | No disponible | No disponible | No disponible | CC-BY-SA-4.0 | Medical Segmentation Decathlon |
| Otros modelos de segmentación cardíaca 3D | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Entrenado con solo 20 casos etiquetados de una única modalidad (MRI 1,5 T Philips Achieva, fase cardíaca única); la generalización a otros escáneres, campos magnéticos o fases cardíacas no está garantizada.
- Segmenta únicamente la aurícula izquierda (etiqueta 1) sobre background (etiqueta 0); no cubre otras estructuras cardíacas.
- El CV Dice no es comparable con métricas de challenge como el Dice lesion-wise; conviene no extrapolar el 0,9332 a otros protocolos de evaluación.
- Riesgo de fallo en volúmenes con artefactos, campo de visión parcial o espaciados muy alejados del rango de entrenamiento (1,37 x 1,25 x 1,25 mm).
- La licencia CC-BY-SA-4.0 es copyleft: obliga a atribuir y a compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial de productos que incorporen los pesos o segmentaciones derivadas.
- Los datos de entrenamiento también están bajo CC-BY-SA-4.0, por lo que las obligaciones de atribución y share-alike se extienden a los datasets derivados.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier expectativa de ese tipo es inaplicable.
- No se documentan cuantizaciones ni requisitos de hardware verificados; en producción conviene medir VRAM y latencia reales antes de dimensionar la infraestructura.
- La fecha de creación del repositorio (2026-11-30) y la ausencia de descargas y likes indican un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-heart
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Paper nnU-Net (Nature Methods, 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation. Nature Methods, 18(2), 203-211.
- Paper MSD (arXiv:1902.09063): https://doi.org/10.48550/arXiv.1902.09063
- Paper MSD (Nature Communications, 2022): https://doi.org/10.1038/s41467-022-30695-9
- Paper nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024). nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation. MICCAI 2024.
