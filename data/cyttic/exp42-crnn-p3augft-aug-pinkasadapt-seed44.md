# cyttic/exp42-crnn-p3augft-aug-pinkasadapt-seed44

## Resumen

El modelo `cyttic/exp42-crnn-p3augft-aug-pinkasadapt-seed44` es un sistema de reconocimiento óptico de escritura manuscrita (HTR) basado en una red neuronal convolucional recurrente (CRNN) con entrenamiento CTC, desarrollado por el autor `cyttic` en el contexto de un proyecto de investigación sobre manuscritos históricos en hebreo. Concretamente, está especializado en la lectura de líneas de texto del *Pinkas*, un corpus de registros comunitarios judíos históricos publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo (2019) bajo licencia CC-BY-4.0. El modelo no es un modelo de lenguaje generativo, sino un reconocedor de secuencias de caracteres a partir de imágenes de líneas manuscritas.

El modelo parte de un ajuste fino (*finetune*) sobre el checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k` y se ha entrenado con 564 líneas reales del Pinkas procedentes de 18 páginas de adaptación, aplicando aumento de datos en tiempo de entrenamiento. La semilla utilizada es la 44, y forma parte de la serie de experimentos `exp42` del autor, orientada a la adaptación de dominio de un lector CTC preentrenado a un corpus concreto de manuscritos.

Su relevancia es acotada pero específica: se trata de un modelo de investigación con un tamaño muy reducido (5,3 millones de parámetros) que demuestra la viabilidad de adaptar un lector CRNN a un dominio manuscrito concreto mediante ajuste fino y aumento de datos, obteniendo un CER de 0,0885 y un WER de 0,3046 en el conjunto de desarrollo. No es un modelo de propósito general ni está pensado para despliegue en producción fuera del ámbito de la transcripción de manuscritos históricos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (orientado a manuscritos hebreos del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, un diseño clásico en reconocimiento de texto manuscrito: una pila de capas convolucionales extrae características visuales de la imagen de la línea, una o varias capas recurrentes modelan la secuencia temporal y una capa final proyecta a un vocabulario de caracteres, entrenada con la función de pérdida CTC para alinear secuencias sin segmentación explícita. El modelo es un ajuste fino del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k`, que a su vez parece derivar de un preentrenamiento con glifos generados por un LLM y datos sintéticos (50k muestras), según se deduce del nombre del checkpoint base.

El ajuste fino se realizó sobre 564 líneas reales del Pinkas procedentes de 18 páginas de adaptación, con aumento de datos activado (módulo `exp42_pinkas/pinkas_augment.py`). La semilla fue la 44. El conjunto de desarrollo consta de 3 páginas (108 líneas) con contraste estirado y decodificación greedy, sobre el que se reportan CER 0,0885 y WER 0,3046. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de las líneas reales del Pinkas y el preentrenamiento previo. No se menciona RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de reconocimiento y no de generación.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre imágenes del corpus Pinkas.
- Decodificación CTC con modo greedy (el reportado en la model card).
- Adaptación de dominio a un corpus manuscrito histórico concreto mediante ajuste fino.
- Entrenamiento con aumento de datos para mejorar la robustez frente a variaciones de escritura.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo multilingüe de propósito general; su ámbito es el corpus Pinkas.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la lectura de imágenes de líneas.

## Casos de uso

- Transcripción de manuscritos históricos del Pinkas: el modelo lee líneas manuscritas y produce una secuencia de caracteres, adecuado para digitalizar registros comunitarios judíos históricos con un CER cercano al 9 % en el dominio de desarrollo.
- Investigación en HTR: sirve como punto de partida para experimentos de adaptación de dominio con pocos datos (564 líneas), útil para estudiar técnicas de aumento de datos y ajuste fino en reconocimiento manuscrito.
- Digitalización de archivos con líneas segmentadas: integrado en un pipeline previo de segmentación de líneas, permite transcribir páginas completas de un corpus concreto.
- Evaluación comparativa de aumentos de datos: al estar etiquetado con semilla y configuración de aumento, permite reproducir y comparar variantes del experimento exp42.
- Generación de transcripciones auxiliares para revisión humana: dado su WER de 0,3046, puede usarse como primera pasada que un revisor humano corrige, reduciendo el coste de transcripción manual.
- Docencia y experimentación con CTC: su tamaño reducido (5,3 M de parámetros) lo hace apto para entornos con recursos limitados y para ilustrar el funcionamiento de CRNN + CTC en cursos de visión por computador.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (dev) | 0,0885 |
| WER (dev) | 0,3046 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, algo esperable dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer, incluso en CPU.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es sobredimensionada; una GPU integrada o CPU es suficiente.
- Cabe en GPU consumer: sí, en todas; el cuello de botella será el preprocesado de imágenes, no el modelo.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere un entorno de inferencia propio (PyTorch, ONNX Runtime); no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos transformer generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (HTR sobre manuscritos históricos) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes; no hay evidencia de uso en producción ni validación externa.
- El rendimiento reportado (CER 0,0885, WER 0,3046) corresponde a un conjunto de desarrollo de solo 3 páginas y 108 líneas, por lo que la generalización a otras páginas o manuscritos es incierta.
- El WER del 30 % implica que aproximadamente una de cada tres palabras contiene errores; no es apto para transcripción automática sin revisión humana.
- Ámbito muy restringido: entrenado sobre 564 líneas reales de 18 páginas del Pinkas; probablemente no generaliza a otros corpus, escrituras o idiomas.
- No se especifican sesgos conocidos ni riesgos de alucinación en el sentido generativo, pero sí existe riesgo de errores sistemáticos de reconocimiento en caracteres poco representados en el conjunto de entrenamiento.
- Licencia MIT: permite uso comercial, pero el corpus Pinkas subyacente está bajo CC-BY-4.0, lo que exige atribución a Rabaev, Kurar Barakat y El-Sana (2019).
- No se documentan limitaciones de contexto ni de idioma más allá de las derivadas del corpus; los idiomas soportados figuran como no disponibles.
- Para producción sería necesario validar el modelo en un conjunto de test independiente y con un pipeline de segmentación de líneas robusto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-pinkasadapt-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible en la información proporcionada (referencia bibliográfica citada en la model card, sin URL)
- Repositorio del código de aumento de datos (`exp42_pinkas/pinkas_augment.py`): no disponible en la información proporcionada
