# MIC-DKFZ/nnUNet_totalsegmentator-ct

## Resumen
nnUNet_totalsegmentator-ct es un modelo de segmentación volumétrica de CT médica desarrollado por MIC-DKFZ (División de Imágenes Médicas Computacionales del Centro Alemán de Investigación del Cáncer, DKFZ). Implementa la arquitectura nnU-Net v2 con el trainer `nnUNetTrainer__nnUNetPlans_torchres__3d_fullres`, un planificador ResEnc L (6 etapas, entre 32 y 320 características, bloques residuales 1-3-4-6-6-6) con parches de 192×192×192 vóxeles a espaciado isotrópico de 1,5 mm. El modelo tiene 102 millones de parámetros y segmenta 117 estructuras anatómicas (órganos, huesos, músculos y vasos) en una única pasada 3D.

Se trata de los pesos del modelo único que TotalSegmentator v3 utiliza para su tarea `total`, entrenado sobre el split oficial de 1.830 casos del dataset público TotalSegmentator v3.0.0 del University Hospital Basel, con 109 casos de test reservados. Es relevante porque ofrece en un solo checkpoints una segmentación multiestructura muy amplia con un modelo abierto (CC-BY-4.0), reemplazando el enfoque anterior de un modelo por estructura y facilitando el despliegue reproducible vía la librería `nnunetv2.hub`. Actualmente el autor lo marca como versión preliminar, pendiente de sustitución por una versión más reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, red 3D ResEnc L (encoder ResEnc, 6 etapas, 1-3-4-6-6-6 bloques residuales, 32-320 features) |
| Parametros totales | 102 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (segmentación de imagen; parche de entrada 192×192×192 vóxeles a 1,5 mm isotrópicos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada de imagen: CT en formato NIfTI) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repo con librería `nnunet`, tamaño 0,2 GB; entrada/salida `.nii.gz`) |

## Arquitectura y entrenamiento
El modelo sigue la metodología nnU-Net v2 con el trainer `nnUNetTrainer__nnUNetPlans_torchres__3d_fullres`, empleando un plan personalizado (`nnUNetPlans_torchres`, planificador `nnUNetPlanner_torchres`) con batch size 2 y red ResEnc L de 6 etapas, entre 32 y 320 características y bloques residuales con recurrencias 1-3-4-6-6-6. El preprocesado y postprocesado usan el remuestreo `resample_torch_fornnunet` (sin remuestreo separado en el eje z), con parches de 192×192×192 vóxeles a espaciado isotrópico de 1,5 mm. La segmentación se devuelve en la geometría original de la imagen de entrada y no se aplica mirroring en tiempo de inferencia. El entrenamiento se realizó con la configuración `fold_all` sobre los 1.830 casos de train del split oficial del dataset TotalSegmentator v3.0.0 (University Hospital Basel), con 109 casos de test retenidos. No se detalla en la información disponible el número exacto de iteraciones, estrategia de augmentation ni si se empleó alguna pérdida especial más allá de la estándar de nnU-Net.

## Capacidades
- Segmentación 3D de 117 estructuras anatómicas en CT (órganos, huesos, músculos y vasos sanguíneos).
- Clasificación multi-etiqueta por vóxel (etiquetas de 0 a 116, con fondo en 0).
- Detección y delineación de estructuras óseas segmentadas individualmente por vértebra (C1-C7, T1-T12, L1-L6, sacro) y huesos largos (húmero, fémur, escápula, clavícula, cadera).
- Segmentación vascular de grandes vasos (aorta, vena cava superior e inferior, venas pulmonares, arterias iliacas, carótidas, subclavias, tronco braquiocefálico, vena porta, vena esplénica).
- Segmentación de órganos torácicos y abdominales con subdivisión pulmonar por lóbulos.
- Segmentación muscular (glúteos mayor y medio, izquierda y derecha).
- Identificación de quistes renales izquierdo y derecho.
- Entrada NIfTI (`.nii.gz`) de canal único (CT); salida NIfTI con valores de etiqueta.
- No dispone de tool calling ni razonamiento multi-paso: es un modelo unimodal de visión médica 3D.
- Capacidad multilingüe: no aplica (no procesa texto).

## Casos de uso
- Planificación quirúrgica automatizada: el modelo entrega en una sola inferencia una segmentación volumétrica de 117 estructuras, lo que permite generar modelos anatómicos 3D para simulación preoperatoria en cirugía abdominal, torácica u ortopédica.
- Radioterapia: segmentación automática de órganos de riesgo (OARs) como pulmones, hígado, riñones, médula espinal, corazón y vejiga a partir de la CT de planificación, reduciendo el tiempo de delineación manual.
- Análisis cuantitativo de composición corporal: gracias a la segmentación de músculos glúteos, vértebras y huesos largos, permite estudios de sarcopenia, osteoporosis y densidad muscular en cohortes clínicas.
- Reconstrucción y registro de imagen multimodal: al disponer de etiquetas densas por estructura, se puede usar como base para registro rígido o deformable entre CT y otras modalidades (RM, PET).
- Investigación en imágenes médicas: como baseline reproducible para entrenar o evaluar modelos de segmentación parcial (aprender a predecir un subconjunto de etiquetas), dado que el checkpoint segmenta las 117 estructuras.
- Educación médica y anatomía: generación de atlas anatómicos 3D anotados a partir de CT públicas para docencia y visualización interactiva.
- Integración en pipelines de cribado: con inferencia a parches de 192³ a 1,5 mm, se puede ejecutar en servidores con GPU de gama media para análisis retrospectivos de grandes bases de datos de CT.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card muestra únicamente una ilustración cualitativa de un caso de test del split oficial (`s0994`) con imagen, referencia y predicción, pero no presenta métricas cuantitativas (Dice, HD95, etc.).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explícitamente; por el tamaño del modelo (102 M de parámetros) y los parches de 192³ vóxeles, se anticipa una demanda moderada (del orden de varios GB por inferencia). Confirmar con pruebas propias, ya que la información disponible no proporciona cifras.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU consumer: no disponible; el tamaño de 102 M de parámetros sugiere que una GPU consumer de gama alta podría ejecutar la inferencia, pero no hay confirmación en la model card.
- Opciones de despliegue: `nnunetv2.hub` con el comando `nnUNetv2_hub predict totalsegmentator-ct -i image.nii.gz -o seg.nii.gz` y la API Python `from nnunetv2.hub import load; model = load('totalsegmentator-ct'); seg = model.predict('image.nii.gz')`. También puede referenciarse directamente el repo con el identificador `MIC-DKFZ/nnUNet_totalsegmentator-ct`. El repositorio ocupa 0,2 GB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Estructuras / tarea | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_totalsegmentator-ct (este) | 102 M | 117 estructuras en CT | CT | CC-BY-4.0 | Hugging Face (repo `MIC-DKFZ/nnUNet_totalsegmentator-ct`) |
| TotalSegmentator v2 (versiones previas) | no disponible | conjuntos de tareas individuales (por grupos de estructuras) | CT y MR | no disponible en la información | Repositorio GitHub `wasserth/TotalSegmentator` |
| TotalSegmentator v3 (tarea `total` vía hub) | no disponible | 117 estructuras en CT | CT | no disponible en la información | Referenciado en la model card como la versión operativa del modelo |

La model card indica que este repositorio contiene los mismos pesos que usa TotalSegmentator v3 en su tarea `total`, por lo que la comparación más directa es con el propio TotalSegmentator v2 (enfoque anterior, dividido en tareas por grupo anatómico). No se dispone de datos cuantitativos de parámetros, métricas ni licencia del resto de variantes en la información proporcionada.

## Limitaciones y advertencias
- El autor indica explícitamente que es un modelo preliminar, que será reemplazado por una versión más reciente: no debe tratarse como versión estable para producción sin comprobar actualizaciones.
- Solo acepta CT de canal único; no se ha entrenado para RM, PET ni otras modalidades.
- El modelo segmenta 117 estructuras, pero no se informa de errores por estructura; en estructuras pequeñas o poco contrastadas (por ejemplo, vasos finos o quistes renales) el riesgo de fallo es mayor aunque no cuantificado.
- Espaciado de trabajo fijado en 1,5 mm isotrópico y parche de 192³: imágenes con resolución o campo de visión muy diferentes pueden requerir precauciones en el remuestreo.
- No se informa de sesgos ni de evaluación específica por subgrupos de población; el entrenamiento proviene de un único dataset público (University Hospital Basel), lo que puede introducir sesgo de dominio.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero se recomienda revisar los términos completos y la atribución al dataset y al modelo.
- El nombre de etiqueta en `dataset.json` puede diferir del nombre mostrado (por ejemplo, `clavicula_left` frente a `clavicle left`), lo que exige mapear correctamente los índices en producción.
- No se reportan métricas de rendimiento ni validación clínica en la información proporcionada; cualquier uso clínico debería validarse de forma independiente y bajo supervisión profesional.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_totalsegmentator-ct
- TotalSegmentator (herramienta completa y tareas adicionales): https://github.com/wasserth/TotalSegmentator
- Dataset TotalSegmentator CT v3.0.0 (University Hospital Basel, CC-BY-4.0): no disponible una URL directa en la información proporcionada
- Artículo de referencia: arXiv:2611.27630 (identificador indicado en las etiquetas del modelo)
- Imagen de ejemplo de test: `preview.png` en el repositorio
