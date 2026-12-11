# ImperialCollegeLondon/OpenHeart

## Resumen

OpenHeart es un modelo de segmentación de imágenes médicas basado en nnU-Net v2, desarrollado por el Computational Cardiac Imaging Group del MRC Laboratory of Medical Sciences y el Imperial College London. Su función es segmentar resonancias magnéticas cardíacas de cine en eje corto (short-axis cine cardiac MRI) en tres estructuras: el pool sanguíneo del ventrículo izquierdo (LV), el miocardio del ventrículo izquierdo y el pool sanguíneo del ventrículo derecho (RV). El modelo está entrenado específicamente en cohortes de pacientes con miocardiopatía hipertrófica (HCM).

A diferencia de los modelos generativos de lenguaje, OpenHeart es un modelo discriminativo de segmentación de imágenes, por lo que no genera texto ni admite instrucciones en lenguaje natural. Se distribuye como pesos de nnU-Net v2 con cinco folds de validación cruzada, cada uno entrenado sobre entre 1.039 y 1.040 volúmenes y validado sobre los 259-260 restantes, a partir de un total de 1.299 volúmenes etiquetados procedentes de cinco centros hospitalarios.

Su relevancia radica en que proporciona una segmentación cardíaca reproducible y de código abierto (licencia MIT) integrada en el ecosistema OpenHeart, lo que facilita la investigación en imagen cardíaca sin depender de herramientas propietarias. No obstante, el propio autor lo restringe a uso de investigación y advierte que no debe emplearse para decisiones clínicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, trainer `nnUNetTrainer`, configuración `2d` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | carpeta de resultados nnU-Net (checkpoints `.pth` + ficheros `.json` de configuración), no safetensors ni GGUF |
| Entrada | un volumen de cine en eje corto (NIfTI), un canal |
| Clases de salida | 1 = pool sanguíneo LV, 2 = miocardio LV, 3 = pool sanguíneo RV |
| Folds | 5 folds de validación cruzada (`hcm/fold_0` … `hcm/fold_4`) |
| Datos de entrenamiento | 1.299 volúmenes etiquetados (fin de diástole y fin de sístole) de 5 centros |
| Tamano del repositorio | 1,1 GB |
| Framework | nnU-Net v2 |
| Pipeline | image-segmentation |

## Arquitectura y entrenamiento

OpenHeart emplea nnU-Net v2 en su configuración `2d` con el trainer estándar `nnUNetTrainer`. nnU-Net es un método auto-configurable de segmentación biomédica que determina automáticamente el preprocesado, la arquitectura de red y el esquema de entrenamiento a partir de las propiedades del dataset; en este caso se ha fijado la configuración 2D, lo que implica que el modelo procesa cortes individuales del volumen en lugar de la volumetría completa. La red produce una segmentación multiclase con tres etiquetas (LV blood pool, LV myocardium y RV blood pool).

El entrenamiento se realizó mediante validación cruzada de cinco folds sobre 1.299 volúmenes de cine en eje corto en fin de diástole y fin de sístole, procedentes de pacientes con miocardiopatía hipertrófica de cinco centros distintos. Cada fold se entrenó sobre 1.039-1.040 volúmenes y se validó sobre los 259-260 restantes. La model card no especifica el número de épocas, la función de pérdida concreta ni si se aplicaron técnicas de aumento de datos más allá de las que nnU-Net incorpora por defecto. En inferencia, si no se especifica `folds`, se ejecutan los cinco folds y se promedian sus predicciones; ejecutar un único fold (`folds=[1]` o `--folds 1`) es aproximadamente cinco veces más rápido.

## Capacidades

- Segmentación de resonancia magnética cardíaca de cine en eje corto en tres estructuras: pool sanguíneo del ventrículo izquierdo, miocardio del ventrículo izquierdo y pool sanguíneo del ventrículo derecho.
- Procesamiento de volúmenes en formato NIfTI con un único canal de entrada.
- Inferencia con ensemble de cinco folds mediante promedio de predicciones, o con un solo fold para mayor velocidad.
- Integración directa con el pipeline OpenHeart a través del paso `Segment`.
- Carga estándar en nnU-Net mediante `nnUNetPredictor.initialize_from_trained_model_folder`.
- Descarga selectiva de folds individuales mediante `allow_patterns` en `snapshot_download`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni generación de texto.

## Casos de uso

- Investigación en miocardiopatía hipertrófica: cuantificación automática de volúmenes y masa miocárdica del ventrículo izquierdo y derecho a partir de estudios de cine en eje corto, usando el ensemble de cinco folds para reducir la varianza de la segmentación.
- Análisis de cohortes retrospectivas: procesamiento por lotes de conjuntos de NIfTI con `openheart run cases/ -o out/ --model "$MODEL"`, lo que permite segmentar cientos de estudios de forma reproducible y con licencia MIT.
- Extracción de biomarcadores de imagen: obtención de las máscaras de LV, miocardio y RV que alimentan cálculos posteriores de fracción de eyección, volúmenes telediastólicos y telestólicos o grosor miocárdico en estudios de investigación.
- Comparación de métodos de segmentación: al ser un modelo nnU-Net estándar, sirve como línea base reproducible frente a otros segmentadores cardíacos en publicaciones y evaluaciones.
- Prototipado rápido en pipelines de investigación: integración del paso `Segment` dentro de OpenHeart para encadenar segmentación y análisis en un flujo de trabajo único, con la opción de un solo fold cuando se prioriza la velocidad.
- Docencia y formación en imagen cardíaca: uso de las máscaras generadas como material de apoyo para revisar la anatomía de las cámaras y del miocardio en casos de HCM, siempre en contexto de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Al tratarse de una configuración 2D de nnU-Net, la huella de memoria por corte es moderada, pero no se especifica una cifra concreta.
- GPU recomendadas: no disponible. La model card no indica GPU objetivo ni requisitos mínimos.
- Compatibilidad con GPU de consumo: no confirmada; al ser una red 2D de nnU-Net, es plausible que quepa en GPU de consumo, pero este dato no está documentado y no debe asumirse.
- Opciones de despliegue: nnU-Net v2 (`nnUNetPredictor`) y el pipeline OpenHeart (`openheart run`), ambos documentados en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. La model card solo indica que ejecutar un único fold es aproximadamente cinco veces más rápido que el ensemble de cinco folds, sin cifras absolutas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de benchmarks ni comparaciones con otros segmentadores cardíacos, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en cohortes de miocardiopatía hipertrófica; su precisión en otras poblaciones (por ejemplo, sujetos sanos o pacientes con otras cardiopatías) no se ha evaluado según la model card.
- Uso exclusivo en investigación: el autor indica explícitamente que no debe emplearse para decisiones clínicas.
- No se documentan sesgos demográficos ni la composición detallada de los cinco centros, por lo que se desconoce su comportamiento en subpoblaciones no representadas en el entrenamiento.
- Al ser un modelo de segmentación, no genera texto, por lo que el riesgo de alucinación en el sentido de los modelos de lenguaje no aplica; sin embargo, puede producir segmentaciones erróneas en casos atípicos o de baja calidad de imagen.
- La licencia MIT permite uso comercial, pero la restricción de uso de investigación y la ausencia de validación clínica desaconsejan cualquier aplicación en producción sanitaria sin una validación externa adicional.
- No se especifican requisitos de preprocesado más allá del formato NIfTI de entrada ni la resolución o espaciado esperados; se asume que el pipeline OpenHeart o nnU-Net aplican el preprocesado estándar.
- El repositorio tiene 1,1 GB y cero descargas registradas en el momento de la consulta, lo que sugiere una adopción todavía muy limitada y escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImperialCollegeLondon/OpenHeart
- Repositorio OpenHeart: https://github.com/ImperialCollegeLondon/OpenHeart
- nnU-Net: https://github.com/MIC-DKFZ/nnUNet
- Artículo de nnU-Net (Isensee et al., Nature Methods 18, 203-211, 2021): no se proporciona enlace directo en la información disponible.
