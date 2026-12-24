# cyttic/exp42-crnn-p0augft-aug-k3p-seed43

## Resumen

`exp42-crnn-p0augft-aug-k3p-seed43` es un modelo de reconocimiento óptico de escritura manuscrita (HTR) publicado por el usuario `cyttic` en Hugging Face. Se trata de un lector basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, afinado sobre el dataset Pinkas y entrenado con la semilla 43. El modelo forma parte de una serie de experimentos denominados "Pinkas pilot (exp42)".

Resuelve el problema de transcribir líneas de texto manuscrito histórico en hebreo procedentes del corpus Pinkas, un conjunto de registros comunitarios judíos europeos de la Edad Moderna. Su relevancia es acotada: es un modelo de investigación con 5,33 millones de parámetros, sin pipeline declarado y sin descargas registradas, orientado a experimentación académica más que a producción.

La ficha se elabora a partir de la información pública disponible en la model card y los metadatos del Hub. No se especifican idiomas, arquitectura detallada ni datos de entrenamiento más allá del finetune declarado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el dataset Pinkas es en hebreo) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con decodificación CTC, la arquitectura habitual en reconocimiento de texto manuscrito a nivel de línea: capas convolucionales que extraen características de la imagen y capas recurrentes que modelan la secuencia antes de una salida CTC. La model card no detalla el número de capas, el tipo de celda recurrente, ni el tamaño de las imágenes de entrada.

El entrenamiento consiste en un finetune a partir del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 43 y 83 líneas reales de Pinkas procedentes de 3 páginas adaptadas. La aumentación de datos estuvo activa durante el entrenamiento (script `exp42_pinkas/pinkas_augment.py`). No se indica el número de épocas, el optimizador ni la composición completa del dataset de entrenamiento. El conjunto de datos base, Pinkas, procede de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019), publicado bajo CC-BY-4.0.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes de documentos históricos.
- Decodificación CTC con estrategia greedy en la evaluación.
- Manejo de páginas con contraste estirado (*contrast-stretched*), según la configuración de evaluación.
- No se declara soporte de tool calling, function calling ni agentes.
- No se declara capacidad multilingüe; el dominio de entrenamiento es Pinkas (hebreo histórico).
- No se declara modo de razonamiento (*thinking mode*), visión general fuera de HTR ni audio.
- No se declara generación de texto libre ni razonamiento matemático.

## Casos de uso

- Digitalización de registros comunitarios judíos históricos: el modelo transcribe líneas manuscritas de Pinkas y puede integrarse en un pipeline de HTR para generar transcripciones de archivo.
- Investigación en humanidades digitales: permite obtener transcripciones preliminares de páginas Pinkas para búsqueda y anotación posterior por parte de expertos.
- Experimentación académica en HTR: sirve como punto de partida para reproducir o comparar variantes de aumentación y finetune con la semilla 43.
- Evaluación de técnicas de aumentación de datos: el script `exp42_pinkas/pinkas_augment.py` permite replicar el régimen de aumentación y medir su impacto en CER/WER.
- Benchmarking de lectores CRNN sobre el subconjunto dev de Pinkas: los archivos `dev_predictions.tsv` y `results.json` permiten contrastar resultados a nivel de línea.
- Punto de partida para finetune en otros corpus de escritura histórica: al ser un checkpoint pequeño (5,33 M de parámetros) y con pesos en safetensors, puede adaptarse con recursos moderados a nuevos dominios.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card corresponden al conjunto de desarrollo de 3 páginas (108 líneas), con contraste estirado y decodificación greedy:

| Metrica | Valor |
|---|---|
| CER (dev, 3 paginas, 108 lineas) | 0.1886 |
| WER (dev, 3 paginas, 108 lineas) | 0.5754 |

No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 5,33 M de parámetros, cabe holgadamente en cualquier GPU de consumo, aunque el pico de memoria depende del tamaño de imagen de entrada, que no se especifica.
- GPU recomendadas: no disponible. Cualquier GPU consumer (RTX 3060, RTX 4090) sería suficiente en términos de pesos; la limitación real vendría del tamaño de lote y de las imágenes procesadas.
- Cabe en GPU consumer: sí, por tamaño de modelo (5,33 M de parámetros).
- Opciones de despliegue: no se especifican; al publicarse solo en safetensors, no consta conversión a GGUF ni integración con vLLM, llama.cpp, Ollama o TGI (estos dos últimos orientados a LLM, no a HTR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible modelos comparables con los que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad. La comparativa queda, por tanto, como no disponible.

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: uso no comercial y compartición bajo la misma licencia; restringe su uso en productos comerciales.
- Modelo de investigación con 0 descargas y pipeline no declarado: no hay garantías de mantenimiento ni de soporte.
- Entrenado sobre un conjunto pequeño (83 líneas reales de 3 páginas adaptadas de Pinkas): riesgo elevado de sobreajuste al dominio y baja generalización a otras colecciones.
- WER de 0.5754 en dev: la calidad de transcripción es limitada, con especial incidencia en errores a nivel de palabra.
- No se declaran idiomas soportados; asumir hebreo histórico es una inferencia a partir del dataset, no una especificación del autor.
- Riesgo de alucinación de caracteres propio de la decodificación CTC en imágenes degradadas; no se documentan estrategias de mitigación.
- No se detallan sesgos, composición del dataset de entrenamiento ni procedencia de los datos de aumentación.
- No consta cuantización disponible ni formatos alternativos a safetensors (no hay GGUF, ONNX ni TensorRT publicados).

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k3p-seed43
- Checkpoint base del finetune: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat y El-Sana): referencia citada en la model card, sin URL directa en la información disponible.
