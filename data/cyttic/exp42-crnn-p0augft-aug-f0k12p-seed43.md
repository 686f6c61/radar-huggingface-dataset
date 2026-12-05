# cyttic/exp42-crnn-p0augft-aug-f0k12p-seed43

## Resumen

exp42-crnn-p0augft-aug-f0k12p-seed43 es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito especializado en escritura hebrea histórica, concretamente en los registros del *Pinkas* (libros de actas de las comunidades judías). Lo desarrolla el autor cyttic como parte de una serie de experimentos identificados como "Pinkas pilot (exp42)". No es un modelo de lenguaje generativo, sino un lector CTC basado en una arquitectura CRNN (red convolucional recurrente) entrenado para transcribir líneas de texto manuscrito a secuencia de caracteres.

El modelo parte de un ajuste fino (*finetune*) sobre el checkpoint previo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, con semilla 43 y un conjunto de 428 líneas reales del Pinkas procedentes de 12 páginas adaptadas. Incorpora aumentación de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea muy concreta y de nicho.

Su relevancia es acotada pero significativa en el ámbito de las humanidades digitales: aborda la transcripción automática de manuscritos hebreos históricos, un dominio con escasez de datos etiquetados y gran variabilidad caligráfica. El modelo reporta un CER de 0,1190 y un WER de 0,4064 sobre un conjunto de desarrollo de 3 páginas (108 líneas), lo que da una medida concreta de su rendimiento en esa tarea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de texto, no de contexto largo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hebreo manuscrito histórico (implícito por el dataset Pinkas); no se declaran idiomas en la model card |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC (*Connectionist Temporal Classification*), el esquema clásico para reconocimiento de texto en imagen: capas convolucionales que extraen rasgos visuales de la línea de texto, seguidas de capas recurrentes que modelan la secuencia y una cabeza de salida CTC que alinea caracteres sin necesidad de segmentación explícita. El modelo es un ajuste fino del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, entrenado con semilla 43 sobre 428 líneas reales del Pinkas de 12 páginas adaptadas.

El entrenamiento emplea aumentación de datos activada (script `exp42_pinkas/pinkas_augment.py`), con una rotación A1 y un pliegue (*fold*) 0. Las páginas retenidas para validación son pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. Los datos proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). El repositorio incluye además `results.json`, `dev_predictions.tsv` y el registro de entrenamiento. No se detalla el número de tokens ni la composición completa del dataset más allá de las 428 líneas citadas.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de texto hebreo histórico (transcripción a secuencia de caracteres).
- Decodificación CTC codiciosa (*greedy*) sobre las predicciones del modelo.
- Especialización en el dominio del *Pinkas*: caligrafía hebrea de registros comunitarios históricos.
- No dispone de generación de texto libre, razonamiento, código ni matemáticas: es un modelo de OCR, no un LLM.
- No se declara soporte de *tool calling*, agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingües más allá del hebreo del corpus de entrenamiento.
- No se declaran modos especiales (thinking, visión general, audio); la entrada es imagen de línea de texto.

## Casos de uso

- Transcripción asistida de manuscritos del Pinkas: el modelo convierte imágenes de líneas de texto hebreo histórico en texto digitalizado, adecuado para proyectos de humanidades digitales que necesiten indexar o buscar en registros comunitarios.
- Digitalización de archivos históricos judíos: integrado en un pipeline de segmentación de páginas y líneas, permite procesar lotes de documentos y generar transcripciones revisables por paleógrafos.
- Investigación paleográfica cuantitativa: las predicciones por línea (`dev_predictions.tsv`) permiten comparar variantes caligráficas y medir la dificultad de transcripción por página.
- Creación de corpus anotados: sirve como preetiquetador para acelerar la anotación manual de nuevas páginas del Pinkas, reduciendo el coste de etiquetado.
- Búsqueda full-text sobre fondos manuscritos: una vez transcritas las líneas, el texto resultante habilita motores de búsqueda sobre archivos que antes solo eran consultables visualmente.
- Evaluación de técnicas de aumentación: al ser un experimento con aumentación activada y semilla fija, es útil como referencia reproducible para comparar estrategias de *data augmentation* en OCR histórico.
- Despliegue ligero en entornos con recursos limitados: con 5,3 millones de parámetros, puede ejecutarse en CPU o GPU de gama baja para procesamiento por lotes de líneas.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1190 |
| WER (Word Error Rate) | 0,4064 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parámetros el modelo ocupa del orden de decenas de MB en precisión completa, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU moderna (RTX 3060 o superior) es más que suficiente, y probablemente también CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier modelo actual e incluso en hardware integrado.
- Opciones de despliegue: no se documentan en la model card; al ser un CRNN con pesos safetensors, requeriría un *runtime* compatible con la arquitectura (por ejemplo, PyTorch) y un pipeline de preprocesado de imagen propio. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otros sistemas de OCR de hebreo histórico ni con el checkpoint base del que parte el ajuste fino (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`), más allá de indicar que este modelo es un *finetune* de aquel.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0augft-aug-f0k12p-seed43 | 5.329.926 | no disponible | CER 0,1190 / WER 0,4064 (dev) | MIT | Hugging Face |
| Checkpoint base (exp42-crnn-p0pre-...) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de OCR hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de nicho: entrenado específicamente sobre el *Pinkas* y su caligrafía; su generalización a otros manuscritos hebreos o a otras lenguas no está demostrada.
- Métricas sobre un conjunto de desarrollo pequeño (108 líneas, 3 páginas): el CER de 0,1190 y el WER de 0,4064 tienen alta incertidumbre y no garantizan el mismo rendimiento en producción.
- El WER elevado (0,4064) indica que más del 40 % de las palabras presentan algún error; requiere revisión humana en usos críticos.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas en zonas de caligrafía ambigua o degradada.
- Sesgos: no documentados; al derivar de un corpus histórico concreto, puede reflejar las particularidades de esas páginas y épocas.
- Idiomas: no se declaran idiomas soportados en la model card; el uso fuera del hebreo del corpus no está validado.
- Licencia MIT: permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que conviene verificar si se redistribuyen derivados.
- Repositorio con 0 descargas y 0 *likes*: no hay evidencia de uso comunitario ni validación externa.
- No se documentan requisitos de preprocesado (segmentación de líneas, normalización de contraste) más allá de la mención a "contrast-stretched" en la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f0k12p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible el enlace directo en la información proporcionada
