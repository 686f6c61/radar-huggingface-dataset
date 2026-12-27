# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-fixed70-s44

## Resumen

`optionb-crnn-lc-hhdonly-aug-n1000-fixed70-s44` es un modelo de reconocimiento de escritura manuscrita (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic`. Se trata de una red convolucional recurrente (CRNN) con decodificación CTC, de arquitectura PyLaia, entrenada desde cero sobre el *split* de líneas HHD Option-B (`cyttic/hhd-optionb-split`). El modelo transcribe líneas de texto manuscrito a texto digital, un problema central en digitalización de archivos históricos y documentos administrativos.

El interés de esta publicación es experimental: forma parte de una curva de aprendizaje (*learning curve*) con 1.000 líneas de entrenamiento procedentes de 74 escritores, bajo un calendario fijo de 70 épocas. El resultado declarado en la model card es CER 0,1105 y WER 0,4467 sobre un conjunto de test de 955 líneas, con datos de aumento activados durante el entrenamiento.

Con 5.329.926 parámetros de pesos, es un modelo ligero, orientado a escenarios de pocos datos y a la evaluación de cómo escala la calidad de transcripción con el volumen de muestras etiquetadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de transcripcion de linea, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no se declara; la tarea es transcripcion de escritura manuscrita) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN de tipo *PyLaia*: cinco bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de un BiLSTM de tres capas que modela la secuencia y una cabeza CTC para la decodificación sin segmentación previa. El modelo se entrenó desde cero (*from scratch*), con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`) y un calendario fijo de 70 épocas. No se emplearon los escritores de desarrollo.

El conjunto de entrenamiento corresponde al *split* HHD Option-B y consta de 1.000 líneas procedentes de 74 escritores, seleccionados mediante subconjuntos anidados de escritores (SUBSET_SEED 42), una configuración típica de estudio de curva de aprendizaje. La decodificación en test se realizó de forma voraz (*greedy*) sobre entrada con expansión de contraste. No se informa del número total de tokens ni de si hubo ajuste con RLHF o DPO (no aplicable en la tarea HTR).

## Capacidades

- Transcripción de líneas de escritura manuscrita a texto plano mediante decodificación CTC.
- Extracción de características visuales secuenciales con 5 bloques convolucionales y modelado de dependencias con BiLSTM de 3 capas.
- Evaluación de curvas de aprendizaje en regímenes de pocos datos (1.000 líneas, 74 escritores).
- Robustez a variaciones de escritura gracias al aumento de datos durante el entrenamiento.
- No soporta tool calling, function calling, agentes ni razonamiento multiturno (no es un modelo de lenguaje generativo).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo *thinking*, visión general, audio): no disponible; el modelo está especializado en imágenes de líneas manuscritas.

## Casos de uso

- Digitalización de archivos históricos: transcripción de líneas manuscritas de documentos escaneados para su indexación y búsqueda posterior; el modelo está entrenado específicamente sobre el corpus HHD.
- Evaluación de curvas de aprendizaje: estudio de cuánto mejora la transcripción al pasar de pocos escritores a más, útil para planificar presupuestos de anotación.
- Procesamiento por lotes de líneas manuscritas: integración en pipelines de OCR/HTR con decodificación *greedy* sobre imágenes contrastadas.
- Etiquetado asistido: pretranscripción automática para que un humano corrija, reduciendo el coste de anotar nuevos corpus con CER 0,1105 de partida.
- Investigación comparativa en HTR: línea base ligera (5,3 M de parámetros) frente a modelos más grandes para medir escalado y coste.
- Despliegue en entornos con pocos recursos: al ser de 5,3 M de parámetros y formato safetensors, es viable en CPU o GPU de gama baja para validación rápida.
- Análisis de robustez frente a aumento de datos: reproducir el experimento con o sin `pinkas_augment.py` para cuantificar su impacto en CER/WER.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Test HHD Option-B (955 lineas, greedy, entrada con expansion de contraste) | CER | 0,1105 |
| Test HHD Option-B (955 lineas, greedy, entrada con expansion de contraste) | WER | 0,4467 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los datos del conjunto de test indicados por el autor.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; con 5,3 M de parámetros el peso en FP32 ronda los 21 MB, por lo que la inferencia es viable en CPU y en cualquier GPU integrada o consumer.
- GPU recomendadas: no disponible; el modelo es lo bastante pequeño para no requerir GPUs de centro de datos (A100, H100) ni RTX 4090 para inferencia.
- Cabe en GPU consumer: sí, por tamaño (formato safetensors, 5,3 M de parámetros); no se especifican requisitos de memoria para lotes grandes.
- Opciones de despliegue: no disponible; al ser un CRNN CTC estilo PyLaia, lo natural es desplegarlo con la librería PyLaia/Laia o con el código de inferencia del autor, no con vLLM, Ollama o TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada más allá de la familia de CRNN CTC estilo PyLaia. Se indican los datos conocidos del modelo frente a la categoría general:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/optionb-crnn-lc-hhdonly-aug-n1000-fixed70-s44 | 5.329.926 | no disponible | MIT | Hugging Face |
| Otros CRNN CTC estilo PyLaia | no disponible | no disponible | no disponible | no disponible |
| Modelos HTR transformer (p. ej. TrOCR) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo 1.000 líneas de 74 escritores: probablemente generaliza mal a escritores y estilos fuera del subconjunto HHD Option-B.
- WER de 0,4467 en test: la tasa de error por palabra es alta, por lo que el texto generado requiere revisión humana en producción.
- No se declaran idiomas soportados; la interpretación del texto depende del vocabulario y de los datos del corpus HHD.
- Riesgo de alucinación en el sentido de transcripciones incorrectas: no hay control de fiabilidad por token; se recomienda validación con CER/WER.
- Licencia MIT permite uso comercial, pero el modelo se publica como experimento de curva de aprendizaje y sin garantías.
- No incluye pipeline de preprocesado estándar en el repo; debe replicarse la expansión de contraste usada en test.
- No disponible información sobre sesgos, datos de entrenamiento detallados ni latencia.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-fixed70-s44
- Split de datos referenciado: `cyttic/hhd-optionb-split` (en Hugging Face)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
