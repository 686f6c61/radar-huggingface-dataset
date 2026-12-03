# cyttic/exp42-crnn-real-aug-k3p

## Resumen

exp42-crnn-real-aug-k3p es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito desarrollado por el usuario cyttic, publicado bajo el identificador `cyttic/exp42-crnn-real-aug-k3p`. Se trata de un experimento piloto (exp42) del tipo CRNN con decodificación CTC, entrenado desde cero sobre 83 líneas reales del dataset Pinkas, un corpus de manuscritos históricos en hebreo. El modelo no es un modelo de lenguaje generativo, sino un lector de líneas de texto manuscrito.

El modelo es relevante como pieza de investigación en el ámbito del reconocimiento de escritura histórica, no como herramienta de producción: sus métricas de error en el conjunto de desarrollo (CER 0,3795 y WER 0,8769) indican un rendimiento todavía muy limitado, coherente con un entrenamiento sobre un conjunto de datos pequeño (83 líneas de 3 páginas adaptadas). Su interés radica en documentar un pipeline reproducible de aumento de datos y ajuste fino sobre manuscritos sefardíes.

Con 5.329.926 parámetros, es un modelo compacto que puede ejecutarse en hardware modesto. La model card no especifica arquitectura detallada, longitud de contexto ni idiomas soportados más allá de lo que se deduce del dataset Pinkas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa lineas de imagen, no secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos hebreos del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, un diseño clasico para reconocimiento de texto en imágenes: capas convolucionales extraen características de la imagen de la línea y una capa recurrente modela la secuencia de caracteres, que se decodifica con CTC sin necesidad de alineación previa. El modelo se entrenó desde cero (finetune from scratch) con semilla 42 sobre 83 líneas reales del dataset Pinkas correspondientes a 3 páginas adaptadas.

El entrenamiento incluyó aumento de datos en tiempo de entrenamiento (train-time augmentation) mediante el script `exp42_pinkas/pinkas_augment.py`. El conjunto de desarrollo empleado para evaluar consta de 3 páginas (108 líneas) con contraste estirado y decodificación greedy, sobre el que se obtuvieron CER 0,3795 y WER 0,8769. No se dispone de información sobre número de épocas, tasa de aprendizaje ni otros hiperparámetros más allá de lo indicado en la model card.

## Capacidades

- Reconocimiento de líneas de texto manuscrito mediante OCR (imagen de línea a secuencia de caracteres).
- Decodificación CTC greedy, sin modelo de lenguaje externo.
- Entrenado específicamente sobre manuscritos históricos del dataset Pinkas (hebreo sefardí).
- Aumento de datos aplicado en entrenamiento, lo que puede aportar cierta robustez a variaciones de contraste.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión general, audio ni capacidades multilingües documentadas.
- No es un modelo generativo de texto: no produce respuestas conversacionales.

## Casos de uso

- Investigación en OCR de manuscritos históricos: sirve como punto de partida reproducible para experimentar con CRNN + CTC sobre el dataset Pinkas y comparar variantes de aumento de datos.
- Reproducción de experimentos: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite replicar y auditar el pipeline.
- Docencia y formación: modelo pequeño (5,3 M de parámetros) adecuado para ilustrar el flujo completo de un sistema OCR clásico en cursos de visión por computador.
- Prueba de concepto de digitalización de archivos sefardíes: puede integrarse en un prototipo de transcripción asistida, siempre con revisión humana dado el alto WER.
- Evaluación de técnicas de aumento de datos: el script `pinkas_augment.py` y la comparación de métricas permiten estudiar el impacto del aumento en un régimen de pocos datos.
- Base para ajuste fino posterior: al ser un checkpoint pequeño y con licencia MIT, puede servir como inicialización para experimentos con más líneas del dataset Pinkas.
- No se recomienda su uso en producción de digitalización real sin un reentrenamiento sustancial, dado el CER cercano al 38 %.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,3795 |
| WER (dev) | 0,8769 |
| Lineas de entrenamiento | 83 |
| Paginas de entrenamiento | 3 |
| Paginas de desarrollo | 3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros sistemas OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (5,3 M de parámetros, ~21 MB en safetensors); en fp16 o int8 el consumo es marginal.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en CPU para inferencia por líneas.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere cargar la arquitectura correspondiente (no incluida en el repo) con PyTorch; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia por línea en GPU, pero no hay datos publicados.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos OCR ni con otros checkpoints del mismo autor. Como referencia cualitativa, los sistemas OCR comerciales (Tesseract, Transkribus, Kraken) manejan volúmenes de datos y arquitecturas muy superiores, pero no se dispone de métricas comparables en esta ficha.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,3795 y WER de 0,8769 en desarrollo indican que más de un tercio de los caracteres se reconocen mal; no es apto para producción sin revisión humana.
- Entrenamiento con muy pocos datos: solo 83 líneas de 3 páginas, lo que favorece el sobreajuste y limita la generalización a otras páginas, manos o estilos.
- Sesgo de dominio: entrenado exclusivamente sobre el dataset Pinkas (manuscritos hebreos sefardíes); no se espera buen rendimiento en otros idiomas, escrituras o documentos impresos.
- Riesgo de alucinación de caracteres: la decodificación CTC greedy sin modelo de lenguaje puede producir secuencias plausibles pero incorrectas.
- Idiomas soportados no documentados oficialmente; la model card no declara lista de idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero el dataset Pinkas subyacente es CC-BY-4.0, por lo que conviene atribuir la fuente de datos.
- No incluye arquitectura en el repositorio: solo `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log; es necesario reconstruir la red para cargar los pesos.
- Fecha de creación futura (2026-12-03) en los metadatos de Hugging Face, lo que puede indicar un experimento de prueba o un error de registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k3p
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible; referencia bibliográfica citada en la model card.
- Script de aumento de datos `exp42_pinkas/pinkas_augment.py`: referenciado en la model card, sin URL pública disponible.
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
