# MIC-DKFZ/nnUNet_msd-hippocampus

## Resumen

nnU-Net msd-hippocampus es un modelo de segmentacion semantica 3D de imagenes medicas publicado por MIC-DKFZ (Division de Fisica Medica Computacional del Centro Aleman de Investigacion del Cancer, DKFZ). Concretamente, es el modelo entrenado sobre la tarea Task04_Hippocampus del Medical Segmentation Decathlon (MSD), que segmenta el hipocampo anterior (cabeza) y posterior (cuerpo y cola) en resonancias magneticas cerebrales T1-weighted MPRAGE recortadas alrededor del hipocampo (aproximadamente 35 x 50 x 35 voxeles a 1 mm de resolucion).

El modelo sigue la metodologia nnU-Net, un framework de auto-configuracion para segmentacion biomedica que ajusta automaticamente el preprocesado, la arquitectura, el muestreo de parches y las estrategias de aumento de datos segun las caracteristicas del dataset. Se distribuye en tres variantes: la U-Net por defecto (6 M de parametros) y dos variantes con bloques residuales (ResEnc M y ResEnc L, 26 M de parametros cada una), todas con parche de 40 x 56 x 40 voxeles y espaciado de 1 x 1 x 1 mm.

Es relevante porque ofrece un punto de partida reproducible y verificado por validacion cruzada de 5 folds para una tarea clinica concreta de neuroimagen, con pesos publicados bajo licencia CC-BY-SA-4.0 y una interfaz de uso directa mediante la libreria `nnunetv2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net); variantes ResEnc M y ResEnc L con bloques residuales |
| Parametros totales | 6 M (variante por defecto); 26 M (ResEnc M y ResEnc L) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de segmentacion de imagenes, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no linguistico) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | pesos nnU-Net (repositorio de 0,7 GB); entrada y salida en `.nii.gz` |

## Arquitectura y entrenamiento

El modelo es una U-Net 3D entrenada con el pipeline nnU-Net, que determina automaticamente el preprocesado (reorientacion, resampleado a 1 x 1 x 1 mm, normalizacion por z-score), el tamano de parche (40 x 56 x 40 voxeles), la profundidad de la red y las estrategias de aumento de datos a partir de las propiedades del dataset. Las variantes ResEnc M y ResEnc L sustituyen los bloques convolucionales estandar por bloques residuales, con 26 M de parametros frente a los 6 M de la U-Net por defecto.

El entrenamiento se realizo sobre los 260 casos etiquetados de Task04_Hippocampus del Medical Segmentation Decathlon (version 1.0, 04/05/2018), con validacion cruzada de 5 folds. La version publicada en este repositorio ejecuta `fold_all` (entrenamiento con todos los casos etiquetados) y, por defecto, sin test-time mirroring; la opcion `--tta` activa el espejado en los ejes 0, 1 y 2, con resultados ligeramente mejores pero hasta 8 veces mas lento. No se indica en la informacion disponible el numero de tokens ni la composicion detallada del dataset mas alla de los 260 casos etiquetados y los 130 casos de test sin etiquetar del MSD.

## Capacidades

- Segmentacion 3D de resonancia magnetica cerebral T1-weighted MPRAGE recortada alrededor del hipocampo.
- Clasificacion de voxeles en tres etiquetas: 0 (fondo), 1 (hipocampo anterior, cabeza) y 2 (hipocampo posterior, cuerpo y cola).
- Inferencia sobre volumenes `.nii.gz` con salida en la geometria del volumen de entrada.
- Tres variantes de red seleccionables (U-Net por defecto, ResEnc M y ResEnc L).
- Test-time mirroring opcional en los ejes 0, 1 y 2 mediante `--tta`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking ni de capacidades de vision general: es un modelo especifico de segmentacion medica.

## Casos de uso

- Segmentacion automatizada de hipocampo en estudios de neuroimagen: el modelo recibe un volumen T1 recortado alrededor del hipocampo y devuelve la segmentacion de cabeza y cola, util para volumetria en cohortes de investigacion.
- Analisis de volumen hipocampal en estudios de trastornos psicoticos: los datos de entrenamiento provienen del Psychiatric Genotype/Phenotype Project de Vanderbilt, por lo que el modelo es adecuado para cuantificar volumen anterior y posterior en poblaciones similares.
- Pipeline de preprocesado en estudios longitudinales: integrable en scripts que recortan el volumen alrededor del hipocampo, ejecutan la inferencia y extraen volumenes por sujeto y visita.
- Validacion de segmentaciones manuales: el modelo puede generar una propuesta inicial que un radiologo o investigador revisa, reduciendo el tiempo de anotacion.
- Comparacion de metodos de segmentacion: las tres variantes publicadas y sus predicciones de validacion cruzada permiten reproducir y comparar resultados frente a otros metodos en el mismo dataset.
- Investigacion reproducible sobre el Medical Segmentation Decathlon: el repositorio incluye las predicciones de validacion de cada fold y los `summary.json`, lo que facilita la comparacion con la literatura del MSD.
- Prototipado clinico en entornos de investigacion: la instalacion mediante `nnunetv2` y la inferencia con una sola llamada permiten desplegar el modelo en estaciones de trabajo con GPU consumer.

## Benchmarks y rendimiento

Resultados de validacion cruzada (CV Dice, media de los 5 folds, con `fold_all` activado):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetPlans__3d_fullres` (por defecto) | 0,8896 | si |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,8862 | si |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,8826 | si |

El CV Dice se calcula por etiqueta y por caso, promediando despues sobre las etiquetas; no es comparable con metricas de reto como el Dice por lesion. No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, comparativas contra otros modelos en el MSD).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 6 M de parametros (variante por defecto) el modelo es muy pequeno; las variantes ResEnc tienen 26 M de parametros.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo y del parche (40 x 56 x 40 voxeles), es esperable que funcione en GPU consumer, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible como dato explicito; el tamano reducido de los pesos (repositorio de 0,7 GB) sugiere que si, pero no se confirma en la informacion.
- Opciones de despliegue: `nnunetv2` mediante `nnUNetv2_hub predict` o la API Python `nnunetv2.hub.load('msd-hippocampus')`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Se indica que `--tta` (test-time mirroring) es hasta 8 veces mas lento que la inferencia sin TTA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnU-Net msd-hippocampus (este modelo) | 6 M (por defecto) / 26 M (ResEnc) | no aplica | CV Dice 0,8896 (por defecto) | CC-BY-SA-4.0 | Hugging Face, via `nnunetv2` |
| nnU-Net ResEnc M msd-hippocampus | 26 M | no aplica | CV Dice 0,8862 | CC-BY-SA-4.0 | Incluido en el mismo repositorio |
| nnU-Net ResEnc L msd-hippocampus | 26 M | no aplica | CV Dice 0,8826 | CC-BY-SA-4.0 | Incluido en el mismo repositorio |

No se dispone en la informacion proporcionada de comparativas con otros modelos de segmentacion de hipocampo (por ejemplo, metodos especificos de la literatura del MSD) ni con otros frameworks de segmentacion medica.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en segmentacion de hipocampo en MRI T1 recortada alrededor de la estructura; no es un modelo de proposito general.
- La entrada debe ser un volumen `.nii.gz` recortado alrededor del hipocampo (aproximadamente 35 x 50 x 35 voxeles a 1 mm); no se especifica el comportamiento con volumenes de cerebro completo ni con otras modalidades.
- El CV Dice no es comparable con metricas de reto como el Dice por lesion; hay que tenerlo en cuenta al comparar con resultados publicados del MSD.
- La licencia CC-BY-SA-4.0 impone compartir bajo la misma licencia las obras derivadas y exige atribucion; conviene revisar las implicaciones para uso comercial o clinico.
- Los datos de entrenamiento provienen de una cohorte concreta (adultos sanos y adultos con trastornos psicoticos no afectivos del Psychiatric Genotype/Phenotype Project de Vanderbilt), por lo que puede haber sesgo de dominio en otras poblaciones.
- No se han publicado en la informacion disponible datos sobre sesgos, tasas de alucinacion (no aplica a un modelo de segmentacion) ni evaluacion en dominios externos.
- Uso previsto de investigacion; no se indica validacion clinica ni certificacion como dispositivo medico.
- La variante por defecto se sirve sin test-time mirroring; activar `--tta` mejora ligeramente los resultados pero puede multiplicar por 8 el tiempo de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-hippocampus
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Paper nnU-Net (Nature Methods, 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation. Nature Methods, 18(2), 203-211.
- Paper del dataset MSD (arXiv:1902.09063): https://doi.org/10.48550/arXiv.1902.09063
- Paper The Medical Segmentation Decathlon (Nature Communications, 2022): https://doi.org/10.1038/s41467-022-30695-9
- Paper nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024).
