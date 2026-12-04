# cyttic/exp42-crnn-p0ft-k6p-seed43

## Resumen

exp42-crnn-p0ft-k6p-seed43 es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) desarrollado por el autor cyttic dentro de su serie experimental "exp42" (Pinkas pilot). Se trata de una red neuronal convolucional recurrente (CRNN) con función de pérdida CTC, especializada en la lectura de líneas de texto manuscrito del corpus histórico Pinkas. No es un modelo de lenguaje generativo: es un modelo de transcripción de imagen a texto, entrenado mediante fine-tuning a partir del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`.

El modelo tiene 5.329.926 parámetros (aproximadamente 5,3 millones), lo que lo sitúa en la categoría de modelos ligeros de visión para OCR. Se ha afinado con 136 líneas reales del Pinkas Dataset procedentes de 6 páginas adaptadas, con semilla 43. Su relevancia es acotada y experimental: se trata de un artefacto de investigación para transcripción de manuscritos históricos, no de un modelo de propósito general.

Los resultados publicados por el autor en las páginas de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy) son una tasa de error de caracteres (CER) de 0,2760 y una tasa de error de palabras (WER) de 0,7494. Estas cifras indican un rendimiento todavía modesto, coherente con un experimento piloto sobre datos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a secuencia, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, el esquema clásico para reconocimiento de texto en imágenes: una pila convolucional extrae características visuales de la imagen de la línea de texto, una capa recurrente modela la secuencia temporal de esas características y la salida se alinea con la transcripción mediante la función de pérdida Connectionist Temporal Classification. El modelo parte del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, sobre el que se aplica fine-tuning.

El entrenamiento de este run (`crnn_p0ft_k6_s43`) utiliza 136 líneas reales del Pinkas Dataset distribuidas en 6 páginas adaptadas, con semilla 43. El corpus Pinkas procede de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, licencia CC-BY-4.0). La evaluación se realiza sobre 3 páginas de desarrollo con 108 líneas, aplicando estiramiento de contraste a las imágenes y decodificación greedy. No se detalla en la información disponible el número total de tokens ni la composición completa del dataset de preentrenamiento del checkpoint base.

## Capacidades

- Transcripción de líneas de texto manuscrito a texto (OCR/HWR) sobre imágenes del dominio Pinkas.
- Reconocimiento de escritura manuscrita histórica en el dominio específico del corpus de entrenamiento.
- Salida de secuencia de caracteres alineada mediante CTC.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras modalidades.
- Capacidades multilingües: no disponibles; el modelo está especializado en el dominio del dataset Pinkas.

## Casos de uso

- Digitalización de manuscritos históricos del corpus Pinkas: el modelo transcribe líneas de imágenes de páginas del Pinkas Dataset, adecuado por haber sido afinado específicamente sobre ese dominio.
- Investigación en HWR histórica: sirve como línea base experimental para comparar estrategias de fine-tuning (semilla, número de páginas, preprocesado de contraste) en la serie exp42.
- Preprocesado de pipelines de archivo documental: puede integrarse como etapa de transcripción preliminar de líneas segmentadas antes de una revisión humana, dado su bajo coste computacional (5,3 M de parámetros).
- Reproducción de experimentos: al publicarse junto con `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite reproducir y auditar el run con semilla 43.
- Evaluación de robustez a preprocesado: su sensibilidad al estiramiento de contraste documentada en la model card lo hace útil para estudiar el impacto del preprocesado en la tasa de error.
- Anotación asistida de corpus: puede generar transcripciones candidatas para acelerar el etiquetado humano de nuevas líneas del mismo dominio, siempre con corrección posterior.
- Prototipado en entornos con recursos limitados: su tamaño reducido permite desplegarlo en CPU o GPU de gama baja para pruebas de concepto de OCR histórico.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (páginas de desarrollo, 3 páginas, 108 líneas, contraste estirado, greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,2760 |
| WER (dev) | 0,7494 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo ocupa del orden de decenas de MB en precisión completa (estimación a partir del recuento de parámetros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama de entrada están sobradamente capacitadas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no se documentan en la información disponible; al ser un CRNN con CTC, requeriría un entorno de inferencia específico (por ejemplo, PyTorch con el código del autor), no siendo directamente compatible con vLLM, llama.cpp u Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La model card no incluye comparaciones con otras arquitecturas CRNN ni con modelos OCR de referencia, por lo que no es posible establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p0ft-k6p-seed43 | 5.329.926 | no aplica | 0,2760 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,2760 y WER de 0,7494 en desarrollo indican que aproximadamente una de cada cuatro letras y tres de cada cuatro palabras presentan errores; no es apto para producción sin revisión humana.
- Dominio muy restringido: entrenado y evaluado únicamente sobre el Pinkas Dataset; no se espera generalización a otras escrituras, idiomas o layouts.
- Datos de entrenamiento escasos: solo 136 líneas reales en el fine-tuning, lo que aumenta el riesgo de sobreajuste y de varianza entre semillas.
- Sesgos conocidos: no documentados en la información disponible; al derivar de un corpus histórico concreto, puede heredar sesgos de ese material.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede emitir transcripciones plausibles pero incorrectas; la decodificación greedy no incorpora modelo de lenguaje corrector.
- Idiomas soportados: no disponibles; no se declara cobertura multilingüe.
- Restricciones de licencia: licencia MIT para el modelo; los datos Pinkas subyacentes son CC-BY-4.0, por lo que debe respetarse la atribución del corpus.
- Caveat de producción: el repo tiene 0 descargas y 0 likes, sin pipeline declarado; es un artefacto experimental sin garantías de soporte ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k6p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la información disponible.
