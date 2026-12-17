# MIC-DKFZ/nnUNet_totalsegmentator-ct

## Resumen

nnUNet_totalsegmentator-ct es un modelo de segmentación semántica de imagen médica publicado por MIC-DKFZ (División de Imagen Médica Computacional del Centro Alemán de Investigación Oncológica, DKFZ). Consiste en una red convolucional 3D de la familia nnU-Net (variante ResEnc L) que segmenta 117 estructuras anatómicas —órganos, huesos, músculos y vasos— sobre volúmenes de tomografía computarizada (CT). Es la red individual que emplea TotalSegmentator v3.0.0 para su tarea `total`.

El modelo se entrenó sobre el conjunto público TotalSegmentator v3.0.0 del Hospital Universitario de Basilea, con 1830 casos de entrenamiento y 109 de test reservados. Se distribuye con la librería `nnunet` en formato de pesos nnU-Net (repo de 0,2 GB) y licencia CC-BY-4.0, lo que permite uso comercial con atribución. Su relevancia radica en que ofrece una segmentación multiestructura de cuerpo completo directamente consumible mediante la API de `nnunetv2.hub`, sin necesidad de montar el pipeline completo de TotalSegmentator.

La model card lo etiqueta explícitamente como modelo preliminar, pendiente de sustitución por una versión más reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 3D tipo nnU-Net, variante ResEnc L (6 etapas, 32-320 canales, bloques residuales 1-3-4-6-6-6) |
| Parametros totales | 102 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen; entrada en parches de 192 x 192 x 192 vóxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada de imagen, sin texto) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pesos nnU-Net (repositorio de 0,2 GB, librería `nnunet`) |
| Espaciado planificado | 1,5 x 1,5 x 1,5 mm isotrópico |
| Entrada | 1 canal: CT en `.nii.gz` |
| Etiquetas de salida | 117 estructuras (valores 1-117; 0 = fondo) |
| Test-time mirroring | no |
| Entrenador / fold | `nnUNetTrainer__nnUNetPlans_torchres__3d_fullres`, fold_all |

## Arquitectura y entrenamiento

El modelo sigue el paradigma nnU-Net: un U-Net 3D con encoder ResEnc L de seis etapas y entre 32 y 320 características, con bloques residuales en proporción 1-3-4-6-6-6. Se usan planes personalizados (`nnUNetPlans_torchres`, planificador `nnUNetPlanner_torchres`, batch size 2) que fijan un parche de 192 x 192 x 192 vóxeles a 1,5 mm isotrópicos, en lugar de los valores por defecto de ResEnc L. El remuestreo de imágenes, segmentaciones y probabilidades predichas se realiza con el remuestreo torch de nnU-Net (`resample_torch_fornnunet`), sin remuestreo independiente del eje z.

El entrenamiento emplea los 1830 casos del split oficial de TotalSegmentator v3.0.0 (Hospital Universitario de Basilea), con 109 casos de test reservados. El modelo se entrenó con `fold_all` sobre el conjunto de entrenamiento completo. La salida se escribe en la geometría del volumen de entrada. No se documentan en la información disponible detalles sobre aumentos de datos, función de pérdida, número de épocas ni estrategia de validación más allá del split indicado.

## Capacidades

- Segmentación semántica 3D de cuerpo completo sobre CT, con 117 clases anatómicas.
- Cobertura de órganos (hígado, bazo, riñones, páncreas, corazón, pulmones por lóbulos, vejiga, próstata, tiroides, intestino, etc.).
- Cobertura de huesos: columna vertebral completa (C1-C7, T1-T12, L1-L6, sacro), húmeros, escápulas, clavículas, fémures, caderas.
- Cobertura de vasos: aorta, venas pulmonares, tronco braquiocefálico, arterias subclavias y carótidas, venas braquiocefálicas, cava superior e inferior, venas porta y esplénica, arterias y venas ilíacas.
- Cobertura de músculos: glúteos mayor, medio y menor, musculatura autóctona de la espalda, iliopsoas.
- Detección de quistes renales (clases 23 y 24).
- Inferencia sobre volúmenes NIfTI (`.nii.gz`) mediante CLI o API Python.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de texto o lenguaje natural: es un modelo puramente de visión por imagen médica.

## Casos de uso

- Segmentación automática de órganos en estudios de TC abdominal: el modelo etiqueta hígado, bazo, riñones, páncreas, vesícula y glándulas suprarrenales en una sola pasada, lo que permite calcular volúmenes y detectar asimetrías sin anotación manual.
- Planificación de radioterapia: la delimitación de órganos de riesgo (pulmones por lóbulos, médula espinal, corazón, esófago, vejiga, próstata) se obtiene automáticamente para contornear los volúmenes de tratamiento.
- Análisis cuantitativo de composición corporal: la segmentación de musculatura (glúteos, iliopsoas, musculatura autóctona) y huesos permite medir áreas y volúmenes musculares y óseos en estudios de sarcopenia u osteoporosis.
- Segmentación vascular para cirugía: la delimitación de aorta, cava, venas porta y esplénica, arterias ilíacas y carótidas sirve como base para reconstrucciones 3D y planificación preoperatoria.
- Detección y cuantificación de quistes renales: las clases específicas de quiste renal izquierdo y derecho permiten medir carga quística en enfermedad renal poliquística.
- Investigación poblacional y cohortes: al procesar grandes series de TC con `nnUNetv2_hub predict`, se pueden extraer fenotipos anatómicos (volúmenes de órganos, número de vértebras, etc.) para estudios epidemiológicos.
- Integración en pipelines clínicos de imagen: la API Python `load('totalsegmentator-ct').predict('image.nii.gz')` devuelve un array NumPy con las etiquetas, fácilmente integrable en DICOM/PACS o en flujos de posprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (Dice, HD95, etc.) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, una red 3D de 102 M de parámetros con parches de 192 x 192 x 192 vóxeles suele requerir del orden de 8-16 GB de VRAM en precisión completa, pero este dato no está confirmado por el autor.
- GPU recomendadas: no especificadas. Por tamaño y tipo de carga (CNN 3D con parches grandes), caben en GPUs de gama alta con suficiente memoria (A100, H100, RTX 4090, RTX A6000) y probablemente en GPUs de 16 GB o más; no hay confirmación oficial.
- Cabe en consumer GPU: no disponible de forma explícita; el modelo es de 102 M de parámetros y el repo pesa 0,2 GB, por lo que el cuello de botella es la memoria de activaciones durante la inferencia por parches, no el tamaño de los pesos.
- Opciones de despliegue: `nnUNetv2_hub predict totalsegmentator-ct -i image.nii.gz -o seg.nii.gz` (CLI) y `from nnunetv2.hub import load; model = load('totalsegmentator-ct'); seg = model.predict('image.nii.gz')` (API Python). También puede usarse a través del pipeline completo de TotalSegmentator (https://github.com/wasserth/TotalSegmentator).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_totalsegmentator-ct (este modelo) | 102 M | Parches 192 x 192 x 192 a 1,5 mm; 117 clases | No disponible | CC-BY-4.0 | Hugging Face (librería nnunet) |
| TotalSegmentator v3 (pipeline completo) | Incluye esta red y otras tareas | Múltiples tareas y resoluciones | No disponible | No disponible en la información | GitHub (wasserth/TotalSegmentator) |
| Otros modelos de segmentación CT de cuerpo completo | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a este modelo frente al pipeline TotalSegmentator del que forma parte, ya que la información proporcionada no incluye datos de alternativas concretas con parámetros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- Modelo preliminar: la propia model card indica que será sustituido por una versión más reciente; no debe considerarse una versión estable para producción clínica.
- Dominio restringido a CT: solo acepta un canal de tomografía computarizada en `.nii.gz`; no procesa RM, PET, texto ni otras modalidades.
- Sin métricas publicadas: no hay datos de Dice, HD95 ni validación externa en la información disponible, lo que impide evaluar su precisión de forma independiente.
- Riesgo de alucinación anatómica: como todo modelo de segmentación, puede asignar etiquetas a estructuras ausentes o mal delimitadas en volúmenes con artefactos, patología extensa o campos de visión parciales.
- Cobertura anatómica fija: las 117 clases están predefinidas; estructuras no incluidas en el dataset no se segmentan.
- Dependencia del remuestreo: el rendimiento depende de que la imagen se resamplee al espaciado planificado de 1,5 mm isotrópico; volúmenes con espaciados muy distintos pueden degradar el resultado.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribución al autor y al dataset TotalSegmentator; no es una licencia de dominio público.
- Sin soporte multilingüe ni de texto: no es aplicable a tareas de lenguaje natural, agentes o tool calling.
- Caveat de producción: al no haber métricas ni validación clínica publicada, cualquier uso en entorno asistencial requiere validación local y supervisión de un especialista.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_totalsegmentator-ct
- TotalSegmentator (herramienta completa): https://github.com/wasserth/TotalSegmentator
- Referencia arXiv indicada en los tags: arxiv:2611.27630 (no verificable en la información disponible)
- Dataset TotalSegmentator v3.0.0 (Hospital Universitario de Basilea): no disponible como enlace directo en la información proporcionada
