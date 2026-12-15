# FactGridCuneiform/Winter2026-2027-Kaggle-Line-Segmenter

## Resumen

Winter2026-2027-Kaggle-Line-Segmenter (checkpoint `run6_heights_s1`) es un modelo de segmentación de imagen basado en U-Net con encoder ResNet-34 que detecta las líneas de texto en fotografías de tablillas cuneiformes. Lo desarrolla FactGridCuneiform dentro del proyecto Winter2026-2027-Kaggle-Line-Segmenter, y es el modelo por defecto de ese repositorio. Para cada línea detectada devuelve un polígono, una línea base, un ángulo y una puntuación de confianza, lo que permite pasar de la imagen de la tablilla a una estructura de líneas utilizable para transcripción asistida.

El modelo resuelve un paso previo habitual en la digitalización de tablillas: separar las líneas de signos antes de aplicar reconocimiento de signos o transcripción. Su relevancia actual radica en que trabaja sobre fotografías de campo con orientaciones variables y scripts distintos (babilonio antiguo y neo, asirio antiguo y neo), y en que se ejecuta en CPU en unos pocos segundos por imagen, lo que lo hace viable en flujos de trabajo de humanidades digitales sin infraestructura GPU.

La arquitectura es una U-Net con encoder ResNet-34 preentrenado en ImageNet, entrada de 1.024 px en el lado largo y ventanas de entrenamiento de 768 px. El modelo ocupa unos 0,1 GB en el repositorio y se distribuye bajo licencia CC BY-NC-SA 4.0, por lo que su uso comercial está prohibido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-34 (pesos ImageNet) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 1.024 px en el lado largo, ventanas de entrenamiento de 768 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

El modelo es una U-Net cuyo encoder es una ResNet-34 inicializada con pesos de ImageNet. La entrada se normaliza a 1.024 px en el lado largo y durante el entrenamiento se usan ventanas de 768 px. La red produce cuatro salidas a un cuarto de la resolución de entrada: kernel de línea, banda de línea, orientación codificada como (sin 2θ, cos 2θ) y altura de línea en dos canales. A partir de estas salidas, el código del repositorio extrae polígonos, líneas base, ángulos y puntuaciones por línea.

El entrenamiento utilizó 507 caras de tablilla: 396 de eBL (babilonio antiguo y neo, asirio antiguo y neo), 84 caras de CDLI de asirio antiguo marcadas a mano y 27 caras de Heidelberg con líneas dibujadas a mano; se reservaron 49 caras para validación. Se entrenó durante 40 épocas con AdamW, schedule one-cycle, precisión mixta y semilla 1. El checkpoint publicado es el de mejor combinación de recall y precisión en validación.

## Capacidades

- Segmentación de líneas de texto en fotografías de tablillas cuneiformes, devolviendo polígono, línea base, ángulo y puntuación por línea.
- Detección de orientación de línea mediante codificación (sin 2θ, cos 2θ) y estimación de altura de línea.
- Procesamiento de fotografías que muestran varias caras de una tablilla mediante la opción `--views auto`.
- Generación de recortes (`--crops`) y superposiciones visuales (`--overlays`) para inspección.
- Ejecución en CPU a unos pocos segundos por imagen.
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades multilingües: es exclusivamente un modelo de visión.

## Casos de uso

- Digitalización de fondos museísticos: aplicar el segmentador a fotografías de tablillas para obtener automáticamente la estructura de líneas antes de pasarlas a un sistema de transcripción o catalogación.
- Transcripción asistida en proyectos de humanidades digitales: usar los polígonos y líneas base como guía para que un transcriptor humano o un modelo de reconocimiento de signos trabaje línea a línea.
- Control de calidad de anotaciones existentes: comparar las líneas predichas con anotaciones manuales (por ejemplo, las de Heidelberg o CDLI) para detectar líneas omitidas o mal delimitadas.
- Procesamiento por lotes de colecciones fotográficas: el bajo coste en CPU permite ejecutar el modelo sobre cientos de imágenes en un servidor sin GPU, generando recortes y superposiciones para revisión posterior.
- Preparación de datasets para reconocimiento de signos: los recortes por línea que genera el modelo sirven como entrada a modelos de clasificación de signos o de OCR cuneiforme.
- Investigación sobre scripts y cronología: las métricas por script (asirio neo, babilonio neo, asirio antiguo, babilonio antiguo) permiten estudiar en qué períodos la segmentación automática es más fiable y priorizar la revisión manual.
- Integración en pipelines de publicación: generar superposiciones visuales que acompañen a ediciones digitales de tablillas, indicando al lector dónde se sitúa cada línea.

## Benchmarks y rendimiento

Recall se define como la proporción de líneas anotadas emparejadas con una línea predicha dentro de 0,35 espaciados de línea; la precisión se mide solo en caras con al menos el 90 % de sus signos anotados.

| Conjunto de test | Caras | Recall | Precision | Primera linea a menos de 0,5 espaciados |
|---|---|---|---|---|
| eBL, todos los scripts | 761 | 0,94 | 0,91 | 87 % |
| eBL, neoasirio | 160 | 0,90 | 0,89 | 60 % |
| eBL, neobabilonio | 183 | 0,94 | 0,91 | 83 % |
| eBL, asirio antiguo | 91 | 0,93 | 0,90 | 86 % |
| eBL, babilonio antiguo | 327 | 0,97 | 0,91 | 96 % |
| Heidelberg, lineas dibujadas a mano | 9 | 0,97 | 1,00 | no disponible |

En fotografías pequeñas, por debajo de 60 px por línea, el recall cae a 0,73.

## Requisitos de hardware

- Inferencia en CPU: el autor indica que se ejecuta en CPU a unos pocos segundos por imagen; no se especifica el número de núcleos ni la memoria RAM necesaria.
- VRAM estimada para GPU: no disponible; el tamaño del repositorio es de 0,1 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; no se publican requisitos ni pruebas en GPU.
- Cabe en GPU consumer: sí, por tamaño del checkpoint (0,1 GB), aunque no hay datos de rendimiento en GPU.
- Opciones de despliegue: script propio del repositorio `line_segmentation.segment.segment_images` (PyTorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: unos pocos segundos por imagen en CPU; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables de segmentación de líneas cuneiformes con los que establecer una comparativa cuantitativa. Los datos disponibles se limitan a los resultados del propio modelo frente a anotaciones de eBL y Heidelberg.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial. Los datos de entrenamiento incluyen fotografías de eBL (CC BY-NC 4.0), British Museum (CC BY-NC-SA 4.0), CDLI (uso no comercial) y anotaciones de Heidelberg (Dencker et al. 2020), lo que refuerza la restricción no comercial.
- Caída de rendimiento en fotografías pequeñas: por debajo de 60 px por línea el recall baja a 0,73.
- Menor fiabilidad en la primera línea en neoasirio: solo el 60 % de las primeras líneas quedan dentro de 0,5 espaciados, frente al 96 % en babilonio antiguo.
- La precisión solo se evalúa en caras con al menos el 90 % de los signos anotados, por lo que puede estar sobreestimada en caras parcialmente anotadas.
- El conjunto de Heidelberg con líneas dibujadas a mano tiene solo 9 caras, por lo que sus métricas tienen poca significación estadística.
- No se publican parámetros totales, requisitos de memoria ni datos de cuantización; cualquier despliegue en producción requiere medir estos aspectos por cuenta propia.
- Es un modelo de segmentación de líneas, no de reconocimiento de signos: no transcribe ni interpreta el contenido de las tablillas.
- No se documentan sesgos ni riesgos de alucinación en el sentido de modelos generativos, pero sí la posibilidad de falsos positivos y líneas omitidas, que deben revisarse manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/FactGridCuneiform/Winter2026-2027-Kaggle-Line-Segmenter
- Repositorio de código: https://github.com/TokenWorks-LLC/Winter2026-2027-Kaggle-Line-Segmenter
- Dataset eBL (Lewenstein et al. 2026): https://doi.org/10.5334/johd.503
- Anotaciones de Heidelberg (Dencker et al. 2020): referencia citada en la model card, sin URL disponible
