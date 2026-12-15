# cyttic/exp42-crnn-hhdaugft-aug-k6p-seed43

## Resumen

`cyttic/exp42-crnn-hhdaugft-aug-k6p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor `cyttic` como parte de una serie de experimentos (exp42) sobre lectura de líneas de manuscritos históricos. El modelo es un finetune de `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 43, entrenado sobre 136 líneas reales del dataset Pinkas procedentes de 6 páginas de adaptación, con aumento de datos activado en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`).

Con 5.329.926 parámetros, se trata de un modelo compacto orientado a una tarea muy específica: la transcripción de líneas de manuscritos del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). En las 3 páginas de validación (108 líneas, con contraste estirado y decodificación greedy) obtiene un CER de 0.1697 y un WER de 0.5258. Su relevancia es acotada: es un artefacto de investigación reproducible (incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento) más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por linea, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN con decodificacion CTC: una parte convolucional extrae características de la imagen de la línea de texto y una parte recurrente modela la secuencia antes de la capa de salida CTC, que permite alinear la predicción con la transcripción sin segmentación explícita a nivel de carácter. Se desconoce el detalle exacto de capas, canales y dimensiones ocultas, ya que la model card no los especifica.

El entrenamiento parte del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` y se finetunea con semilla 43 sobre 136 líneas reales del dataset Pinkas correspondientes a 6 páginas de adaptación. Durante el entrenamiento se aplica aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`. No se indica el número de épocas, la tasa de aprendizaje ni si hubo fases adicionales de ajuste. El modelo se evaluó con decodificación greedy sobre 3 páginas de desarrollo (108 líneas) con contraste estirado, obteniendo CER 0.1697 y WER 0.5258.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (OCR de línea completa), orientado al dataset Pinkas.
- Decodificación CTC sin necesidad de segmentación previa por caracteres.
- Finetune específico sobre escritura histórica del dataset Pinkas.
- Aumento de datos integrado en el pipeline de entrenamiento (no en inferencia).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües documentadas.
- No es un modelo de generación de texto ni de visión general: su única función es la transcripción OCR de líneas.

## Casos de uso

- Digitalización de manuscritos históricos del dataset Pinkas: el modelo transcribe líneas completas de páginas escaneadas, lo que permite construir corpus de texto a partir de archivos históricos con un CER de aproximadamente 0.17 en el conjunto de desarrollo.
- Investigación en OCR de escritura histórica: sirve como línea base reproducible (semilla fija, datos y scripts incluidos) para comparar técnicas de aumento de datos o arquitecturas CRNN en el mismo dataset.
- Pipelines de transcripción por línea: al ser un modelo de 5,3 millones de parámetros, puede ejecutarse en CPU o GPU modesta dentro de un flujo que recorta líneas de una página y las pasa secuencialmente al modelo.
- Evaluación comparativa de checkpoints: el repositorio incluye `results.json` y `dev_predictions.tsv`, lo que facilita la comparación con otros runs de la serie exp42 sobre las mismas páginas de desarrollo.
- Prototipado de sistemas de búsqueda documental: las transcripciones generadas pueden indexarse para búsqueda por texto en archivos históricos, aceptando el nivel de error actual del modelo.
- Docencia y experimentación en CTC: por su tamaño reducido y su licencia MIT, es adecuado para estudiar el funcionamiento de CRNN + CTC en un caso real con datos públicos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0.1697 |
| WER | 0.5258 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parámetros en safetensors, el peso en precisión completa ronda los 21 MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y la inferencia en CPU es viable para volúmenes moderados.
- Cabe en GPU consumer: sí, en cualquier modelo actual.
- Opciones de despliegue: no disponible en la información proporcionada; al ser un modelo CRNN con pesos safetensors, requeriría cargarse con el código de inferencia del autor (no incluido en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna de la misma serie, el checkpoint base `cyttic/optionb-crnn-hhdonly-aug-s42` es el punto de partida del finetune, pero no se han publicado métricas de ese checkpoint en la información disponible para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está especializado en el dataset Pinkas; su rendimiento fuera de ese dominio (otras escrituras, idiomas o tipos de documento) no está documentado y previsiblemente será pobre.
- El WER de 0.5258 es alto: aunque el CER es moderado, la tasa de error por palabra implica que las transcripciones requieren revisión humana para muchos usos.
- Las métricas se obtuvieron con contraste estirado y decodificación greedy sobre solo 3 páginas (108 líneas); la varianza de la evaluación es elevada.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera de distribución.
- La licencia MIT permite uso comercial, pero el dataset Pinkas subyacente tiene licencia CC-BY-4.0, por lo que deben respetarse las condiciones de atribución de los datos.
- No se incluye código de inferencia ni pipeline en el repositorio; el tamaño del repo es de 0.0 GB según los metadatos del Hub, lo que puede indicar que los pesos no están realmente disponibles o que el repo está vacío en el momento de la consulta.
- El modelo no es apto para tareas de generación de texto, razonamiento o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k6p-seed43
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
