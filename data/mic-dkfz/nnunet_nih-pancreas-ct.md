# MIC-DKFZ/nnUNet_nih-pancreas-ct

## Resumen

nnUNet_nih-pancreas-ct es un modelo de segmentacion de imagen medica publicado por MIC-DKFZ (Division of Medical Image Computing del German Cancer Research Center, DKFZ). Segmenta el pancreas en tomografias computarizadas abdominales con contraste, devolviendo una mascara binaria (fondo frente a pancreas) a partir de un volumen CT en formato NIfTI. El problema que resuelve es la delimitacion precisa de un organo de morfologia muy variable y bajo contraste frente a tejidos adyacentes, una tarea con impacto directo en planificacion quirurgica, radioterapia y analisis cuantitativo.

El modelo pertenece a la familia nnU-Net v2, la propuesta de auto-configuracion de pipelines de segmentacion biomedica publicada en Nature Methods en 2021 y revisada en MICCAI 2024. Se distribuye como un checkpoint listo para inferencia mediante la libreria `nnunetv2.hub`: el repositorio ocupa 3,3 GB e incluye tres variantes de red denominadas `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto, 141 M de parametros), `...ResEncUNetMPlans...` (102 M) y `nnUNetPlans` (31 M).

Su relevancia ahora es doble: por un lado ofrece un modelo de referencia abierto (CC-BY-3.0) para una tarea clinica concreta con resultados de validacion cruzada trazables; por otro, demuestra el flujo de distribucion de modelos nnU-Net a traves del hub de Hugging Face con una unica linea de comandos o de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D convolucional (familia nnU-Net v2; variante por defecto ResEnc L) |
| Parametros totales | 141 M (ResEnc L, por defecto); 102 M (ResEnc M); 31 M (nnUNetPlans) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (procesa parches de 112 x 256 x 256 vóxeles con espaciado 1 x 0,8594 x 0,8594 mm en la variante por defecto) |
| Tipos de cuantizacion | no disponible (pesos de red entrenados; no se documentan esquemas de cuantizacion) |
| Idiomas soportados | no aplica (modelo de imagen; etiquetas en ingles) |
| Licencia | CC-BY-3.0 |
| Formato de pesos | no disponible en la informacion proporcionada (checkpoints nnU-Net dentro del repositorio de 3,3 GB) |

## Arquitectura y entrenamiento

El modelo es una U-Net 3D totalmente convolucional configurada automaticamente por nnU-Net v2. La variante por defecto, `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres`, emplea bloques residuales de codificacion (ResEnc L) con un parche de entrada de 112 x 256 x 256 vóxeles y reescalado a un espaciado de 1 x 0,8594 x 0,8594 mm. Las variantes ResEnc M y nnUNetPlans reducen el parche a 80 x 192 x 160 vóxeles y el numero de parametros a 102 M y 31 M respectivamente. El unico canal de entrada es la imagen CT y la salida tiene dos etiquetas: 0 para fondo y 1 para pancreas.

El entrenamiento se realizo sobre la coleccion NIH Pancreas-CT publicada en The Cancer Imaging Archive (TCIA), con 82 volumenes CT abdominales con contraste y segmentaciones manuales del pancreas. El autor incluye las 82 exploraciones de la version original, incluidas las cases 25 y 70 que TCIA retiro en la Version 2 por ser duplicados de la case 2; las particiones mantienen 2, 25 y 70 en el mismo fold. Las imagenes y etiquetas se reorientaron a la orientacion canonica mas cercana. No se documenta en la informacion proporcionada el numero de tokens ni el uso de RLHF o DPO, por tratarse de un modelo de vision supervisado. Los pesos se publican con `fold_all` (entrenamiento sobre todos los casos) y sin test-time mirroring por defecto; la opcion `--tta` activa el espejo en los ejes 0, 1 y 2, con mejoras ligeras y una ralentizacion de hasta 8x.

## Capacidades

- Segmentacion binaria 3D de pancreas en CT abdominal con contraste, voxel a voxel, preservando la geometria del volumen de entrada.
- Inferencia sobre volumenes NIfTI (`.nii.gz`) de un solo canal, con remuestreo interno a la resolucion de red y salida en la geometria original.
- Tres variantes de red intercambiables que permiten ajustar el equilibrio entre precision y coste computacional (31 M, 102 M y 141 M de parametros).
- Test-time augmentation opcional mediante espejo en los ejes 0, 1 y 2 (`--tta`).
- Integracion via CLI (`nnUNetv2_hub predict`) y via Python (`nnunetv2.hub.load`), lo que facilita su inclusion en pipelines automaticos.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: su dominio es exclusivamente la segmentacion de imagen medica.

## Casos de uso

- Planificacion de radioterapia abdominal: el modelo genera una mascara 3D del pancreas que puede usarse como punto de partida para delimitar el organo de riesgo (OAR) y calcular restricciones de dosis. La variante por defecto (Dice de validacion cruzada 0,8686) ofrece una segmentacion util como inicializacion antes de la revision del oncologo.
- Planificacion quirurgica de pancreatectomias: la mascara tridimensional permite al cirujano visualizar la extension y relaciones del pancreas en la TC preoperatoria, reduciendo el tiempo de delineado manual.
- Analisis cuantitativo de volumen y atenuacion: al disponer de la etiqueta binaria en la geometria original, es posible calcular volumen pancreatico y estadisticas de densidad Hounsfield dentro del organo para estudios de cohorte.
- Preprocesado para modelos rio abajo: la mascara puede recortar la region de interes y alimentar modelos posteriores de deteccion de lesiones, clasificacion de pancreatitis o cuantificacion de grasa intrapancreatica.
- Validacion de otros segmentadores: al publicarse las predicciones de validacion por fold y los `summary.json` junto a las particiones, el repositorio sirve como referencia reproducible para comparar nuevos algoritmos con la misma metrica CV Dice.
- Investigacion sobre pancreas sano: la coleccion procede de donantes renales y pacientes sin patologia abdominal mayor ni cancer de pancreas, por lo que el modelo es adecuado para caracterizar anatomia normal frente a cohortes patologicas.
- Despliegue exploratorio en entornos sin GPU de gama alta: la variante `nnUNetPlans` de 31 M de parametros permite prototipar la segmentacion con menos recursos que ResEnc L, a costa de un Dice minimamente inferior (0,8679 frente a 0,8686).

## Benchmarks y rendimiento

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,8686 | si |
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` | 0,8684 | si |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,8679 | si |

La metrica CV Dice de nnU-Net agrupa las predicciones de validacion de los 5 folds, de modo que cada caso de entrenamiento cuenta una vez; el Dice se calcula por caso y se promedia, de manera que las etiquetas pequenas o raras pesan igual que las grandes. El autor advierte de que no es comparable con metricas de challenge como el Dice por lesion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo procesa parches 3D de hasta 112 x 256 x 256 vóxeles con 141 M de parametros, lo que sitúa la demanda de memoria por encima de los modelos 2D convencionales.
- GPU recomendadas: no especificadas por el autor. Para los parches de 3D, GPU con memoria amplia (por ejemplo, A100, H100 o RTX 4090) son la opcion razonable; debe verificarse el consumo real con la variante elegida.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; la variante `nnUNetPlans` (31 M de parametros, parche 80 x 192 x 160) es la mas probable de ejecutarse en tarjetas de gama alta de consumo.
- Opciones de despliegue: CLI `nnUNetv2_hub predict nih-pancreas-ct -i image.nii.gz -o seg.nii.gz` y API Python `from nnunetv2.hub import load; model = load('nih-pancreas-ct'); seg = model.predict('image.nii.gz')`. La flag `--tta` activa test-time mirroring (hasta 8x mas lento).
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que el TTA puede multiplicar por 8 el tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / parche | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nnUNet_nih-pancreas-ct` (este) | 141 M / 102 M / 31 M segun variante | Parche 112 x 256 x 256 (ResEnc L) o 80 x 192 x 160 | CV Dice 0,8686 / 0,8684 / 0,8679 | CC-BY-3.0 | Hugging Face (MIC-DKFZ) |
| nnU-Net v2 genérico (verificacion en MICCAI 2024) | Depende de la tarea | Configuracion automatica por dataset | Referencia del propio framework | MIT (codigo), pesos segun dataset | Repositorios MIC-DKFZ |
| Otros segmentadores basados en U-Net 3D (por ejemplo, variantes Swin UNETR) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con modelos externos; la unica comparacion documentada es entre las tres variantes del propio repositorio.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para pancreas en CT abdominal con contraste de una cohorte concreta (donantes renales y pacientes sin patologia abdominal mayor ni cancer de pancreas); no se ha validado en TC sin contraste, otras modalidades ni en pancreas patologico con tumores.
- El repositorio no incluye test set; los resultados son de validacion cruzada sobre los mismos 82 casos, por lo que el rendimiento real en una cohorte externa puede ser inferior.
- Se incluyen casos duplicados (25 y 70 respecto a la case 2), lo que puede introducir sesgo favorable en la validacion cruzada si no se inspeccionan las particiones.
- Riesgo de alucinacion entendido como predicciones erroneas o falsos positivos en tejido adyacente: el autor advierte de que el Dice de validacion cruzada no es comparable con metricas de challenge como el Dice por lesion.
- La salida se limita a dos etiquetas (fondo y pancreas); no identifica conducto pancreatico, lesiones ni otras estructuras.
- La licencia CC-BY-3.0 obliga a atribucion del autor y del dataset; para uso clinico en produccion debe verificarse la compatibilidad regulatoria y la trazabilidad de los datos de entrenamiento (TCIA).
- La orientacion canonica aplicada a imagenes y etiquetas puede diferir de la del volumen de entrada; el modelo reescribe la segmentacion en la geometria original, pero debe verificarse el resultado.
- No se documentan cuantizaciones ni requisitos de hardware; el despliegue en entornos con memoria limitada debe validarse experimentalmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_nih-pancreas-ct
- Fuente del dataset NIH Pancreas-CT (TCIA): https://www.cancerimagingarchive.net/collection/pancreas-ct/
- Paper nnU-Net (Nature Methods, 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation. Nature Methods, 18(2), 203-211.
- Dataset Pancreas-CT Version 2 (TCIA, 2016): Roth H, Farag A, Turkbey EB, Lu L, Liu J, Summers RM. https://doi.org/10.7937/K9/TCIA.2016.tNB1kqBU
- Paper nnU-Net Revisited (MICCAI, 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024). nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation.
