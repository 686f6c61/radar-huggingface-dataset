# cyttic/exp42-crnn-real-aug-fixed100-f0k3p

## Resumen

`cyttic/exp42-crnn-real-aug-fixed100-f0k3p` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` como parte de una serie de experimentos denominada "Pinkas pilot" (exp42). El modelo está entrenado específicamente para leer líneas de texto manuscrito del corpus Pinkas, un conjunto de datos de manuscritos históricos en hebreo publicado en Zenodo en 2019 por Rabaev, Kurar Barakat y El-Sana.

El modelo se entrenó desde cero durante 100 épocas fijas sobre 108 líneas reales procedentes de 3 páginas del conjunto de datos Pinkas, con aumento de datos activado (rotaciones y remuestreo). Con 5.329.926 parámetros, es un modelo pequeño orientado a una tarea muy acotada: el reconocimiento de líneas manuscritas, no un modelo de lenguaje general.

Su relevancia es limitada fuera de ese nicho: se trata de un experimento de investigación con 0 descargas y 0 likes en el Hub, publicado el 15 de diciembre de 2026, sin pipeline declarado ni idiomas documentados. Resulta útil como referencia para quienes trabajen en OCR de manuscritos históricos, decodificación CTC o estrategias de aumento de datos para datos escasos, pero no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje con contexto tokenizado; el alcance es la longitud de una linea de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF, ONNX ni similares) |
| Idiomas soportados | no disponibles (el corpus de entrenamiento es manuscrito hebreo del dataset Pinkas, pero el autor no declara idiomas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (ad hoc; archivo `model.safetensors` junto a `results.json`, `dev_predictions.tsv` y log de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para OCR de líneas: una pila convolucional extrae características de la imagen y una capa recurrente modela la secuencia de caracteres, con pérdida y decodificación CTC para alinear la salida con la transcripción sin segmentación previa. El entrenamiento se realizó "from scratch" (sin preentrenamiento) con la semilla 42.

Los datos de entrenamiento son 108 líneas reales extraídas de 3 páginas del dataset Pinkas. El aumento de datos en entrenamiento está activado y procede de `exp42_pinkas/pinkas_augment.py`; incluye "A1 rotation fold 0", es decir, un pliegue de rotaciones. Las páginas retenidas para evaluación son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. El esquema de entrenamiento es fijo a 100 épocas y se toma el modelo final, sin selección por páginas de desarrollo ("the dev pages chose nothing"), lo que evita fuga de datos por selección de checkpoint. No se documenta uso de RLHF, DPO ni técnicas de alineación por preferencias, algo esperable en un modelo de OCR.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (OCR de línea) sobre imágenes de páginas del corpus Pinkas.
- Decodificación CTC voraz (greedy) para producir transcripciones de caracteres a partir de la secuencia de salida de la red.
- Evaluación en modo de contraste estirado de las páginas de desarrollo (según el autor).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión de propósito general ni otras modalidades.
- Comprensión multilingüe: no documentada; el modelo está entrenado sobre un corpus hebreo histórico concreto.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Digitalización de archivos históricos judíos: el modelo reconoce líneas manuscritas del fondo Pinkas y puede usarse como primer paso de un pipeline de transcripción asistida, siempre que las líneas se segmenten antes de la inferencia.
- Investigación sobre OCR con datos escasos: con solo 108 líneas de entrenamiento, sirve como referencia para estudiar hasta qué punto el aumento de datos compensa la falta de anotaciones, comparando los CER/WER frente a experimentos sin aumento.
- Línea base para ajuste fino (fine-tuning) en otros corpus manuscritos: sus 5,3 millones de parámetros y el formato safetensors permiten adaptarlo fácilmente a otros conjuntos de líneas manuscritas.
- Análisis de estrategias de CV: el diseño con páginas retenidas explícitas y pliegues de rotación documenta una metodología de validación reproducible para tareas de OCR de línea.
- Evaluación de decodificación CTC: los archivos `dev_predictions.tsv` y `results.json` permiten contrastar CER/WER con otras variantes de decodificación sin reentrenar.
- Prototipado académico de bajo coste: al ser un modelo pequeño, puede ejecutarse en CPU o en GPUs de gama media, lo que facilita experimentos docentes con presupuesto reducido.

## Benchmarks y rendimiento

Único resultado reportado por el autor, en las 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (character error rate) | 0.2543 |
| WER (word error rate) | 0.6922 |
| Lineas de evaluacion | 108 (3 paginas de desarrollo) |
| Epocas de entrenamiento | 100 (esquema fijo) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, benchmarks estándar de modelo de lenguaje como MMLU o HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 5,33 millones de parámetros, el peso en float32 ocupa aproximadamente 21 MB (5,33 M × 4 bytes); el uso real estará dominado por las activaciones intermedias de la imagen de entrada, no por los pesos.
- GPU recomendadas: cualquier GPU moderna, desde una GTX 1650 o RTX 3050 hasta A100, H100 o similares; no existen requisitos específicos documentados.
- Cabe sin problema en GPU consumer: sí, incluso en CPU exclusiva con un tiempo de inferencia razonable para imágenes de línea.
- Opciones de despliegue: no documentadas. El repo solo incluye `model.safetensors` e instrucciones ausentes sobre framework, por lo que habría que inferir el código de modelo (PyTorch u otro) para cargarlo; no hay indicios de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos equivalentes comparables dentro de la información proporcionada; las herramientas habituales de OCR (Tesseract, TrOCR, modelos de Kraken, CALAMARI) no aparecen en la documentación del repo y no se pueden contrastar sobre el mismo corpus sin datos. Se indica por tanto "no disponible".

## Limitaciones y advertencias

- Corpus de entrenamiento muy reducido: 108 líneas de 3 páginas, lo que implica una generalización muy limitada a otras páginas, otros escribas o incluso otras iluminaciones.
- CER 0.2543 y WER 0.6922 en desarrollo indican una tasa de error alta: aproximadamente uno de cada cuatro caracteres y siete de cada diez palabras se predicen mal; el resultado es insuficiente para transcripción automática sin revisión humana.
- Sesgo hacia el estilo caligráfico y el contraste específicos del fondo Pinkas; el autor no documenta sesgos, pero los resultados dependen de su preprocesado (contraste estirado).
- Riesgo de alucinación de caracteres/alucinación de transcripciones: los modelos CTC pueden producir caracteres espurios en zonas ambiguas o en blanco.
- Licencia CC-BY-NC-SA-4.0: **no permite uso comercial** y exige atribución y compartir-al-igual; además, el dataset Pinkas se publicó bajo CC-BY-4.0 y su atribución debe mantenerse.
- No hay idiomas declarados formalmente en el Hub; no debe asumirse soporte de otros idiomas ni de escritura latina.
- Sin pipeline ni código de inferencia documentado: es necesario reconstruir el cargador del modelo a partir de los checkpoints y la descripción de la arquitectura.
- Proyecto de investigación con 0 descargas y 0 likes, sin mantenimiento declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f0k3p
- Dataset Pinkas (Zenodo, 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/records/3400557 (referencia citada en la model card como "The Pinkas Dataset"); no se incluye URL exacta en la model card.
- Archivos del repo mencionados: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento y `exp42_pinkas/pinkas_augment.py` (ruta citada en la model card; no se ofrece enlace directo).
- Repositorio o paper adicionales: no disponibles en la información proporcionada.
