# MIC-DKFZ/nnUNet_fedbca

## Resumen

nnUNet_fedbca es un modelo de segmentación semántica de imágenes médicas publicado por MIC-DKFZ (División de Computación Médica del Centro Alemán de Investigación del Cáncer, DKFZ) en Hugging Face. Concretamente, se trata de un modelo nnU-Net entrenado sobre el dataset277_BladderCancerMRI_semantic, derivado del conjunto multicéntrico FedBCa, que contiene resonancias magnéticas pélvicas axiales T2-weighted de 3 teslas de 221 pacientes con cáncer de vejiga procedentes de cuatro hospitales chinos. La tarea es una segmentación binaria: separar el tumor vesical del fondo.

El modelo se enmarca en la familia nnU-Net, un método de auto-configuración para segmentación biomédica 3D publicado en Nature Methods en 2021 y revisado en MICCAI 2024. nnU-Net no es una arquitectura única, sino un pipeline que adapta automáticamente el preprocesado, la arquitectura (U-Net residual o estándar), el muestreo y las estrategias de entrenamiento al dataset concreto. En este caso, el checkpoint publicado corresponde al trainer `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` con configuración fold_all y test-time mirroring.

Su relevancia es doble: por un lado, ofrece un baseline reproducible y listo para usar sobre un dataset público de cáncer de vejiga con licencia CC-BY-4.0; por otro, ejemplifica el nuevo ecosistema de distribución de modelos nnU-Net a través del hub (`nnUNetv2_hub`), que permite cargar y ejecutar el modelo con una sola llamada en Python o en línea de comandos. El repositorio ocupa 3,9 GB e incluye los pesos, las predicciones de validación de los cinco folds y los ficheros summary.json.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net con trainer `nnUNetResEncUNetMPlans`, configuración 3d_fullres (U-Net residual 3D) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en precisión nativa de nnU-Net) |
| Idiomas soportados | no aplica (procesa imágenes NIfTI, no texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | checkpoint nativo de nnU-Net (incluido en el repo de 3,9 GB); no se distribuye en safetensors ni GGUF |
| Modalidad de entrada | MRI pélvica axial T2-weighted 3T, un canal |
| Formato de entrada | `.nii.gz` (NIfTI) |
| Etiquetas de salida | 0 = background, 1 = tumor vesical |
| Estrategia de inferencia | fold_all con test-time mirroring |

## Arquitectura y entrenamiento

El modelo sigue el pipeline nnU-Net, que en este caso selecciona el plan `nnUNetResEncUNetMPlans` con configuración `3d_fullres`. Se trata de una U-Net residual 3D que procesa el volumen completo a resolución nativa, con normalización z-score por caso, aumento de datos configurado automáticamente (rotaciones, escalados, elastic deformations, gamma, etc.) y entrenamiento con pérdida combinada de Dice y cross-entropy. La configuración `3d_fullres` implica parche 3D completo, sin submuestreo de resolución, lo que es adecuado para estructuras pequeñas como el tumor vesical.

El entrenamiento se realizó sobre el dataset FedBCa (221 pacientes, cuatro centros chinos), con la particularidad de que los mapas de instancia originales del tumor se fusionaron en una única etiqueta binaria. Además, se corrigieron las cabeceras de 6 ficheros de etiquetas para alinear su espaciado de slices con el de las imágenes correspondientes, debido a ruido de coma flotante. No se documenta en la model card el número de épocas, el tamaño de parche exacto ni la composición detallada del split de entrenamiento/validación, más allá de que se publican las predicciones de validación de los cinco folds. No se menciona uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de segmentación.

Como innovación destacable, el repo incluye las predicciones de validación de los cinco folds junto a los splits, lo que permite reproducir exactamente la métrica CV Dice reportada y auditar el rendimiento por caso. El modelo se distribuye a través del hub de nnU-Net (`nnUNetv2_hub`), una infraestructura reciente que empaqueta el trainer, los planes y los pesos en un único artefacto cargable.

## Capacidades

- Segmentación semántica binaria 3D de tumor vesical en MRI pélvica T2-weighted 3T.
- Procesamiento de volúmenes NIfTI completos (`.nii.gz`) con un solo canal de entrada.
- Inferencia con test-time mirroring y agregación fold_all (media de los cinco folds).
- Carga programática vía `from nnunetv2.hub import load` y ejecución en línea de comandos con `nnUNetv2_hub predict fedbca`.
- Salida como array NumPy con valores de etiqueta 0 (fondo) y 1 (tumor).
- Reproducibilidad: el repo incluye predicciones de validación de los cinco folds y summary.json con métricas por etiqueta y por caso.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión médica.

## Casos de uso

- Investigación en cáncer de vejiga: uso como baseline reproducible para comparar nuevos métodos de segmentación tumoral sobre el dataset FedBCa, gracias a que el repo publica las predicciones de validación de los cinco folds y las métricas CV Dice por etiqueta.
- Evaluación de aprendizaje federado: el dataset original se publicó junto a un baseline de federated learning; este modelo sirve como referencia centralizada contra la que medir estrategias federadas en segmentación de cáncer vesical.
- Preprocesado para radiómica: la máscara tumoral generada puede alimentar pipelines de extracción de características radiómicas (forma, textura, intensidad) para estudios de correlación con estadiaje o respuesta al tratamiento.
- Anotación asistida: el modelo puede pre-segmentar el tumor en nuevos estudios MRI y reducir el tiempo de anotación manual por parte de radiólogos, que revisan y corrigen la máscara propuesta.
- Control de calidad de datasets: al aplicar el modelo a volúmenes de un nuevo centro, las discrepancias con la anotación de referencia pueden señalar casos mal etiquetados o con protocolo de adquisición distinto.
- Docencia y formación: uso en entornos académicos para ilustrar el pipeline nnU-Net de extremo a extremo, desde la carga del modelo hasta la visualización de la segmentación en 3D.
- Desarrollo de herramientas clínicas de investigación: integración en visores o plataformas de investigación que necesiten una segmentación automática de tumor vesical sin depender de infraestructura propietaria, dado que la licencia CC-BY-4.0 permite uso comercial con atribución.

## Benchmarks y rendimiento

La model card reporta la métrica CV Dice de nnU-Net (predicciones de validación de los cinco folds agrupadas, Dice por caso y promediado). No se reportan métricas de desafío tipo lesion-wise Dice, y la propia model card advierte que no son comparables.

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (por defecto) | 0,7636 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,7613 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,7532 | sí |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo esperable al tratarse de un modelo de segmentación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Para una U-Net residual 3D en configuración `3d_fullres` sobre volúmenes MRI pélvicos, es habitual necesitar entre 8 y 24 GB de VRAM según el tamaño del volumen y el sliding-window; conviene validarlo empíricamente.
- GPU recomendadas: no documentadas por el autor. Por el perfil típico de nnU-Net 3D, GPUs con 16-24 GB o más (A100, H100, RTX 4090, RTX A6000) son adecuadas; GPUs consumer de 8-12 GB pueden funcionar con sliding-window ajustado.
- Cabe en GPU consumer: probablemente sí en RTX 3090/4090 (24 GB) y posiblemente en RTX 3080/4070 (10-12 GB) con configuración conservadora, aunque no está confirmado en la información disponible.
- Opciones de despliegue: `nnUNetv2_hub` (CLI y API Python), pipeline nnU-Net estándar (`nnUNetv2_predict`), y exportación a ONNX/TorchScript no documentada en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Modalidad | Parámetros | Contexto | CV Dice | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| nnUNet_fedbca (este modelo) | Segmentación tumoral vesical | MRI T2 3T | no disponible | no aplica | 0,7636 | CC-BY-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNet variante `nnUNetPlans__3d_fullres` (mismo dataset) | Segmentación tumoral vesical | MRI T2 3T | no disponible | no aplica | 0,7532 | CC-BY-4.0 | Incluido en el mismo repo |
| nnUNet variante `nnUNetResEncUNetLPlans__3d_fullres` (mismo dataset) | Segmentación tumoral vesical | MRI T2 3T | no disponible | no aplica | 0,7613 | CC-BY-4.0 | Incluido en el mismo repo |
| Otros modelos nnU-Net del hub MIC-DKFZ | Segmentación de distintas anatomías | Variable | no disponible | no aplica | variable | CC-BY-4.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos externos (por ejemplo, Swin UNETR, MONAI, TotalSegmentator) sobre este mismo dataset en la información proporcionada, por lo que la comparación se limita a las variantes del propio nnU-Net evaluadas por el autor.

## Limitaciones y advertencias

- Modelo específico de una única tarea y modalidad: solo segmenta tumor vesical en MRI pélvica axial T2-weighted 3T; no es un modelo generalista ni acepta texto.
- Dominio de entrenamiento restringido: 221 pacientes de cuatro hospitales chinos; el rendimiento puede degradarse en poblaciones, protocolos de adquisición o equipos distintos (por ejemplo, 1,5 T u otras secuencias).
- La métrica CV Dice (0,7636) es moderada y corresponde a una validación cruzada interna, no a una validación externa multicéntrica independiente; la propia model card advierte que no es comparable con métricas de desafío tipo lesion-wise Dice.
- Riesgo de falsos negativos y positivos en tumores pequeños o de bajo contraste, típico en segmentación 3D con Dice en torno a 0,76; no debe usarse como única fuente para decisiones clínicas.
- No es un dispositivo médico: no cuenta con marcado CE ni aprobación FDA; su uso en contexto clínico requiere validación regulatoria independiente.
- Licencia CC-BY-4.0: permite uso comercial y modificación con atribución, pero exige citar nnU-Net y el dataset FedBCa según las referencias de la model card.
- El repositorio incluye las predicciones de validación y los splits, lo que facilita la auditoría, pero no se documentan sesgos demográficos ni análisis de subgrupos por centro.
- El formato de pesos es el nativo de nnU-Net; no se ofrece GGUF, safetensors ni ONNX, lo que limita su integración en runtimes no basados en PyTorch.
- No se documentan requisitos de hardware ni latencias, por lo que el despliegue en producción requiere una fase de perfilado previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_fedbca
- Dataset FedBCa en Zenodo: https://zenodo.org/records/13622759
- Artículo del dataset FedBCa (Scientific Data, 2024): https://doi.org/10.1038/s41597-024-03971-0
- nnU-Net original (Nature Methods, 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation. Nature Methods, 18(2), 203-211.
- nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024). nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation.
- Repositorio de nnU-Net: no disponible en la información proporcionada.
- Demo o Space asociado: no disponible.
