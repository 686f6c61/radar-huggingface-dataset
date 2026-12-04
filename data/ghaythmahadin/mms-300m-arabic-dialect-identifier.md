# GhaythMahadin/mms-300m-arabic-dialect-identifier

## Resumen

Tamyïz es un modelo de clasificación de audio entrenado para la identificación de dialectos árabes (Arabic Dialect Identification, ADI) a partir de habla. Lo desarrollan Badr M. Abdullah y Matthew Baas, y se distribuye en Hugging Face bajo el identificador GhaythMahadin/mms-300m-arabic-dialect-identifier. El modelo parte del checkpoint preentrenado facebook/mms-300m (arquitectura wav2vec 2.0, 315,7 millones de parámetros) y se ajusta finamente para distinguir cinco variedades: árabe estándar moderno (MSA), egipcio, del Golfo, levantino y magrebí.

El problema que resuelve es concreto: dada una señal de voz en árabe, asignarle una de esas cinco clases dialectales con una puntuación de confianza. Esto es útil en pipelines de recopilación y filtrado de corpus de habla, donde la etiqueta dialectal es un metadato necesario para construir recursos por variedad o para separar MSA del resto.

El modelo se entrena sobre habla de radiodifusión televisiva de Al Jazeera (MGB-3 ADI-5) y se evalúa sobre el benchmark multidominio MADIS-5, donde el autor declara una precisión del 80,73 %. Es relevante por su tamaño contenido (315 M de parámetros, repo de 1,3 GB), su licencia permisiva CC BY 4.0 y su integración directa con la librería transformers mediante el pipeline de clasificación de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 (Transformer sobre representaciones convolucionales de audio) |
| Parametros totales | 315.702.405 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada dependiente de la duración de la señal) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Árabe (y sus variedades: MSA, egipcio, del Golfo, levantino, magrebí) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de entrada | 16 kHz (requisito explícito del autor) |
| Tarea | audio-classification |
| Modelo base | facebook/mms-300m |
| Numero de clases | 5 |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura wav2vec 2.0, un extractor convolucional de características de audio seguido de un codificador Transformer con atención. Se inicializa desde facebook/mms-300m, el checkpoint masivamente multilingüe de Meta para habla, y se ajusta finamente como clasificador de cinco clases sobre habla de radiodifusión televisiva. No se dispone de detalles sobre el número exacto de pasos de entrenamiento, la composición precisa del dataset más allá de su origen (MGB-3 ADI-5, con material de Al Jazeera: noticias, entrevistas, debates y programas), ni sobre el uso de técnicas de aumento de datos o regularización.

El conjunto de entrenamiento es MGB-3 ADI-5, que cubre las cinco variedades objetivo. La innovación principal no está en la arquitectura, sino en el ajuste de un modelo multilingüe de habla de propósito general para una tarea de identificación dialectal concreta, con evaluación en un benchmark multidominio (MADIS-5) para medir robustez frente a variación de dominio y ruido. El autor declara que el modelo se entrenó para tolerar variación en el entorno de grabación y que funciona razonablemente sobre segmentos ruidosos.

## Capacidades

- Clasificación de dialecto árabe en habla: asigna una de cinco etiquetas (MSA, egipcio, del Golfo, levantino, magrebí) con puntuación de confianza por clase.
- Salida probabilística multiclase: el pipeline devuelve una lista de etiquetas ordenadas por confianza, lo que permite umbrales de decisión y análisis de ambigüedad.
- Robustez declarada frente a ruido y variación de entorno de grabación, con ejemplos en la model card de habla ruidosa de grabaciones teatrales antiguas.
- Procesamiento de audio a 16 kHz; requiere remuestreo previo si la señal tiene otra frecuencia.
- Integración nativa con transformers mediante `pipeline("audio-classification")`.
- Capacidad de ejecución en CPU o GPU (`device='cpu'` o `device='cuda'`).
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto ni otras modalidades: es exclusivamente un clasificador de audio.

## Casos de uso

- Filtrado de corpus de habla por dialecto: en un pipeline de recopilación de audio en árabe, el modelo etiqueta cada segmento y permite separar automáticamente las cinco variedades para construir subcorpus equilibrados por dialecto.
- Selección de datos MSA para TTS: el autor cita explícitamente el filtrado de habla en árabe estándar moderno para alimentar sistemas de síntesis de voz, descartando segmentos dialectales que degradarían la calidad del modelo TTS.
- Enrutamiento en atención al cliente: un sistema de voz puede clasificar el dialecto del interlocutor y derivar la llamada a un agente o a un modelo de reconocimiento de habla ajustado a esa variedad.
- Análisis sociolingüístico y de medios: procesamiento de archivos de televisión o radio para cuantificar la presencia de cada variedad en distintos programas y franjas horarias.
- Preetiquetado para anotación humana: el clasificador genera etiquetas iniciales con confianza, reduciendo el coste de anotación manual en proyectos de etiquetado dialectal.
- Segmentación de contenido audiovisual: detección de cambios de dialecto dentro de una emisión para dividir el audio en tramos homogéneos antes de tareas posteriores de transcripción o traducción.
- Control de calidad de datasets multilingües: verificación de que los segmentos etiquetados como una variedad concreta realmente lo son, detectando errores de metadatos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Benchmark | Tarea | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Cross-domain ADI in Speech (MADIS-5) | spoken-arabic-dialect-ID | accuracy | 80,73 % | No |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 315,7 M de parámetros; en precisión completa (fp32) ocupa aproximadamente 1,26 GB de pesos, y en fp16 alrededor de 0,63 GB. Con overhead de activaciones, cabe holgadamente en GPUs de 4 GB o más.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090, A100 o H100 ofrecen un margen amplio, pero el modelo no las necesita. Una GPU de gama de entrada (GTX 1650, RTX 3050) o incluso una iGPU es viable.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo con al menos 2-4 GB de VRAM.
- Ejecución en CPU: viable para volúmenes moderados; el pipeline de transformers admite `device='cpu'`.
- Opciones de despliegue: transformers (pipeline de audio-classification), y exportación a otros runtimes si se convierte el checkpoint; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de audio de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la duración del audio, el hardware y el tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Clases | Licencia | Contexto/entrada |
|---|---|---|---|---|---|
| Tamyïz (este modelo) | 315,7 M | Clasificación de dialecto árabe | 5 | CC BY 4.0 | Audio a 16 kHz |
| facebook/mms-300m | 315,7 M | Reconocimiento de habla multilingüe | no aplica | CC BY-NC 4.0 (uso no comercial) | Audio a 16 kHz |
| Modelos ADI basados en wav2vec 2.0 de la literatura | variable | Clasificación de dialecto árabe | variable | variable | Audio a 16 kHz |

La comparación más directa es con el checkpoint base facebook/mms-300m, del que este modelo hereda la arquitectura y los pesos iniciales, pero que está orientado a reconocimiento de habla y no a clasificación dialectal. Frente a otros clasificadores ADI de la literatura, la ventaja de Tamyïz es su licencia CC BY 4.0 (permite uso comercial con atribución) y su integración directa con transformers. No se dispone de datos de benchmarks de esos modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo cubre cinco clases dialectales; variedades no incluidas (por ejemplo, dialectos de zonas específicas dentro de las cinco grandes categorías) se forzarán a una de las clases existentes, con posible pérdida de granularidad.
- El modelo se entrena con habla de radiodifusión de Al Jazeera, lo que puede introducir sesgo hacia el registro formal y hacia los locutores de ese medio; el rendimiento sobre habla espontánea o conversacional no está cuantificado en la información disponible.
- Riesgo de error en segmentos cortos o con ruido intenso: la confianza declarada en los ejemplos es alta, pero no se documentan tasas de error por duración o relación señal-ruido.
- Requiere audio a 16 kHz; sin remuestreo previo las predicciones pueden degradarse.
- La precisión del 80,73 % es un dato declarado por el autor y no verificado de forma independiente.
- Licencia CC BY 4.0: permite uso comercial y modificaciones siempre que se atribuya la autoría; no hay restricciones adicionales documentadas, pero conviene revisar los términos de los datos de entrenamiento (MGB-3) para usos derivados.
- No es un modelo generativo: no produce transcripciones ni texto, solo etiquetas de clase con probabilidad.
- No se documentan sesgos demográficos por género, edad o región dentro de cada clase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GhaythMahadin/mms-300m-arabic-dialect-identifier
- Modelo base MMS-300m: https://huggingface.co/facebook/mms-300m
- Paper (arXiv 2505.24713): https://arxiv.org/pdf/2505.24713
- Dataset MADIS-5: https://huggingface.co/datasets/badrex/MADIS5-spoken-arabic-dialects
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/badrex/arabic-dialect-identifier-demo
- Recursos MGB-3 ADI: https://arabicspeech.org/adi_resources/mgb3
