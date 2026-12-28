# cyttic/exp42-crnn-p3augft-aug-selftrain-f2k3p-seed43

## Resumen

`cyttic/exp42-crnn-p3augft-aug-selftrain-f2k3p-seed43` es un modelo OCR especializado en reconocimiento de texto manuscrito hebreo sobre la colección histórica Pinkas, desarrollado por el usuario `cyttic`. Se trata de un modelo CRNN (red neuronal convolucional recurrente) con cabeza CTC, afinado a partir del punto de control `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` con semilla 43, según indica la model card.

El modelo está pensado para leer líneas de manuscritos históricos del dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019). El afinado combina 83 líneas reales de 3 páginas de adaptación con 121 líneas etiquetadas por el propio modelo de 3 páginas (autoentrenamiento), sin transcripciones externas, y emplea aumento de datos en tiempo de entrenamiento.

Con 5.329.926 parámetros, licencia MIT y pesos en `safetensors`, el repositorio está orientado a experimentación en OCR histórico y no incluye documentación de idiomas, pipeline ni resultados de benchmarks más allá del CER/WER de desarrollo. Su relevancia es acotada: aporta evidencia sobre estrategias de autoentrenamiento y adaptación de dominio en OCR CRNN con pocos datos etiquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabeza CTC (según model card: "crnn CTC reader") |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no generativo de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; la model card referencia el dataset Pinkas de escritura manuscrita hebrea histórica |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un lector CRNN con decodificación CTC (`crnn CTC reader`). Se obtiene mediante fine-tuning del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` con semilla 43, en el marco del experimento `exp42` (`run lines_f2_s43`). No se detallan en la información disponible el número de capas convolucionales, el tipo de capa recurrente (LSTM/GRU), el tamaño de entrada de imagen ni el vocabulario de caracteres.

El conjunto de entrenamiento combina 83 líneas reales procedentes de 3 páginas de adaptación junto con 121 líneas de otras páginas etiquetadas por el modelo de 3 páginas sin usar transcripciones (autoentrenamiento). Se aplica aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`, incluyendo una rotación A1 en la partición 2. Las páginas retenidas (held-out) son `pinkas:Page 112_2`, `pinkas:Page 127_2`, `pinkas:Page 131_1`, `pinkas:Page 116_2`, `pinkas:Page 105_2` y `pinkas:Page 113_1`. La evaluación se realiza sobre 3 páginas de desarrollo (108 líneas) con estirado de contraste y decodificación voraz (greedy).

## Capacidades

- Reconocimiento de líneas de texto manuscrito hebreo histórico pertenecientes al corpus Pinkas.
- Decodificación CTC voraz sobre imágenes de línea (según la configuración de evaluación descrita).
- Adaptación de dominio con etiquetado automático (autoentrenamiento) a partir de un modelo previo.
- No consta generación de texto libre: es un modelo de OCR discriminativo, no un modelo de lenguaje.
- No consta soporte de tool calling, function calling ni agentes.
- No consta soporte multilingüe más allá del texto manuscrito del dataset Pinkas.
- No consta vision configurada como multimodal general: la entrada es imagen de línea de texto.

## Casos de uso

- Digitalización de manuscritos históricos judíos: el modelo reconoce líneas del corpus Pinkas y puede integrarse en un pipeline de OCR con detección previa de líneas y posprocesado lingüístico para transcribir páginas de archivo.
- Investigación en humanidades digitales: permite obtener transcripciones automáticas de manuscritos de la colección Pinkas para análisis léxico y búsqueda documental, con la advertencia de un CER de 0,1602 en desarrollo.
- Experimentación en adaptación de dominio de OCR: sirve como referencia para estudiar cómo el autoentrenamiento (121 líneas etiquetadas por el modelo de 3 páginas) y el aumento de datos afectan al CER con solo 83 líneas reales etiquetadas.
- Evaluación comparativa de técnicas de OCR histórico: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita reproducir y comparar con otros checkpoints de la serie `exp42`.
- Base para fine-tuning en colecciones manuscritas cercanas: al ser un CRNN CTC de 5,3 millones de parámetros con licencia MIT, puede reentrenarse sobre nuevas páginas de archivo con requisitos de cómputo reducidos.
- Prototipado de lectura de líneas en entornos con recursos limitados: el tamaño reducido del modelo (5,3 millones de parámetros) permite inferencia en CPU o en GPU de gama media para pruebas de transcripción.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son los de desarrollo (3 páginas, 108 líneas, estirado de contraste, decodificación voraz):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1602 | Dev (3 páginas, 108 líneas) |
| WER | 0,5019 | Dev (3 páginas, 108 líneas) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 millones de parámetros en `safetensors` (precisión no indicada), la huella es de decenas de megabytes en disco y el modelo cabe en memoria de cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, GTX/RTX de gama media) o incluso CPU es suficiente para inferencia por lotes de líneas.
- Cabe en GPU consumer: sí, dado el tamaño de 5,33 millones de parámetros y un repositorio de 0,0 GB.
- Opciones de despliegue: no disponible en la información proporcionada (no se cita vLLM, llama.cpp, Ollama ni TGI; al ser un CRNN CTC en `safetensors` requeriría código de inferencia específico del autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de OCR manuscrito ni con otros checkpoints de la serie `exp42` más allá de la mención al checkpoint base `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`.

## Limitaciones y advertencias

- Alcance muy restringido: el modelo está afinado para líneas manuscritas del corpus Pinkas; su rendimiento fuera de ese dominio no está documentado.
- Métricas de desarrollo moderadas: CER 0,1602 y WER 0,5019 sobre 3 páginas (108 líneas) con estirado de contraste y decodificación voraz; el WER indica que aproximadamente la mitad de las palabras presentan algún error.
- Evaluación limitada: solo se reportan resultados en el conjunto de desarrollo; no hay métricas en test ni por página.
- Riesgo de alucinación en OCR: como todo modelo CTC, puede producir caracteres o secuencias plausibles pero incorrectas, especialmente en texto dañado o con contraste deficiente.
- Idiomas y sesgos: los metadatos no declaran idiomas soportados; solo la model card vincula el modelo al dataset Pinkas, por lo que no hay información sobre sesgos ni sobre otros alfabetos.
- Licencia MIT: permite uso comercial y modificación con atribución de copyright y aviso de licencia; el dataset Pinkas subyacente se cita como CC-BY-4.0, por lo que deben respetarse ambas condiciones.
- Estado experimental: el nombre del repositorio (`exp42`, semilla 43) corresponde a un run de experimentación; no consta pipeline declarado ni documentación de interfaz de inferencia.
- Sin evidencia de madurez: 0 descargas y 0 likes en el Hub en la fecha de creación, y sin métricas de producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-selftrain-f2k3p-seed43
- Checkpoint base citado: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (referencia de la model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.
