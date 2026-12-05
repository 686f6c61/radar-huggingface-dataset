# cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k

## Resumen

exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito, concretamente un lector CTC basado en una red neuronal convolucional recurrente (CRNN), desarrollado por el usuario cyttic en el marco de su proyecto "Pinkas pilot" (experimento 42). No se trata de un modelo de lenguaje generativo pese a que su identificador incluya el sufijo "llmgen": el nombre hace referencia al conjunto de datos sintético de entrenamiento `cyttic/heb-pinkasglyph-f1k12p-llmgen-50k`, generado a partir de glifos hebreos y orientado al reconocimiento de texto manuscrito histórico.

El modelo se entrena desde cero (pretrain from scratch) sobre el corpus Pinkas Dataset, un conjunto de documentos manuscritos hebreos históricos publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo (2019). El objetivo es leer líneas de texto manuscrito de libros de registro comunitarios (pinkasim) mediante una arquitectura CRNN con decodificación CTC, un enfoque clásico y ligero para OCR de secuencias.

Su relevancia es acotada y experimental: cuenta con 5.329.926 parámetros (unos 5,3 millones), no registra descargas ni interacciones, y sus métricas de desarrollo son modestas (CER 0,5189 y WER 0,9956 sobre tres páginas de validación). Es útil como referencia para investigación en OCR de manuscritos hebreos y como línea base reproducible, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 (aproximadamente 5,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por lineas, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo historico segun el dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors (incluye ademas results.json, dev_predictions.tsv y log de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC: una pila de capas convolucionales extrae rasgos visuales de la imagen de la línea de texto, una capa recurrente modela la secuencia temporal de esos rasgos y una cabeza de clasificación lineal emite, para cada paso, la distribución sobre el vocabulario de caracteres, que se decodifica de forma codiciosa (greedy) sin modelo de lenguaje externo. Es el esquema habitual en OCR de manuscritos por líneas y no incorpora mecanismos de atención transformer ni decodificación especulativa.

El entrenamiento parte de cero (pretrain from scratch) con semilla 42, sobre el conjunto sintético `cyttic/heb-pinkasglyph-f1k12p-llmgen-50k` (50.000 muestras generadas a partir de glifos hebreos). No se aplicó aumento de datos en tiempo de entrenamiento (train-time augmentation off). Se utilizó un esquema de validación por pliegues de rotación (A1 rotation fold 1) con páginas reservadas del Pinkas Dataset: Page 130_2, Page 115_1, Page 121_2, Page 130_1, Page 107_1 y Page 122_1. No se documentan en la información disponible el número de tokens, la composición exacta del dataset ni el uso de RLHF/DPO (no aplicable a un modelo de OCR).

## Capacidades

- Reconocimiento de texto manuscrito por líneas: transcribe imágenes de líneas de manuscrito hebreo histórico a secuencias de caracteres mediante decodificación CTC greedy.
- Lectura de documentos del corpus Pinkas: está especializado en el estilo caligráfico y la disposición de los libros de registro comunitarios recogidos en el Pinkas Dataset.
- Salida de transcripción a nivel de carácter, sin postprocesado lingüístico (no emplea modelo de lenguaje para corregir la salida).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el entrenamiento se limita al dominio hebreo del dataset.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la entrada de imagen de línea.

## Casos de uso

- Investigación en OCR de manuscritos hebreos: sirve como línea base reproducible (semilla 42, pliegue documentado) para comparar nuevas arquitecturas o estrategias de aumento de datos sobre el Pinkas Dataset.
- Reproducción de experimentos: al incluir results.json, dev_predictions.tsv y el log de entrenamiento, permite auditar y repetir el pipeline de evaluación sobre las páginas reservadas.
- Generación de datos sintéticos para OCR: el conjunto `heb-pinkasglyph-f1k12p-llmgen-50k` y este modelo pueden emplearse conjuntamente para estudiar el efecto del preentrenamiento sintético en la lectura de manuscritos reales.
- Análisis de caligrafía histórica: la transcripción por líneas facilita tareas de indexación preliminar de páginas de pinkasim en proyectos de humanidades digitales, siempre con revisión humana dada la tasa de error.
- Estudio de decodificación CTC: el modelo permite analizar el comportamiento de la decodificación greedy frente a decodificación con beam search o con modelo de lenguaje en un dominio de vocabulario cerrado.
- Docencia y experimentación con arquitecturas CRNN: su tamaño reducido (5,3 M de parámetros) permite entrenar y evaluar variantes en hardware modesto, incluida una GPU de consumo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de desarrollo sobre tres páginas (108 líneas), con contraste estirado y decodificación greedy:

| Metrica | Valor |
|---|---|
| CER (character error rate) en dev | 0,5189 |
| WER (word error rate) en dev | 0,9956 |
| Paginas de dev | 3 |
| Lineas de dev | 108 |
| Decodificacion | greedy |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros sistemas de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 5,3 M de parámetros en precisión completa (fp32) el peso ocupa aproximadamente 21 MB, por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; no requiere A100 ni H100. Una GTX 1050, RTX 3050 o incluso CPU son suficientes.
- Cabe en GPU de consumo: sí, en todas las gamas actuales e incluso en hardware integrado.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere un runtime compatible con la arquitectura del autor (no es un modelo de la familia transformers estándar); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por línea en GPU, pero no hay medición publicada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo frente a alternativas en la información proporcionada. A modo de contexto cualitativo:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k | 5,3 M | no aplica (OCR por lineas) | CER 0,5189 en dev (3 paginas) | MIT | Hugging Face, 0 descargas |
| Modelos OCR CRNN genericos (p. ej. Kraken, Calamari) | variable | no aplica | no disponible | variable (mayoria open source) | ampliamente disponibles |
| Modelos OCR basados en transformer (p. ej. TrOCR) | cientos de millones | no aplica | no disponible | variable | disponibles en Hugging Face |

No se han publicado comparaciones directas con estos sistemas en la información disponible; la tabla solo refleja diferencias de escala y licencia, no de calidad.

## Limitaciones y advertencias

- Calidad de transcripción baja: CER de 0,5189 y WER de 0,9956 implican que aproximadamente la mitad de los caracteres y prácticamente todas las palabras se transcriben mal en el conjunto de desarrollo; no es apto para uso productivo sin revisión humana.
- Evaluación muy reducida: las métricas provienen de solo 3 páginas y 108 líneas, por lo que su fiabilidad estadística es limitada.
- Dominio restringido: entrenado exclusivamente sobre manuscrito hebreo histórico del Pinkas Dataset y sobre datos sintéticos; no se espera generalización a otras escrituras, idiomas o caligrafías.
- Sin modelo de lenguaje de corrección: la decodificación greedy no aprovecha contexto lingüístico, lo que agrava los errores en palabras.
- Sesgos conocidos: no documentados en la información disponible; al derivarse de un corpus histórico concreto, puede heredar sesgos de ese corpus.
- Riesgo de alucinación: en un modelo CTC no aplica en el sentido generativo, pero puede producir caracteres espurios o suprimir trazos en imágenes fuera de distribución.
- Licencia MIT: permite uso comercial y modificación, pero el corpus de origen (Pinkas Dataset, Zenodo 2019) está bajo CC-BY-4.0, por lo que conviene verificar las obligaciones de atribución al redistribuir datos derivados.
- Sin soporte documentado de pipeline ni de ecosistema transformers: la integración requiere implementar la arquitectura del autor manualmente.
- Metadatos incompletos: no se especifican idiomas, tipos de cuantización ni pipeline en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f1k12p-llmgen-50k
- Dataset sintético de entrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-f1k12p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3235621 (referencia citada en la model card; no se incluye URL directa en la información disponible)
