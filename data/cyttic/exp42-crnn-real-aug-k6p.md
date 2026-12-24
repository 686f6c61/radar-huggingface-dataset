# cyttic/exp42-crnn-real-aug-k6p

## Resumen

exp42-crnn-real-aug-k6p es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, publicado por el usuario cyttic en Hugging Face. El modelo forma parte de una serie experimental denominada "Pinkas pilot (exp42)" y se entrenó desde cero (finetune from scratch) con semilla 42 sobre 136 líneas reales del conjunto de datos Pinkas correspondientes a 6 páginas adaptadas. Incorpora aumento de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`.

El modelo resuelve la tarea de lectura de texto en manuscritos históricos del corpus Pinkas, un conjunto de datos de documentos hebreos históricos publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo (2019, CC-BY-4.0). Su relevancia es acotada: se trata de un experimento de investigación con 5.329.926 parámetros, sin descargas ni "likes" en el Hub en el momento de la consulta, y con métricas de error todavía altas (CER 0,2311 y WER 0,6658 en el conjunto de desarrollo), lo que indica un modelo en fase exploratoria más que una herramienta lista para producción.

La ficha se basa únicamente en los metadatos del Hub y en la model card del autor; no se ha dispuesto de información adicional sobre arquitectura detallada, composición exacta del dataset o resultados de benchmarks externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal recurrente convolucional) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo procesa lineas de imagen, no secuencias de texto con ventana fija) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los datos de entrenamiento provienen del corpus Pinkas de manuscritos hebreos historicos) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (archivo `model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (convolutional recurrent neural network) con cabeza de decodificación CTC, el esquema clásico para OCR de líneas de texto introducido por Shi et al. (2015). La model card no detalla el número de capas convolucionales, el tipo de capas recurrentes (LSTM, GRU o bidireccionales) ni la dimensión de los estados ocultos; solo confirma que el modelo se entrenó desde cero con semilla 42 sobre 136 líneas reales del corpus Pinkas extraídas de 6 páginas adaptadas. El entrenamiento incorporó aumento de datos en tiempo de ejecución mediante el script `exp42_pinkas/pinkas_augment.py`, cuyo contenido específico no se describe.

El conjunto de datos de origen es *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0), un corpus de manuscritos hebreos históricos. No se indica el número de tokens, la composición del dataset ni si se aplicó RLHF, DPO u otro tipo de alineación, algo esperable en un modelo de OCR. Tampoco se documenta ninguna innovación técnica destacable más allá del aumento de datos.

## Capacidades

- Reconocimiento de texto en líneas de imagen de manuscritos históricos del corpus Pinkas (hebreo histórico, según el dataset de origen).
- Decodificación CTC con estrategia greedy en la evaluación del conjunto de desarrollo.
- Salida de transcripción por línea; el archivo `dev_predictions.tsv` contiene las predicciones del conjunto de desarrollo.
- Soporte de tool calling / function calling: no disponible (no es una capacidad aplicable a un modelo OCR).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el entrenamiento se limita a 136 líneas de 6 páginas del corpus Pinkas.
- Modo "thinking" o etiquetas think: no aplica.
- Visión: sí, en el sentido estricto de procesar imágenes de líneas de texto como entrada.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo puede transcribir líneas de documentos del corpus Pinkas para proyectos de humanidades digitales, aunque su CER de 0,2311 exige revisión humana posterior.
- Investigación en OCR histórico: sirve como línea base experimental para comparar arquitecturas CRNN o estrategias de aumento de datos en manuscritos de escritura cursiva.
- Generación de transcripciones preliminares para indexación: las predicciones por línea (`dev_predictions.tsv`) pueden alimentar búsquedas aproximadas sobre colecciones documentales antes de la corrección manual.
- Validación de pipelines de preprocesado: el modelo permite evaluar el impacto de técnicas como el estiramiento de contraste (aplicado en las páginas de desarrollo) sobre la tasa de error.
- Reproducción de experimentos: al incluir semilla, log de entrenamiento y script de aumento, el modelo facilita la réplica de resultados en entornos académicos.
- Entrenamiento de modelos derivados: con 5,3 millones de parámetros y pesos en safetensors, puede servir como punto de partida para ajuste fino en subconjuntos más pequeños de manuscritos.
- Detección de errores sistemáticos en transcripción: el análisis de las predicciones de desarrollo permite identificar patrones de confusión de caracteres útiles para mejorar el corpus.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son las métricas del conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,2311 |
| WER (Word Error Rate) | 0,6658 |
| Conjunto evaluado | 3 paginas, 108 lineas |
| Decodificacion | Greedy |
| Preprocesado | Estiramiento de contraste |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; tales benchmarks no son aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 5,3 millones de parametros en precision float32, el peso del modelo ocupa aproximadamente 21 MB, por lo que la huella de memoria es minima.
- GPU recomendadas: no disponible; por el tamano del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria suficiente, aunque no se documenta soporte de CUDA ni requisitos especificos.
- Cabida en GPU consumer: si, previsiblemente en cualquier GPU consumer con al menos 1 GB de VRAM, dado el tamano de los pesos.
- Opciones de despliegue: no disponible; el repositorio solo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, sin scripts de inferencia ni integracion con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no a OCR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos OCR de referencia habituales (como los basados en CRNN de Shi et al. o TrOCR) no aparecen citados en la model card, por lo que no se puede establecer una comparativa con datos verificables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-k6p | 5.329.926 | no aplica | CER 0,2311 / WER 0,6658 en dev | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,2311 y WER de 0,6658 en el conjunto de desarrollo indican que aproximadamente una de cada cuatro caracteres y dos de cada tres palabras se transcriben incorrectamente; no es apto para producción sin revisión humana.
- Entrenamiento muy reducido: solo 136 líneas de 6 páginas, lo que limita la generalización a otros documentos, escrituras o dominios.
- Sesgos conocidos: no documentados; al entrenarse únicamente con el corpus Pinkas, es probable un sesgo hacia el estilo de escritura y la calidad de escaneo de ese corpus.
- Riesgo de alucinación: en OCR, el riesgo se manifiesta como sustituciones, omisiones o inserciones de caracteres; no se documenta análisis de errores por tipo.
- Limitaciones de idioma: no se declaran idiomas soportados en los metadatos; el corpus de origen es de manuscritos hebreos históricos, pero la model card no confirma explícitamente el alfabeto ni el idioma de salida.
- Restricciones de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige atribución y compartir igual; cualquier producto derivado debe mantener la misma licencia.
- Caveats para producción: ausencia de pipeline declarado en el Hub, cero descargas y cero "likes"; no hay scripts de inferencia, tokenizador ni documentación de integración. El tamaño del repositorio aparece como 0.0 GB en los metadatos, lo que puede indicar un problema de empaquetado o de cálculo del Hub.
- Dependencia del preprocesado: las métricas se obtuvieron con estiramiento de contraste; el rendimiento puede degradarse con imágenes sin ese preprocesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k6p
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana, CC-BY-4.0): no se proporciona URL directa en la informacion disponible; la referencia es *The Pinkas Dataset*, Zenodo 2019.
- Paper de CRNN con CTC (Shi et al., 2015): no se proporciona URL en la informacion disponible.
- Repositorio de codigo o demo: no disponible.
