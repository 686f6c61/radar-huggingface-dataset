# cyttic/exp42-crnn-real-aug-k12p

## Resumen

exp42-crnn-real-aug-k12p es un modelo de reconocimiento óptico de caracteres (OCR) de escritura manuscrita histórica, concretamente un lector CRNN con decodificación CTC, publicado por el usuario cyttic en Hugging Face. No se trata de un modelo de lenguaje generativo, sino de un sistema de visión especializado en transcribir líneas de texto manuscrito procedentes del corpus Pinkas, un conjunto de documentos históricos judíos. El modelo se ha entrenado desde cero (finetune from scratch) con la semilla 42 y constituye el piloto de una serie de experimentos denominada exp42.

El modelo contiene 5.329.926 parámetros y se distribuye en formato safetensors bajo licencia MIT. El entrenamiento se realizó sobre 326 líneas reales del corpus Pinkas, extraídas de 12 páginas adaptadas, aplicando aumentación de datos en tiempo de entrenamiento mediante el script pinkas_augment.py. En el conjunto de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy) alcanza un CER de 0,1428 y un WER de 0,4611.

Su relevancia es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, orientado a experimentación con OCR de manuscritos históricos. No dispone de pipeline declarado ni de información sobre idiomas soportados más allá de la inferible del corpus de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (convolutional recurrent neural network) con salida CTC para el reconocimiento de secuencias de texto manuscrito. Este tipo de red combina capas convolucionales para la extracción de rasgos visuales con capas recurrentes que modelan la secuencia de caracteres, y emplea la función de pérdida Connectionist Temporal Classification para alinear la imagen de entrada con la transcripción sin necesidad de segmentación previa a nivel de carácter. El modelo se ha entrenado desde cero, sin inicialización a partir de pesos preexistentes, con semilla 42.

El entrenamiento utilizó 326 líneas reales del corpus Pinkas procedentes de 12 páginas adaptadas, con aumentación de datos activada mediante el script exp42_pinkas/pinkas_augment.py. No se especifica el número de tokens ni la composición detallada del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de OCR). El corpus de origen es el Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). El repositorio incluye, además de los pesos, un results.json, un dev_predictions.tsv y el registro de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de documentos históricos del corpus Pinkas.
- Transcripción de secuencias completas mediante decodificación CTC greedy.
- Procesamiento de imágenes con contraste estirado (contrast-stretched) como preprocesado de entrada.
- Entrenamiento con aumentación de datos para mejorar la robustez frente a variaciones de escritura.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step.
- No dispone de capacidades multilingües declaradas.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá del OCR.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo transcribe líneas de documentos del corpus Pinkas, adecuado para proyectos de preservación documental que trabajen con este conjunto o con materiales similares.
- Investigación en OCR de escritura manuscrita: sirve como línea base reproducible (semilla 42, registro de entrenamiento incluido) para comparar arquitecturas CRNN frente a enfoques transformer en reconocimiento de texto histórico.
- Experimentación con aumentación de datos: el script pinkas_augment.py y los resultados asociados permiten evaluar el impacto de la aumentación en un corpus pequeño de 326 líneas.
- Análisis paleográfico asistido: la transcripción automática de líneas facilita la indexación y búsqueda de contenido en colecciones manuscritas.
- Prototipado de pipelines de OCR histórico: al ser un modelo pequeño (5,3 millones de parámetros) y con licencia MIT, puede integrarse en prototipos sin restricciones de uso comercial.
- Evaluación comparativa de decodificación CTC: el modelo permite reproducir el flujo de decodificación greedy sobre páginas con contraste estirado y medir CER y WER.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1428 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0,4611 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 millones de parámetros, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 4090 o incluso una GPU integrada moderna serían suficientes.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: no se especifican en la información disponible; al ser safetensors, requiere cargar los pesos con la implementación CRNN del autor (no se documenta en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (OCR de manuscritos históricos con arquitectura CRNN y CTC), por lo que no se puede establecer una comparativa fiable sin inventar datos.

## Limitaciones y advertencias

- Entrenado únicamente con 326 líneas reales de 12 páginas del corpus Pinkas; la generalización a otros documentos o estilos de escritura es muy limitada.
- CER de 0,1428 y WER de 0,4611 en el conjunto de desarrollo indican un rendimiento moderado, insuficiente para transcripción de producción sin revisión humana.
- No se declaran idiomas soportados; el alcance lingüístico depende del corpus Pinkas y no está documentado.
- Riesgo de alucinación y errores de sustitución inherente a la decodificación CTC en escritura manuscrita.
- Sin información sobre sesgos; al ser un modelo de OCR, los sesgos relevantes serían los del corpus de entrenamiento (documentos históricos concretos).
- Licencia MIT permite uso comercial, pero el corpus de origen (Pinkas Dataset) es CC-BY-4.0 y requiere atribución.
- Modelo de investigación con cero descargas y sin pipeline declarado; no hay garantías de mantenimiento ni soporte.
- No se documentan los pasos de preprocesado necesarios (contraste estirado) ni el código de inferencia en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k12p
- Pinkas Dataset (Zenodo, 2019): no se proporciona URL directa en la información disponible; referencia bibliográfica: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0.
