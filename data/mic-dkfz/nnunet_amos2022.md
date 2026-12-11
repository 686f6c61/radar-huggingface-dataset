# MIC-DKFZ/nnUNet_amos2022

## Resumen

nnUNet_amos2022 es un modelo de segmentación semántica 3D de imágenes médicas publicado por el grupo MIC-DKFZ (División de Computación Médica del German Cancer Research Center, DKFZ) en Hugging Face. No es un modelo de lenguaje: es una red neuronal convolucional U-Net entrenada con el framework nnU-Net v2 para segmentar 15 órganos abdominales en tomografías computarizadas (CT) y resonancias magnéticas (MRI) del abdomen. El modelo se distribuye como un artefacto listo para usar con la librería `nnunetv2` y el repositorio ocupa 3 GB.

El modelo resuelve el problema de la segmentación multi-órgano abdominal a partir de volúmenes NIfTI en formato `.nii.gz`, con una única modalidad de entrada (canal `nonCT`) que mezcla CT y MRI. Está entrenado sobre el dataset AMOS 2022 (Multi-Modality Abdominal Multi-Organ Segmentation Challenge, MICCAI 2022), en su release post-challenge de Zenodo, con 360 casos etiquetados (300 CT y 60 MRI) y 240 imágenes de test sin etiquetar.

Su relevancia radica en que ofrece pesos ya entrenados y validados mediante validación cruzada de 5 folds agrupada por paciente, con resultados de Dice CV documentados por variante de arquitectura, lo que permite reproducir y desplegar segmentación abdominal multi-órgano sin reentrenar. La variante por defecto es `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` con fold_all y un Dice CV de 0,8942.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net v2); variante por defecto ResEnc L (ResEncUNetLPlans), con alternativas U-Net estándar y ResEnc M |
| Parametros totales | 102 M (ResEnc L y ResEnc M); 31 M (U-Net nnU-Net por defecto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes); parche de red 96 x 224 x 224 voxels en ResEnc L, 64 x 160 x 192 en U-Net por defecto, 64 x 160 x 160 en ResEnc M |
| Tipos de cuantizacion | no disponible (pesos de red convolucional; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 (pesos y datos de entrenamiento) |
| Formato de pesos | no disponible explícitamente; artefacto consumible vía `nnunetv2.hub` (repositorio de 3 GB) |

## Arquitectura y entrenamiento

El modelo es una U-Net 3D completamente convolucional configurada automáticamente por nnU-Net v2. La variante por defecto, `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres`, usa el backbone ResEnc L con 102 M de parámetros, parche de 96 x 224 x 224 voxels y espaciado de rejilla de 2 x 0,713 x 0,713 mm. Se ofrecen dos alternativas: ResEnc M (102 M, parche 64 x 160 x 160) y la U-Net estándar de nnU-Net (31 M, parche 64 x 160 x 192). La imagen se remuestrea al espaciado indicado, se procesa por parches y la segmentación se escribe en la geometría del volumen de entrada.

El entrenamiento usa los 360 casos de los conjuntos oficiales de entrenamiento y validación de AMOS 2022 (300 CT y 60 MRI) fusionados en `imagesTr`, convertidos al formato nnU-Net con CT y MRI en un único canal de entrada. Se corrigieron las etiquetas de glándula adrenal de `amos_0156` (intercambiadas en el release). Los 5 folds de validación cruzada se agruparon por paciente, identificado a partir de la fecha de nacimiento y el sexo de los metadatos, para evitar fuga de información entre folds. La variante por defecto se ejecuta con fold_all (entrenada con todos los datos) y sin test-time mirroring; la opción `--tta` añade mirroring en los ejes 0, 1 y 2 con mejores resultados pero hasta 8 veces más lenta.

## Capacidades

- Segmentación semántica 3D multi-órgano abdominal en CT y MRI, con 15 clases de órganos más fondo.
- Etiquetas: bazo, riñón derecho, riñón izquierdo, vesícula biliar, esófago, hígado, estómago, aorta, vena cava inferior, páncreas, glándula adrenal derecha, glándula adrenal izquierda, duodeno, vejiga y próstata/útero.
- Entrada en formato NIfTI (`.nii.gz`) con un canal denominado `nonCT` que admite CT y MRI mezclados.
- Salida como array numpy con los valores de etiqueta, reescrita en la geometría del volumen de entrada.
- Inferencia por parches con remuestreo interno al espaciado de la rejilla del modelo.
- Test-time mirroring opcional (`--tta`) en los tres ejes espaciales.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas: no es un modelo generativo de texto.

## Casos de uso

- Segmentación automática de órganos abdominales en estudios CT: el modelo procesa volúmenes NIfTI y devuelve la máscara multi-órgano en la geometría original, adecuado para pipelines de radiómica y análisis volumétrico.
- Segmentación en MRI abdominal: aunque el modelo se entrena con CT y MRI en un mismo canal, permite obtener máscaras de órganos en resonancia; conviene tener en cuenta que vejiga y próstata/útero no están anotadas en la mayoría de casos MRI.
- Preprocesado para planificación quirúrgica: la segmentación de hígado, riñones, bazo y páncreas sirve como entrada para herramientas de planificación y medición de volúmenes.
- Investigación en imagen médica: los pesos y las predicciones de validación de cada fold, junto con los splits, permiten reproducir experimentos y comparar métodos de segmentación.
- Docencia y prototipado: el uso vía `nnunetv2_hub predict` o la API Python `load('amos2022')` facilita integrar segmentación abdominal en cuadernos y demos sin entrenamiento previo.
- Control de calidad y cuantificación: la salida por etiquetas permite calcular volúmenes por órgano y detectar anomalías morfológicas de forma automatizada en lotes de estudios.
- Evaluación comparativa de arquitecturas: las tres variantes publicadas (ResEnc L, ResEnc M y U-Net) permiten medir el compromiso entre precisión y coste computacional en el mismo dataset.

## Benchmarks y rendimiento

Resultados de validación cruzada publicados en la model card (Dice CV de nnU-Net, con predicciones de los 5 folds agrupadas por paciente; no comparable con métricas de reto como Dice por lesión):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,8942 | sí |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,8882 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,8851 | sí |

No se han publicado en la información disponible resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros), que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño de parche (hasta 96 x 224 x 224 voxels en ResEnc L) y del volumen de entrada.
- GPU recomendadas: no disponible explícitamente; por el tamaño de parche y los 102 M de parámetros, se requiere una GPU con memoria suficiente para tensores 3D de gran volumen, típicamente de gama alta (A100, H100 o similares).
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; el parche 3D grande y el repositorio de 3 GB sugieren que puede requerir GPUs con bastante memoria, pero no se documenta.
- Opciones de despliegue: `nnunetv2` (comando `nnUNetv2_hub predict`) y API Python `nnunetv2.hub.load`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput: no disponibles; la model card indica que `--tta` es hasta 8 veces más lento que la inferencia sin mirroring.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / parche | CV Dice (AMOS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_amos2022 (ResEnc L, por defecto) | 102 M | 96 x 224 x 224 | 0,8942 | CC-BY-4.0 | Hugging Face (este repo) |
| nnUNet_amos2022 (ResEnc M) | 102 M | 64 x 160 x 160 | 0,8882 | CC-BY-4.0 | Hugging Face (este repo) |
| nnUNet_amos2022 (U-Net por defecto) | 31 M | 64 x 160 x 192 | 0,8851 | CC-BY-4.0 | Hugging Face (este repo) |

No se dispone en la información proporcionada de datos de otros modelos de segmentación abdominal comparables (por ejemplo, variantes del reto AMOS) para ampliar la comparativa.

## Limitaciones y advertencias

- En los casos MRI, vejiga y próstata/útero solo están anotadas en `amos_0518` y `amos_0596`, por lo que los modelos no están entrenados para segmentar estos dos órganos en MRI.
- El Dice CV publicado no es comparable con métricas de reto como el Dice por lesión; es una media por etiqueta donde etiquetas pequeñas y raras pesan igual que las grandes.
- El modelo mezcla CT y MRI en un único canal de entrada (`nonCT`), lo que puede limitar la especialización por modalidad.
- Riesgo de degradación en dominios distintos al dataset AMOS (otros protocolos, fabricantes o poblaciones), no cuantificado en la información disponible.
- Sesgos demográficos y de adquisición: no se documentan análisis de sesgo; los datos provienen de dos hospitales de Shenzhen.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar nnU-Net, AMOS y nnU-Net Revisited según la model card.
- El uso clínico requiere validación local y no debe considerarse dispositivo médico; la model card no documenta certificación regulatoria.
- No es un modelo de lenguaje: no admite prompts, tool calling ni generación de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_amos2022
- Reto AMOS 2022: https://amos22.grand-challenge.org/
- nnU-Net (paper Nature Methods): Isensee et al., 2021, Nature Methods 18(2), 203-211
- AMOS (paper NeurIPS 2022): Ji et al., 2022, Advances in Neural Information Processing Systems 35 (Datasets and Benchmarks Track), 36722-36732, https://doi.org/10.52202/068431-2661
- nnU-Net Revisited (paper MICCAI 2024): Isensee et al., 2024
- Repositorio nnU-Net v2 y librería `nnunetv2`: no disponible en la información proporcionada
