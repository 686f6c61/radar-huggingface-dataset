# cyttic/exp42-crnn-real-aug-k3p-seed43

## Resumen

exp42-crnn-real-aug-k3p-seed43 es un modelo de reconocimiento óptico de caracteres (OCR) de línea completa basado en una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, publicado por el usuario cyttic en Hugging Face. Forma parte del denominado "Pinkas pilot (exp42)", una serie de experimentos orientados al reconocimiento de texto manuscrito histórico en documentos de la tradición Pinkas, un corpus de registros comunitarios judíos documentado en el dataset académico de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019).

El modelo no es un modelo de lenguaje generativo ni un transformer: es un lector CTC especializado en líneas de texto, entrenado desde cero (finetune from scratch) con la semilla 43 sobre 83 líneas reales del corpus Pinkas, correspondientes a 3 páginas de adaptación, y con aumento de datos activado durante el entrenamiento. Su tamaño es muy reducido, con 5.329.926 parámetros en formato safetensors, lo que lo sitúa en la categoría de modelos ligeros desplegables en CPU.

Su relevancia es acotada y experimental: se trata de un artefacto de investigación reproducible (incluye log de entrenamiento, predicciones de desarrollo y results.json) más que de un modelo listo para producción. Los resultados reportados por el autor en las 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy) son un CER de 0,3834 y un WER de 0,8631, cifras que reflejan un prototipo en fase temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR de línea, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imágenes: una pila convolucional extrae características visuales de la línea de texto, una capa recurrente modela la secuencia temporal resultante y la cabeza CTC permite alinear secuencias sin segmentación explícita a nivel de carácter. El autor indica que el entrenamiento se realizó "from scratch" (sin pesos preentrenados) con la semilla 43, sobre 83 líneas reales del corpus Pinkas, y con aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py`.

El conjunto de datos de entrenamiento es muy pequeño (83 líneas) y el conjunto de desarrollo consta de 3 páginas con 108 líneas, preprocesadas con estiramiento de contraste y decodificadas de forma greedy. El corpus Pinkas proviene del dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se dispone de información sobre número de tokens de entrenamiento, composición detallada del dataset, ni sobre uso de RLHF/DPO, técnicas de decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de líneas de texto manuscrito histórico (OCR de línea completa) mediante decodificación CTC.
- Salida de transcripciones a nivel de carácter y palabra, evaluables con CER y WER.
- Entrenamiento con aumento de datos para mejorar la robustez frente a variaciones de escritura.
- Preprocesamiento asociado de estiramiento de contraste para las páginas de evaluación.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües documentadas.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá del OCR.

## Casos de uso

- Digitalización de registros históricos: el modelo puede transcribir líneas de manuscritos de la tradición Pinkas, un caso de uso típico en proyectos de humanidades digitales donde se requiere texto buscable a partir de imágenes.
- Investigación en OCR histórico: sirve como línea base reproducible (semilla fija, log de entrenamiento y predicciones publicadas) para comparar variantes de aumento de datos y arquitecturas CRNN.
- Prototipado de pipelines de transcripción: al ser un modelo de 5,3 millones de parámetros, puede integrarse en un pipeline de segmentación de líneas + reconocimiento para experimentar con bajo coste computacional.
- Evaluación de técnicas de aumento de datos: el autor documenta explícitamente el script de aumento, lo que permite reproducir y comparar el efecto del data augmentation en corpus pequeños.
- Docencia y formación: por su tamaño reducido y su licencia MIT, es adecuado como ejemplo didáctico de OCR con CTC en cursos de aprendizaje profundo.
- Análisis de calidad de corpus: las predicciones en `dev_predictions.tsv` permiten auditar errores de reconocimiento y estudiar patrones de confusión en escritura manuscrita.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,3834 | 3 páginas de desarrollo, 108 líneas, contraste estirado, greedy |
| WER | 0,8631 | 3 páginas de desarrollo, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 5,3 millones de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; una GTX 1650, RTX 3060 o incluso CPU son suficientes.
- Cabe en GPU consumer: sí, en cualquier modelo actual e incluso en placas integradas.
- Opciones de despliegue: PyTorch nativo (pesos safetensors); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-k3p-seed43 | 5,3 M | no aplica | CER 0,3834 / WER 0,8631 en dev | MIT | Hugging Face |
| CRNN CTC estándar (Shi et al.) | variable | no aplica | no disponible | no disponible | Referencia académica |
| TrOCR (Microsoft) | 62 M – 558 M | no aplica | no disponible | MIT | Hugging Face |
| Kraken / OCRopus | variable | no aplica | no disponible | no disponible | Repositorios |

No se dispone de datos comparativos verificables en la información proporcionada; la comparativa anterior es orientativa por categoría y no debe interpretarse como una evaluación empírica.

## Limitaciones y advertencias

- El conjunto de entrenamiento es extremadamente pequeño (83 líneas), lo que limita la generalización a otras manos, estilos o corpus.
- El WER de 0,8631 indica que la mayoría de las palabras se reconocen con errores; no es apto para producción sin un postprocesado o un modelo de corrección.
- Los resultados se han medido en solo 3 páginas de desarrollo (108 líneas), por lo que la varianza estadística es alta.
- No hay información sobre sesgos conocidos, pero al entrenarse sobre un corpus histórico específico puede heredar sesgos de representación de ese material.
- Riesgo de alucinación: al ser un modelo CTC de OCR, no genera texto libre, pero puede producir transcripciones incorrectas o caracteres espurios.
- Limitaciones de contexto e idioma: no documentadas; el corpus Pinkas está en hebreo histórico, pero el autor no declara idiomas soportados.
- Licencia MIT: permite uso comercial, pero el corpus de entrenamiento (Pinkas, CC-BY-4.0) impone obligaciones de atribución que deben respetarse.
- Para producción se recomienda validar en un conjunto de evaluación independiente y considerablemente mayor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k3p-seed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/record/3235657 (referencia citada en la model card; enlace no verificado en la información proporcionada)
