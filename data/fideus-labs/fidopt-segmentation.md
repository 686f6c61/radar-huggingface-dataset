# fideus-labs/fidopt-segmentation

## Resumen

FidOpt segmentation es una coleccion de 20 aplicaciones de segmentacion de imagen medica empaquetadas como apps de KonfAI dentro de un unico repositorio de Hugging Face (fideus-labs/fidopt-segmentation). Lo publica fideus-labs y forma parte del proyecto fidopt, un marco de evaluacion de segmentacion medica. Cada app reproduces una linea base de fidopt (Cellpose, CT-FM, FastSurfer, TotalSegmentator, MONAI, SynthSeg, lungmask, StarDist, InstanSeg, LungMask, FCBFormer, MedicalSAM3, etc.) reescrita en los terminos de KonfAI: la red en model.py, los pesos convertidos desde la publicacion original mediante convert.py y los ajustes del autor como valores por defecto de Prediction.yml.

El paquete cubre modalidades muy distintas: CT, resonancia magnetica, radiografia, microscopia, histologia y ultrasonido, con tareas que van desde la segmentacion corporal completa (117 estructuras de TotalSegmentator v2 en CTFM_WholeBody; 104 estructuras de TotalSegmentator v1 en MONAI_WholeBody) hasta la segmentacion de nucleos celulares en imagenes 2D, vasos retinianos, lobulos pulmonares, polipos de colonoscopia o parcellation cortical cerebral. No es un modelo unico de linguistica sino un conjunto de redes de segmentacion especializadas por tarea, de las que no se detalla el numero de parametros en la model card.

Su relevancia actual reside en la estandarizacion de la inferencia y evaluacion: las apps admiten ensembles, test-time augmentation, evaluacion (Evaluation.yml), estimacion de incertidumbre (Uncertainty.yml), fine-tuning (Config.yml) y ajustes por linea de comandos (--set), ademas de ejecucion por ventanas para procesar volumenes de cualquier tamano con GPUs limitadas. El repo ocupa 43,3 GB y esta bajo licencia Apache-2.0 (aunque cada app hereda la licencia de los pesos originales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible a nivel global; cada app usa la red de su linea base original (redes CNN 2D/3D, U-Nets, Vision Transformers, ensambles Keras, etc.) ejecutadas por KonfAI |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que el conjunto sea MoE) |
| Longitud de contexto | No disponible (modelos de vision por segmentacion; procesamiento por ventanas nativo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (repositorio); licencias por app: Apache-2.0, BSD-3-Clause, MIT, LicenseRef-SAM-License y FreeSurfer Software License Agreement (pesos de SynthSeg) |
| Formato de pesos | Pesos convertidos para KonfAI (formato no especificado; el repo pesa 43,3 GB y las tags incluyen onnx) |

## Arquitectura y entrenamiento

FidOpt segmentation no entrena modelos nuevos: es un port de lineas base existentes. Cada app se define por tres componentes: model.py (la red original reescrita en KonfAI), convert.py (conversion de pesos originales, descargados por URL y verificados con SHA-256 contra la red del autor) y Prediction.yml (las preprocesos y postprocesos como transforms de KonfAI con los ajustes por defecto del autor). Las arquitecturas concretas son las de las publicaciones de origen: das U-Nets Keras para SynthSeg, redes especificas para FastSurferVINN, FCBFormer, LWNet, StarDist 0.9.2, InstanSeg 0.1.2, Cellpose 3.1.1.2, TotalSegmentator, MONAI brats_mri_segmentation y wholeBody_ct_segmentation, Medical SAM3, etc. La model card no aporta detalles de training (tokens, dataset, RLHF/DPO), ya que cada port valida su rendimiento frente al caso del autor original, documentado en un REPORT.md individual.

Lo destacable en terminos de ingenieria es el estratificado de inferencia: las apps que ejecutan la red por ventanas procesan volumenes de cualquier tamano en una GPU de cualquier tamano; las que compilan todas las etapas pueden ejecutarse en KonfAI Edge. Las apps producen un mapa de etiquetas en la rejilla de la imagen, con ids propios, y app.json define la terminologia (terminology) que el benchmark usa para mapear contra el vocabulario de estructuras de cada dataset (por nombre, nunca por id). Adicionalmente soportan ensembles, test-time copies, evaluacion, incertidumbre y fine-tuning de forma nativa.

## Capacidades

- Segmentacion de imagenes medicas 2D y 3D en CT, RM, radiografia, histologia, microscopia y ultrasonido.
- Segmentacion automatica por linea base: cuerpo completo, lobulos pulmonares, ventriculos y parcellation cortical, nucleos celulares, vasos retinianos, polipos, tumores cerebrales, quistes renales, vasos hepaticos y estructuras craneofaciales.
- Segmentacion con prompt en MedicalSAM3 (solo texto) para cabeza fetal o nodulo tiroideo en ultrasonido.
- Inferencia sobre volumenes de cualquier tamano mediante ejecucion por ventanas.
- Ensembles y test-time augmentation para robustez.
- Estimacion de incertidumbre (Uncertainty.yml).
- Evaluacion reproducible (Evaluation.yml).
- Fine-tuning por app (Config.yml).
- Configuracion por linea de comandos (--set).
- Output con terminologia estandarizada via app.json para evaluacion contra vocabularios de estructuras.
- No soporta generacion de texto ni otras capacidades de lenguaje: no es un modelo multimodal de texto; los idiomas de la ficha no aplican.

## Casos de uso

- Radiologia de cuerpo entero en CT: usar CTFM_WholeBody para segmentar 117 estructuras a su resolucion nativa o MONAI_WholeBody para 104 estructuras; el procesamiento por ventanas permite procesar volumenes grandes con una GPU modesta.
- Neuroimagen en RM T1: usar FastSurferVINN para obtener 95 estructuras (aseg y 62 regiones corticales DKT) o SynthSeg/SynthSeg_v1 para parcellation robusta a contraste y resolucion, util en estudios de segmentacion cerebral automatica.
- Neumologia: segmentacion de los dos pulmones y de los cinco lobulos con Lungmask y Lungmask_Lobes sobre CT toracico.
- Oncologia cerebral: MONAI_BraTS para extraer nucleo tumoral no realzado, edema y tumor realzado en glioma multimodal (T1, T1c, T2, FLAIR).
- Patologia digital y microscopia: StarDist_HE o InstanSeg para segmentar nucleos en imagenes H&E o fluorescence, Cellpose_cyto3 para objetos celulares generalistas y Otsu_Nuclei como umbral clasico rapido.
- Cardiologia abdominal/renal: TotalSegmentator_kidney_cysts para quistes renales y TotalSegmentator_liver_vessels para vasos hepaticos y tumores.
- Oftalmologia: LWNet para segmentar vasos retinianos en fotografias de fondo de ojo (DRIVE).
- Gastroenterologia: FCBFormer sobre fotogramas de colonoscopia para segmentar polipos.
- Ultrasonido con prompt: MedicalSAM3 para cabeza fetal o nodulo tiroideo mediante prompt textual.
- Evaluacion de modelos: usar las apps como lineas base reproducibles con Evaluation.yml y Uncertainty.yml, con comparacion de terminologias por app.json.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los REPORT.md de cada app, que recogen las cifras del caso del autor original, pero no se detallan dichos numeros en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el repo pesa 43,3 GB, por lo que la VRAM por app depende de la red concreta (TotalSegmentator y CTFM_WholeBody requieren mas memoria que las apps 2D como Cellpose, StarDist o Otsu).
- GPU recomendadas: no especificadas; cualquiera compatible con CUDA, con ejecucion por ventanas que permite usar GPUs de menor capacidad para volumenes grandes.
- Opciones de despliegue: KonfAI (pip install konfai-apps; konfai-apps infer fideus-labs/fidopt-segmentation:CTFM_WholeBody -i ct.nii.gz -o out), y KonfAI Edge para apps cuyas etapas todas compilan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| FidOpt segmentation (este repo) | Suite de apps KonfAI con lineas base | 20 tareas en CT, RM, microscopia, US, radiografia | Apache-2.0 en repo; cada app conserva licencia original | Hugging Face, 43,3 GB, 19.541 descargas |
| TotalSegmentator | Modelo autocontenido de cuerpo entero en CT | 117 estructuras (v2) y tareas especializadas | Apache-2.0 (single models) | Paquete Python independiente |
| MONAI bundles | Suites de segmentacion medica | wholeBody, brats, etc. | Apache-2.0 | MONAI Model Zoo |
| SynthSeg | Segmentacion cerebral robusta | 30-31 estructuras + parcellation | FreeSurfer / Apache-2.0 en versiones | FreeSurfer y Keras |

Nota: estas alternativas son, en la mayoria de los casos, los propios modelos originales que el repo de fideus-labs porta a KonfAI; no se dispone de comparativas de rendimiento cuantitativas en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia Apache-2.0 del repositorio no cubre todos los pesos; cada app tiene su propia licencia (BSD-3-Clause, MIT, LicenseRef-SAM-License y FreeSurfer Software License Agreement), con implicaciones distintas para uso comercial.
- Las apps de SynthSeg tienen pesos bajo FreeSurfer Software License Agreement: revisar restricciones antes de uso comercial.
- MedicalSAM3 esta bajo LicenseRef-SAM-License: verificar terminos.
- No es un modelo generativo ni de lenguaje; no aplica a tareas de texto, razonamiento o codigo. Los "idiomas" del repo no estan disponibles.
- La segmentacion medica puede fallar en casos fuera de distribucion (contrastes, resoluciones, modalidades distintas a las de entrenamiento) y las apps solo reproducen el caso del autor; hay que revisar cada REPORT.md para conocer que se omite y donde difiere el port.
- Riesgo de que las apps no alcancen exactamente el rendimiento del original: la model card indica que cada una se valida "caso a caso" y que el port puede dejar fuera etapas.
- El repo tiene 43,3 GB; la descarga completa es costosa y conviene bajar solo la app concreta.
- Al ser un port, el mantenimiento depende de las versiones de KonfAI y de los pesos originales descargados por URL con SHA-256.

## Enlaces

- Hugging Face: https://huggingface.co/fideus-labs/fidopt-segmentation
- Proyecto fidopt: https://github.com/fideus-labs/fidopt
- Libreria KonfAI (pip install konfai-apps)
