# cyttic/exp42-crnn-p0augft-aug-k3p-seed44

## Resumen

`cyttic/exp42-crnn-p0augft-aug-k3p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita hebrea histórica, concretamente en el corpus Pinkas. Lo desarrolla el grupo cyttic y forma parte de la serie de experimentos exp42, orientada al reconocimiento de texto en documentos manuscritos mediante arquitecturas CRNN con decodificación CTC. Con 5.329.926 parámetros, es un modelo compacto pensado para lectura de líneas de texto, no para generación.

El modelo es un fine-tune del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, entrenado sobre 83 líneas reales extraídas de 3 páginas del dataset Pinkas, con aumento de datos activado en tiempo de entrenamiento. Su relevancia es acotada pero concreta: sirve como punto de partida o referencia para pipelines de transcripción de manuscritos hebreos y para experimentos de OCR histórico con recursos limitados.

No es un modelo de lenguaje generalista: no genera texto libre ni mantiene conversaciones. Es un lector CTC de líneas de imagen a secuencia de caracteres, con un rendimiento en validación de CER 0,1964 y WER 0,6005 sobre 3 páginas de desarrollo (108 líneas) con estiramiento de contraste y decodificación greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo manuscrito historico (corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (red neuronal convolucional recurrente) con salida CTC, el esquema clasico para reconocimiento de secuencias de imagen a texto. La parte convolucional extrae caracteristicas de la imagen de la linea y la parte recurrente modela la secuencia de caracteres, con la funcion de perdida CTC para alinear sin segmentacion explicita. El modelo parte de un checkpoint previo (`exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`) y se ajusta con semilla 44 sobre 83 lineas reales de 3 paginas del corpus Pinkas.

El entrenamiento incluye aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. Los datos proceden del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0). El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir y auditar el experimento. No se documentan en la informacion disponible detalles sobre numero de tokens de entrenamiento (no aplica en OCR) ni sobre tecnicas de RLHF/DPO (no aplican a este tipo de modelo).

## Capacidades

- Reconocimiento de texto manuscrito hebreo historico a nivel de linea de imagen.
- Transcripcion de lineas de documentos del corpus Pinkas.
- Decodificacion CTC greedy sobre imagenes con estiramiento de contraste.
- Aumento de datos integrado en el pipeline de entrenamiento (rotaciones, deformaciones y variaciones propias de `pinkas_augment.py`).
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: esta especializado en el dominio Pinkas.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales.

## Casos de uso

- Transcripcion asistida de manuscritos hebreos historicos: el modelo convierte imagenes de lineas del corpus Pinkas en secuencias de caracteres, util como primer paso en un pipeline de digitalizacion de archivos historicos.
- Investigacion en OCR historico: sirve como baseline reproducible (semilla 44, resultados y predicciones publicadas) para comparar tecnicas de aumento de datos o arquitecturas CRNN en escritura hebrea.
- Fine-tuning sobre nuevos corpus manuscritos: al ser un modelo pequeno (5,3 M de parametros) y con licencia MIT, puede reentrenarse sobre colecciones locales con recursos de computo modestos.
- Preprocesado de datos para modelos de lenguaje: las transcripciones generadas pueden alimentar corpus de texto historico para posteriores tareas de NLP.
- Evaluacion de pipelines de aumento de datos: el repositorio incluye el log y las predicciones de desarrollo, lo que permite medir el impacto del aumento (`aug`) frente a variantes sin aumento.
- Docencia y prototipado en OCR: su tamano reducido permite ejecutarlo en CPU o en GPUs de gama baja para demostraciones y practicas.
- Analisis de calidad de digitalizacion: comparando las predicciones del modelo con transcripciones humanas se pueden detectar lineas mal escaneadas o con contraste insuficiente.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo (3 paginas, 108 lineas, estiramiento de contraste, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1964 |
| WER (Word Error Rate) | 0,6005 |
| Conjunto de evaluacion | 3 paginas / 108 lineas |
| Decodificacion | greedy |
| Preprocesado | estiramiento de contraste |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de OCR estandar (no aplican a este modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (5,3 M de parametros); en la practica, el cuello de botella es la imagen de entrada, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 4090, etc.) y en entornos sin GPU.
- Opciones de despliegue: al ser un checkpoint safetensors de una CRNN personalizada, requiere cargarlo con el codigo del autor (no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por linea en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p0augft-aug-k3p-seed44 | 5,3 M | no aplica | OCR manuscrito hebreo (Pinkas) | MIT | Hugging Face |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | no disponible | no aplica | OCR manuscrito hebreo (checkpoint base) | no disponible | Hugging Face |
| Tesseract (LSTM) | no disponible | no aplica | OCR impreso y manuscrito generico | Apache 2.0 | Codigo abierto |
| Kraken / OCR-D | no disponible | no aplica | OCR historico multiidioma | Apache 2.0 | Codigo abierto |

La comparacion directa con Tesseract o Kraken no es posible con los datos disponibles, ya que no se han publicado evaluaciones cruzadas sobre el mismo subconjunto de Pinkas. El checkpoint base del mismo autor es la referencia mas directa para medir el efecto del fine-tune y del aumento de datos.

## Limitaciones y advertencias

- El modelo esta entrenado sobre solo 83 lineas reales de 3 paginas, por lo que su generalizacion a otros manuscritos o estilos es muy limitada.
- El WER de 0,6005 indica que mas de la mitad de las palabras se transcriben incorrectamente en el conjunto de desarrollo; no es apto para transcripcion automatica sin revision humana.
- Especializado exclusivamente en escritura hebrea del corpus Pinkas; no soporta otros idiomas ni escritura impresa.
- No es un modelo de lenguaje: no genera texto libre, no responde preguntas y no admite instrucciones.
- Riesgo de alucinacion en el sentido de sustituciones y omisiones de caracteres propias del CTC; no hay garantia de fidelidad en la transcripcion.
- Aunque la licencia es MIT, los datos de entrenamiento (Pinkas Dataset) estan bajo CC-BY-4.0, lo que exige atribucion en usos derivados.
- No se documentan sesgos especificos, pero el corpus reducido puede introducir sesgo hacia el estilo de los escribanos presentes en las 3 paginas de entrenamiento.
- No hay informacion sobre cuantizacion ni sobre compatibilidad con runtimes de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/record/3235204 (referencia citada en la model card; no se proporciona URL directa en la informacion disponible)
