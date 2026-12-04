# MIC-DKFZ/nnUNet_msd-heart

## Resumen

nnU-Net (no-new-Net) es un framework de segmentación de imágenes biomédicas desarrollado por el grupo MIC-DKFZ (División de Informática Médica del Centro Alemán de Investigación del Cáncer, Heidelberg). Este repositorio concreto, `MIC-DKFZ/nnUNet_msd-heart`, contiene los pesos entrenados para la tarea Task02_Heart del Medical Segmentation Decathlon (MSD): segmentación del atrio izquierdo en resonancia magnética cardíaca 3D mono-modal, adquirida en un Philips Achieva de 1,5 T en una única fase cardíaca. El modelo resuelve el problema de delinear automáticamente la cavidad del atrio izquierdo en volúmenes de RM, una tarea crítica para la planificación de ablaciones de fibrilación auricular.

La relevancia de nnU-Net no reside en una arquitectura novedosa, sino en su metodología de auto-configuración: el pipeline deriva automáticamente el preprocesado, la arquitectura (U-Net 3D completa), el esquema de entrenamiento y las estrategias de aumento de datos a partir de las propiedades del dataset (espaciado, tamaño de parche, intensidades). Esto lo ha convertido en la línea base de facto en segmentación médica 3D, con resultados que superan o igualan a métodos especializados en múltiples competiciones.

Este checkpoint emplea el plan `nnUNetResEncUNetMPlans` con configuración `3d_fullres`, entrenado con validación cruzada de 5 folds y agregación fold_all. El repositorio ocupa 2,8 GB e incluye las predicciones de validación de cada fold junto con los `summary.json` por etiqueta y por caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D completa (nnU-Net, variante ResEncUNetM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precisión nativa de entrenamiento) |
| Idiomas soportados | no aplica (modelo de visión médica, sin capacidades lingüísticas) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | no disponible (repositorio nnU-Net, 2,8 GB) |

## Arquitectura y entrenamiento

El modelo es una U-Net 3D con bloques residuales (ResEncUNetM), configurada automáticamente por el planificador de nnU-Net. La configuración `3d_fullres` implica procesar el volumen completo a la resolución nativa del dataset, con parches 3D derivados del análisis del espaciado y del tamaño de las estructuras. El entrenamiento se realizó con validación cruzada de 5 folds y agregación fold_all, e inferencia con test-time mirroring (aumento por espejo en el eje correspondiente). El preprocesado incluye normalización de intensidades basada en estadísticos del dataset y reorientación de ejes, siguiendo el pipeline estándar de nnU-Net v2.

Los datos de entrenamiento son 20 casos etiquetados del Task02_Heart del MSD (imágenes en `imagesTr/labelsTr`) y 10 casos de test sin etiquetar (`imagesTs`). La procedencia original es el Left Atrial Segmentation Challenge 2013 (LASC'13), cedido por King's College London, y la conversión desde el MSD es 1:1 sin modificaciones. No se documenta en la información disponible el número de épocas, la función de pérdida exacta ni el esquema de aumento de datos más allá de lo que aplica por defecto nnU-Net (que combina Dice y entropía cruzada, y aumentos de rotación, escalado, ruido y elasticidad). No se empleó RLHF ni DPO, al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Segmentación semántica 3D de imágenes de resonancia magnética cardíaca: produce una máscara volumétrica con dos clases (fondo y atrio izquierdo).
- Inferencia sobre volúmenes NIfTI (`.nii.gz`) de un único canal (MRI).
- Ejecución mediante la CLI `nnUNetv2_hub predict msd-heart -i image.nii.gz -o seg.nii.gz` o la API Python `nnunetv2.hub.load('msd-heart')`.
- Test-time mirroring activado por defecto para mejorar la robustez de la predicción.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni capacidades multilingües: es un modelo puramente de visión médica.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio o vídeo.

## Casos de uso

- Planificación de ablación de fibrilación auricular: el modelo delimita el atrio izquierdo en RM 3D, lo que permite a los cardiólogos estimar el volumen auricular y planificar el procedimiento de ablación por catéter con una referencia anatómica automática.
- Investigación en cardiología estructural: segmentación masiva de cohortes retrospectivas para estudios de remodelado auricular, donde la ventana de contexto no aplica pero sí la consistencia volumétrica entre casos.
- Validación de pipelines de segmentación: al ser un checkpoint de referencia con CV Dice de 0,9332, sirve como línea base para comparar nuevos métodos de segmentación cardíaca 3D.
- Docencia y formación: generación de máscaras de referencia para enseñar anatomía cardíaca en imagen, con la ventaja de que el modelo es reproducible y de código abierto.
- Preprocesado para modelos posteriores: la máscara del atrio izquierdo puede alimentar modelos de clasificación de riesgo de fibrilación auricular o de análisis de textura miocárdica.
- Despliegue en entornos clínicos de investigación: integrable en pipelines DICOM-to-NIfTI mediante la CLI de nnU-Net v2, con licencia CC-BY-SA-4.0 que permite uso académico y comercial con atribución y compartir-al-igual.
- Reproducción de resultados del MSD: permite verificar los números publicados del Task02_Heart sin reentrenar, ya que el repositorio incluye predicciones de validación por fold y los `summary.json`.

## Benchmarks y rendimiento

Los resultados publicados en la model card son de validación cruzada interna (CV Dice), no de la métrica oficial del challenge MSD.

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (por defecto) | 0,9332 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,9330 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,9311 | sí |

La métrica CV Dice agrupa las predicciones de validación de los 5 folds y calcula Dice por etiqueta y caso, promediando después. No es comparable con métricas de challenge como Dice por lesión. No se han publicado en la información disponible resultados de benchmarks externos (por ejemplo, sobre el conjunto de test del MSD) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa del pipeline nnU-Net 3D fullres, se suele requerir entre 8 y 16 GB de VRAM para volúmenes cardíacos, pero este dato no está confirmado para este checkpoint concreto.
- GPU recomendadas: no disponible. Por el tamaño del repositorio (2,8 GB) y la configuración 3d_fullres, cabría esperar GPUs de gama alta (A100, H100) o consumer de gama alta (RTX 3090, RTX 4090), pero no se documenta.
- ¿Cabe en GPU consumer? No confirmado; el repositorio de 2,8 GB sugiere que sí en GPUs con suficiente VRAM, pero no hay dato oficial.
- Opciones de despliegue: nnU-Net v2 vía `nnUNetv2_hub` (CLI y API Python). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que son frameworks para modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | CV Dice / métrica | Licencia | Disponibilidad |
|---|---|---|---|---|
| nnU-Net ResEncUNetM (este) | Segmentación atrio izquierdo 3D | 0,9332 (CV Dice) | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ) |
| nnU-Net ResEncUNetL | Segmentación atrio izquierdo 3D | 0,9311 (CV Dice) | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ) |
| nnU-Net plano estándar | Segmentación atrio izquierdo 3D | 0,9330 (CV Dice) | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ) |

Las tres variantes pertenecen al mismo framework y al mismo dataset, por lo que la comparación es interna. No se dispone en la información proporcionada de comparaciones con otros frameworks de segmentación cardíaca (por ejemplo, MONAI, Swin UNETR o TotalSegmentator) sobre este mismo dataset, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con 20 casos de RM cardíaca 1,5 T de un único centro (King's College London) y una sola fase cardíaca; su generalización a otros escáneres, campos magnéticos o fases cardíacas no está validada.
- Solo segmenta dos clases (fondo y atrio izquierdo); no delimita ventrículos, venas pulmonares ni otras estructuras cardíacas.
- Riesgo de degradación ante volúmenes con espaciado, orientación o intensidades muy distintas a las del MSD; el pipeline nnU-Net reorienta y normaliza, pero no corrige diferencias de contraste entre protocolos.
- La métrica CV Dice de 0,9332 es interna y no equivale a la métrica oficial del challenge MSD; no debe presentarse como resultado de competición.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribución y a compartir las obras derivadas bajo la misma licencia. Los datos de entrenamiento también son CC-BY-SA-4.0.
- No es un modelo de lenguaje: no admite prompts, tool calling, agentes ni razonamiento multi-paso; cualquier uso en esos contextos es inadecuado.
- No se documentan sesgos demográficos ni análisis de subgrupos (edad, sexo, etnia) en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que no implica calidad, pero sí ausencia de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-heart
- Paper nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Paper MSD (arXiv:1902.09063): https://arxiv.org/abs/1902.09063
- Paper Medical Segmentation Decathlon (Nature Communications, 2022): https://doi.org/10.1038/s41467-022-30695-9
- Paper nnU-Net Revisited (MICCAI 2024): no disponible como URL directa en la información proporcionada
- Sitio del Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Repositorio de código nnU-Net v2: no disponible en la información proporcionada
