# MIC-DKFZ/nnUNet_msd-pancreas

## Resumen

nnU-Net msd-pancreas (repositorio `MIC-DKFZ/nnUNet_msd-pancreas`) es un modelo de segmentacion semantica 3D de imagenes medicas desarrollado por el grupo MIC-DKFZ (Division de Informatica Medica del Centro Aleman de Investigacion del Cancer, DKFZ). Segmenta tomografias computarizadas (CT) en fase venosa portal para delimitar dos estructuras: el pancreas (etiqueta 1) y la masa pancreatica, ya sea quiste o tumor (etiqueta 2). El modelo se ha entrenado sobre la tarea 07 del Medical Segmentation Decathlon (MSD), Task07_Pancreas, con 281 casos etiquetados procedentes del Memorial Sloan Kettering Cancer Center.

Tecnicamente no es un modelo de lenguaje, sino una red neuronal convolucional 3D de tipo U-Net con bloques residuales (ResEnc), configurada automaticamente por el framework nnU-Net v2. El repositorio publica tres variantes entrenadas con planes distintos: U-Net por defecto (31 M de parametros), ResEnc M (102 M) y ResEnc L (141 M), todas con reescalado a espaciado 2.5 x 0.8027 x 0.8027 mm y procesamiento por parches 3D. Es relevante porque ofrece una linea base reproducible, con pesos abiertos y resultados de validacion cruzada publicados, para tareas de segmentacion pancreatica en investigacion clinica y desarrollo de pipelines de imagen medica.

La licencia CC-BY-SA-4.0 (tanto de pesos como de datos) y el formato nativo de nnU-Net v2 lo convierten en una pieza directamente integrable en flujos de trabajo de investigacion, aunque no sustituye en ningun caso la validacion clinica regulatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D convolucional (nnU-Net v2); variantes ResEnc M y ResEnc L con bloques residuales |
| Parametros totales | 31 M (U-Net por defecto), 102 M (ResEnc M), 141 M (ResEnc L) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de segmentacion de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en precision de entrenamiento, sin cuantizaciones publicadas) |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | CC-BY-SA-4.0 (pesos y datos de entrenamiento) |
| Formato de pesos | Formato nativo de nnU-Net v2 (checkpoint de PyTorch); repo de 3.3 GB; entrada/salida en NIfTI (`.nii.gz`) |

## Arquitectura y entrenamiento

El modelo sigue la metodologia nnU-Net, un framework auto-configurable que deriva hiperparametros (espaciado de reescalado, tamano de parche, profundidad de red, aumentos de datos) a partir de las propiedades estadisticas del dataset. La red es una U-Net 3D con conexiones de salto, entrenada con parches de 40 x 224 x 224 voxeles (U-Net y ResEnc M) o 56 x 320 x 256 (ResEnc L) sobre imagenes reescaladas a 2.5 x 0.8027 x 0.8027 mm. Las variantes ResEnc sustituyen los bloques convolucionales estandar por bloques residuales, lo que aumenta la capacidad y mejora el Dice de validacion cruzada.

El entrenamiento utiliza los 281 casos etiquetados de Task07_Pancreas del MSD, con validacion cruzada de 5 folds y un modelo final `fold_all` (entrenado con todos los casos). No se documenta uso de RLHF, DPO ni tecnicas de aprendizaje por refuerzo, por tratarse de un modelo supervisado de segmentacion. La inferencia puede activar test-time mirroring (TTA) sobre los ejes 0, 1 y 2, lo que mejora ligeramente los resultados a costa de hasta 8 veces mas tiempo de computo. Los resultados de validacion cruzada publicados son: CV Dice 0.6746 para ResEnc M (variante por defecto), 0.6735 para ResEnc L y 0.6663 para la U-Net estandar.

## Capacidades

- Segmentacion semantica 3D de CT abdominal en fase venosa portal.
- Delimitacion del pancreas completo (etiqueta 1).
- Deteccion y segmentacion de masa pancreatica (quiste o tumor, etiqueta 2).
- Procesamiento de volumenes NIfTI completos con salida en la geometria original de la imagen de entrada.
- Tres variantes de red intercambiables (U-Net, ResEnc M, ResEnc L) con distintos compromisos de precision y coste.
- Test-time mirroring opcional (TTA) sobre los tres ejes espaciales.
- Integracion mediante CLI (`nnUNetv2_hub predict`) y API Python (`nnunetv2.hub.load`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Segmentacion automatica de pancreas en estudios de investigacion: el modelo procesa CT en fase venosa portal y devuelve la mascara del pancreas y de la masa, util para cohortes retrospectivas donde el etiquetado manual es inviable.
- Cuantificacion volumetrica de tumores pancreaticos: a partir de la etiqueta 2 se puede calcular el volumen tumoral y su evolucion entre estudios seriados para investigacion en respuesta a tratamiento.
- Preprocesado para pipelines de radiomica: la mascara del pancreas y de la masa sirve como region de interes para extraer caracteristicas de textura y forma en estudios de imagen.
- Generacion de datos etiquetados para entrenar o validar otros modelos: las predicciones de las variantes ResEnc pueden usarse como pseudoetiquetas en conjuntos no anotados (con la cautela habitual sobre ruido de etiqueta).
- Herramienta de anotacion asistida: el modelo propone una segmentacion inicial que un radiologo revisa y corrige, reduciendo el tiempo de delineacion manual en tareas de investigacion.
- Benchmarking de metodos de segmentacion 3D: al publicar los cinco folds y los `summary.json` por caso y etiqueta, el repositorio sirve como referencia reproducible para comparar nuevas arquitecturas en Task07_Pancreas.
- Integracion en flujos de despliegue local: la API Python y el CLI permiten incorporar la segmentacion en scripts de procesamiento por lotes sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de validacion cruzada de nnU-Net (CV Dice, media por etiqueta sobre los 5 folds, con todos los casos de entrenamiento contados una vez):

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (por defecto) | 0.6746 | si |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0.6735 | si |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0.6663 | si |

La model card advierte explicitamente de que esta metrica CV Dice no es comparable con metricas de reto como el Dice por lesion. No se han publicado en la informacion disponible resultados de benchmarks externos (por ejemplo, comparativas con otros metodos sobre el conjunto de test del MSD).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Por el tamano de los parches (hasta 56 x 320 x 256 voxeles) y el numero de parametros (31-141 M), se espera que la inferencia requiera una GPU con al menos 8-16 GB de VRAM, pero este dato no esta confirmado en la documentacion del repositorio.
- GPU recomendadas: no disponible. No se indican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible. No se confirma ni descarta que quepa en GPUs consumer.
- Opciones de despliegue: nnU-Net v2 mediante CLI (`nnUNetv2_hub predict`) y API Python (`nnunetv2.hub.load`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible. La model card indica que el test-time mirroring (`--tta`) puede ser hasta 8 veces mas lento que la inferencia sin TTA, pero no ofrece tiempos absolutos.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de segmentacion pancreatica. Como referencia interna, el propio repositorio compara sus tres variantes (U-Net, ResEnc M y ResEnc L) en la tabla de CV Dice incluida en la seccion de benchmarks. No hay datos de modelos externos (por ejemplo, otras arquitecturas de segmentacion 3D o soluciones comerciales) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento procede de un unico centro (Memorial Sloan Kettering Cancer Center) y de una modalidad concreta (CT en fase venosa portal), por lo que la generalizacion a otros protocolos de adquisicion, equipos o poblaciones no esta garantizada.
- Riesgo de alucinacion: como modelo de segmentacion, puede producir mascaras erroneas o fragmentadas en casos fuera de distribucion (patologia atipica, artefactos, anatomias alteradas por cirugia previa).
- Limitaciones de contexto o idioma: no aplica en el sentido de modelos de lenguaje; la limitacion relevante es la resolucion y el espaciado de la imagen de entrada, reescalada a 2.5 x 0.8027 x 0.8027 mm antes de la red.
- Restricciones de licencia: CC-BY-SA-4.0 obliga a atribuir y a compartir las obras derivadas bajo la misma licencia; conviene revisar implicaciones para uso comercial o productos derivados.
- Caveats para produccion: el CV Dice de 0.67 es una metrica de investigacion; no sustituye la validacion clinica ni la aprobacion regulatoria. La model card advierte de que la metrica no es comparable con metricas de reto como el Dice por lesion. El modelo no debe usarse como unico criterio en decisiones clinicas.
- La inferencia sin TTA es la configuracion por defecto del repositorio; activar `--tta` mejora ligeramente los resultados pero puede multiplicar por hasta 8 el tiempo de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_msd-pancreas
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Paper nnU-Net (Nature Methods, 2021): Isensee, F., Jaeger, P. F., Kohl, S. A., Petersen, J., & Maier-Hein, K. H. (2021). nnU-Net: a self-configuring method for deep learning-based biomedical image segmentation. Nature Methods, 18(2), 203-211.
- Paper del dataset MSD (arXiv:1902.09063): https://doi.org/10.48550/arXiv.1902.09063
- Paper The Medical Segmentation Decathlon (Nature Communications, 2022): https://doi.org/10.1038/s41467-022-30695-9
- Paper nnU-Net Revisited (MICCAI 2024): Isensee, F., Wald, T., Ulrich, C., Baumgartner, M., Roy, S., Maier-Hein, K., & Jaeger, P. F. (2024). nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation. MICCAI 2024.
