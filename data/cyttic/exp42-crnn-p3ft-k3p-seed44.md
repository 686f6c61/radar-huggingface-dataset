# cyttic/exp42-crnn-p3ft-k3p-seed44

## Resumen

`cyttic/exp42-crnn-p3ft-k3p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` como parte del experimento «exp42» sobre escritura manuscrita histórica. El modelo se entrena mediante fine-tuning a partir del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k`, utilizando 83 líneas reales del dataset Pinkas correspondientes a 3 páginas de adaptación y la semilla 44.

El problema que aborda es la transcripción automática de líneas manuscritas del corpus Pinkas, un conjunto de registros históricos anotados manualmente. Es relevante en el ámbito de la investigación en humanidades digitales y OCR histórico, donde los modelos genéricos rinden mal sobre escritura cursiva antigua y se recurre a arquitecturas ligeras especializadas con fine-tuning sobre pocas muestras.

Con 5.329.926 parámetros de pesos completos según los metadatos del Hub, es un modelo pequeño, pensado para iteración rápida en investigación más que para despliegue en producción. El resultado comunicado por el autor en las páginas de desarrollo es un CER de 0,2612 y un WER de 0,7274 en decodificación greedy sobre 108 líneas de 3 páginas con contraste estirado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma CRNN clásico: una pila de capas convolucionales que extrae características visuales de la imagen de la línea de texto, seguida de capas recurrentes que modelan la secuencia temporal y una cabeza de salida con pérdida CTC para alinear la predicción con la transcripción sin necesidad de segmentación a nivel de carácter. La decodificación empleada en la evaluación es greedy (sin búsqueda de haz ni modelo de lenguaje externo).

El entrenamiento parte de un modelo base (`exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k`) ya preentrenado sobre glifos Pinkas generados con LLM, y aplica fine-tuning con 83 líneas reales del dataset Pinkas procedentes de 3 páginas de adaptación, con semilla 44. La evaluación se realizó sobre 3 páginas de desarrollo con 108 líneas y contraste estirado. Los datos fuente provienen de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, licencia CC-BY-4.0). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO (no aplicable en este tipo de modelo OCR).

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen del corpus Pinkas.
- Decodificación CTC de secuencias de caracteres a partir de características visuales.
- Fine-tuning sobre conjuntos pequeños de líneas reales (83 líneas en este run) a partir de un modelo preentrenado con datos sintéticos.
- Evaluación con métricas CER y WER sobre páginas de desarrollo con contraste estirado.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües documentadas.
- No hay modo de pensamiento (*thinking*), visión general ni audio: la visión se limita a la tarea OCR.

## Casos de uso

- Transcripción de registros históricos Pinkas: el modelo convierte imágenes de líneas manuscritas en texto, lo que permite digitalizar documentos de archivo comunales sin transcripción manual línea a línea.
- Investigación en OCR histórico: sirve como punto de partida para experimentos de fine-tuning con pocas muestras sobre otros corpus manuscritos, aprovechando su tamaño reducido (5,3 M de parámetros).
- Evaluación de técnicas de aumento de contraste: el modelo está entrenado y evaluado con páginas de contraste estirado, por lo que resulta adecuado para medir el impacto de preprocesados de imagen en la tasa de error de reconocimiento.
- Generación de líneas sintéticas asistidas por LLM: al derivar de un checkpoint preentrenado con glifos generados por LLM, puede utilizarse para validar pipelines de datos sintéticos frente a datos reales.
- Línea base (baseline) en competiciones o estudios comparativos de OCR manuscrito, dado que reporta CER y WER explícitos y reproducibles con semilla fija.
- Prototipado rápido en CPU o GPU modesta: con 5,3 M de parámetros y pesos safetensors, es viable ejecutar inferencia en entornos de investigación sin infraestructura dedicada.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,2612 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,7274 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (FP32) dado el tamaño de 5,3 M de parámetros; no se dispone de cifras oficiales de consumo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo (por ejemplo, GTX o RTX de gama baja) y probablemente en CPU para inferencia por lotes pequeños, aunque no hay datos oficiales de latencia.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI); al ser un CRNN con pesos safetensors, requeriría un script de inferencia propio o el código de entrenamiento del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (OCR manuscrito histórico con CRNN/CTC) ni resultados de benchmarks frente a alternativas.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; cualquier despliegue en producción comercial queda excluido.
- El modelo se ha fine-tuneado con solo 83 líneas reales de 3 páginas, lo que reduce su generalización a otras páginas, escritores o estilos manuscritos.
- El WER de 0,7274 en desarrollo indica una tasa alta de errores a nivel de palabra, coherente con un CER de 0,2612; la salida requiere corrección posterior en la mayoría de aplicaciones reales.
- La evaluación se realizó con decodificación greedy y contraste estirado; no hay datos sobre rendimiento sin preprocesado o con búsqueda de haz.
- Riesgo de alucinación de caracteres en zonas con tinta tenue, degradación o manuscritos no representados en el dataset Pinkas.
- No se documentan idiomas soportados ni cobertura fuera del corpus Pinkas; no debe asumirse capacidad multilingüe.
- El repositorio ocupa 0,0 GB según el Hub y no se especifica el pipeline de inferencia; la reproducibilidad depende de los ficheros auxiliares incluidos (results.json, dev_predictions.tsv, log de entrenamiento).

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k3p-seed44
- Modelo base citado: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
