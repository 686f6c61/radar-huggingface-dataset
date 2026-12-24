# cyttic/exp42-crnn-p3ft-aug-pinkasadapt-seed44

## Resumen

`exp42-crnn-p3ft-aug-pinkasadapt-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) de línea completa basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor `cyttic` dentro del proyecto experimental "Pinkas pilot" (exp42). El modelo no es un modelo de lenguaje generativo, sino un lector de texto especializado en manuscritos históricos del corpus Pinkas, y se ha obtenido mediante ajuste fino (*fine-tuning*) a partir del checkpoint previo `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k`, con semilla 44.

El modelo se entrenó sobre 564 líneas reales procedentes de 18 páginas de adaptación del corpus Pinkas, aplicando aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). Su relevancia radica en que aborda un problema concreto y difícil: la transcripción automática de manuscritos históricos hebreos con escritura cursiva y variabilidad caligráfica, donde los modelos OCR genéricos rinden mal. Con aproximadamente 5,3 millones de parámetros, es un modelo muy ligero, adecuado para despliegue en entornos con recursos limitados.

En la partición de desarrollo (3 páginas, 108 líneas, con estirado de contraste y decodificación greedy) alcanza un CER de 0,1010 y un WER de 0,3549, métricas que deben interpretarse en el contexto de un corpus manuscrito altamente especializado y de un conjunto de evaluación muy pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR de linea, no secuencial-generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrenado sobre manuscritos del corpus Pinkas, escritura hebrea) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, un esquema clásico para reconocimiento de texto en imágenes: capas convolucionales extraen características visuales de la línea de texto, capas recurrentes modelan la secuencia y la salida CTC permite alinear las predicciones con la transcripción sin segmentación previa a nivel de carácter. No se dispone de detalles sobre el número de capas, dimensiones de los mapas de características ni tipo de celda recurrente (LSTM/GRU).

El entrenamiento parte de un ajuste fino sobre `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k`, con semilla 44, usando 564 líneas reales de 18 páginas de adaptación y aumento de datos activado durante el entrenamiento. No se indica el número de épocas, la tasa de aprendizaje ni la composición exacta del conjunto de preentrenamiento. El corpus de origen es *The Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0). El repositorio incluye `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, lo que permite reproducir y auditar el proceso.

## Capacidades

- Reconocimiento de texto en imágenes de líneas manuscritas del corpus Pinkas (transcripción a nivel de línea).
- Decodificación CTC greedy para generar la secuencia de caracteres directamente desde la salida de la red.
- Robustez parcial a variaciones caligráficas gracias al aumento de datos aplicado en entrenamiento.
- Procesamiento de imágenes con estirado de contraste (la evaluación de desarrollo se realizó con esta preprocesación).
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión general.
- No soporta tool calling, function calling ni uso como agente.
- No se documentan capacidades multilingües; el dominio es la escritura hebrea de manuscritos históricos.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas de manuscritos Pinkas (registros comunitarios históricos) para su indexación y búsqueda, aprovechando su entrenamiento específico en ese tipo de escritura cursiva.
- Proyectos de humanidades digitales: integración en pipelines de transcripción asistida donde un investigador revisa las predicciones del modelo, reduciendo el esfuerzo manual frente a transcribir desde cero.
- Extracción de metadatos en repositorios documentales: procesar lotes de imágenes de líneas para poblar catálogos con texto recuperable, con la ventaja de un modelo de solo 5,3 millones de parámetros desplegable en CPU.
- Evaluación comparativa de técnicas de OCR histórico: el repositorio incluye `dev_predictions.tsv` y `results.json`, lo que facilita su uso como línea base reproducible en experimentos de reconocimiento de manuscritos.
- Investigación en aumento de datos para OCR: el script `exp42_pinkas/pinkas_augment.py` y la configuración de entrenamiento permiten estudiar el impacto del aumento de datos en un dominio de bajos recursos.
- Prototipado en entornos con recursos limitados: al ser un modelo ligero en formato safetensors, puede ejecutarse en portátiles o servidores modestos para validar ideas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de la partición de desarrollo del propio autor:

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1010 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |
| WER | 0,3549 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje generativo. Tampoco se ofrecen comparaciones con otros sistemas OCR en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parámetros en precisión completa (FP32) el peso ocupa aproximadamente 21 MB, y en FP16 unos 11 MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100, H100 ni RTX 4090. Una GPU integrada o una RTX 3060 en adelante ofrecen margen de sobra.
- Cabe en GPU consumer: sí, en prácticamente cualquier modelo (GTX 1050, RTX 2060, RTX 3050, etc.) y también en CPU.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere un entorno de inferencia compatible con PyTorch y el código de la arquitectura; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, los sistemas OCR de línea basados en CRNN-CTC (como los empleados en reconocimiento de manuscritos históricos) comparten la misma familia arquitectónica, pero no se ofrecen métricas de modelos alternativos en la model card ni en los metadatos del Hub.

| Modelo | Parametros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3ft-aug-pinkasadapt-seed44 | 5.329.926 | no aplica (OCR de linea) | 0,1010 | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente sobre el corpus Pinkas y puede degradarse fuera de ese dominio (otras caligrafías, idiomas o tipos de documento).
- Riesgo de alucinación: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas en caracteres ambiguos; el WER de 0,3549 en desarrollo indica un margen de error considerable a nivel de palabra.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; el dominio es la escritura hebrea de manuscritos históricos. No es un modelo de lenguaje y no procesa texto libre.
- Evaluación muy limitada: las métricas proceden de solo 3 páginas y 108 líneas de desarrollo, por lo que la varianza estadística es alta y los resultados pueden no generalizar.
- Restricciones de licencia: cc-by-nc-sa-4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; además, el corpus Pinkas de origen es CC-BY-4.0, por lo que conviene revisar la compatibilidad de licencias en productos derivados.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB en los metadatos del Hub; conviene verificar la integridad de los archivos antes de integrarlo en un pipeline.
- Dependencia de código: al no ser un formato estándar de inferencia (GGUF, ONNX), su uso requiere el código de la arquitectura CRNN y la lógica de decodificación CTC del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-aug-pinkasadapt-seed44
- Checkpoint base del ajuste fino: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible; referencia bibliográfica citada en la model card.
