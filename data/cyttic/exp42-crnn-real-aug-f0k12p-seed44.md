# cyttic/exp42-crnn-real-aug-f0k12p-seed44

## Resumen

El modelo `exp42-crnn-real-aug-f0k12p-seed44` es un checkpoint experimental publicado por el usuario de Hugging Face `cyttic` dentro de una serie de pruebas denominada Pinkas pilot (exp42), concretamente la ejecución `crnn_f0k12p_real_aug_s44`. Se trata de un lector CRNN (red convolucional recurrente) con decodificación CTC entrenado desde cero sobre líneas reales del dataset Pinkas, un corpus de manuscritos históricos en hebreo (documentos de registro comunitario del siglo XVIII). El checkpoint corresponde a la semilla 44 y se ha entrenado con 428 líneas reales procedentes de 12 páginas adaptadas, aplicando aumentación de datos en tiempo de entrenamiento.

El problema que aborda es el reconocimiento óptico de escritura manuscrita histórica (HTR) a nivel de línea, un dominio donde los modelos genéricos de OCR tienen un rendimiento deficiente por la variabilidad de la caligrafía, la degradación del soporte y la tipografía cursiva. Junto con los pesos (`model.safetensors`), el repositorio incluye `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, lo que facilita la reproducibilidad del experimento.

Su relevancia actual es limitada fuera del contexto de investigación: se trata de un modelo de nicho, con 5,3 millones de parámetros, entrenado sobre un conjunto de datos muy pequeño, licencia no comercial y sin resultados de benchmarks estándar. Resulta útil como referencia reproducible para experimentos de HTR en el dataset Pinkas y para comparar configuraciones de aumentación y semillas dentro de la misma serie experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/OCR, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un CRNN con salida CTC, un esquema clásico en reconocimiento de texto en imágenes: una pila de capas convolucionales extrae características de la imagen de la línea de texto, una capa recurrente modela la secuencia resultante y una cabeza lineal produce las emisiones que se decodifican con CTC (en la evaluación de desarrollo se emplea decodificación greedy). El modelo se ha entrenado desde cero, sin inicialización a partir de pesos preentrenados, según indica la model card.

El entrenamiento utiliza 428 líneas reales del dataset Pinkas correspondientes a 12 páginas adaptadas. Se aplica aumentación en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, con un pliegue de rotación A1 en el pliegue 0. Las páginas retenidas para evaluación son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. El conjunto de desarrollo consta de 3 páginas y 108 líneas con estirado de contraste. No se indica en la información disponible si hubo fases de RLHF, DPO u otros ajustes posteriores, ni el número de tokens o épocas de entrenamiento.

## Capacidades

- Reconocimiento óptico de escritura manuscrita a nivel de línea (HTR) sobre imágenes de documentos históricos.
- Decodificación CTC de secuencias de caracteres, con decodificación greedy en la evaluación de desarrollo.
- Entrenamiento con aumentación de datos orientada a robustez frente a variaciones de página (rotación, contraste).
- Sin soporte conocido de generación de texto libre, diálogo, codigo o matemáticas.
- Sin soporte documentado de tool calling, function calling ni uso como agente.
- Capacidades multilingües no documentadas; el entrenamiento se limita al dominio del dataset Pinkas.
- No dispone de modo de razonamiento, visión general ni audio: la entrada es una imagen de línea de texto.

## Casos de uso

- Investigación en HTR: el modelo sirve como línea base reproducible para comparar configuraciones de aumentación, tamaños de conjunto y semillas dentro de la serie exp42 sobre el dataset Pinkas.
- Evaluación de estrategias de aumentación: al haberse entrenado con `pinkas_augment.py` y rotación A1, permite medir el impacto de la aumentación frente a checkpoints de la misma serie sin aumentación.
- Experimentos de semilla: la semilla 44 forma parte de una comparativa de reproducibilidad; se usaría para analizar la varianza entre ejecuciones con los mismos hiperparámetros.
- Análisis de errores en manuscritos hebreos históricos: con `dev_predictions.tsv` se pueden inspeccionar confusiones de caracteres y palabras en 108 líneas de desarrollo con CER 0.1291 y WER 0.4290.
- Prototipado académico de transcripción asistida: para digitalizar líneas de registros comunitarios del siglo XVIII en un contexto de investigación, con revisión humana obligada por el WER del 42,9 %.
- Docencia y formación: ejemplo práctico de un pipeline CRNN + CTC desde cero, con pesos, predicciones y registro de entrenamiento disponibles para estudio.

## Benchmarks y rendimiento

Los únicos datos disponibles son los de evaluación de desarrollo del propio autor, medidos sobre 3 páginas (108 líneas) con estirado de contraste y decodificación greedy:

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1291 | Dev (3 paginas, 108 lineas) |
| WER | 0.4290 | Dev (3 paginas, 108 lineas) |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,3 millones de parámetros, el modelo ocupa aproximadamente 21 MB en precisión fp32 y unos 11 MB en fp16, además de la activación de las capas convolucionales y recurrentes, que depende de la resolución de la línea de entrada (no disponible en la documentación).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM es suficiente, incluidas GPU integradas o CPU.
- Cabe en cualquier GPU de consumo (por ejemplo, GTX 1050, RTX 3060, RTX 4090) y previsiblemente en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no documentadas por el autor; al ser un checkpoint de safetensors de una arquitectura CRNN personalizada, requiere cargar la definición del modelo del repositorio de entrenamiento (no incluida en la información disponible). No hay conversión a GGUF ni integración con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia contextual, en HTR histórico existen modelos como Kraken o TrOCR, pero no se dispone de sus métricas en el dataset Pinkas para una comparación rigurosa, por lo que no se incluye tabla comparativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-real-aug-f0k12p-seed44 | 5.329.926 | no disponible | CER 0.1291 / WER 0.4290 (dev) | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial, exige atribución y obliga a compartir derivados bajo la misma licencia. No es apta para productos comerciales.
- Entrenamiento con solo 428 líneas reales de 12 páginas: riesgo alto de sobreajuste y de generalización pobre a otras manos, épocas o dominios documentales.
- El WER de 0.4290 en desarrollo indica que casi la mitad de las palabras presentan errores; requiere revisión humana en cualquier flujo de transcripción.
- El CER de 0.1291 se ha medido con estirado de contraste y decodificación greedy sobre 3 páginas; la varianza con un conjunto de evaluación tan pequeño es alta.
- El modelo está especializado en líneas de escritura hebrea del dataset Pinkas; no se documenta soporte para otros idiomas ni para texto impreso.
- Riesgo de alucinación no aplicable en el sentido de generación abierta, pero sí de sustituciones y omisiones de caracteres en la salida CTC, especialmente en zonas degradadas.
- No se describe la arquitectura exacta ni el código de inferencia en el repositorio; la reproducibilidad depende del repositorio de entrenamiento del autor, no incluido en la información disponible.
- El repositorio figura con tamaño de 0.0 GB y sin descargas ni likes, lo que sugiere un uso meramente experimental y sin validación externa.

## Enlaces

- [Hugging Face: cyttic/exp42-crnn-real-aug-f0k12p-seed44](https://huggingface.co/cyttic/exp42-crnn-real-aug-f0k12p-seed44)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — referencia citada en la model card, sin URL directa en la informacion disponible.
- Archivos incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, registro de entrenamiento (train log).
