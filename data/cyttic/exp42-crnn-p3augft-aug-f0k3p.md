# cyttic/exp42-crnn-p3augft-aug-f0k3p

## Resumen

exp42-crnn-p3augft-aug-f0k3p es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario cyttic en el marco del proyecto experimental "exp42". El modelo se ha afinado (fine-tuning) a partir de un checkpoint previo del mismo autor para la lectura de líneas manuscritas del dataset Pinkas, un corpus de manuscritos hebreos históricos.

El modelo resuelve una tarea muy específica: transcribir líneas de texto manuscrito en escritura hebrea antigua a partir de imágenes, mediante una arquitectura CRNN que combina capas convolucionales para extracción de rasgos visuales y capas recurrentes para modelar la secuencia de caracteres, entrenada con la función de pérdida CTC. Con 5.329.926 parámetros, es un modelo compacto orientado a un dominio estrecho y no a propósito general.

Su relevancia es acotada y experimental: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, pensado para reproducir un experimento concreto de fine-tuning sobre 108 líneas reales de tres páginas del corpus Pinkas. El rendimiento reportado en el conjunto de desarrollo es de CER 0,1543 y WER 0,4950, lo que indica una calidad de transcripción moderada, lejos de un uso productivo generalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card (dominio: manuscrito hebreo del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC ("crnn CTC reader" segun la model card). Las capas convolucionales procesan la imagen de la línea de texto y las capas recurrentes modelan la secuencia resultante, que se decodifica con CTC para producir la transcripción sin necesidad de segmentación previa a nivel de carácter. El modelo parte de un fine-tuning del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k`, con semilla 42.

El entrenamiento se realizó sobre 108 líneas reales del corpus Pinkas distribuidas en tres páginas de adaptación, con aumento de datos activado en tiempo de entrenamiento (modulo `exp42_pinkas/pinkas_augment.py`) y un esquema de validación cruzada por pliegues (A1 rotation fold 0). Las páginas retenidas para evaluación fueron pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. Los datos provienen del *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO, algo esperable al no tratarse de un modelo de lenguaje.

## Capacidades

- Reconocimiento de texto manuscrito (HWR) a nivel de línea sobre imágenes del corpus Pinkas.
- Transcripción de escritura hebrea histórica manuscrita en el dominio específico del dataset Pinkas.
- Decodificación CTC sin segmentación explícita de caracteres.
- Aumento de datos aplicado en entrenamiento (rotación, entre otras transformaciones definidas en el script de aumento).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües, de visión general, audio ni modo de razonamiento (thinking).

## Casos de uso

- Digitalización de manuscritos hebreos históricos: el modelo puede transcribir líneas de documentos del corpus Pinkas para proyectos de preservación digital, aprovechando su especialización en ese dominio concreto.
- Investigación en HWR histórico: sirve como punto de partida reproducible para experimentos de fine-tuning con CRNN+CTC sobre corpus manuscritos pequeños, dado que la model card documenta semilla, páginas y configuración de aumento.
- Evaluación comparativa de pipelines OCR: su CER de 0,1543 en desarrollo permite usarlo como referencia base frente a otros lectores CTC en tareas de manuscrito hebreo.
- Anotación asistida de corpus: puede generar transcripciones preliminares de líneas Pinkas que un paleógrafo revise y corrija, reduciendo el esfuerzo de anotación manual.
- Reproducción de experimentos académicos: al incluir results.json, dev_predictions.tsv y el log de entrenamiento, permite auditar y replicar el experimento concreto `crnn_f0k3p_p3augft_aug_s42`.
- Pruebas de aumento de datos: el checkpoint permite comparar el efecto del aumento (augmentation) frente al modelo base del que deriva, aislando la contribución de esa técnica.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden al conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,1543 |
| WER (dev) | 0,4950 |
| Conjunto de evaluacion | 3 paginas, 108 lineas |
| Decodificacion | Greedy |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo coherente con la naturaleza del modelo, que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,3 millones de parámetros, el modelo ocupa del orden de decenas de megabytes en precisión completa; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060 o superior es más que suficiente. Para lotes grandes de líneas, una RTX 4090 o A100 acelera el throughput.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere un runtime compatible con la arquitectura del autor (no es un modelo de la familia transformers estándar); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-f0k3p | 5.329.926 | no aplica | HWR linea (Pinkas) | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k | no disponible | no aplica | HWR linea (Pinkas), checkpoint base | no disponible | Hugging Face |
| Alternativas OCR genericas (p. ej. TrOCR, Kraken) | no disponible | no aplica | HWR/OCR general | variable | Hugging Face / repos |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero likes: no hay evidencia de uso en producción ni validación externa.
- Rendimiento moderado: WER de 0,4950 en desarrollo implica que aproximadamente la mitad de las palabras presentan errores en ese conjunto.
- Dominio muy estrecho: entrenado sobre 108 líneas de tres páginas del corpus Pinkas; la generalización fuera de ese corpus es incierta.
- Riesgo de sobreajuste al conjunto de adaptación y a las páginas concretas utilizadas.
- Posibles sesgos derivados de la composición del corpus Pinkas (manuscritos hebreos históricos de un periodo y estilo determinados).
- Riesgo de alucinación de caracteres en zonas degradadas o de bajo contraste de la imagen.
- Licencia MIT para el modelo, pero los datos de entrenamiento (Pinkas) están bajo CC-BY-4.0, lo que exige atribución en usos derivados de los datos.
- No se documentan limitaciones de contexto ni de idioma más allá del dominio hebreo del corpus.
- Al no ser un modelo de lenguaje, no admite prompts, tool calling ni razonamiento multi-paso; cualquier expectativa en ese sentido es inadecuada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-f0k3p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k
- Dataset Pinkas (Zenodo 2019): https://zenodo.org/record/3235204 (referencia citada en la model card; URL exacta no confirmada en la informacion disponible)
