# MIC-DKFZ/nnUNet_tom500

## Resumen

nnUNet_tom500 es un modelo de segmentación de imagen médica publicado por el grupo MIC-DKFZ (División de Imagen Médica Computacional del Centro Alemán de Investigación del Cáncer) en el hub de Hugging Face. Se trata del modelo entrenado con el framework nnU-Net sobre el conjunto de datos TOM500, compuesto por resonancias magnéticas T2 ponderadas del área orbitaria de pacientes con enfermedad ocular tiroidea, procedentes del Shanghai Ninth People's Hospital. El modelo segmenta nueve estructuras orbitarias: cinco músculos extraoculares, nervio óptico, grasa orbitaria, glándula lagrimal y globo ocular.

La arquitectura subyacente es una U-Net 3D completamente convolucional configurada automáticamente por nnU-Net, con 44 millones de parámetros en la variante por defecto (`nnUNetTrainer__nnUNetPlans__3d_fullres`) y dos variantes con bloques residuales (ResEnc M y L) de 137 y 138 millones de parámetros. Se entrenó sobre los 400 casos oficiales de entrenamiento del dataset, con validación cruzada de 5 folds, y alcanza un Dice de validación cruzada de 0,9411 en la variante por defecto.

Es relevante porque ofrece un modelo listo para producción con licencia CC0-1.0 (tanto pesos como datos), sin restricciones de uso comercial, y una interfaz directa mediante `nnUNetv2.hub` que simplifica el despliegue en pipelines clínicos o de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net default); variantes ResEnc M y ResEnc L con bloques residuales |
| Parametros totales | 44 M (variante por defecto); 137 M (ResEnc M); 138 M (ResEnc L) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de segmentación, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | CC0-1.0 (pesos y datos de entrenamiento) |
| Formato de pesos | no disponible (repositorio nnU-Net de 3,9 GB; formato nativo de nnU-Net) |
| Modalidad de entrada | RM T2 ponderada, archivo `.nii.gz`, un canal (T2w) |
| Resolución de red | 3,85 x 0,3125 x 0,3125 mm |
| Tamano de parche | 16 x 256 x 384 voxeles (default); 20 x 384 x 512 (ResEnc L); 14 x 256 x 384 (ResEnc M) |
| Numero de etiquetas | 10 (fondo + 9 estructuras orbitarias) |
| Test-time mirroring | Ejes 0, 1, 2 (opcional con `--tta`, hasta 8x mas lento) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nnU-Net, un framework de segmentación biomédica auto-configurable basado en una U-Net 3D completamente convolucional. La variante por defecto emplea la configuración `nnUNetPlans` con 44 millones de parámetros y parches de 16 x 256 x 384 voxeles a una resolución de 3,85 x 0,3125 x 0,3125 mm. Las variantes ResEnc M y L sustituyen los bloques convolucionales estándar por bloques residuales, incrementando el número de parámetros hasta 137-138 millones y ampliando el tamaño de parche (hasta 20 x 384 x 512 en ResEnc L). El modelo procesa la imagen remuestreada a la resolución indicada y escribe la segmentación en la geometría original de la entrada.

El entrenamiento se realizó sobre los 400 casos oficiales de entrenamiento del dataset TOM500 (los 100 casos de validación oficial no se utilizaron). Se aplicó validación cruzada de 5 folds y se entrenó además con `fold_all` (todos los datos). No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un modelo de segmentación. La innovación técnica principal es la propia metodología nnU-Net, que configura automáticamente el preprocesado, la arquitectura y el entrenamiento según las características del dataset. El repositorio incluye las predicciones de validación de cada fold y los ficheros `summary.json` con métricas por etiqueta y por caso.

## Capacidades

- Segmentación semántica 3D de imágenes de resonancia magnética orbitaria T2 ponderada.
- Identificación de nueve estructuras: recto superior, recto lateral, recto medial, recto inferior, nervio óptico, grasa orbitaria, glándula lagrimal, oblicuo superior y globo ocular, además del fondo.
- Procesamiento de volúmenes completos en formato NIfTI (`.nii.gz`) con un único canal de entrada (T2w).
- Tres variantes de red intercambiables (default, ResEnc M, ResEnc L) con rendimiento muy similar (Dice 0,9408-0,9411) pero distinto coste computacional.
- Soporte de test-time mirroring opcional sobre los ejes 0, 1 y 2 para mejorar ligeramente los resultados a costa de hasta 8x más tiempo de inferencia.
- Interfaz de línea de comandos (`nnUNetv2_hub predict tom500`) y API Python (`nnunetv2.hub.load`).
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Planificación quirúrgica orbitaria: el modelo segmenta automáticamente los músculos extraoculares, el nervio óptico y el globo ocular en RM T2, proporcionando volúmenes y contornos que el cirujano puede revisar antes de una descompresión orbitaria en enfermedad ocular tiroidea.
- Cuantificación de la proptosis y del volumen orbitario: a partir de la segmentación del globo ocular y la grasa orbitaria, se pueden calcular métricas volumétricas reproducibles para monitorizar la progresión de la enfermedad o la respuesta al tratamiento.
- Investigación clínica retrospectiva: el modelo permite procesar cohortes amplias de RM orbitarias de forma automática (400 casos de entrenamiento ya validados con Dice 0,9411), facilitando estudios poblacionales sobre enfermedad ocular tiroidea sin anotación manual.
- Evaluación de la hipertrofia de músculos extraoculares: la segmentación individualizada de los cinco músculos permite medir áreas y volúmenes por músculo, útil para clasificar subtipos de oftalmopatía tiroidea.
- Integración en pipelines de radiología: mediante la API Python `nnunetv2.hub.load('tom500')`, el modelo se puede insertar en un flujo DICOM-NIfTI para generar segmentaciones automáticas antes de la lectura del radiólogo.
- Docencia y validación de algoritmos: al ser un modelo con licencia CC0-1.0 y métricas de validación cruzada publicadas por fold, sirve como referencia reproducible para comparar nuevos métodos de segmentación orbitaria.
- Desarrollo de herramientas de imagen médica: la licencia CC0-1.0 permite incorporar los pesos en productos comerciales o investigación traslacional sin restricciones de atribución obligatoria.

## Benchmarks y rendimiento

Los resultados publicados en la model card son de validación cruzada (CV Dice), calculados agrupando las predicciones de validación de los 5 folds y promediando el Dice por etiqueta y por caso.

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (default) | 0,9411 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,9410 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,9408 | sí |

La model card advierte explícitamente de que esta métrica CV Dice no es comparable con métricas de competición como el Dice por lesión. No se han publicado resultados de benchmarks adicionales (por ejemplo, comparaciones con otros modelos o métricas por etiqueta individual) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, una U-Net 3D de 44 M de parámetros con parches de 16 x 256 x 384 voxeles suele requerir varios GB de VRAM, pero no se ha publicado una cifra concreta.
- GPU recomendadas: no disponible. El tamaño de parche (hasta 20 x 384 x 512 en ResEnc L) sugiere que las variantes ResEnc pueden necesitar GPUs con más memoria que la variante por defecto.
- Cabe en GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: el modelo se distribuye a través del hub de nnU-Net (`nnUNetv2_hub predict tom500` o `nnunetv2.hub.load('tom500')`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de segmentación.
- Latencia y throughput: no disponible. La model card indica únicamente que el test-time mirroring (`--tta`) puede ser hasta 8 veces más lento que la inferencia sin TTA.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Contexto / parche | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nnUNet_tom500 (default) | 44 M | RM T2 orbitaria, 9 estructuras | 16 x 256 x 384 | CV Dice 0,9411 | CC0-1.0 | Hub nnU-Net / HF |
| nnUNet_tom500 (ResEnc M) | 137 M | RM T2 orbitaria, 9 estructuras | 14 x 256 x 384 | CV Dice 0,9408 | CC0-1.0 | Hub nnU-Net / HF |
| nnUNet_tom500 (ResEnc L) | 138 M | RM T2 orbitaria, 9 estructuras | 20 x 384 x 512 | CV Dice 0,9410 | CC0-1.0 | Hub nnU-Net / HF |

No se dispone en la información proporcionada de otros modelos comparables de segmentación orbitaria con los que establecer una comparativa externa. Las tres variantes del propio modelo son mutuamente comparables y muestran un rendimiento prácticamente idéntico (diferencia máxima de 0,0003 en CV Dice) con un coste de parámetros muy distinto.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en RM T2 ponderada del área orbitaria; no es aplicable a otras modalidades (TC, RM T1) ni a otras regiones anatómicas.
- La CV Dice publicada (0,9411) se calcula promediando por etiqueta, de modo que etiquetas pequeñas o raras pesan igual que las grandes; no es directamente comparable con métricas de competición como el Dice por lesión.
- No se han publicado métricas por etiqueta individual ni análisis de errores en la información disponible, por lo que se desconoce el rendimiento específico en estructuras pequeñas como el oblicuo superior o la glándula lagrimal.
- El entrenamiento se realizó únicamente con los 400 casos oficiales de entrenamiento del dataset TOM500; la generalización a otras poblaciones, escáneres o protocolos de adquisición no está documentada.
- El modelo no ha sido validado en los 100 casos de validación oficiales del dataset, lo que limita la comparabilidad con resultados publicados sobre TOM500.
- Riesgo de alucinación en el sentido de falsos positivos o negativos en la segmentación: la model card indica que un caso donde la etiqueta se predice pero está ausente en la referencia cuenta como 0 en el Dice, lo que sugiere que pueden aparecer predicciones espurias.
- Aunque la licencia CC0-1.0 no impone restricciones de uso comercial, se recomienda validación clínica local antes de cualquier uso en diagnóstico o planificación quirúrgica.
- El test-time mirroring mejora ligeramente los resultados pero puede multiplicar por hasta 8 el tiempo de inferencia, lo que puede ser prohibitivo en entornos con requisitos de latencia estrictos.
- No se especifican sesgos conocidos ni limitaciones de idioma (no aplican al ser un modelo de imagen), pero la procedencia única de los datos (Shanghai Ninth People's Hospital) puede introducir sesgo poblacional.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_tom500
- Dataset TOM500 (figshare): https://springernature.figshare.com/articles/dataset/TOM500_A_Multi-Organ_Annotated_Orbital_MRI_Dataset_for_Thyroid_Eye_Disease/27133389?file=49499655
- Artículo del dataset (Scientific Data): https://doi.org/10.1038/s41597-025-04427-9
- Artículo nnU-Net (Nature Methods): Isensee et al., 2021, Nature Methods 18(2), 203-211
- Artículo nnU-Net Revisited (MICCAI 2024): Isensee et al., 2024
