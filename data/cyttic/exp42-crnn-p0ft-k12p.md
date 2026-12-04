# cyttic/exp42-crnn-p0ft-k12p

## Resumen

exp42-crnn-p0ft-k12p es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HTR) publicado por el usuario cyttic en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, diseñada para transcribir líneas de texto manuscrito procedente del corpus Pinkas, un conjunto de documentos históricos hebreos datado en el siglo XVIII y recopilado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019). No es un modelo de lenguaje generativo ni un transformer: es un sistema de visión por computador especializado en reconocimiento de escritura manuscrita histórica.

El modelo corresponde a un ajuste fino (fine-tuning) del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, entrenado con semilla 42 sobre 326 líneas reales del Pinkas extraídas de 12 páginas adaptadas. Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea muy concreta y de nicho, dentro de un proyecto de investigación (denominado "Pinkas pilot, exp42") más amplio que parece iterar sobre distintas configuraciones de entrenamiento.

Su relevancia es limitada fuera del ámbito de la transcripción de manuscritos históricos en hebreo. Los resultados reportados en la model card son modestos (CER 0,2130 y WER 0,6244 sobre el conjunto de desarrollo de 3 páginas y 108 líneas), lo que indica que el modelo todavía se encuentra en fase experimental. La licencia MIT permite su reutilización, pero la ausencia de documentación detallada sobre arquitectura exacta, datos de entrenamiento y tokenizador limita su aplicabilidad directa en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (presumiblemente hebreo, por el corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, un esquema clásico en reconocimiento de texto manuscrito: una pila de capas convolucionales extrae características visuales de la imagen de la línea de texto, una capa recurrente (probablemente LSTM o GRU) modela la secuencia temporal de esas características, y la pérdida CTC permite alinear secuencias de longitud variable sin necesidad de segmentación explícita a nivel de carácter. El modelo parte de un checkpoint previo (`exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`) y se ajusta con semilla 42 sobre 326 líneas reales del corpus Pinkas, correspondientes a 12 páginas adaptadas.

El conjunto de datos de entrenamiento es el Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0), un corpus de documentos manuscritos hebreos históricos. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de las 326 líneas, ni si se aplicaron técnicas como data augmentation, curriculum learning o regularización adicional. Tampoco se detalla la configuración de hiperparámetros (tasa de aprendizaje, número de épocas, tamaño de batch) más allá de la semilla. El repositorio incluye `results.json`, `dev_predictions.tsv` y un log de entrenamiento que podrían contener esa información, pero no se ha proporcionado su contenido.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de documentos históricos hebreos (corpus Pinkas).
- Transcripción a nivel de carácter y de palabra mediante decodificación CTC.
- Procesamiento de imágenes de líneas de texto previamente segmentadas (no realiza detección ni segmentación de líneas).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo multilingüe general; su ámbito se restringe al dominio del corpus de entrenamiento.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades multimodales más allá del OCR.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo puede transcribir líneas de manuscritos del siglo XVIII del corpus Pinkas, facilitando la creación de ediciones digitales searchables. Es adecuado por su especialización en ese dominio concreto, aunque el CER de 0,2130 exige revisión humana posterior.
- Investigación en HTR (handwritten text recognition): sirve como punto de partida o baseline para experimentos de reconocimiento de escritura manuscrita histórica, dado que el proyecto exp42 parece iterar sobre configuraciones y el checkpoint previo está disponible.
- Ajuste fino sobre nuevos corpus manuscritos: al ser un modelo compacto (5,3 M de parámetros) con licencia MIT, puede reentrenarse con relativa facilidad sobre otros conjuntos de líneas manuscritas, siempre que se disponga de datos anotados a nivel de línea.
- Prototipado de pipelines de transcripción: integrable en flujos que segmenten páginas en líneas y pasen cada línea al CRNN para obtener una transcripción preliminar, que luego se corrige manualmente o con un modelo de lenguaje.
- Análisis cuantitativo de corpus históricos: permite extraer texto de grandes volúmenes de líneas para estudios de frecuencia léxica, onomástica o paleografía, aceptando el ruido del WER elevado.
- Docencia y experimentación en arquitecturas CRNN-CTC: por su tamaño reducido y su licencia permisiva, es útil para demostrar el funcionamiento de CTC en reconocimiento de secuencias visuales sin requerir hardware especializado.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,2130 |
| WER (Word Error Rate) | 0,6244 |
| Conjunto de evaluacion | 3 paginas, 108 lineas, dev |
| Decodificacion | greedy |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros benchmarks estándar) en la información disponible, ya que no son aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32, dado el reducido tamaño de 5,3 M de parámetros (aproximadamente 21 MB de pesos en FP32).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una GTX 1650, RTX 3060 o incluso CPU son viables.
- Cabe holgadamente en cualquier GPU consumer e incluso en dispositivos de borde.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere un runtime personalizado (PyTorch, probablemente) que implemente la arquitectura CRNN-CTC; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que están orientados a transformers generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por línea en GPU y decenas de milisegundos en CPU, pero no hay datos confirmados.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de HTR sobre el corpus Pinkas ni con alternativas genéricas como TrOCR, Kraken o Tesseract. El propio proyecto exp42 incluye otros checkpoints (por ejemplo, `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, del que este deriva), pero no se han facilitado sus métricas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El CER de 0,2130 y el WER de 0,6244 sobre el conjunto de desarrollo indican un rendimiento limitado; el modelo no es apto para transcripción automática sin revisión humana.
- Entrenado sobre solo 326 líneas de 12 páginas, lo que implica un riesgo alto de sobreajuste y escasa generalización a otras manos, épocas o estilos caligráficos.
- No se documentan sesgos específicos, pero al derivar de un corpus histórico concreto, hereda las características paleográficas y ortográficas de ese material.
- Riesgo de alucinación en el sentido de sustituciones, omisiones e inserciones de caracteres propias del decodificado CTC, especialmente en palabras poco frecuentes.
- Limitación idiomática: presumiblemente restringido a hebreo histórico; no se declaran idiomas soportados en la model card.
- La licencia MIT permite uso comercial, pero la licencia del corpus de entrenamiento (CC-BY-4.0) puede imponer obligaciones de atribución sobre los datos, no sobre los pesos.
- Ausencia de documentación sobre tokenizador, preprocesado de imágenes y configuración de inferencia, lo que dificulta la reproducibilidad.
- El repositorio figura con 0 descargas y 0 likes, y el tamaño reportado es 0.0 GB, lo que sugiere un modelo de nicho sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k12p
- Checkpoint previo del que deriva: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no se ha proporcionado el enlace directo en la información disponible; referencia citada en la model card como Zenodo 2019, CC-BY-4.0.
