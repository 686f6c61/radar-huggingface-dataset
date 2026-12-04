# MIC-DKFZ/nnUNet_msd-prostate

## Resumen

nnUNet_msd-prostate es un modelo de segmentación de imágenes médicas publicado por MIC-DKFZ (División de Computación Médica del Centro Alemán de Investigación del Cáncer, Heidelberg) en el Hub de Hugging Face. Se trata de un modelo nnU-Net entrenado sobre la tarea Task05_Prostate del Medical Segmentation Decathlon (MSD), cuyo objetivo es segmentar la zona periférica (PZ) y la zona de transición (TZ) de la próstata en resonancia magnética multiparamétrica. El modelo resuelve un problema clásico de segmentación volumétrica 3D en imagen médica: dado un par de volúmenes (T2 y mapa ADC), produce una máscara etiquetada por vóxel.

La relevancia de esta ficha no reside en la novedad arquitectónica, sino en su valor como referencia reproducible: es un modelo nnU-Net estándar empaquetado con pesos, particiones de validación cruzada y resultados por fold, lo que permite reproducir exactamente las métricas publicadas. El repositorio ocupa 3,9 GB y contiene los cinco folds de validación cruzada junto con el modelo final entrenado sobre todos los datos (fold_all).

nnU-Net es un método auto-configurable: no es una arquitectura fija, sino un pipeline que adapta automáticamente preprocesado, parches, aumento de datos y arquitectura a las propiedades del dataset. En este caso concreto, la variante por defecto es `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres`, una U-Net residual 3D con planes de tamaño medio, entrenada a resolución completa en 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, variante `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (U-Net residual 3D, planes M, resolución completa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos de red neuronal; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-SA-4.0 (pesos y datos de entrenamiento) |
| Formato de pesos | no disponible explícitamente; formato nativo de nnU-Net v2 (checkpoint de PyTorch, `.pth`) |
| Canales de entrada | 2 (T2 y ADC), un archivo `.nii.gz` por canal |
| Etiquetas de salida | 0 = background, 1 = PZ (zona periférica), 2 = TZ (zona de transición) |
| Tamaño del repositorio | 3,9 GB |
| Modalidad | Resonancia magnética multiparamétrica de próstata |

## Arquitectura y entrenamiento

El modelo sigue el paradigma nnU-Net: un pipeline que determina automáticamente la configuración de entrenamiento a partir de las propiedades estadísticas del dataset (espaciado de vóxeles, tamaño de imagen, intensidades). La red es una U-Net residual 3D con planes de tamaño medio (`ResEncUNetMPlans`) entrenada a resolución completa en 3D (`3d_fullres`), con parches 3D, aumento de datos por espejado y rotaciones, y normalización por z-score. La inferencia utiliza test-time mirroring (aumento en tiempo de prueba por espejado), una técnica estándar de nnU-Net para mejorar la robustez de la predicción.

Los datos de entrenamiento provienen de la tarea Task05_Prostate del Medical Segmentation Decathlon (versión 1.0, 04/05/2018): 32 casos etiquetados en `imagesTr`/`labelsTr` y 16 casos sin etiquetar en `imagesTs`, con dos canales cada uno (T2 y ADC). Los datos originales son volúmenes 4D del MSD, convertidos 1:1 a un archivo por canal (`_0000` T2, `_0001` ADC) sin modificar valores de vóxel, geometría ni etiquetas. No se documenta en la información disponible el número exacto de épocas, la composición detallada del dataset más allá de la fuente MSD, ni si se aplicó algún esquema de refinamiento posterior al entrenamiento supervisado. El modelo final (`fold_all`) se entrena sobre todos los casos etiquetados, mientras que los cinco folds de validación cruzada permiten reproducir las métricas reportadas.

## Capacidades

- Segmentación volumétrica 3D de la próstata en dos regiones anatómicas: zona periférica (PZ) y zona de transición (TZ).
- Entrada multimodal: combina imagen T2 y mapa ADC como dos canales independientes.
- Segmentación a resolución completa en 3D, preservando la geometría original del estudio (espaciado y orientación).
- Inferencia con test-time mirroring para mayor estabilidad de las predicciones.
- Modelo entrenado sobre datos del Medical Segmentation Decathlon, con validación cruzada de 5 folds reproducible.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión médica.
- No dispone de modo de razonamiento (thinking), visión general, audio ni generación de texto.

## Casos de uso

- Segmentación automática de zonas prostáticas en investigación clínica: el modelo genera máscaras de PZ y TZ a partir de T2 y ADC, lo que permite calcular volúmenes zonales de forma reproducible en cohortes de estudio sin anotación manual.
- Preprocesado para pipelines de radiómica: las máscaras de PZ y TZ se pueden usar para extraer características de textura e intensidad por zona, un paso habitual en estudios de caracterización tumoral.
- Apoyo a la planificación de biopsias dirigidas: la delimitación de la zona periférica facilita la localización de regiones sospechosas en flujos de biopsia por fusión de imagen.
- Validación de algoritmos de segmentación: al incluir los cinco folds de validación cruzada con predicciones y `summary.json`, sirve como referencia reproducible para comparar nuevos métodos de segmentación prostática.
- Docencia y formación en imagen médica: permite mostrar la anatomía zonal de la próstata sobre casos reales del MSD con segmentaciones de referencia.
- Investigación en aprendizaje profundo médico: es un punto de partida para fine-tuning o para estudiar el comportamiento de nnU-Net en datasets pequeños (32 casos etiquetados), un escenario típico en imagen médica.
- Integración en pipelines de investigación con nnU-Net v2: mediante `nnUNetv2_hub predict` o la API de Python `nnunetv2.hub.load`, se puede incorporar la inferencia en scripts de procesamiento por lotes.

## Benchmarks y rendimiento

Los resultados publicados son de validación cruzada (CV Dice) del propio autor. La métrica CV Dice agrupa las predicciones de los cinco folds, de modo que cada caso de entrenamiento se evalúa una vez; el Dice se calcula por etiqueta y caso y se promedia, de forma que etiquetas pequeñas o raras pesan igual que las grandes. No es comparable con métricas de challenge como el Dice por lesión.

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (por defecto) | 0,7600 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,7562 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,7561 | sí |

No se han publicado en la información disponible resultados desglosados por etiqueta (PZ y TZ por separado), ni comparaciones con otros modelos externos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al tratarse de una U-Net 3D a resolución completa con parches, el consumo depende del tamaño del volumen de entrada y del tamaño de parche configurado por los planes M; en la práctica se recomienda una GPU con al menos 8-16 GB de VRAM para volúmenes prostáticos típicos, aunque este dato no está confirmado por el autor.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo (U-Net 3D de tamaño medio), es probable que quepa en GPUs de consumo como RTX 3090 o RTX 4090, pero no hay confirmación oficial.
- Cabe en GPU de consumo: probablemente sí, pero no confirmado en la documentación disponible.
- Opciones de despliegue: nnU-Net v2 mediante `nnUNetv2_hub predict` (CLI) o `nnunetv2.hub.load` (Python); también es posible usar el flujo estándar de nnU-Net v2 con los checkpoints del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | CV Dice / métrica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_msd-prostate (este modelo) | nnU-Net v2, ResEnc M, 3d_fullres | MSD Task05_Prostate (32 casos etiquetados) | 0,7600 CV Dice | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ) |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | nnU-Net v2, planes por defecto | MSD Task05_Prostate | 0,7562 CV Dice | CC-BY-SA-4.0 | Incluido en el mismo repositorio |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | nnU-Net v2, ResEnc L, 3d_fullres | MSD Task05_Prostate | 0,7561 CV Dice | CC-BY-SA-4.0 | Incluido en el mismo repositorio |

No se dispone en la información proporcionada de comparaciones con modelos de terceros (por ejemplo, otras arquitecturas de segmentación prostática) ni de métricas de challenge del MSD.

## Limitaciones y advertencias

- Modelo de nicho: solo segmenta próstata en RM multiparamétrica (T2 + ADC); no es un modelo de propósito general ni acepta otras modalidades o anatomías.
- Dataset de entrenamiento muy pequeño (32 casos etiquetados), lo que limita la generalización a poblaciones, equipos o protocolos de adquisición distintos de los del MSD.
- La métrica CV Dice no es comparable con métricas de challenge (Dice por lesión) ni con resultados de la literatura que usen otras definiciones; hay que interpretarla con cautela.
- Riesgo de alucinación en el sentido de falsos positivos o segmentaciones anatómicamente implausibles en casos fuera de distribución; no debe usarse como única fuente en decisiones clínicas.
- No es un dispositivo médico ni está validado para uso clínico; su uso previsto es la investigación.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y compartiendo obras derivadas bajo la misma licencia; conviene revisar las implicaciones de la cláusula share-alike antes de integrarlo en productos propietarios.
- No se documentan sesgos demográficos ni análisis de subgrupos en la información disponible.
- El repositorio no incluye información sobre cuantización ni versiones optimizadas para despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-prostate
- nnU-Net (paper Nature Methods): https://doi.org/10.1038/s41592-020-01008-z
- nnU-Net Revisited (MICCAI 2024): https://doi.org/10.48550/arXiv.2404.09556
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- MSD dataset paper (arXiv:1902.09063): https://doi.org/10.48550/arXiv.1902.09063
- MSD challenge paper (Nature Communications): https://doi.org/10.1038/s41467-022-30695-9
- Repositorio nnU-Net v2: https://github.com/MIC-DKFZ/nnUNet
