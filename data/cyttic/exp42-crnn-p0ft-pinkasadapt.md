# cyttic/exp42-crnn-p0ft-pinkasadapt

## Resumen

exp42-crnn-p0ft-pinkasadapt es un modelo de reconocimiento óptico de escritura manuscrita (HTR, por sus siglas en inglés) desarrollado por el usuario cyttic. Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, especializada en la lectura de líneas de texto manuscrito del corpus Pinkas, un conjunto de manuscritos históricos en hebreo. El modelo parte de un checkpoint previo del mismo autor (`exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`) y se ha ajustado finamente sobre 564 líneas reales procedentes de 18 páginas del corpus Pinkas.

Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea muy concreta: transcribir líneas de manuscritos históricos. No es un modelo de lenguaje general ni un modelo multimodal; su función es puramente de reconocimiento de texto en imagen. Su relevancia radica en el nicho de digitalización de patrimonio documental, donde los modelos genéricos de OCR rinden mal sobre escritura manuscrita histórica.

La model card reporta métricas de validación sobre 3 páginas (108 líneas) con contraste estirado y decodificación voraz: CER de 0,1723 y WER de 0,5509. El modelo se distribuye con licencia MIT y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (datos de entrenamiento en hebreo historico, segun el corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con función de pérdida CTC, el esquema clasico para reconocimiento de texto en imagen: una pila convolucional extrae características de la imagen de la línea, una capa recurrente modela la secuencia y la decodificación CTC alinea la salida con la transcripción sin necesidad de segmentación explícita por carácter. No se dispone de detalles sobre el número de capas, canales o unidades recurrentes en la información proporcionada.

El entrenamiento consiste en un ajuste fino (finetune) desde el checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, con semilla 42, sobre 564 líneas reales de 18 páginas del corpus Pinkas. El corpus Pinkas procede del dataset publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). La model card indica que la evaluación se realizó con contraste estirado y decodificación voraz sobre 3 páginas de desarrollo (108 líneas). No se especifica si hubo aumento de datos, composición exacta del conjunto de entrenamiento ni técnicas de regularización.

## Capacidades

- Reconocimiento de líneas de texto manuscrito histórico mediante OCR/HTR.
- Transcripción a nivel de carácter y de palabra con decodificación CTC (voraz en la evaluación reportada).
- Especialización en escritura manuscrita del corpus Pinkas (manuscritos hebreos históricos).
- Ajuste fino adicional sobre datos reales del dominio objetivo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingües documentadas.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras modalidades fuera del OCR de líneas.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo transcribe líneas de documentos del corpus Pinkas, adecuado para proyectos de patrimonio documental que necesitan texto plano a partir de imágenes de manuscritos.
- Creación de corpus de investigación: permite generar transcripciones automáticas de manuscritos históricos para análisis lingüístico, histórico o paleográfico, con revisión humana posterior dada la tasa de error reportada.
- Indexación y búsqueda en archivos: al convertir imágenes de líneas en texto, facilita la búsqueda por palabras clave en colecciones digitalizadas de manuscritos.
- Preprocesamiento para pipelines de NLP histórica: las transcripciones sirven como entrada a modelos de lenguaje o análisis estadístico de textos históricos.
- Punto de partida para ajuste fino en dominios similares: al ser un checkpoint pequeño (5,3 M de parámetros) con licencia MIT, puede reentrenarse sobre otros corpus de manuscritos con recursos limitados.
- Evaluación comparativa de HTR: sirve como línea base ligera para comparar técnicas de reconocimiento de escritura manuscrita en corpus históricos.
- Prototipado en entornos con hardware modesto: su tamaño reducido permite experimentar en CPU o GPU de gama baja.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1723 | 3 paginas de desarrollo (108 lineas), contraste estirado, decodificacion voraz |
| WER | 0,5509 | 3 paginas de desarrollo (108 lineas), contraste estirado, decodificacion voraz |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo ocupa del orden de decenas de MB en precisión completa, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una GTX 1650 o superior basta.
- Cabe en GPU consumer: sí, en todas las gamas, e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: no se documentan opciones específicas (vLLM, llama.cpp, Ollama, TGI); al ser un modelo CRNN de OCR, requeriría un wrapper de inferencia propio con el código de preprocesado de imágenes correspondiente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de HTR sobre el corpus Pinkas ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El CER de 0,1723 y el WER de 0,5509 indican una tasa de error elevada; las transcripciones requieren revisión humana antes de su uso en producción.
- La evaluación se realizó sobre solo 3 páginas (108 líneas), una muestra muy pequeña que limita la fiabilidad de las métricas.
- El modelo está especializado en el corpus Pinkas; su rendimiento fuera de ese dominio (otras escrituras, otros idiomas, documentos modernos) es desconocido y probablemente deficiente.
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus histórico limitado puede reflejar particularidades de esa colección.
- Riesgo de alucinación: en modelos CTC la salida está restringida al vocabulario aprendido, pero pueden producirse sustituciones y omisiones sistemáticas en zonas de baja calidad de imagen.
- Licencia MIT: permite uso comercial y modificación, pero el corpus de entrenamiento (Pinkas, CC-BY-4.0) impone obligaciones de atribución sobre los datos originales.
- No se especifican requisitos de preprocesado más allá del contraste estirado usado en la evaluación; un preprocesado distinto puede degradar el rendimiento.
- No hay información sobre el vocabulario de salida ni sobre el manejo de caracteres fuera de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-pinkasadapt
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible el enlace directo en la información proporcionada.
