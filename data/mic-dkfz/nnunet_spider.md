# MIC-DKFZ/nnUNet_spider

## Resumen

nnU-Net spider es un modelo de segmentacion semantica 3D de imagenes medicas entrenado sobre el dataset SPIDER (Sagittal lumbar spine MRI), que contiene resonancias magneticas lumbares sagitales en secuencias T1, T2 y T2-SPACE de 218 pacientes con dolor lumbar procedentes de cuatro hospitales neerlandeses. El modelo segmenta vertebras lumbares, discos intervertebrales y el canal espinal, y se distribuye como un checkpoint de nnU-Net en formato nativo de la libreria `nnunetv2`, publicado por el grupo MIC-DKFZ (Division de Computing de Imagenes Medicas del German Cancer Research Center).

El modelo no es un transformer generativo ni un LLM: es una red convolucional 3D de segmentacion completamente automatica, instanciada mediante el framework de auto-configuracion nnU-Net v2. Resuelve el problema de la delineacion manual de estructuras raquideas en RM, una tarea lenta y con alta variabilidad interobservador, y es relevante porque ofrece un baseline reproducible y validado con particion agrupada por paciente sobre un benchmark publico.

El checkpoint publicado corresponde al entrenamiento `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` con `fold_all` (reentrenamiento sobre los cinco folds) y test-time mirroring, y alcanza un CV Dice de 0,7594 en la validacion cruzada de cinco folds. El repositorio ocupa 3,4 GB e incluye las predicciones de validacion de cada fold y los ficheros `summary.json` con metricas por etiqueta y por caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 3D U-Net con bloques residuales (variante ResEnc UNet L, configuracion automatica de nnU-Net v2, plan `3d_fullres`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada volumetrica 3D; patch size definido por el plan `3d_fullres`, no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en precision nativa de PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen; no procesa texto) |
| Licencia | CC-BY-4.0 (pesos y datos de entrenamiento) |
| Formato de pesos | checkpoint nativo de nnU-Net v2 (libreria `nnunet`); entrada y salida en `.nii.gz` |

## Arquitectura y entrenamiento

La arquitectura es una U-Net 3D con conexiones residuales en el encoder y decoder, instanciada por el planificador de nnU-Net v2 bajo el plan `3d_fullres` y el trainer `nnUNetResEncUNetLPlans`. nnU-Net determina automaticamente el tamano de parche, la profundidad de la red, el numero de canales por nivel, la estrategia de aumento de datos y el esquema de entrenamiento a partir de las propiedades estadisticas del dataset (espaciado, intensidades, tamano de las estructuras), sin intervencion manual del usuario. La entrada es un unico canal (imagen MR) y la salida es un mapa de etiquetas con 20 clases (0 a 19).

El entrenamiento se realizo sobre el dataset SPIDER, compuesto por 447 series MRI (218 pacientes, cuatro hospitales, secuencias T1, T2 y T2-SPACE), donde cada serie es un caso independiente identificado como `SPIDER_<paciente>_<t1|t2|t2SPACE>`. Las series de un mismo paciente no estan registradas entre si y se mantienen agrupadas en el mismo fold mediante una particion 5-fold agrupada por paciente, lo que evita fuga de informacion entre train y validacion. Los valores de etiqueta originales (vertebras 1-n, canal espinal 100, discos 201-209) se remapearon a 1-9, 10 y 11-19 respectivamente. El modelo publicado usa `fold_all` y test-time mirroring. No se documentan en la informacion disponible detalles sobre numero de epocas, composicion exacta del dataset de entrenamiento ni uso de tecnicas de refinamiento adicionales.

## Capacidades

- Segmentacion volumetrica 3D de vertebras lumbares (hasta 9 vertebras, contadas desde la mas caudal), discos intervertebrales (hasta 9, el disco por debajo de cada vertebra) y canal espinal en RM sagital lumbar.
- Procesamiento de tres secuencias distintas (T1, T2 y T2-SPACE) como casos independientes, sin necesidad de registro entre series.
- Inferencia end-to-end sobre volumenes NIfTI (`.nii.gz`) mediante CLI (`nnUNetv2_hub predict spider`) o API Python (`nnunetv2.hub.load('spider').predict(...)`).
- Salida como array NumPy con los valores de etiqueta 0-19 documentados en la model card.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision medica.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- **Pre-anotacion en radiologia clinica**: el modelo genera una mascara inicial de vertebras, discos y canal espinal sobre RM lumbar, que el radiologo revisa y corrige. Reduce el tiempo de delineacion manual en estudios de columna y es adecuado porque cubre las tres secuencias habituales (T1, T2, T2-SPACE) sin registro previo.
- **Cuantificacion morfologica automatizada**: a partir de la segmentacion se pueden derivar areas del canal espinal, alturas discales y angulos de lordosis para estudios de estenosis o degeneracion discal, usando la salida 3D directamente como base de medicion.
- **Investigacion en dolor lumbar**: analisis retrospectivo de cohortes con 218 pacientes y 447 series, donde la segmentacion consistente permite comparar morfologia entre hospitales y secuencias.
- **Pipeline de control de calidad de datasets**: el modelo puede actuar como anotador de referencia para detectar casos mal etiquetados o fuera de distribucion en un conjunto de RM lumbares, comparando la prediccion con la referencia existente.
- **Entrenamiento de modelos derivados**: el checkpoint `fold_all` sirve como inicializacion o como profesor en destilacion para modelos mas ligeros orientados a despliegue en entornos con recursos limitados.
- **Prototipado de herramientas de planificacion quirurgica**: la segmentacion de vertebras y discos es un componente previo para planificacion de cirugia de columna, aunque requiere validacion clinica adicional antes de uso en produccion.

## Benchmarks y rendimiento

Resultados de validacion cruzada publicados en el repositorio (CV Dice de nnU-Net, predicciones de los cinco folds agrupadas por paciente):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,7594 | si |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,7568 | si |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,7554 | si |

La metrica CV Dice calcula el Dice por etiqueta y caso, promedia por caso y luego entre etiquetas, de modo que las etiquetas pequenas y raras pesan igual que las grandes. No es comparable con metricas de challenge como el Dice por lesion. No se han publicado resultados de benchmarks adicionales (por ejemplo, metricas del challenge SPIDER) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser una CNN 3D con plan `3d_fullres`, el consumo depende del tamano de parche y del volumen de entrada; en la practica suele requerir GPU con memoria moderada-alta, pero no se documenta cifra concreta.
- GPU recomendadas: no disponible. Por el tamano del repositorio (3,4 GB) y la naturaleza 3D del modelo, se espera que quepa en GPUs de consumo con suficiente VRAM, pero no se confirma en la model card.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: CLI `nnUNetv2_hub predict` y API Python `nnunetv2.hub.load`; el modelo se ejecuta con la libreria `nnunet` (nnU-Net v2). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| nnU-Net spider (este modelo) | CNN 3D U-Net (ResEnc L, `3d_fullres`) | no disponible | volumen RM 3D, un canal | CV Dice 0,7594 | CC-BY-4.0 |
| nnU-Net `nnUNetPlans__3d_fullres` (misma familia) | CNN 3D U-Net estandar | no disponible | volumen RM 3D, un canal | CV Dice 0,7554 | CC-BY-4.0 |
| nnU-Net `nnUNetResEncUNetMPlans__3d_fullres` (misma familia) | CNN 3D U-Net ResEnc M | no disponible | volumen RM 3D, un canal | CV Dice 0,7568 | CC-BY-4.0 |
| Otros modelos de segmentacion de columna en SPIDER | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de comparaciones con modelos de terceros sobre el mismo dataset.

## Limitaciones y advertencias

- Modelo especifico de RM lumbar sagital: no debe aplicarse a otras modalidades (TC, radiografia) ni a otras regiones anatomicas sin reentrenamiento.
- Las series de un mismo paciente no estan registradas entre si; la salida de cada serie es independiente y no se puede fusionar directamente sin un paso de registro externo.
- El CV Dice de 0,7594 se calcula con el protocolo interno de nnU-Net y no es comparable con metricas de challenge (por ejemplo, Dice por lesion); no debe usarse para afirmar superioridad frente a otros metodos en el benchmark SPIDER.
- La numeracion de vertebras es relativa (contada desde la mas caudal), no una identificacion anatomica absoluta (L1-L5); en casos con vertebras de transicion o campos de vision incompletos la asignacion puede ser ambigua.
- Riesgo de alucinacion en el sentido de segmentaciones plausibles pero incorrectas en estructuras ausentes o parcialmente visibles; requiere revision por personal cualificado.
- No es un dispositivo medico: no se documenta validacion regulatoria ni uso clinico aprobado. Su uso en produccion clinica exige validacion local y cumplimiento normativo.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero obliga a citar nnU-Net y el dataset SPIDER; conviene revisar los terminos de la licencia del dataset original (Zenodo, CC-BY-4.0).
- No se documentan sesgos demograficos ni de adquisicion mas alla de la procedencia neerlandesa de los datos (cuatro hospitales), lo que limita la generalizacion a otras poblaciones y equipos.
- No se documentan requisitos de VRAM ni latencia, lo que dificulta planificar el despliegue sin pruebas previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_spider
- Dataset SPIDER (Zenodo): https://zenodo.org/records/10159290
- Sitio del challenge SPIDER: https://spider.grand-challenge.org/
- Paper del dataset: van der Graaf JW et al. (2024), Scientific Data 11, 264, https://doi.org/10.1038/s41597-024-03090-w
- Paper de nnU-Net: Isensee F et al. (2021), Nature Methods 18(2), 203-211
- Paper nnU-Net Revisited: Isensee F et al. (2024), MICCAI 2024
- Repositorio de nnU-Net v2: https://github.com/MIC-DKFZ/nnUNet
