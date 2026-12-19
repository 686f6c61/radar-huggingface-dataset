# MIC-DKFZ/nnUNet_verse2019

## Resumen

nnU-Net verse2019 es un modelo de segmentacion volumetrica de vertebras en tomografias computarizadas (TC) de columna, entrenado sobre el conjunto de datos del reto VerSe 2019 (MICCAI 2019). Lo publica el grupo MIC-DKFZ (Division de Fisica Medica Computacional del German Cancer Research Center, DKFZ) dentro del ecosistema nnU-Net, un framework de auto-configuracion para segmentacion de imagen biomedica. El modelo recibe una serie TC en formato NIfTI y devuelve una mascara con 25 etiquetas de vertebra (C1 a L6, incluida la variante anatomica L6).

Se trata de una red U-Net 3D (variante ResEnc L) con 102 millones de parametros, entrenada con parches de 160 x 224 x 192 voxeles a un espaciado isotropico de 1 mm. El repositorio ocupa 2,9 GB e incluye los pesos de tres variantes de entrenamiento, las predicciones de validacion cruzada de los 5 folds y los ficheros de particion. Su relevancia practica radica en que ofrece una linea base reproducible y con licencia abierta (CC-BY-SA-4.0) para una tarea clinica muy extendida: etiquetar y segmentar vertebras individuales en TC multidetector, lo que habilita tareas posteriores como la gradacion de fracturas o la planificacion quirurgica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D convolucional (nnU-Net; variante por defecto ResEnc L) |
| Parametros totales | 102 M (variantes ResEnc L y ResEnc M); 31 M (variante nnUNetPlans) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentacion de imagen; entrada en parches de 160 x 224 x 192 voxeles) |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | pesos nnU-Net (repositorio de 2,9 GB con checkpoints y predicciones); entradas y salidas en `.nii.gz` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nnU-Net, una U-Net 3D completamente convolucional con conexiones de salto, normalizacion por instancia y activaciones LeakyReLU, cuyos hiperparametros (profundidad, numero de canales, tamano de parche, espaciado de reescalado) se derivan automaticamente de las propiedades del dataset. La variante por defecto es `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres`, una U-Net residual con bloques de encoder residuales (ResEnc L) de 102 M de parametros, parche de 160 x 224 x 192 voxeles y reescalado a 1 mm isotropico. Se ofrecen tambien ResEnc M (102 M, parche 112 x 160 x 128) y la U-Net estandar de nnU-Net (31 M, parche 112 x 160 x 128).

El entrenamiento usa 80 series de TC de `imagesTr` del conjunto VerSe 2019 en su estructura por sujeto (BIDS), con particion en 5 folds agrupada por paciente para evitar fuga de datos entre entrenamiento y validacion. Las etiquetas son las originales de VerSe (25 clases: fondo, C1-C7, T1-T12, L1-L6). No se documenta el numero de tokens ni el uso de RLHF o DPO, por tratarse de un modelo de vision. La innovacion tecnica destacable es el esquema de auto-configuracion de nnU-Net y el uso de mirroring en ejes 0, 1 y 2 como test-time augmentation opcional (`--tta`), que mejora ligeramente los resultados a costa de hasta 8 veces mas tiempo de inferencia.

## Capacidades

- Segmentacion semantica 3D de vertebras individuales en TC de columna, con 25 etiquetas (fondo, C1-C7, T1-T12, L1-L6).
- Identificacion de nivel vertebral, incluida la variante anatomica de sexta vertebra lumbar (L6).
- Procesamiento de volumenes NIfTI (`.nii.gz`) con un unico canal de entrada (TC).
- Escritura de la segmentacion en la geometria del volumen de entrada, tras reescalado interno a 1 mm isotropico.
- Test-time augmentation opcional mediante mirroring en los ejes 0, 1 y 2.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Segmentacion automatica de vertebras en TC de columna: el modelo procesa la serie TC y devuelve una mascara etiquetada C1-L6, sustituyendo o acelerando el etiquetado manual en estudios radiologicos.
- Gradacion de fracturas vertebrales: al aislar cada vertebra individualmente, la mascara sirve de entrada a clasificadores de fractura o a mediciones morfometricas (altura y deformidad vertebral).
- Planificacion quirurgica y de instrumentacion: la identificacion precisa del nivel vertebral permite localizar la vertebra objetivo en intervenciones de columna y en planificacion de tornillos pediculares.
- Analisis de variantes anatomicas: la clase L6 permite detectar y cuantificar la presencia de sexta vertebra lumbar, relevante en estudios epidemiologicos y de imagen.
- Control de calidad y preprocesado en pipelines de imagen medica: la segmentacion sirve como paso previo para registro, cuantificacion de densidad osea o analisis de alineacion espinal.
- Investigacion reproducible: el repositorio incluye las predicciones de validacion cruzada de los 5 folds y los ficheros de particion, lo que permite comparar metodos nuevos contra una linea base publica bajo la misma licencia.
- Despliegue en entornos clinicos o de investigacion: la CLI `nnUNetv2_hub predict verse2019` y la API Python `nnunetv2.hub.load` facilitan la integracion en flujos existentes sin reentrenamiento.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a Dice de validacion cruzada (CV Dice) de nnU-Net, calculado por etiqueta y promediado sobre los casos, con las predicciones de los 5 folds agrupadas. No es comparable con metricas de reto como el Dice por lesion.

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0.7652 | si |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0.7368 | si |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0.7331 | si |

No se han publicado resultados de benchmarks adicionales (por ejemplo, metricas del reto VerSe 2019) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, una U-Net 3D con parches de 160 x 224 x 192 voxeles y 102 M de parametros suele requerir del orden de 8-16 GB de VRAM en inferencia con precisión completa, aunque el dato no esta confirmado por el autor.
- GPU recomendadas: no disponible. Por el tamano de parche y el tipo de red, se espera que funcione en GPU de gama alta (A100, H100) y, con menor margen, en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090); no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: no disponible de forma confirmada.
- Opciones de despliegue: `nnUNetv2_hub` (CLI y API Python), con soporte de `--tta` para mirroring en ejes 0, 1 y 2; el repositorio incluye checkpoints y predicciones de validacion cruzada.
- Latencia y throughput estimados: no disponibles. La model card solo indica que `--tta` puede ser hasta 8 veces mas lento que la inferencia sin mirroring.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnU-Net verse2019 (este modelo, ResEnc L) | 102 M | Parche 160 x 224 x 192 voxeles, 1 mm isotropico | CV Dice 0.7652 | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ/nnUNet_verse2019) |
| nnU-Net verse2019 (ResEnc M) | 102 M | Parche 112 x 160 x 128 voxeles, 1 mm isotropico | CV Dice 0.7368 | CC-BY-SA-4.0 | Incluido en el mismo repositorio |
| nnU-Net verse2019 (nnUNetPlans) | 31 M | Parche 112 x 160 x 128 voxeles, 1 mm isotropico | CV Dice 0.7331 | CC-BY-SA-4.0 | Incluido en el mismo repositorio |
| Otros modelos de segmentacion vertebral (p. ej. variantes de VerSe) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables externos en la informacion proporcionada; la comparativa se limita a las tres variantes incluidas en el propio repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el entrenamiento se limita a 80 series de TC de un unico centro (TUM Munich), lo que puede reducir la generalizacion a otros escaneres, protocolos o poblaciones.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de falsos positivos o etiquetas erroneas en vertebras ausentes o con anatomias atipicas; el CV Dice por etiqueta penaliza estos casos.
- Limitaciones de contexto o idioma: no aplica el concepto de contexto textual; la entrada debe ser una serie TC en `.nii.gz` con un unico canal. El modelo no procesa texto ni otros idiomas.
- Restricciones de licencia: CC-BY-SA-4.0, que exige atribucion y compartir derivados bajo la misma licencia; conviene revisar las implicaciones para uso comercial y para productos derivados.
- Caveats para produccion: el CV Dice de 0.7652 es una metrica interna de nnU-Net y no es comparable con metricas de reto como el Dice por lesion; el uso de `--tta` mejora ligeramente los resultados pero puede multiplicar por hasta 8 el tiempo de inferencia; el modelo no incluye deteccion de fracturas ni clasificacion, solo segmentacion.
- El repositorio no documenta cuantizaciones ni requisitos de hardware oficiales, por lo que el despliegue en produccion requiere validacion propia de VRAM y latencia.

## Enlaces

- Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_verse2019
- Dataset VerSe 2019 (OSF): https://osf.io/jtfa5/
- nnU-Net (Nature Methods, 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation. Nature Methods, 18(2), 203-211.
- VerSe 2019 (Radiology: Artificial Intelligence, 2020): https://doi.org/10.1148/ryai.2020190138
- VerSe 2019 (Scientific Data, 2021): https://doi.org/10.1038/s41597-021-01060-0
- VerSe benchmark (Medical Image Analysis, 2021): https://doi.org/10.1016/j.media.2021.102166
- nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024). nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation. MICCAI 2024.
