# MIC-DKFZ/nnUNet_msd-spleen

## Resumen

nnUNet_msd-spleen es un modelo de segmentación de imágenes médicas publicado por el equipo MIC-DKFZ (División de Computación Médica del German Cancer Research Center, DKFZ) en Hugging Face. Se trata de un checkpoint de nnU-Net v2 entrenado sobre la tarea Task09_Spleen del Medical Segmentation Decathlon (MSD), cuyo objetivo es delimitar el bazo en tomografías computarizadas (CT) de fase venosa portal de pacientes sometidos a quimioterapia por metástasis hepáticas.

El modelo implementa la configuración `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres`, es decir, una U-Net residual 3D con planes de preprocesamiento autoconfigurados por nnU-Net y resolución completa en el eje axial. No es un modelo de lenguaje ni un transformer generativo: es un segmentador denso 3D que produce una máscara binaria (fondo frente a bazo) a partir de un volumen CT en formato NIfTI.

Su relevancia actual radica en que ejemplifica el paradigma de nnU-Net como referencia robusta en segmentación biomédica 3D, y en que se distribuye empaquetado para su uso directo mediante la librería `nnunetv2.hub`, con pesos, splits y predicciones de validación cruzada incluidos en el repositorio. El rendimiento reportado (Dice de validación cruzada de 0,9707) lo sitúa como una línea base sólida para tareas de segmentación de órganos abdominales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net residual 3D (nnU-Net v2, `nnUNetResEncUNetLPlans`, `3d_fullres`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (entrada de imagen médica; sin capacidades lingüísticas) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | checkpoint nativo de nnU-Net v2 (no se especifica safetensors ni GGUF); entrada y salida en `.nii.gz` |
| Tamano del repositorio | 3,3 GB |
| Modalidad de entrada | CT (1 canal) |
| Etiquetas de salida | 0 = background, 1 = spleen |
| Estrategia de inferencia | fold_all con test-time mirroring |

## Arquitectura y entrenamiento

La arquitectura es una U-Net residual 3D configurada automáticamente por nnU-Net v2. El plan `nnUNetResEncUNetLPlans` emplea bloques residuales en el encoder y decoder, con normalización por instancia y convoluciones 3D, y se ejecuta en la configuración `3d_fullres`, que procesa el volumen completo a la resolución nativa del dataset (sin submuestreo en el eje axial). La predicción se realiza con la estrategia `fold_all`, que combina los cinco modelos de la validación cruzada, y aplica test-time mirroring (aumento de datos en inferencia mediante reflexión espacial) para promediar predicciones.

El entrenamiento se realizó sobre los 41 casos etiquetados de Task09_Spleen del Medical Segmentation Decathlon, convertidos 1:1 desde la release original del MSD sin modificaciones en los datos. Los 20 casos de test del MSD se incluyen como `imagesTs` sin etiquetas. No se documenta en la model card el número de épocas, la composición exacta del dataset más allá de la fuente MSD, ni si hubo técnicas de regularización adicionales; nnU-Net aplica por defecto aumentación de datos geométrica e intensidad, entrenamiento con pérdida Dice + entropía cruzada y selección de hiperparámetros por validación cruzada de 5 folds.

## Capacidades

- Segmentación binaria 3D del bazo en CT abdominal de fase venosa portal.
- Procesamiento de volúmenes completos en formato NIfTI (`.nii.gz`) mediante la API `nnunetv2.hub`.
- Inferencia con ensemble de 5 folds (`fold_all`) y test-time mirroring.
- Salida como array NumPy con valores de etiqueta 0 (fondo) y 1 (bazo).
- Uso directo desde línea de comandos (`nnUNetv2_hub predict`) o desde Python (`from nnunetv2.hub import load`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento explícito (thinking mode), visión general, audio ni generación de texto.

## Casos de uso

- Segmentación automática de bazo en estudios de metástasis hepáticas: el modelo delimita el bazo en CT de fase venosa portal, lo que permite cuantificar volumen esplénico como biomarcador en pacientes oncológicos sin anotación manual.
- Preprocesado para radiómica: la máscara generada sirve como región de interés para extraer características de textura e intensidad del bazo en pipelines de análisis cuantitativo.
- Evaluación de respuesta a quimioterapia: la variación de volumen esplénico entre estudios seriados puede monitorizarse automáticamente reutilizando el mismo modelo sobre cada CT del seguimiento.
- Docencia y validación de algoritmos: al incluir splits, predicciones de validación cruzada y `summary.json` por fold, el repositorio sirve como referencia reproducible para comparar nuevos segmentadores de bazo.
- Integración en estaciones de posprocesado radiológico: el modelo puede invocarse desde scripts clínicos para generar máscaras auxiliares antes de la revisión del radiólogo, acelerando la lectura de estudios abdominales.
- Investigación en segmentación 3D: como checkpoint de nnU-Net con Dice de validación cruzada de 0,9707, es una línea base para estudiar variantes de arquitectura, aumentación o estrategias de ensemble en segmentación de órganos.
- Generación de datasets derivados: las máscaras predichas sobre los 20 casos `imagesTs` sin etiquetar pueden usarse como pseudoetiquetas en experimentos de aprendizaje semi-supervisado, con la cautela de que no sustituyen a anotación experta.

## Benchmarks y rendimiento

Los resultados disponibles son los de validación cruzada interna reportados en la model card. El Dice de validación cruzada (CV Dice) se calcula agrupando las predicciones de los 5 folds, de modo que cada caso de entrenamiento cuenta una vez, y promediando por etiqueta; no es comparable con métricas de challenge como el Dice por lesión.

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,9707 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,9691 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,9653 | sí |

No se han publicado en la información disponible resultados de benchmarks externos (por ejemplo, métricas del challenge MSD sobre el conjunto de test) ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de una U-Net 3D a resolución completa sobre volúmenes CT, el consumo depende del tamaño del volumen de entrada y del patch de inferencia deslizante, y suele requerir GPUs con al menos 8-16 GB para volúmenes abdominales típicos.
- GPU recomendadas: no documentadas por el autor; por la naturaleza del modelo, GPUs tipo NVIDIA A100, H100 o RTX 4090 son adecuadas, y GPUs consumer de gama media-alta (RTX 3090, RTX 4080) pueden ejecutarlo con gestión de memoria por patches.
- Cabe en GPU consumer: previsiblemente sí en modelos con 8 GB o más, aunque no se confirma en la información disponible.
- Opciones de despliegue: librería `nnunetv2` (API `nnunetv2.hub`), línea de comandos `nnUNetv2_hub predict`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Modalidad | Dataset | Dice reportado | Licencia |
|---|---|---|---|---|---|
| nnUNet_msd-spleen (este) | U-Net residual 3D (nnU-Net v2) | CT | MSD Task09_Spleen | 0,9707 (CV) | CC-BY-SA-4.0 |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | U-Net 3D (nnU-Net v2) | CT | MSD Task09_Spleen | 0,9691 (CV) | CC-BY-SA-4.0 |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | U-Net residual 3D media (nnU-Net v2) | CT | MSD Task09_Spleen | 0,9653 (CV) | CC-BY-SA-4.0 |

Las tres variantes pertenecen al mismo repositorio y comparten dataset y licencia; la comparación con segmentadores alternativos de bazo (por ejemplo, arquitecturas tipo Swin UNETR o MONAI) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de una sola tarea y una sola etiqueta (bazo); no generaliza a otros órganos ni a otras modalidades de imagen sin reentrenamiento.
- Entrenado exclusivamente con CT de fase venosa portal de pacientes con metástasis hepáticas en quimioterapia (Memorial Sloan Kettering); el rendimiento puede degradarse en otras poblaciones, protocolos de adquisición o fases de contraste.
- Solo 41 casos etiquetados de entrenamiento, lo que limita la diversidad y aumenta el riesgo de sobreajuste a las características del dataset MSD.
- El CV Dice de 0,9707 es una métrica interna de validación cruzada y no es directamente comparable con métricas de challenge ni con Dice por lesión; no debe presentarse como rendimiento en test externo.
- Riesgo de alucinación en el sentido de segmentaciones espurias: el modelo puede predecir bazo en regiones sin bazo o fallar en casos con anatomía alterada (esplenectomía, variantes anatómicas, artefactos).
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obliga a compartir obras derivadas bajo la misma licencia; conviene revisar implicaciones antes de integrarlo en productos propietarios.
- No es un dispositivo médico: no se documenta validación regulatoria ni clínica, por lo que no debe usarse como única fuente en decisiones diagnósticas o terapéuticas.
- No dispone de capacidades de texto, razonamiento ni tool calling; cualquier uso que requiera interpretación lingüística debe combinarse con otro modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-spleen
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Paper de nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Paper del dataset MSD (arXiv:1902.09063): https://doi.org/10.48550/arXiv.1902.09063
- Paper del challenge MSD (Nature Communications, 2022): https://doi.org/10.1038/s41467-022-30695-9
- nnU-Net Revisited (MICCAI 2024): no disponible enlace directo en la información proporcionada
- Repositorio de nnU-Net v2: no disponible enlace directo en la información proporcionada
