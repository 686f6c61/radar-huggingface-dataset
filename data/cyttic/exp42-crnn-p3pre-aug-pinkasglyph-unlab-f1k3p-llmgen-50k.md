# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` y publicado en Hugging Face con licencia MIT. No es un modelo de lenguaje generativo pese a las siglas "llmgen" presentes en el identificador: se trata de un lector de líneas de texto entrenado específicamente sobre datos sintéticos del conjunto `cyttic/heb-pinkasglyph-unlab-f1k3p-llmgen-50k`, orientado a la transcripción de manuscritos históricos del *Pinkas Dataset*.

El modelo tiene 5.329.926 parámetros de pesos completos según los metadatos del Hub y un tamaño de repositorio de 0,0 GB (pesos en formato safetensors). Se entrenó desde cero (pretrain from scratch) con semilla 42 y aumentación de datos activada en tiempo de entrenamiento, incluyendo una rotación del pliegue 1 (A1). El modelo reporta un CER de 0,2416 y un WER de 0,7242 sobre un conjunto de desarrollo de 3 páginas y 108 líneas con contraste estirado y decodificación greedy.

Su relevancia es acotada: se trata de un experimento de investigación (exp42) en fase piloto, con 0 descargas y 0 likes en el momento de la consulta, pensado para validar una metodología de generación sintética de glifos y aumentación sobre escritura histórica, no como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre glifos de manuscritos del Pinkas Dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC: capas convolucionales para extraer características de la imagen de la línea de texto seguidas de capas recurrentes y una cabeza de clasificación por fotograma, con decodificación CTC greedy en inferencia. No se dispone de más detalle sobre el número de capas, canales o unidades recurrentes en la información proporcionada.

El entrenamiento se realizó desde cero (pretrain from scratch) con semilla 42 sobre el conjunto sintético `cyttic/heb-pinkasglyph-unlab-f1k3p-llmgen-50k`, con aumentación activada en tiempo de entrenamiento (archivo `exp42_pinkas/pinkas_augment.py`) y una rotación del pliegue 1 (A1). Las páginas retenidas (*held-out*) para evaluación son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. El conjunto de desarrollo consta de 3 páginas y 108 líneas, con contraste estirado y decodificación greedy.

Los datos de origen del *Pinkas Dataset* proceden de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento (*train log*).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (OCR de líneas) mediante decodificación CTC.
- Transcripción de glifos procedentes de manuscritos históricos del *Pinkas Dataset*.
- Evaluación reproducible mediante predicciones en `dev_predictions.tsv` y métricas en `results.json`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión general.
- No se documenta soporte de *tool calling*, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe explícita; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Digitalización de registros históricos: el modelo transcribe líneas de manuscritos del *Pinkas Dataset* para alimentar proyectos de preservación documental, aprovechando su entrenamiento específico sobre glifos de ese corpus.
- Validación de pipelines de OCR histórico: sirve como línea base reproducible (CER 0,2416, WER 0,7242 sobre 108 líneas de desarrollo) para comparar métodos de aumentación o generación sintética de glifos.
- Investigación en generación sintética de datos: el identificador del conjunto (`llmgen-50k`) sugiere el uso de datos generados por un LLM para entrenar el lector; el modelo permite medir el impacto de esa estrategia frente a datos reales.
- Experimentos de aumentación de datos: con la aumentación activada y una rotación A1 del pliegue 1, el modelo sirve para estudiar el efecto de la aumentación en el reconocimiento de escritura histórica.
- Análisis de errores por línea: el archivo `dev_predictions.tsv` permite inspeccionar fallos de transcripción y ajustar el preprocesado (por ejemplo, el estiramiento de contraste aplicado en desarrollo).
- Docencia y prototipado: por su tamaño reducido (5,3 M de parámetros) y licencia MIT, es adecuado para prácticas de OCR con CTC y para reproducir el experimento con semilla 42.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2416 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,7242 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros, los pesos en FP32 ocupan aproximadamente 21 MB y en FP16 unos 11 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es más que suficiente, e incluso CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: no disponible; el repositorio solo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, sin scripts de inferencia documentados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (lectores CRNN-CTC para manuscritos históricos) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Modelo experimental en fase piloto (exp42) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Rendimiento modesto en desarrollo: CER de 0,2416 y WER de 0,7242 sobre 108 líneas, lo que indica una tasa de error elevada para transcripción fiable.
- Evaluación limitada a 3 páginas de desarrollo con contraste estirado y decodificación greedy; no se reportan resultados con otras condiciones de imagen.
- Sesgos conocidos: no disponibles, aunque el entrenamiento sobre un corpus sintético específico puede no generalizar a otros manuscritos o dominios.
- Riesgo de alucinación: no aplica en el sentido de un LLM generativo, pero sí existe riesgo de transcripciones incorrectas o caracteres espurios propios de la decodificación CTC.
- Idiomas soportados: no disponibles; el modelo está entrenado sobre glifos del *Pinkas Dataset*, por lo que su cobertura lingüística fuera de ese corpus no está documentada.
- Licencia MIT para el modelo, pero los datos de origen (*Pinkas Dataset*) están bajo CC-BY-4.0, lo que exige atribución en usos derivados.
- El identificador contiene "llmgen", pero el modelo no es un LLM: es un lector CRNN-CTC; no debe emplearse como modelo de lenguaje.
- No se documentan scripts de inferencia ni pipeline en el Hub, lo que dificulta su reproducción directa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k
- Conjunto sintético de entrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-unlab-f1k3p-llmgen-50k
- *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
