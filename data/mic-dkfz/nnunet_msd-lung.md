# MIC-DKFZ/nnUNet_msd-lung

## Resumen

nnUNet_msd-lung es un modelo de segmentación de tumores pulmonares en TC torácica de sección fina, publicado por el equipo MIC-DKFZ (División de Imagen Médica Computacional del Centro Alemán de Investigación Oncológica). Corresponde a la tarea Task06_Lung del Medical Segmentation Decathlon (MSD), un conjunto de datos de pacientes con cáncer de pulmón no microcítico procedente de Stanford University y disponible en TCIA como NSCLC Radiogenomics. El modelo es una red neuronal convolucional 3D de tipo U-Net (nnU-Net) que recibe un volumen de TC en formato NIfTI y devuelve una máscara de segmentación con dos etiquetas: fondo (0) y tumor pulmonar (1).

El repositorio incluye tres variantes de la arquitectura nnU-Net: la configuración por defecto (`nnUNetTrainer__nnUNetPlans__3d_fullres`, 31 M de parámetros), ResEnc M (102 M) y ResEnc L (141 M). Todas se entrenaron sobre 63 casos etiquetados y se evaluaron mediante validación cruzada de 5 folds, con un Dice medio de 0,6826 para la variante por defecto. El tamaño total del repositorio es de 3,3 GB.

Es relevante porque ofrece un modelo de referencia reproducible y entrenado con la metodología nnU-Net v2, empaquetado para su uso directo mediante la librería `nnunetv2.hub` o la CLI `nnUNetv2_hub`, lo que simplifica la evaluación en pipelines de imagen médica sin necesidad de reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D convolucional (nnU-Net); variantes ResEnc M y ResEnc L con bloques residuales |
| Parametros totales | 31 M (por defecto), 102 M (ResEnc M), 141 M (ResEnc L) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | pesos nativos de nnU-Net v2 (checkpoint `.pth`); entrada y salida en `.nii.gz` |

## Arquitectura y entrenamiento

El modelo sigue la metodología nnU-Net, que configura automáticamente el preprocesado, el espaciado de reesampleo, el tamaño de parche y la arquitectura en función de las propiedades del conjunto de datos. La variante por defecto es una U-Net 3D con parche de 80 × 192 × 160 vóxeles y espaciado de 1,245 × 0,7852 × 0,7852 mm. Las variantes ResEnc M (parche 80 × 192 × 160) y ResEnc L (parche 112 × 256 × 256) sustituyen los bloques convolucionales por bloques residuales, con 102 M y 141 M de parámetros respectivamente.

El entrenamiento se realizó sobre los 63 casos etiquetados de Task06_Lung del MSD (TC de tórax de sección fina con segmentación de tumor pulmonar), con los 32 casos de test sin etiquetar incluidos en `imagesTs`. No se indica en la información disponible el número de épocas, el número de tokens (no aplica) ni si hubo etapas de refinamiento posteriores. La innovación técnica principal es el uso de la configuración automática de nnU-Net v2 y la disponibilidad de variantes con bloques residuales (ResEnc) que permiten comparar el compromiso entre capacidad y coste computacional.

## Capacidades

- Segmentación semántica 3D de tumores pulmonares en TC torácica de sección fina.
- Salida con dos etiquetas: 0 (fondo) y 1 (tumor pulmonar, cáncer de pulmón no microcítico).
- Entrada en formato NIfTI (`.nii.gz`) con un único canal (TC).
- Ejecución mediante CLI (`nnUNetv2_hub predict`) o API Python (`nnunetv2.hub.load`).
- Soporte de test-time mirroring opcional (`--tta`) sobre los ejes 0, 1 y 2, con mejora ligera de resultados y hasta 8 veces más de tiempo de inferencia.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento (no es un modelo de lenguaje).

## Casos de uso

- Segmentación automática de tumores pulmonares en estudios de TC para investigación oncológica: el modelo genera máscaras binarias de tumor sobre volúmenes NIfTI, lo que permite cuantificar volumen tumoral y comparar cohortes sin anotación manual.
- Preprocesado para pipelines de radiómica: las máscaras generadas sirven como región de interés para extraer características de textura y forma en estudios de NSCLC.
- Evaluación de algoritmos de segmentación: al tratarse de una implementación de referencia de nnU-Net sobre Task06_Lung, sirve como línea base reproducible para comparar nuevos métodos de segmentación 3D.
- Control de calidad en flujos clínicos de imagen: el modelo puede ejecutarse sobre TC de tórax para obtener una primera segmentación que un radiólogo revise, reduciendo el tiempo de delineación manual.
- Docencia y formación en imagen médica: el repositorio incluye predicciones de validación cruzada por fold y `summary.json` con métricas por caso, útiles para explicar la evaluación de modelos de segmentación.
- Integración en servicios de inferencia: mediante la CLI `nnUNetv2_hub` o la API Python, el modelo se puede invocar desde scripts de procesado por lotes sobre directorios de estudios NIfTI.

## Benchmarks y rendimiento

Resultados de validación cruzada (5 folds, predicciones de validación agrupadas, Dice calculado por caso y promediado):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (por defecto) | 0,6826 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,6780 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,6765 | sí |

El CV Dice de nnU-Net no es comparable con métricas de competición como el Dice por lesión. No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, métricas del challenge MSD).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño de parche (80 × 192 × 160 vóxeles para la variante por defecto, 112 × 256 × 256 para ResEnc L) y el número de parámetros (31 M a 141 M) permiten inferir que la variante por defecto es la más ligera, pero no se especifican cifras de memoria.
- GPU recomendadas: no disponible. Por el tamaño de los parches 3D y el coste de la convolución 3D, se espera que requiera GPU con memoria suficiente para volúmenes de imagen médica, pero no se detallan modelos concretos.
- Cabe en GPU de consumo: no disponible; no se indica.
- Opciones de despliegue: `nnUNetv2_hub` (CLI y API Python de nnU-Net v2). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible. Se indica únicamente que el test-time mirroring (`--tta`) puede ser hasta 8 veces más lento que la inferencia sin TTA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_msd-lung (por defecto) | 31 M | TC 3D, parche 80 × 192 × 160 | CV Dice 0,6826 | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNet_msd-lung ResEnc M | 102 M | TC 3D, parche 80 × 192 × 160 | CV Dice 0,6780 | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNet_msd-lung ResEnc L | 141 M | TC 3D, parche 112 × 256 × 256 | CV Dice 0,6765 | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ) |

No se dispone en la información proporcionada de comparativas con otros modelos de segmentación de tumores pulmonares (por ejemplo, otros participantes del MSD Task06_Lung).

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para segmentación de tumores pulmonares en TC torácica de sección fina; no es aplicable a otras modalidades ni a otras estructuras anatómicas.
- El CV Dice de 0,6826 indica un rendimiento moderado; la segmentación de tumores pequeños o de bajo contraste puede ser imprecisa.
- La métrica CV Dice de nnU-Net no es directamente comparable con métricas de competición como el Dice por lesión.
- El conjunto de entrenamiento es pequeño (63 casos etiquetados), lo que limita la generalización a distribuciones de datos distintas de las del MSD.
- La licencia CC-BY-SA-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; es necesario revisar las implicaciones para uso comercial.
- Los datos de entrenamiento (MSD Task06_Lung) también están bajo CC-BY-SA-4.0.
- No se han publicado en la información disponible datos sobre sesgos, tasas de alucinación (no aplica) ni restricciones adicionales de uso clínico.
- El modelo no debe utilizarse como herramienta diagnóstica sin validación clínica y supervisión profesional.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-lung
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Paper nnU-Net (Nature Methods, 2021): https://doi.org/10.1038/s41592-020-01008-z
- Paper MSD (arXiv:1902.09063): https://doi.org/10.48550/arXiv.1902.09063
- Paper MSD (Nature Communications, 2022): https://doi.org/10.1038/s41467-022-30695-9
- Paper nnU-Net Revisited (MICCAI 2024): no disponible como enlace directo en la información proporcionada
