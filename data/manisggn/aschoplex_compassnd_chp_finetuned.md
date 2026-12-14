# manisggn/Aschoplex_compassnd_chp_finetuned

## Resumen

Aschoplex_compassnd_chp_finetuned es un conjunto de pesos de segmentacion de imagen medica desarrollado por el usuario manisggn, orientado a la delimitacion automatica del plexo coroideo (choroid plexus, ChP) en resonancias magneticas cerebrales tridimensionales ponderadas en T1. El modelo parte del proyecto original ASCHOPLEX del grupo FAIR-Unipd y ha sido reajustado (fine-tuning) sobre anotaciones manuales del cohorte multi-centro COMPASS-ND, un estudio canadiense de neuroimagen sobre deterioro cognitivo y demencias.

Tecnicamente no es un modelo de lenguaje, sino un ensemble de cinco redes neuronales convolucionales y transformerias 3D: tres instancias de DynUNet y dos de UNETR, todas con parche de entrada de 128 voxeles y entrenadas con combinaciones distintas de funciones de perdida (Dice, Dice+CrossEntropy). La inferencia se ejecuta de forma secuencial sobre GPU mediante MONAI 1.0.1 y PyTorch 1.13.1, y produce una mascara binaria en formato NIfTI en el espacio de la imagen original, junto con el volumen estimado del plexo coroideo en milimetros cubicos.

Su relevancia es acotada pero concreta: el plexo coroideo es una estructura implicada en la barrera hematoencefalica y en procesos neuroinflamatorios, y su segmentacion manual es lenta y variable entre observadores. Este repositorio empaqueta checkpoints, configuraciones MONAI y un script de inferencia reproducible, con licencia Apache 2.0, lo que facilita su uso en investigacion clinica sin friccion de acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 3x DynUNet + 2x UNETR (segmentacion 3D) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: parches 3D de 128 voxeles) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision original) |
| Idiomas soportados | no aplica (procesa imagenes MRI, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch (`best_metric_model.pt`), configuraciones MONAI, script Python |
| Tamano del repositorio | 0,8 GB (aprox. 770 MB de checkpoints) |
| Modalidad de entrada | MRI T1 3D en formato NIfTI (`.nii.gz`) |
| Salida | Mascara binaria NIfTI + volumen ChP en mm³ |
| Entorno validado | Python 3.9, PyTorch 1.13.1+cu117, MONAI 1.0.1, NumPy 1.23.5 |
| Hardware probado | NVIDIA RTX A6000 (48 GB VRAM) |

## Arquitectura y entrenamiento

El ensemble combina dos familias de arquitecturas de segmentacion medica implementadas en MONAI. DynUNet es una U-Net 3D con conexiones residuales y convoluciones adaptadas al tamano del parche, adecuada para estructuras pequenas con bordes poco definidos. UNETR es un transformer 3D que tokeniza el volumen en parches y aplica auto-atencion, lo que aporta un campo receptivo global que complementa la vision local de las CNN. Los cinco modelos se entrenaron de forma independiente con funciones de perdida distintas: tres variantes de DynUNet (`DiceCE_1_0`, `DiceCE_4_0`, `Dice_2_0`) y dos de UNETR (`DiceCE_0_0`, `DiceCE_3_0`), lo que introduce diversidad en el ensemble.

El reajuste se realizo sobre anotaciones manuales de plexo coroideo del cohorte COMPASS-ND, multi-centro, lo que expone al modelo a variabilidad de escaneres y protocolos. No se documentan en la informacion disponible el numero de sujetos, el volumen de tokens o parches de entrenamiento, ni si se aplicaron tecnicas de aumento de datos especificas. La inferencia ejecuta los cinco modelos de forma secuencial para reducir el pico de memoria GPU, y agrega las predicciones en una unica mascara binaria.

## Capacidades

- Segmentacion automatica 3D del plexo coroideo en MRI T1 ponderada.
- Ensemble de cinco modelos con agregacion de predicciones para reducir varianza.
- Salida en espacio nativo de la imagen original (NIfTI) y calculo del volumen en mm³.
- Procesamiento de estudios multi-centro (entrenado sobre COMPASS-ND).
- Ejecucion local en GPU NVIDIA sin dependencia de servicios en la nube.
- Script de inferencia CLI con argumentos de entrada y directorio de salida.
- No soporta tool calling, agentes, texto ni razonamiento multimodal mas alla de la imagen medica.

## Casos de uso

- Investigacion en neuroimagen: cuantificar el volumen del plexo coroideo en cohortes de pacientes con deterioro cognitivo, usando el modelo para procesar lotes de T1 en un pipeline reproducible con MONAI.
- Estudios de neuroinflamacion: correlacionar el volumen de ChP con biomarcadores de liquido cefalorraquideo o PET, aprovechando la salida volumetrica en mm³ que genera el script.
- Analisis longitudinal: segmentar la misma estructura en exploraciones seriadas de un mismo sujeto para medir cambios de volumen a lo largo del tiempo, con la ventaja de que el ensemble reduce la variabilidad entre ejecuciones.
- Validacion de pipelines de segmentacion: usar los cinco checkpoints como referencia para comparar con otros metodos (p. ej. nnU-Net) en tareas de segmentacion de estructuras pequenas.
- Docencia y formacion: emplear el repositorio como ejemplo funcional de ensemble MONAI con configuraciones DynUNet y UNETR en un entorno controlado.
- Preprocesado de datasets: generar mascaras de ChP como paso previo a estudios de armonizacion o de extraccion de caracteristicas morfometricas.
- Reproducibilidad de resultados: al estar los pesos y configuraciones publicados con licencia Apache 2.0, permite replicar experimentos de segmentacion sin depender de codigo propietario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye valores de Dice, IoU ni comparaciones cuantitativas con otros metodos. El unico dato de rendimiento es una estimacion provisional de tiempo de inferencia de 2 a 10 minutos por exploracion en una RTX A6000, que el propio autor califica como no medida.

## Requisitos de hardware

- GPU NVIDIA compatible con CUDA obligatoria; la inferencia en CPU no esta soportada ni validada.
- GPU probada: NVIDIA RTX A6000 con 48 GB de VRAM. No se documenta el minimo de VRAM necesario.
- VRAM estimada: no disponible; los cinco modelos se ejecutan secuencialmente para reducir el pico de memoria, lo que sugiere que el requisito por modelo es menor que el total.
- Cabe en GPU de consumo: no confirmado. Dado el tamano de los checkpoints (unos 770 MB en total) y la ejecucion secuencial, es plausible en GPUs de 12-24 GB, pero no hay validacion publicada.
- Despliegue: script Python propio (`run_inference.py`) sobre PyTorch 1.13.1 y MONAI 1.0.1; requiere el paquete `einops` para UNETR.
- Latencia estimada: 2-10 minutos por escaner en RTX A6000 (estimacion provisional del autor, no medida).
- Almacenamiento: aproximadamente 770 MB de checkpoints mas dependencias.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Aschoplex_compassnd_chp_finetuned | Ensemble 3D (DynUNet + UNETR) | MRI T1 3D | Apache 2.0 | Hugging Face |
| ASCHOPLEX original (FAIR-Unipd) | Ensemble 3D sobre dataset propio | MRI T1 3D | no disponible en la informacion | GitHub |
| nnU-Net | CNN 3D auto-configurada | Multiples modalidades | Apache 2.0 | GitHub |
| MONAI UNETR / DynUNet base | Arquitecturas individuales | Volumenes 3D | Apache 2.0 | MONAI Model Zoo |

No se dispone de datos cuantitativos de rendimiento para establecer una comparacion numerica con estas alternativas. La diferencia principal frente al ASCHOPLEX original es el reajuste sobre COMPASS-ND, que adapta el modelo a la distribucion de ese cohorte multi-centro.

## Limitaciones y advertencias

- Modelo de investigacion: no esta validado para uso clinico ni diagnostico; no debe emplearse para decisiones medicas.
- Solo segmenta plexo coroideo en T1 3D; no es un modelo generalista ni procesa otras modalidades (T2, FLAIR, PET) ni texto.
- Requiere GPU NVIDIA; la inferencia en CPU no esta soportada, lo que limita su despliegue en entornos sin acelerador.
- Dependencia de versiones concretas (PyTorch 1.13.1, MONAI 1.0.1, Python 3.9) que pueden complicar la instalacion en entornos modernos.
- El ensemble ejecuta cinco modelos secuencialmente, con tiempos de 2-10 minutos por escaner, poco adecuado para procesamiento masivo en tiempo real.
- Riesgo de sesgo hacia la distribucion de COMPASS-ND: el rendimiento puede degradarse en escaneres con protocolos, fabricantes o poblaciones distintas a las del entrenamiento.
- No se publican metricas de validacion (Dice, sensibilidad, especificidad), por lo que no es posible evaluar su precision a priori.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion clinica desaconseja cualquier aplicacion medica directa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/manisggn/Aschoplex_compassnd_chp_finetuned
- Repositorio original ASCHOPLEX: https://github.com/FAIR-Unipd/ASCHOPLEX
- MONAI: https://monai.io/
- DOI del repositorio: 10.57967/hf/11733
