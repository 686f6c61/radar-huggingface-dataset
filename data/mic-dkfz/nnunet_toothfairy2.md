# MIC-DKFZ/nnUNet_toothfairy2

## Resumen

nnUNet_toothfairy2 es un modelo de segmentación semántica 3D basado en nnU-Net v2, desarrollado por MIC-DKFZ (División de Imagen Médica Computacional del Centro Alemán de Investigación del Cáncer), entrenado sobre el dataset Dataset119_ToothFairy2_All de la challenge ToothFairy2 (MICCAI 2024, Universidad de Módena y Reggio Emilia). Segmenta tomografías de haz cónico maxilofaciales (CBCT, 0,3 mm isotrópico, escalado en unidades Hounsfield) en 42 clases: mandíbula, maxilar, canales alveolares inferiores, senos maxilares, faringe, puentes, coronas, implantes y los 32 dientes individuales.

El modelo se distribuye como un repositorio de nnU-Net Hub con tres variantes de arquitectura (U-Net estándar de 31 M de parámetros y dos variantes ResEnc de 102 M) y se invoca mediante `nnUNetv2_hub predict` o la API de Python `nnunetv2.hub.load`. Su relevancia radica en que ofrece una segmentación dental y maxilofacial multiestructura de referencia, entrenada con 480 volúmenes CBCT, lista para usar en pipelines clínicos y de investigación sin reentrenamiento.

La ficha se centra en la variante recomendada por el autor, `nnUNetTrainer_onlyMirror01_DASegOrd0__nnUNetResEncUNetLPlans__3d_fullres` con fold_all y sin test-time mirroring por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D con bloques residuales (ResEnc L en la variante recomendada); nnU-Net v2 |
| Parametros totales | 102 M (ResEnc L y ResEnc M); 31 M (U-Net por defecto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de parche 112 x 224 x 256 vóxeles a 0,3 x 0,3 x 0,3 mm (ResEnc L) |
| Tipos de cuantizacion | no disponible (pesos en precisión de entrenamiento, sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | nnU-Net checkpoint (repositorio de 3,2 GB); entrada y salida en NIfTI `.nii.gz` |

## Arquitectura y entrenamiento

nnU-Net v2 es un framework de segmentación médica que autoconfigura el preprocesado, la arquitectura y el esquema de entrenamiento a partir de las propiedades del dataset. En esta ficha, la variante recomendada emplea un ResEnc L (U-Net 3D con bloques residuales y mayor capacidad) con parche de 112 x 224 x 256 vóxeles a 0,3 mm isotrópico, 102 M de parámetros y entrenamiento con `fold_all` (los cinco folds agregados). La variante U-Net por defecto usa parche 80 x 160 x 160 y 31 M de parámetros; la ResEnc M comparte los 102 M con un parche menor.

El entrenamiento se realizó sobre los 480 volúmenes de entrenamiento de ToothFairy2: 417 del set A ("P", campo de visión menor) y 63 del set B ("F", campo de visión mayor). Los datos se convirtieron de la release oficial en MHA a NIfTI eliminando los IDs FDI no usados para que las etiquetas quedasen consecutivas de 0 a 42. El trainer `onlyMirror01_DASegOrd0` aplica data augmentation con espejo en los ejes 0 y 1 y una estrategia de orden de canales/etiquetas específica. No se documenta en la información disponible el número de épocas, la composición exacta del dataset ni el uso de técnicas de regularización adicionales.

## Capacidades

- Segmentación semántica 3D multiestructura de CBCT maxilofacial en 42 clases (0 = fondo, 1-42 = estructuras).
- Delimitación individual de los 32 dientes con nomenclatura anatómica completa (incisivos, caninos, premolares y molares superiores e inferiores, incluidas muelas del juicio).
- Segmentación de estructuras óseas y de partes blandas: mandíbula inferior, maxilar superior, canales alveolares inferiores izquierdo y derecho, senos maxilares izquierdo y derecho y faringe.
- Detección y segmentación de restauraciones y dispositivos: puentes, coronas e implantes.
- Procesado a resolución isotrópica de 0,3 mm con reescalado automático de la imagen de entrada a la spacing de entrenamiento y escritura de la segmentación en la geometría original.
- Test-time mirroring opcional (`--tta`) en los ejes 0 y 1, con mejora leve de resultados a costa de hasta 8 veces más tiempo de inferencia.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo: es un modelo puramente de visión por imagen médica.

## Casos de uso

- Planificación de implantes dentales: el modelo segmenta el implante existente, la mandíbula y el canal alveolar inferior, lo que permite medir distancias al nervio y evaluar la disponibilidad ósea antes de la cirugía.
- Odontología digital y diseño de prótesis: la segmentación individual de los 32 dientes y de coronas y puentes sirve como base para modelos CAD/CAM de prótesis y férulas.
- Análisis ortodóncico automatizado: la identificación diente a diente con nomenclatura anatómica permite calcular posiciones, angulaciones y apiñamientos sin anotación manual.
- Cirugía maxilofacial y planificación de extracciones: la delimitación de muelas del juicio y su relación con el canal alveolar inferior facilita la evaluación preoperatoria del riesgo nervioso.
- Investigación en imagen médica: el modelo actúa como etiquetador automático de grandes cohortes de CBCT para estudios epidemiológicos o de aprendizaje profundo, reduciendo el coste de anotación.
- Control de calidad y auditoría de datasets: al segmentar 42 clases de forma reproducible, permite detectar volúmenes mal anotados o con campo de visión insuficiente (por ejemplo, ausencia de senos maxilares en los casos P).
- Integración en PACS o visores clínicos: la API de Python (`nnunetv2.hub.load`) y la CLI (`nnUNetv2_hub predict`) permiten insertar la segmentación en un pipeline hospitalario que reciba NIfTI y devuelva la máscara en la geometría original.

## Benchmarks y rendimiento

La model card proporciona resultados de validación cruzada (CV Dice) de nnU-Net, pero el texto disponible se corta antes de mostrar la tabla numérica. No se han publicado en la información disponible los valores concretos de CV Dice por etiqueta ni comparaciones con otros modelos.

Advertencia del autor: la CV Dice de nnU-Net no es comparable con la métrica oficial de la challenge ToothFairy2. La CV Dice excluye los casos en que la etiqueta está ausente en referencia y predicción, y penaliza con 0 una predicción de etiqueta ausente en referencia; la métrica de la challenge asigna Dice 1 a esos casos. Muchas etiquetas están ausentes en la mayoría de los casos (senos maxilares y maxilar superior quedan fuera del campo de visión de la mayoría de los casos P), por lo que las cifras difieren notablemente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con parche de 112 x 224 x 256 vóxeles y 102 M de parámetros, se estima un consumo en el rango de 8-16 GB para la variante ResEnc L en precisión completa; la variante U-Net de 31 M con parche 80 x 160 x 160 debería requerir menos.
- GPU recomendadas: GPU con al menos 16 GB de VRAM para ResEnc L (A100, H100, RTX 4090, RTX A6000). La variante U-Net de 31 M es la opción más ligera para GPUs consumer de 8-12 GB.
- Cabe en GPU consumer: previsiblemente sí en RTX 3090/4090 (24 GB) para todas las variantes; en GPUs de 8-12 GB conviene usar la variante U-Net por defecto.
- Opciones de despliegue: nnU-Net v2 Hub (`nnUNetv2_hub predict toothfairy2 -i image.nii.gz -o seg.nii.gz`), API Python `nnunetv2.hub.load('toothfairy2')`, y despliegue manual con los checkpoints de nnU-Net v2. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput: no disponibles. El autor indica que `--tta` (test-time mirroring) es hasta 8 veces más lento que la inferencia sin TTA.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia cualitativa de la categoría (segmentación dental y maxilofacial en CBCT), los modelos comparables serían las soluciones participantes en ToothFairy2 (MICCAI 2024) y otros segmentadores dentales basados en nnU-Net o en arquitecturas tipo Swin UNETR, pero no se dispone de sus cifras para una comparación rigurosa.

| Modelo | Parametros | Contexto / parche | Licencia | Disponibilidad |
|---|---|---|---|---|
| nnUNet_toothfairy2 (ResEnc L) | 102 M | 112 x 224 x 256 vóxeles a 0,3 mm | CC-BY-SA-4.0 | Hugging Face (nnU-Net Hub) |
| nnUNet_toothfairy2 (U-Net) | 31 M | 80 x 160 x 160 vóxeles a 0,3 mm | CC-BY-SA-4.0 | Hugging Face (nnU-Net Hub) |
| Otros segmentadores ToothFairy2 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos de dominio: entrenado únicamente con CBCT de 0,3 mm isotrópico y escalado en HU; el rendimiento puede degradarse con otras modalidades (TC multidetector, TAC de haz fan) o resoluciones distintas.
- Campo de visión: los casos del set A ("P") tienen un campo de visión menor que excluye senos maxilares y maxilar superior en la mayoría de los casos; el modelo puede no segmentar correctamente estas estructuras cuando no están presentes en la imagen.
- Riesgo de alucinación: como todo segmentador, puede predecir etiquetas ausentes en la referencia (la CV Dice lo penaliza con 0), especialmente en estructuras pequeñas o poco representadas.
- Métrica: la CV Dice publicada no es directamente comparable con la métrica oficial de la challenge ToothFairy2; no debe usarse para comparar con resultados de la competición.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obliga a compartir obras derivadas bajo la misma licencia; revisar implicaciones en productos propietarios.
- Uso clínico: no se documenta validación regulatoria ni certificación como dispositivo médico; cualquier uso clínico requiere validación local y supervisión profesional.
- Coste computacional: la variante ResEnc L con TTA puede ser hasta 8 veces más lenta; en entornos con requisitos de latencia conviene evaluar la variante U-Net de 31 M.
- Idiomas: no aplica; el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_toothfairy2
- Paper de referencia (arXiv:2411.17213): https://arxiv.org/abs/2411.17213
- nnU-Net v2 (repositorio): no disponible en la información proporcionada
- ToothFairy2 challenge (MICCAI 2024): no disponible en la información proporcionada
