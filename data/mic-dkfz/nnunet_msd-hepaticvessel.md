# MIC-DKFZ/nnUNet_msd-hepaticvessel

## Resumen

nnU-Net msd-hepaticvessel es un modelo de segmentación semántica 3D para imagen médica, concretamente para TC de fase venosa portal en pacientes con tumores hepáticos primarios o metastásicos. Lo desarrolla el grupo MIC-DKFZ (División de Computing in Radiology del German Cancer Research Center, DKFZ) y se distribuye como pesos preentrenados del framework nnU-Net v2, correspondientes a la tarea Task08_HepaticVessel del Medical Segmentation Decathlon (MSD). El modelo segmenta dos estructuras: vasos hepáticos (etiqueta 1) y tumor hepático (etiqueta 2), sobre un canal de entrada único de TC.

Técnicamente es una U-Net residual 3D completa (no un modelo de lenguaje) entrenada con el pipeline auto-configurante de nnU-Net, en la variante `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` con entrenamiento fold_all y test-time mirroring. El repositorio ocupa 3,3 GB e incluye los pesos, las predicciones de validación cruzada de las 5 particiones y los ficheros `summary.json` por caso y por etiqueta.

Su relevancia práctica es doble: por un lado ofrece un baseline reproducible y validado para segmentación hepática en TC, y por otro ejemplifica el nuevo flujo de distribución de nnU-Net v2 vía Hugging Face Hub (`nnUNetv2_hub`), que permite cargar y ejecutar el modelo con una sola línea de Python sin gestionar manualmente la estructura de directorios de nnU-Net.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net residual 3D (ResEncUNetM), pipeline nnU-Net v2, planes `3d_fullres` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D; entrada volumétrica tipo parche 3D) |
| Tipos de cuantizacion | no disponible (pesos en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (no es modelo de lenguaje) |
| Licencia | CC-BY-SA-4.0 (pesos y datos de entrenamiento) |
| Formato de pesos | checkpoint nativo de nnU-Net v2 (no safetensors ni GGUF); entrada/salida en `.nii.gz` |
| Canales de entrada | 1 (TC) |
| Etiquetas de salida | 0 background, 1 vasos hepáticos, 2 tumor hepático |
| Tamano del repositorio | 3,3 GB |
| Variante desplegada | `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres`, fold_all, test-time mirroring |

## Arquitectura y entrenamiento

El modelo sigue la receta nnU-Net: una U-Net 3D con bloques residuales en el encoder (variante ResEncUNetM), configurada automáticamente a partir de las propiedades del dataset (espaciado, intensidades, tamaño de parche, batch size, augmentaciones). El entrenamiento usa los 303 casos etiquetados del Task08_HepaticVessel del MSD, procedentes del Memorial Sloan Kettering Cancer Center, con segmentaciones de vasos hepáticos y tumores en TC de fase venosa portal. Los 140 casos de test del MSD no etiquetados se incluyen en `imagesTs` pero no intervienen en el entrenamiento supervisado.

La variante desplegada es la de mejor CV Dice entre las tres evaluadas (`ResEncUNetM` 0,6844, `nnUNetPlans` 0,6815, `ResEncUNetL` 0,6755), entrenada con fold_all (todos los casos etiquetados) y predicción con test-time mirroring. El repositorio publica las predicciones de validación de las 5 particiones y los `summary.json` por etiqueta y por caso, lo que permite auditar el rendimiento sin reentrenar. No se documenta en la información disponible el número exacto de épocas, la composición detallada de augmentaciones ni el uso de RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Segmentación semántica 3D de vasos hepáticos y tumores hepáticos en TC de fase venosa portal.
- Entrada volumétrica completa en formato NIfTI (`.nii.gz`), un único canal de TC.
- Salida como array NumPy con valores de etiqueta 0/1/2, exportable a `.nii.gz`.
- Ejecución vía CLI (`nnUNetv2_hub predict`) o API Python (`from nnunetv2.hub import load`).
- Inferencia con test-time mirroring para robustez frente a orientación del volumen.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión médica especializado.
- No dispone de modo thinking, visión 2D genérica, audio ni otras modalidades.

## Casos de uso

- Planificación quirúrgica hepática: el modelo delimita vasos y tumor en TC preoperatorio, lo que permite al cirujano estimar la relación entre la lesión y la vascularización antes de una resección.
- Seguimiento de lesiones metastásicas: al segmentar el tumor de forma automática en estudios seriados, facilita la comparación volumétrica entre exploraciones y la evaluación de respuesta a tratamiento.
- Cuantificación de carga tumoral: la salida por etiquetas permite calcular volumen tumoral y volumen vascular de forma reproducible, útil en ensayos clínicos y en investigación oncológica.
- Preprocesado para radiómica: las máscaras generadas sirven como entrada a pipelines de extracción de features (forma, textura, intensidad) sobre la región tumoral y perivascular.
- Docencia y validación de algoritmos: al publicar predicciones de validación cruzada y `summary.json` por caso, el modelo actúa como referencia auditable para comparar nuevos segmentadores hepáticos.
- Integración en estaciones de trabajo radiológicas: mediante la API `nnunetv2.hub`, se puede invocar la segmentación desde un script Python dentro de un PACS o visor, generando la máscara en segundos por volumen en GPU.
- Control de calidad de anotaciones: comparar la predicción del modelo con una segmentación manual permite detectar discrepancias y priorizar la revisión de casos dudosos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los CV Dice de validación cruzada de nnU-Net (media por etiqueta, con las 5 particiones agrupadas):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (desplegada) | 0,6844 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,6815 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,6755 | sí |

No se han publicado en la información disponible resultados desagregados por etiqueta (vasos vs. tumor), ni métricas de reto tipo lesion-wise Dice, ni comparaciones con otros modelos en esta ficha. El propio autor advierte que el CV Dice no es comparable con métricas de challenge como el Dice lesión a lesión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño de parche configurado por los planes `3d_fullres` y del volumen de entrada. En la práctica, la inferencia 3D completa de nnU-Net suele requerir GPUs con al menos 8-16 GB de VRAM para parches de tamaño moderado, pero este dato no está confirmado en la model card.
- GPU recomendadas: no especificadas por el autor; por el tipo de carga (U-Net 3D, un solo canal) es habitual usar A100, H100, RTX 4090 o RTX A6000, aunque no hay cifras oficiales.
- ¿Cabe en GPU de consumo? No confirmado; probablemente sí en GPUs con suficiente VRAM para el parche 3D, pero sin dato oficial.
- Opciones de despliegue: CLI `nnUNetv2_hub predict` y API Python `nnunetv2.hub.load`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | CV Dice publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnU-Net msd-hepaticvessel (este) | U-Net residual 3D, nnU-Net v2 | MSD Task08 (303 casos etiquetados) | 0,6844 (ResEncUNetM) | CC-BY-SA-4.0 | Hugging Face Hub |
| nnU-Net `nnUNetPlans` 3d_fullres (misma familia) | U-Net 3D estándar | MSD Task08 | 0,6815 | CC-BY-SA-4.0 | Incluido en el mismo repo como variante |
| nnU-Net `ResEncUNetL` 3d_fullres (misma familia) | U-Net residual 3D grande | MSD Task08 | 0,6755 | CC-BY-SA-4.0 | Incluido en el mismo repo como variante |
| Otros segmentadores hepáticos (p. ej. MONAI, Swin UNETR) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es interna a la familia nnU-Net, ya que el autor solo publica métricas de sus tres variantes. No hay en la información disponible resultados de modelos externos sobre el mismo split que permitan una comparación justa.

## Limitaciones y advertencias

- El CV Dice de 0,6844 es moderado y está dominado por la dificultad de la etiqueta de tumor; no debe interpretarse como precisión clínica.
- El modelo está entrenado exclusivamente con TC de fase venosa portal; su uso con otras fases (arterial, sin contraste) o con otras modalidades (RM) no está validado y puede degradar gravemente la segmentación.
- La segmentación de vasos hepáticos y tumores en TC presenta variabilidad interobservador alta; el modelo hereda los sesgos de anotación del MSD y del centro de origen (Memorial Sloan Kettering).
- Riesgo de falsos positivos y falsos negativos en lesiones pequeñas o de bajo contraste; el CV Dice penaliza los casos predichos pero ausentes en la referencia, lo que sugiere sensibilidad a este tipo de error.
- No es un dispositivo médico: no está validado para uso clínico diagnóstico ni para toma de decisiones terapéuticas sin supervisión de un radiólogo.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribución y a compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones si se integra en un producto propietario.
- Los pesos y los datos de entrenamiento comparten licencia CC-BY-SA-4.0; cualquier redistribución debe respetar ambas.
- No se documentan cuantizaciones ni optimizaciones de inferencia; el rendimiento en GPUs de gama baja no está garantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-hepaticvessel
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Paper nnU-Net (Nature Methods, 2021): Isensee et al., https://doi.org/10.1038/s41592-020-01008-z
- Paper MSD (arXiv:1902.09063): Simpson et al., https://doi.org/10.48550/arXiv.1902.09063
- Paper MSD (Nature Communications, 2022): Antonelli et al., https://doi.org/10.1038/s41467-022-30695-9
- Paper nnU-Net Revisited (MICCAI 2024): Isensee et al., https://doi.org/10.48550/arXiv.2404.09556 (referencia citada en la model card)
