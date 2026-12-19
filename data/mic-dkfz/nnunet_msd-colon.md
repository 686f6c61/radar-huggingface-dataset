# MIC-DKFZ/nnUNet_msd-colon

## Resumen

nnUNet_msd-colon es un modelo de segmentacion medica 3D basado en nnU-Net, desarrollado por MIC-DKFZ (Division of Medical Image Computing del German Cancer Research Center). El modelo segmenta tumores primarios de colon en exploraciones de tomografia computarizada (CT) de pacientes sometidos a reseccion de cancer colorrectal. Corresponde a la tarea Task10_Colon del Medical Segmentation Decathlon (MSD), convertida 1:1 desde la publicacion original del MSD.

El repositorio contiene tres variantes de red (U-Net estandar de nnU-Net y dos configuraciones ResEnc, M y L) entrenadas sobre 126 casos etiquetados del MSD y validadas sobre 64 casos de test sin etiquetar. La variante por defecto, `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres`, alcanza un CV Dice de 0,4808 con 141 M de parametros. El modelo se distribuye bajo licencia CC-BY-SA-4.0, la misma que los datos de entrenamiento originales, y se integra en el ecosistema nnU-Net v2 mediante la libreria `nnunetv2.hub`.

Es relevante para investigadores y desarrolladores en imagen medica que necesitan un baseline reproducible y bien documentado para segmentacion de tumores de colon en CT, con pesos, splits y predicciones de validacion cruzada publicados en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (nnU-Net default) y ResEnc M / ResEnc L (variantes residuales) |
| Parametros totales | 31 M (U-Net default), 102 M (ResEnc M), 141 M (ResEnc L) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de segmentacion, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | Pesos nnU-Net (repositorio de 3,3 GB; entrada y salida en `.nii.gz`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura nnU-Net, un framework de segmentacion biomedica auto-configurable que determina automaticamente el preprocesado, la arquitectura de red, el plan de parches y el esquema de entrenamiento a partir de las propiedades del dataset. La variante por defecto es una ResEnc L (U-Net con bloques residuales) que opera sobre parches 3D de 80 x 256 x 256 voxeles a un espaciado de 3 x 0,7812 x 0,7812 mm. El modelo recibe un unico canal (CT) y produce una segmentacion con dos etiquetas: fondo (0) y tumor primario de colon (1).

El entrenamiento se realizo sobre 126 casos etiquetados del Task10_Colon del Medical Segmentation Decathlon, procedentes de pacientes del Memorial Sloan Kettering Cancer Center (incluyendo escaneos de instituciones externas con protocolos heterogeneos). Los 64 casos de test del MSD sin etiquetar se incluyen en `imagesTs`. El entrenamiento usa validacion cruzada de 5 folds y la variante por defecto emplea `fold_all` (todos los folds agregados). No se especifican en la informacion disponible detalles sobre funciones de perdida, esquema de aumento de datos ni numero de epocas, aunque son los estandar de nnU-Net v2.

## Capacidades

- Segmentacion 3D de tumores primarios de colon en imagenes de CT.
- Entrada en formato NIfTI (`.nii.gz`), un unico canal de imagen.
- Salida como array numpy con etiquetas 0 (fondo) y 1 (tumor).
- Tres variantes de red seleccionables (U-Net default, ResEnc M, ResEnc L) con distintos compromisos de precision y coste computacional.
- Test-time mirroring opcional (`--tta`) sobre los ejes 0, 1 y 2, con mejora ligera de resultados a costa de hasta 8x mas tiempo de inferencia.
- Integracion con nnU-Net v2 mediante CLI (`nnUNetv2_hub predict`) y API Python (`nnunetv2.hub.load`).
- No dispone de capacidades de lenguaje, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Segmentacion de tumores de colon en CT para investigacion en oncologia: el modelo puede generar mascaras de referencia o predicciones automaticas sobre cohortes de pacientes, acelerando estudios retrospectivos de imagen medica.
- Baseline en competiciones y benchmarks de segmentacion: al tratarse de una tarea oficial del Medical Segmentation Decathlon con splits y predicciones de validacion cruzada publicados, sirve como punto de comparacion reproducible para nuevos metodos.
- Desarrollo de pipelines de radiomica: las segmentaciones del tumor permiten extraer caracteristicas de forma, intensidad y textura para modelos predictivos de respuesta al tratamiento o supervivencia.
- Herramientas de anotacion asistida: el modelo puede pre-anotar tumores que un radiologo revisa y corrige, reduciendo el tiempo de etiquetado en la creacion de nuevos datasets.
- Validacion de tecnicas de segmentacion 3D: la disponibilidad de tres variantes (U-Net default, ResEnc M, ResEnc L) permite estudiar el efecto de la arquitectura y el tamano del modelo sobre el rendimiento en una tarea clinica concreta.
- Integracion en flujos de investigacion con nnU-Net v2: mediante `nnUNetv2_hub predict` o la API Python, el modelo se puede incorporar en scripts de procesado por lotes de estudios NIfTI.

## Benchmarks y rendimiento

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,4808 | si |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,4643 | si |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,4560 | si |

El CV Dice es la metrica de validacion cruzada de nnU-Net: las predicciones de validacion de los 5 folds se agrupan y el Dice se calcula por caso y por etiqueta, promediando despues sobre los casos. No es comparable con metricas de competicion como el Dice por lesion. El repositorio incluye las predicciones de validacion de cada fold y el `summary.json` con valores por etiqueta y por caso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Los modelos tienen 31 M, 102 M y 141 M de parametros, pero el consumo depende del tamano de parche 3D (hasta 80 x 256 x 256 voxeles en ResEnc L) y del sliding window de nnU-Net.
- GPU recomendadas: no disponible. Por el tamano de los parches 3D, se requiere una GPU con memoria suficiente para procesar volumenes de hasta 80 x 256 x 256; no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: nnU-Net v2 mediante `nnUNetv2_hub predict` (CLI) o `nnunetv2.hub.load` (API Python). No se mencionan otras opciones como vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card indica que el test-time mirroring (`--tta`) puede ser hasta 8x mas lento que la inferencia sin TTA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_msd-colon (ResEnc L) | 141 M | No aplica | CV Dice 0,4808 | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNet_msd-colon (U-Net default) | 31 M | No aplica | CV Dice 0,4643 | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ) |
| nnUNet_msd-colon (ResEnc M) | 102 M | No aplica | CV Dice 0,4560 | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ) |

No se dispone en la informacion proporcionada de datos sobre otros modelos comparables de segmentacion de tumores de colon en CT (por ejemplo, variantes de Swin UNETR, nnFormer o modelos especificos de la tarea Task10_Colon fuera de nnU-Net).

## Limitaciones y advertencias

- El CV Dice de 0,4808 es bajo en terminos absolutos, lo que refleja la dificultad de la tarea (tumores de colon con bordes poco definidos y variabilidad entre protocolos de CT).
- El CV Dice de nnU-Net no es comparable con metricas de competicion como el Dice por lesion; no debe usarse para comparar directamente con resultados publicados de challenges.
- El modelo esta entrenado exclusivamente sobre 126 casos del MSD Task10_Colon, procedentes de un unico centro principal con escaneos externos; puede degradarse en poblaciones o protocolos de adquisicion muy distintos.
- La licencia CC-BY-SA-4.0 es copyleft: las obras derivadas (incluidos pesos ajustados o modelos entrenados a partir de estos) deben distribuirse bajo la misma licencia, lo que puede restringir su uso en productos comerciales cerrados.
- No se proporcionan datos sobre sesgos por subpoblaciones (edad, sexo, etnia) ni sobre rendimiento en distintos escáneres o protocolos.
- La salida es una segmentacion binaria (fondo vs. tumor); no distingue subtipos histologicos ni estadios.
- No se especifican requisitos de hardware ni tiempos de inferencia, por lo que el despliegue en produccion requiere validacion propia.
- El modelo no es un dispositivo medico ni ha sido validado clinicamente; su uso en decision clinica requiere evaluacion regulatoria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-colon
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Paper nnU-Net (Nature Methods 2021): https://doi.org/10.1038/s41592-020-01008-z
- Paper MSD dataset (arXiv:1902.09063): https://doi.org/10.48550/arXiv.1902.09063
- Paper Medical Segmentation Decathlon (Nature Communications 2022): https://doi.org/10.1038/s41467-022-30695-9
- Paper nnU-Net Revisited (MICCAI 2024): no disponible como enlace directo en la informacion proporcionada
- Repositorio nnU-Net: no disponible como enlace directo en la informacion proporcionada
