# cyttic/exp42-crnn-hhdaugft-aug-f0k12p

## Resumen

`cyttic/exp42-crnn-hhdaugft-aug-f0k12p` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` como parte de una serie de experimentos denominada "exp42" o "Pinkas pilot". El modelo está especializado en la lectura de líneas de texto manuscrito del corpus histórico *Pinkas*, un conjunto de documentos hebreos manuscritos de la colección Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0).

El modelo se obtiene mediante ajuste fino (*finetune*) a partir del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 42, entrenado sobre 428 líneas reales de 12 páginas adaptadas del corpus Pinkas. Incorpora aumentación de datos en tiempo de entrenamiento (rotación A1 con pliegue 0) y se evalúa con decodificación voraz (*greedy*) sobre 3 páginas de desarrollo (108 líneas con contraste estirado), obteniendo un CER de 0,1071 y un WER de 0,3499.

Su relevancia radica en que ejemplifica el uso de arquitecturas CRNN ligeras para OCR de manuscritos históricos en dominios de bajos recursos, con un total de 5.329.926 parámetros, lo que permite entrenamiento e inferencia en hardware modesto. Es un modelo de nicho orientado a investigación, no a producción generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura CRNN con salida CTC, típica de los sistemas de reconocimiento de texto en imágenes: una pila de capas convolucionales extrae características visuales de la línea de texto y una componente recurrente modela la secuencia antes de la decodificación CTC. El checkpoint se inicializa desde `cyttic/optionb-crnn-hhdonly-aug-s42` y se ajusta con semilla 42 sobre 428 líneas reales procedentes de 12 páginas adaptadas del corpus Pinkas.

Durante el entrenamiento se aplica aumentación de datos con rotación A1 (pliegue 0) mediante el script `exp42_pinkas/pinkas_augment.py`. Las páginas retenidas para evaluación son `pinkas:Page 127_1`, `122_2`, `113_2`, `121_1`, `114_2` y `116_1`. No se dispone de información sobre el número total de tokens o épocas de entrenamiento, la composición detallada del dataset ni el uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (OCR de línea completa).
- Decodificación CTC con estrategia voraz (*greedy*) en evaluación.
- Especialización en manuscritos históricos del corpus Pinkas (documentos hebreos).
- Aumentación de datos integrada en el pipeline de entrenamiento (rotación).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de razonamiento (*thinking*) ni capacidades de visión más allá del OCR.
- Capacidades multilingües no documentadas; el dominio es el hebreo manuscrito histórico.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo puede transcribir líneas manuscritas del corpus Pinkas con un CER de 0,1071 en el conjunto de desarrollo, adecuado para proyectos de preservación documental con revisión humana posterior.
- Investigación en OCR de bajos recursos: sirve como punto de partida (*finetune*) para otros corpus manuscritos similares gracias a sus 5,3 millones de parámetros y a la licencia MIT.
- Generación de transcripciones preliminares para human-in-the-loop: el WER de 0,3499 indica que la salida requiere corrección, por lo que encaja en flujos donde un transcriptor revisa y corrige.
- Experimentación académica en arquitecturas CRNN: el checkpoint y los ficheros `results.json`, `dev_predictions.tsv` y el log de entrenamiento permiten reproducir y comparar variantes de aumentación.
- Indexación y búsqueda de documentos históricos: las transcripciones generadas pueden alimentar índices de texto para búsqueda sobre colecciones manuscritas.
- Evaluación de técnicas de aumentación (rotación A1): el modelo documenta el efecto de la aumentación en el rendimiento, útil para diseñar pipelines de entrenamiento de OCR.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1071 | Dev (3 páginas, 108 líneas, contraste estirado, greedy) |
| WER | 0,3499 | Dev (3 páginas, 108 líneas, contraste estirado, greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 5,3 millones de parámetros, la huella es mínima (del orden de decenas de MB en precisión completa), apta para CPU.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: no disponible en la información proporcionada; al ser un CRNN con pesos safetensors, requiere un cargador compatible con la arquitectura del autor (no es un modelo de lenguaje estándar de vLLM, llama.cpp u Ollama).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información suministrada. Como referencia cualitativa, el propio checkpoint base `cyttic/optionb-crnn-hhdonly-aug-s42` es el antecedente directo del que deriva este ajuste fino.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre 428 líneas de 12 páginas del corpus Pinkas; la generalización a otros manuscritos o idiomas no está demostrada.
- WER elevado (0,3499) en desarrollo: la salida requiere revisión humana para uso documental.
- Riesgo de alucinación de caracteres inherente a la decodificación CTC en OCR, especialmente con contrastes o rotaciones no vistas.
- Idiomas soportados no documentados; no debe asumirse soporte multilingüe.
- Licencia MIT: permite uso comercial, pero el corpus fuente Pinkas está bajo CC-BY-4.0, por lo que deben respetarse las atribuciones correspondientes a los datos.
- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado en el Hub.
- No es un modelo de lenguaje: no admite prompts de texto ni contexto conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f0k12p
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Zenodo, 2019, Rabaev, Kurar Barakat, El-Sana, CC-BY-4.0): no se proporciona URL directa en la información disponible.
