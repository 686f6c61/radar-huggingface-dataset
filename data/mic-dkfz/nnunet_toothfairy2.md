# MIC-DKFZ/nnUNet_toothfairy2

## Resumen

nnUNet_toothfairy2 es un paquete de modelos de segmentación 3D publicados por MIC-DKFZ (División de Imagen Médica Computacional del DKFZ alemán) en el hub de nnU-Net v2. Se entrenó sobre las 480 volúmenes de entrenamiento del reto ToothFairy2 (MICCAI 2024, Universidad de Módena y Reggio Emilia), compuestos por tomografías de haz cónico (CBCT) maxilofacial con resolución isotrópica de 0,3 mm y valores en unidades Hounsfield.

El modelo resuelve la segmentación automática en 42 clases: mandíbula y maxilar superior, canales alveolares inferiores izquierdo y derecho, senos maxilares, faringe, puentes, coronas, implantes y los 32 dientes codificados por pieza dental. Es relevante porque cubre de golpe estructuras dentales individuales y rehabilitaciones protésicas, algo que los modelos dentales anteriores no ofrecían en un único checkpoint.

Técnicamente se trata de tres variantes 3D full-res de nnU-Net (U-Net estándar y ResEncUNet en tamaños M y L) con 31 M y 102 M de parámetros respectivamente. La inferencia se realiza en parches de 80×160×160 o 112×224×256 vóxeles y la predicción se devuelve en la geometría del volumen de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D / ResEncUNet (nnU-Net v2, 3d_fullres) |
| Parametros totales | 31 M (variante nnUNetPlans) / 102 M (variantes ResEnc M y L) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de parche de 80×160×160 o 112×224×256 vóxeles con spacing de 0,3×0,3×0,3 mm |
| Tipos de cuantizacion | No disponible (pesos de red neuronal entrenados en precisión estándar, sin cuantizaciones publicadas) |
| Idiomas soportados | No aplica (modelo de imagen médica; etiquetas en inglés) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | Pesos nativos nnU-Net (checkpoint .pth) dentro del repo; entrada y salida en NIfTI (.nii.gz) |

## Arquitectura y entrenamiento

Las tres variantes son encoder-decoder convolucionales 3D tipo U-Net dentro del framework nnU-Net v2. `nnUNetTrainer_onlyMirror01_DASegOrd0__nnUNetPlans__3d_fullres` usa la U-Net 3D por defecto con 31 M de parámetros y parches de 80×160×160 a 0,3 mm isotrópicos. Las variantes de mayor capacidad emplean convoluciones residuales (ResEnc): ResEnc M con parches de 80×160×160 y ResEnc L con parches de 112×224×256, ambas con 102 M de parámetros. El modelo principal del repositorio es el ResEnc L entrenado con fold_all (todos los volúmenes de entrenamiento), y las demás variantes se incluyen para comparación.

El entrenamiento se realizó sobre los 480 volúmenes de entrenamiento del dataset Dataset119_ToothFairy2_All: 417 del conjunto A ("P") y 63 del conjunto B ("F") con mayor campo de visión. Los datos provienen del lanzamiento oficial en MHA y se convirtieron a NIfTI eliminando los IDs de etiqueta basados en FDI no utilizados para que las etiquetas sean consecutivas entre 0 y 42. El data augmentation incluye mirroring en los ejes 0 y 1 (`onlyMirror01`), y las variantes admiten test-time mirroring con `--tta` sobre los mismos ejes. Se usa `DASegOrd0` para el orden de etiquetas en el entrenamiento con deep supervision.

## Capacidades

- Segmentación semántica 3D de CBCT maxilofacial en 42 etiquetas: hueso mandibular y maxilar, canales alveolares izquierdo y derecho, senos maxilares izquierdo y derecho, faringe, puentes, coronas, implantes y los 32 dientes individuales.
- Segmentación pieza a pieza de dientes superiores e inferiores en las cuatro cuadrantes, desde incisivo central hasta tercer molar.
- Detección simultánea de estructuras anatómicas y rehabilitaciones protésicas (bridge, crown, implant).
- Uso directo sobre NIfTI (.nii.gz) mediante la API de hub de nnU-Net v2 (`nnunetv2.hub`).
- Inferencia con test-time mirroring opcional (`--tta`) para mejorar ligeramente el resultado a costa de hasta 8× más tiempo.
- Re-muestreo automático a 0,3 mm isotrópico y devolución de la segmentación en la geometría original del volumen.
- No dispone de tool calling, capacidad de agentes, visión general ni multilingüismo; es un modelo específico de segmentación de imagen.

## Casos de uso

- Planificación de rehabilitación oral con implantes: el modelo segmenta individualmente el hueso maxilar y mandibular, los senos maxilares y los canales alveolares inferiores, de modo que el clínico puede medir altura y anchura ósea disponible y evaluar el riesgo de perforación del seno antes de colocar un implante.
- Cirugía maxilofacial y traumatología: identificación automática de faringe, huesos y piezas dentales en CBCT permite construir modelos de planificación quirúrgica y guías de corte sin segmentación manual de 42 estructuras.
- Ortopedia dentofacial: la segmentación individual de los 32 dientes permite extraer la posición y orientación de cada pieza, útil para analizar apiñamiento, apoyo de terceros molares y proximidad al canal alveolar.
- Control de calidad de material protésico: el modelo detecta automáticamente puentes, coronas e implantes presentes en el CBCT, lo que permite inventariar rehabilitaciones y comparar con el informe clínico.
- Investigación epidemiológica en imagen dental: con 480 volúmenes de entrenamiento y etiquetas homogéneas, sirve como etiquetador precursor para cohortes grandes de CBCT donde no haya segmentación manual disponible.
- Automatización de pipelines de imagen médica: mediante `nnunetv2_hub predict toothfairy2 -i image.nii.gz -o seg.nii.gz` se puede encadenar la segmentación con análisis volumétrico en Python para estudios de seguimiento longitudinal.
- Docencia y evaluación de algoritmos: la colección de variantes (U-Net estándar, ResEnc M y ResEnc L) permite comparar arquitecturas bajo el mismo dataset y la misma métrica de validación cruzada.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible más allá de los resultados de validación cruzada que se describen cualitativamente en la model card. La card indica que la CV Dice de nnU-Net difiere de la métrica del reto ToothFairy2 (que puntúa como Dice 1 una etiqueta ausente tanto en la referencia como en la predicción) y que las etiquetas pequeñas y raras —puentes, coronas e implantes— quedan penalizadas por falsos positivos en la CV Dice. No se proporcionan cifras concretas por etiqueta ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo pesa 3,2 GB e incluye pesos de las variantes. Para una ResEnc L 3D con parches de 112×224×256 y 102 M de parámetros se espera una necesidad significativa, aunque no se indica tasa de memory footprint exacta.
- GPUs recomendadas: no disponible. Por el tamaño de parche y los 102 M de parámetros, se espera que las variantes ResEnc L requieran GPU con al menos 16-24 GB de VRAM para ejecución en 3d_fullres sin subdivisiones adicionales.
- Cabe en GPU de consumo: no confirmado por el autor; las variantes de 31 M (nnUNetPlans) y ResEnc M con parches de 80×160×160 son las candidatas más razonables para GPU de consumo con 12-24 GB.
- Opciones de despliegue: `nnunetv2_hub` (CLI y API de Python) es la vía oficial documentada; también es posible usar el entorno de nnU-Net v2 instalandolo con los planes y checkpoints del repo.
- Latencia y throughput: no disponibles; la única referencia temporal es que `--tta` (test-time mirroring) puede ser hasta 8× más lento que la inferencia sin TTA.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros modelos en la información disponible. Los modelos candidatos de la misma categoría (segmentadores dentales 3D como ToothSeg, modelos de la familia nnU-Net entrenados en otros datasets de CBCT) no aparecen referenciados en la card con cifras comparables.

| Modelo | Parametros | Contexto / parche | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_toothfairy2 (ResEnc L) | 102 M | Parche 112×224×256 a 0,3 mm | CV Dice sin cifras publicadas en la card | CC-BY-SA-4.0 | Hugging Face, nnU-Net hub |
| nnUNet_toothfairy2 (U-Net) | 31 M | Parche 80×160×160 a 0,3 mm | No disponible | CC-BY-SA-4.0 | Hugging Face, nnU-Net hub |
| Otros segmentadores dentales 3D | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgo conocido: los volúmenes provienen de dos conjuntos con distribución desigual (417 del conjunto A y 63 del conjunto B con mayor campo de visión); el modelo puede comportarse peor en volúmenes fuera de la distribución del CBCT de entrenamiento.
- Riesgo de alucinación: no procede en el sentido de generación de texto, pero sí hay riesgo de falsos positivos en etiquetas raras (puentes, coronas, implantes), que la métrica de validación cruzada penaliza como Dice 0.
- La métrica CV Dice de nnU-Net no es comparable con la métrica oficial del reto ToothFairy2; no se deben equiparar los números entre ambas evaluaciones.
- El modelo solo recibe un canal (CT) y solo procesa NIfTI con extensión .nii.gz; no espera TC con contraste ni otras modalidades.
- Las etiquetas están en inglés y el espacio de etiquetas es cerrado (0-42); no segmenta estructuras fuera de esa lista.
- Restricciones de licencia: CC-BY-SA-4.0 exige atribución y que las obras derivadas se licencien igual, lo que puede condicionar el uso comercial si se reconstruye o modifica el modelo.
- En producción con `--tta` conviene presupuestar hasta 8× de tiempo adicional; sin TTA los resultados son ligeramente peores.
- No se han publicado cifras de VRAM ni de latencia, por lo que la planificación de despliegue debe hacerse con pruebas propias en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_toothfairy2
- Paper de referencia (arXiv:2411.17213): https://arxiv.org/abs/2411.17213
- Repositorio de nnU-Net v2: https://github.com/MIC-DKFZ/nnUNet
