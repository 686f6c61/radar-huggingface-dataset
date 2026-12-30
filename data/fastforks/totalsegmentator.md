# fastforks/totalsegmentator

## Resumen

TotalSegmentator (fastforks) es un paquete de segmentación 3D automática de tomografías computarizadas (CT) que etiqueta 117 estructuras anatómicas —órganos, huesos, músculos y vasos— a partir de un volumen CT en unidades Hounsfield. El modelo original lo desarrollan Wasserthal et al. (Radiology: AI, 2023) sobre nnU-Net v2, y esta entrada de Hugging Face es una model card de integración mantenida por el proyecto fastforks, que no aloja pesos propios sino que descarga los del autor y los verifica mediante SHA-256.

La relevancia práctica de esta ficha radica en que ofrece un envoltorio reproducible para ejecutar TotalSegmentator fuera del entorno original de nnU-Net, con dos backends (`portable` y `kernels`) y variantes que cubren distintos compromisos entre resolución y velocidad: `total` (fusión de cinco redes parciales a 1,5 mm), `total-3mm` (red única rápida a 3 mm), `v3` (1,5/3/6 mm), `v3-small`, `v3-total-single` (red única a 1,5 mm, conjunto de datos 839) y un modelo de codificador nnFoundation para CT y MRI. El proyecto se marca como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2 con U-Net 3D; variante de codificador nnFoundation |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada volumétrica 3D `[D, H, W]` en unidades Hounsfield) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pth` sin cuantizar) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | `other` / `mixed-see-variant-table`: licencia por variante con uso comercial restringido según tabla |
| Formato de pesos | PyTorch `.pth` más `plans.json` y `dataset.json` de nnU-Net v2 |

## Arquitectura y entrenamiento

TotalSegmentator se construye sobre nnU-Net v2, una arquitectura de U-Net 3D completamente convolucional con entrenamiento auto-configurado de preprocesamiento (reorientación, reescalado de espaciado, normalización por percentiles) y parcheado 3D. La variante `total` es una fusión de cinco redes parciales entrenadas a una resolución isotrópica de 1,5 mm (datasets 291 a 295: órganos, vértebras, cardiaco, músculos y costillas), mientras que `total-3mm` es una única red a 3 mm pensada para inferencia rápida. La versión 3 incorpora la variante `v3-total-single` (conjunto de datos 839) a 1,5 mm, que TotalSegmentator 3.1 usa por defecto, y cambia la taxonomía: etiqueta L6 por separado e incluye S1 en el sacro.

Los datos de entrenamiento provienen de conjuntos CT con etiquetado experto y volúmenes de partición por región anatómica (part1 a part5 en la versión 2), con tamaños de miles de sujetos por partición. No se documentan en la información disponible el número total de tokens (no aplica) ni detalles de refinamiento por RLHF/DPO (no aplica a un modelo de segmentación). El modelo de codificador nnFoundation acepta CT o MRI y devuelve mapas de características del codificador.

## Capacidades

- Segmentación volumétrica de 117 estructuras anatómicas en CT: órganos (hígado, bazo, riñón, páncreas, etc.), vértebras, huesos de la pelvis, músculos y vasos principales.
- Salida de un volumen de etiquetas enteras `[D, H, W]` sobre la rejilla de entrada, con 0 reservado para fondo, y nombres de etiquetas.
- Lectura de NIfTI con espaciado de vóxel mediante `volume.read_nifti`, preservando unidades Hounsfield.
- Variantes de resolución intercambiables: 1,5 mm, 3 mm y 6 mm, con opciones single-network y multi-network.
- Taxonomía v3 con L6 separado e S1 dentro del sacro.
- Codificador de características para CT y MRI (nnFoundation) orientado a tareas downstream.
- Ejecución en GPU CUDA mediante PyTorch, con dos backends: `portable` y `kernels`.
- No soporta generación de texto, tool calling, agentes ni visión 2D clásica; es un modelo de imagen-segmentation.

## Casos de uso

- **Planificación quirúrgica preoperatoria:** segmentar órganos, huesos y vasos de un CT abdominal o torácico para obtener volúmenes y superficies de referencia; la salida sobre la rejilla original de 1,5 mm permite superponer los contornos en el planificador sin remuestreo adicional.
- **Dosimetría en radioterapia:** cuantificar el volumen de órganos de riesgo (pulmón, hígado, riñón, corazón) a partir de la masa y la densidad derivada de las unidades Hounsfield, usando `total` para mayor precisión y `total-3mm` para simulaciones rápidas.
- **Curaduría de datasets de imagen médica:** etiquetar de forma automática cientos de estudios CT para generar máscaras de órganos o vértebras que sirvan como preanotación supervisada, reduciendo el coste de anotación manual.
- **Medición de composición corporal:** cuantificar músculo esquelético, grasa y hueso en estudios de oncología o sarcopenia usando las variantes de músculos y costillas, con la red `total-3mm` para estudios de gran cohorte.
- **Investigación en biomarcadores volumétricos:** extraer volúmenes de estructura por paciente y correlacionarlos con variables clínicas o de pronóstico, dado que la salida es una etiqueta discreta por vóxel y se puede agregar directamente a nivel de órgano.
- **Extracción de características para modelos downstream:** usar el codificador nnFoundation para obtener mapas de características de CT o MRI y alimentar clasificadores o modelos de registro, evitando reentrenar un backbone desde cero.
- **Automatización de pipelines de imagen en PACS:** integrar la descarga verificada de pesos del autor y la ejecución CUDA en un servicio que procese estudios entrantes y devuelva la máscara junto al fichero de nombres de etiquetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card cita la publicación original (Wasserthal et al., Radiology: AI 2023) como aval metodológico, pero no incluye cifras de Dice ni comparativas numéricas en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; en la práctica depende del tamaño de parche de nnU-Net v2 (1,5 mm frente a 3 mm) y del volumen de entrada.
- GPU recomendadas: no disponible de forma explícita; el proyecto asume PyTorch con CUDA y se ha validado en CUDA según tags. La ejecución puede funcionar en GPU consumer con memoria suficiente, aunque el tamaño exacto de memoria necesaria no está documentado.
- Cabe en GPU consumer: no disponible la cifra de VRAM mínima; hay que consultar los planes de nnU-Net descargados (`plans.json`) para fijar el parche y la memoria esperada.
- Opciones de despliegue: runtime `fastforks` con backends `portable` y `kernels`; pesos servidos por el propio proyecto fastforks desde las releases del autor (github.com/wasserth/TotalSegmentator) con verificación SHA-256. No se documenta integración con vLLM, llama.cpp ni Ollama (no aplica a segmentación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / relación | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TotalSegmentator (esta ficha) | no disponible | 117 estructuras en CT; variantes 1,5/3/6 mm | no disponible | `other`, mixta por variante | Hugging Face (card) + releases del autor |
| nnU-Net v2 (genérico) | no disponible | depende de la tarea y del dataset | no disponible | Apache 2.0 (código) / uso de pesos según autor | GitHub y PyPI |
| SynthSeg (FreeSurfer) | no disponible | segmentación de RM cerebral, no CT | no disponible | licencia propia | FreeSurfer y Hugging Face |
| TotalSegmentator original (wasserth) | no disponible | mismas 117 estructuras y variantes | no disponible | mixta por variante | GitHub con releases |

La comparativa se limita a lo documentado: no hay datos de parámetros ni de rendimiento en esta ficha.

## Limitaciones y advertencias

- Este repositorio es solo una model card: no contiene pesos. La inferencia requiere descargar los archivos del autor y verificar su SHA-256; sin esa verificación no hay garantía de integridad.
- Licencia `other` con tabla por variante: el uso comercial depende de cada variante y debe comprobarse en el enlace a la licencia del proyecto original antes de desplegar en producción.
- El proyecto se etiqueta como `experimental`; no hay promesas de estabilidad de API ni de soporte.
- No se han publicado cifras de Dice ni comparativas en la ficha; cualquier afirmación de precisión debe remitirse a la publicación original.
- La cuantificación de órganos y la dosimetría son tareas de apoyo; la ficha no documenta validación clínica regulatoria y no debe usarse como dispositivo médico sin los ensayos y certificaciones correspondientes.
- Cambios de taxonomía entre versiones (v2 y v3; en v3 L6 pasa a etiqueta propia y S1 se asigna al sacro) pueden romper mapas de etiquetas existentes si se migra sin revalidar.
- No hay idiomas ni funcionalidades de texto: la ficha no tiene sentido para tareas de lenguaje, y los campos de contexto e idiomas figuran como no disponibles o no aplicables.
- No se documenta el tamaño de parche ni la VRAM mínima, por lo que el despliegue en GPU consumer debe medirse empíricamente con la variante seleccionada.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/totalsegmentator
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernel libraries (backend kernels): https://huggingface.co/fastforks/kernel-libs
- Repositorio original: https://github.com/wasserth/TotalSegmentator
- Licencia original: https://github.com/wasserth/TotalSegmentator/blob/184fa4765456492b2ab81a981cc387465906b003/LICENSE
- Pesos v2 (releases): https://github.com/wasserth/TotalSegmentator/releases/download/v2.0.0-weights/
- Publicación: Wasserthal et al., Radiology: Artificial Intelligence, 2023 (referencia citada en la model card; sin DOI en la información disponible)
