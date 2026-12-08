# DKAI-Tech/DKAI-BreastSeg-FTV-v1

## Resumen

DKAI BreastSeg-FTV v1 es un modelo de segmentacion 3D basado en nnU-Net v2, desarrollado por DKAI Tech, para la delimitacion automatica de volumen tumoral funcional (FTV, *functional tumor volume*) en resonancia magnetica de mama con contraste dinamico (DCE-MRI) previa al tratamiento. El modelo resuelve un problema concreto de imagen medica: generar mascaras binarias 3D del tumor a partir de tres canales de entrada (precontraste, postcontraste temprano y sustraccion positiva), con el objetivo de cuantificar el volumen tumoral de forma reproducible en estudios de investigacion.

Tecnicamente es una `PlainConvUNet` 3D en configuracion `3d_fullres` con 30.704.074 parametros entrenables, integrada en el framework nnU-Net v2.8.1 sobre PyTorch 2.8.0. El modelo se entrena y evalua sobre el corpus BreastDCEDL I-SPY2 (784 casos de entrenamiento y 99 de validacion en el fold 0, mas 99 casos de test interno bloqueado), y no sobre el conjunto I-SPY1. La licencia es CC BY 4.0, alineada con la del corpus de entrenamiento.

Su relevancia actual reside en que ofrece un checkpoint reproducible con contrato de entrada documentado, hash SHA-256 verificado y metricas de validacion con intervalos de confianza bootstrap, lo que facilita la comparacion entre grupos de investigacion. No obstante, el propio autor lo restringe a uso de investigacion y advierte explicitamente de que no esta validado para diagnostico clinico ni para planificacion de tratamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2 `PlainConvUNet`, configuracion `3d_fullres` |
| Parametros totales | 30.704.074 parametros entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de segmentacion de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint `.pth` en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (documentacion y metadatos) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `checkpoint_final.pth` dentro de un zip de exportacion nnU-Net (`nnunet-dataset010-ispy2-commercial_v1.0.0.zip`) |
| Framework | nnunetv2 2.8.1, torch 2.8.0+cu128 |
| SHA-256 del checkpoint | `c9afe7f8614192b4e50e2e2b47a7b44c8c7d1736dcf757dad6fd4e8a6df46eeb` |
| Tamano del repositorio | 0,2 GB |
| Entrada | 3 canales NIfTI `.nii.gz`: precontraste (`_0000`), postcontraste temprano (`_0001`), sustraccion positiva `max(early - pre, 0)` (`_0002`) |
| Salida | mascara binaria 3D (0 = fondo, 1 = tumor FTV) en la rejilla de entrada |
| Fold | solo fold 0 (sin ensemble de 5 folds) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net convolucional 3D plana (`PlainConvUNet`) generada por el pipeline automatico de nnU-Net v2 en la configuracion `3d_fullres`. nnU-Net no es una arquitectura fija, sino un sistema que deriva hiperparametros (profundidad, numero de canales por nivel, tamano de parche, estrategia de aumento de datos y postprocesado) a partir de las propiedades estadisticas del dataset. En este caso el resultado es una red convolucional 3D con 30.704.074 parametros entrenables, sin atencion ni componentes transformer.

El entrenamiento se realizo sobre el corpus BreastDCEDL I-SPY2 (DOI TCIA `10.7937/42WQ-TH78`), con un split de 784 casos para entrenamiento y 99 para validacion del fold 0 durante el desarrollo, mas 99 casos de holdout interno bloqueado que no forman parte del zip publico de entrenamiento. Las etiquetas son mascaras funcionales de tipo FTV (con criterio de realce porcentual PE >= 70 %), no contornos estructurales de tumor completo (STV). No se documenta en la informacion disponible el numero exacto de tokens, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO (no aplicables a un modelo de segmentacion). La innovacion tecnica destacable es la congelacion de los ajustes de inferencia (`tile_step_size=0.5`, `use_gaussian=True`, `use_mirroring=True` para TTA, sin postprocesado) y la publicacion del hash SHA-256 del checkpoint para garantizar reproducibilidad. El checkpoint evaluado es `checkpoint_final.pth`, no `checkpoint_best.pth`.

## Capacidades

- Segmentacion 3D binaria de tumor mamario de tipo FTV sobre DCE-MRI pretratamiento con tres canales de entrada.
- Generacion de mascaras volumetricas en la rejilla del estudio de entrada, con calculo directo de volumen en mililitros mediante `voxel_count × prod(header.get_zooms()[:3]) / 1000.0`.
- Inferencia con test-time augmentation (mirroring) y muestreo gaussiano de parches para mejorar la robustez de la prediccion.
- Procesamiento de estudios NIfTI con geometria controlada: se exige que el espaciado de voxel sea correcto en la cabecera y que la orientacion DICOM se mapee a la convencion de entrenamiento (eje 0 = cortes axiales) antes de la inferencia.
- No soporta tool calling, function calling, razonamiento multi-paso ni generacion de texto: es un modelo puramente de vision 3D.
- Capacidades multilingues: no aplica; los metadatos y la documentacion estan en ingles.
- Capacidad especial: cuantificacion de FTV correlacionada con el volumen de referencia (Pearson r = 0,956 en el test interno), lo que permite su uso como medida cuantitativa en estudios longitudinales.

## Casos de uso

- **Benchmarking de investigacion en segmentacion mamaria:** el modelo sirve como linea base reproducible para comparar nuevos metodos de segmentacion FTV sobre el corpus I-SPY2, gracias al contrato de entrada fijo, el hash del checkpoint y las metricas con intervalos de confianza publicadas.
- **Cuantificacion de volumen tumoral en estudios longitudinales:** a partir de la mascara predicha se calcula el FTV en mililitros por estudio, lo que permite analizar la evolucion del volumen tumoral entre exploraciones previas y posteriores al tratamiento en cohortes de investigacion.
- **Preprocesado de pipelines de imagen medica:** la salida binaria 3D puede alimentar etapas posteriores de extraccion de caracteristicas radiómicas o de clasificacion, ya que el modelo entrega mascaras en la misma rejilla que la entrada y sin postprocesado adicional.
- **Auditoria y control de calidad de anotaciones:** comparar las mascaras predichas con las segmentaciones manuales de un estudio permite detectar discrepancias sistematicas y priorizar la revision de casos con Dice bajo (el 6,1 % de los casos del test interno queda por debajo de 0,5).
- **Investigacion sobre subgrupos de tamano tumoral:** dado que el rendimiento decae en tumores pequenos (Dice medio 0,730 en el tercil mas pequeno frente a 0,837 en el mayor), el modelo es util para estudiar la sensibilidad de los metodos de segmentacion en funcion del volumen y disenar estrategias especificas para lesiones pequenas.
- **Despliegue en entornos con GPU modesta para experimentacion:** con un pico de 2,33 GiB de VRAM en una NVIDIA L4, el modelo se puede ejecutar en estaciones de trabajo con GPU de gama media para prototipado e investigacion, sin necesidad de infraestructura de alto rendimiento.
- **Reproduccion de resultados en publicaciones:** al estar el checkpoint congelado y documentados los ajustes de inferencia y la semilla del bootstrap (20261130), otros grupos pueden replicar exactamente las cifras reportadas en el articulo o memoria tecnica asociada.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. La validacion de desarrollo usa el fold 0 de I-SPY2 (n=99) y el test interno bloqueado usa el holdout de I-SPY2 (n=99). El bootstrap emplea 2.000 remuestreos por paciente con semilla 20261130 e intervalos de confianza al 95 %.

| Metrica | Validacion desarrollo (n=99) | Test interno bloqueado (n=99) |
|---|---|---|
| Dice medio (IC 95 %) | 0,8218 [0,7886; 0,8500] | 0,8036 [0,7707; 0,8355] |
| Dice mediano (IC 95 %) | 0,8749 | 0,8629 [0,8274; 0,8885] |
| IoU medio (IC 95 %) | 0,7194 | 0,6969 [0,6604; 0,7346] |
| HD95 mediano, mm (IC 95 %) | no disponible | 4,25 [2,95; 7,66] |
| ASSD medio, mm | no disponible | 4,46 |
| Sensibilidad media | no disponible | 0,815 |
| Precision media | no disponible | 0,841 |
| Correlacion de Pearson del FTV | no disponible | 0,956 |
| Casos con Dice < 0,5 | 5,1 % (5/99) | 6,1 % (6/99) |
| Casos con Dice < 0,7 | no disponible | 17,2 % (17/99) |
| Fallos tecnicos | no disponible | 0 |

Brecha de generalizacion (test interno menos desarrollo): Dice medio -0,0182. Rendimiento por subgrupo de tamano en el test interno: tercil pequeno Dice medio 0,730 (n=29), tercil medio 0,832 (n=41), tercil grande 0,837 (n=29). El autor advierte de que el pseudo Dice por EMA registrado durante el entrenamiento (~0,87) no es una validacion de volumen completo y no debe citarse como rendimiento de test.

## Requisitos de hardware

- **VRAM estimada:** pico de 2,33 GiB en inferencia sobre NVIDIA L4 con los ajustes congelados del modelo.
- **GPU recomendadas:** NVIDIA L4 para el escenario medido; cualquier GPU con al menos 4 GiB de VRAM libre deberia ser suficiente para la inferencia en la configuracion documentada, aunque no se publican mediciones en otras tarjetas.
- **GPU de consumo:** por el reducido consumo de memoria, el modelo cabe en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 3060 de 12 GiB o superiores); no se documentan latencias medidas en estas tarjetas.
- **Opciones de despliegue:** el flujo oficial es nnU-Net v2.8.1 con `nnUNetv2_install_pretrained_model_from_zip` y `nnUNetv2_predict`; requiere definir `nnUNet_results`, `nnUNet_raw` y `nnUNet_preprocessed`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput:** latencia p50 de 13,2 s y p95 de 67,5 s por caso en NVIDIA L4. No se publica throughput agregado ni latencias en otras GPU.
- **Dependencias:** `nnunetv2==2.8.1` y `torch>=2.8.0`; se recomienda CUDA 12.x para inferencia en GPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros modelos de segmentacion FTV sobre el mismo split de I-SPY2, por lo que no es posible establecer una comparativa numerica fiable. A continuacion se resumen las caracteristicas del modelo frente a alternativas genericas de la misma categoria, sin cifras de rendimiento comparables.

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DKAI BreastSeg-FTV v1 | nnU-Net 3D `PlainConvUNet` | 30.704.074 | 3 canales DCE-MRI, parches 3D | CC BY 4.0 | Hugging Face |
| nnU-Net v2 generico (entrenado por el usuario) | nnU-Net 3D | depende del dataset | configurable | Apache 2.0 (framework) | codigo abierto, sin checkpoint especifico de mama |
| Otros segmentadores FTV de I-SPY2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Uso exclusivamente de investigacion:** el autor declara explicitamente que el modelo no esta validado para diagnostico clinico, planificacion de tratamiento ni despliegue, y que no cuenta con aprobacion FDA ni marcado CE.
- **Sin evaluacion externa en I-SPY1:** la prueba externa no se ha realizado porque el mapeo de orientacion no esta resuelto, lo que limita la evidencia de generalizacion a otras cohortes.
- **Un solo fold:** no se emplea ensemble de 5 folds, por lo que la varianza entre particiones no esta caracterizada.
- **Orientacion y lateralidad no verificadas:** los NIfTI de origen usan cosenos directores identidad y no se ha comprobado la orientacion ni la lateralidad, lo que exige un mapeo cuidadoso desde DICOM antes de la inferencia.
- **Solo mascaras FTV:** el modelo no segmenta el tumor estructural completo (STV); usar sus salidas como contornos STV requiere validacion de dominio adicional.
- **Rendimiento debil en tumores pequenos:** Dice medio de 0,730 en el tercil de menor tamano, con un 17,2 % de casos por debajo de 0,7 en el test interno.
- **Riesgo de falsos negativos y positivos:** sensibilidad media de 0,815 y precision media de 0,841 implican que una fraccion no despreciable de voxeles tumorales no se detecta y que parte de la mascara predicha corresponde a tejido no tumoral.
- **Sesgos de la cohorte:** el modelo se entrena solo con I-SPY2, una cohorte concreta de cancer de mama; no se documenta su comportamiento en otras poblaciones, fabricantes de escaner o protocolos de adquisicion.
- **Restricciones de licencia:** CC BY 4.0 exige atribucion; el uso comercial requiere revision legal separada segun el autor, a pesar de que la licencia permita uso comercial con atribucion.
- **Sin garantia:** el modelo se distribuye sin garantia de ningun tipo.
- **Advertencia sobre metricas:** el pseudo Dice por EMA del entrenamiento (~0,87) no debe citarse como rendimiento de test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DKAI-Tech/DKAI-BreastSeg-FTV-v1
- Dataset BreastDCEDL I-SPY2 en Zenodo: https://zenodo.org/records/17578255
- DOI TCIA del dataset: https://doi.org/10.7937/42WQ-TH78
- Perfil del autor en Hugging Face: https://huggingface.co/DKAI-Tech
