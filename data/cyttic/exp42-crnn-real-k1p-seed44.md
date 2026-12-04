# cyttic/exp42-crnn-real-k1p-seed44

## Resumen

exp42-crnn-real-k1p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado para leer texto en escritura hebrea histórica sobre el corpus Pinkas. Lo desarrolla el grupo cyttic y se publica bajo licencia MIT. No es un modelo de lenguaje: es un modelo de visión especializado en transcripción de líneas de texto manuscrito.

El modelo forma parte de una serie de experimentos (exp42) y esta ejecución concreta (`crnn_real_k1_s44`) se ha entrenado desde cero (finetune from scratch) con semilla 44, partiendo únicamente de 12 líneas reales del corpus Pinkas correspondientes a una página adaptada. Con 5.329.926 parámetros, es un modelo muy compacto, pensado para experimentación controlada más que para producción.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible (incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento) cuyo rendimiento en validación es bajo (CER 0.7443, WER 1.0433 sobre 3 páginas de desarrollo con 108 líneas), lo que refleja el régimen de pocos datos (few-shot) en el que fue entrenado. Resulta útil como línea base y como ejemplo de pipeline CRNN-CTC para manuscritos históricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre corpus Pinkas en escritura hebrea historica) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC: las capas convolucionales extraen características visuales de la imagen de línea y las capas recurrentes modelan la secuencia de caracteres, que se decodifica con CTC greedy. El modelo se ha entrenado desde cero (sin pesos preentrenados) con semilla 44 sobre 12 líneas reales del corpus Pinkas correspondientes a 1 página adaptada. No se especifica el número total de tokens ni la composición completa del dataset más allá de estas 12 líneas.

Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0). La evaluación se realiza sobre 3 páginas de desarrollo (108 líneas) con contraste estirado (contrast-stretched) y decodificación greedy. No se documenta el uso de RLHF, DPO ni ninguna técnica de alineación, lo cual es esperable en un modelo OCR. La innovación destacable es más metodológica que arquitectónica: un experimento de entrenamiento desde cero con muy pocos datos para medir el comportamiento del pipeline CRNN-CTC en condiciones de escasez.

## Capacidades

- Reconocimiento de líneas de texto manuscrito en escritura hebrea histórica (corpus Pinkas).
- Transcripción de imágenes de línea a secuencia de caracteres mediante decodificación CTC greedy.
- Entrenamiento reproducible: incluye `results.json`, `dev_predictions.tsv` y log de entrenamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües documentadas.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Línea base de referencia en investigación OCR: sirve para comparar el rendimiento de pipelines CRNN-CTC frente a modelos preentrenados o transformers de visión en manuscritos históricos con pocos datos.
- Reproducción de experimentos: al incluir semilla, log y predicciones de desarrollo, permite replicar el entrenamiento y auditar el comportamiento del modelo.
- Estudio de regímenes few-shot: con solo 12 líneas de entrenamiento, es útil para analizar cómo degrada el CER/WER al reducir datos.
- Docencia y divulgación: ejemplo mínimo y ligero (5,3 M de parámetros) de un pipeline OCR completo desde cero, adecuado para tutoriales.
- Prueba de concepto en digitalización de archivos: permite validar la infraestructura de preprocesado (estirado de contraste, segmentación en líneas) antes de invertir en modelos mayores.
- Integración en prototipos de transcripción histórica: como componente inicial en sistemas de humanidades digitales que después se sustituirán por modelos de mayor calidad.

## Benchmarks y rendimiento

Resultados de desarrollo publicados por el autor (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.7443 |
| WER (Word Error Rate) | 1.0433 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con precisión completa, dado el tamaño de 5,3 M de parámetros.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en cualquier GPU de consumo e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con PyTorch y `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo OCR).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-real-k1p-seed44 | 5,3 M | OCR manuscrito hebreo histórico | MIT | Hugging Face |
| TrOCR (Microsoft) | 334 M (base) | OCR manuscrito/impreso general | MIT | Hugging Face |
| CRNN clasico (Shi et al.) | ~8 M | OCR de texto en escena | variable | Repositorios academicos |

No se dispone de comparativas de rendimiento directas con estos modelos en la información proporcionada; los datos de CER/WER del modelo solo son comparables dentro de la propia serie exp42.

## Limitaciones y advertencias

- Rendimiento muy bajo en validación (CER 0,7443; WER 1,0433), insuficiente para uso productivo.
- Entrenado con solo 12 líneas reales: alta probabilidad de sobreajuste y escasa generalización.
- Especializado exclusivamente en escritura hebrea histórica del corpus Pinkas; no es transferible a otros idiomas o dominios sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto libre, no responde a instrucciones ni soporta agentes.
- Sesgos conocidos: no documentados, pero el corpus Pinkas puede introducir sesgos de estilo, época y caligrafía.
- Riesgo de alucinación: en OCR se traduce en sustituciones e inserciones de caracteres, agravado por el bajo CER alcanzado.
- Licencia MIT: permite uso comercial, pero el rendimiento actual desaconseja cualquier despliegue en producción.
- Sin cuantizaciones publicadas ni pipelines de despliegue documentados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k1p-seed44
- Pinkas Dataset (Zenodo 2019, CC-BY-4.0): referencia citada en la model card (Rabaev, Kurar Barakat, El-Sana); enlace directo no disponible en la información proporcionada.
