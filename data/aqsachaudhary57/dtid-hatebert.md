# aqsachaudhary57/dtid-hatebert

## Resumen

DTID-hateBERT es un checkpoint de clasificación de texto en inglés especializado en la detección de islamofobia, desarrollado por el usuario aqsachaudhary57 (adscrito a UTAR, según la model card) como parte del sistema DTID (Decomposition of Target and Intensity of Discrimination, por las siglas que se deducen de los nombres de los artefactos). El modelo no es un transformer nuevo, sino un ajuste fino (fine-tuning) del modelo base GroNLP/hateBERT, un BERT preentrenado sobre corpus de lenguaje de odio.

La particularidad del sistema es que descompone la tarea en dos factores independientes: un factor de odio (`hatebert__hate__s42.pt`) que estima la probabilidad de que el texto sea discurso de odio, y un factor de objetivo (`hatebert__target__s42.pt`) que estima la probabilidad de que el colectivo objetivo sea musulmán. La puntuación final se calcula como s(x) = p_H(x) · q_Islam(x), con un umbral de validación tau_val = 0,3359.

El modelo es relevante como pieza de investigación en moderación de contenido y análisis de discurso de odio dirigido, pero su estado es claramente experimental: cero descargas, licencia no declarada, uso exclusivamente de investigación y un manuscrito pendiente de revisión. No debe considerarse un modelo listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), ajuste fino de GroNLP/hateBERT |
| Parametros totales | no disponible (heredados del modelo base BERT-base, aproximadamente 110 M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la del modelo base BERT, típicamente 512 tokens, no confirmada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (.pt), según los nombres de fichero de la model card |

## Arquitectura y entrenamiento

La arquitectura subyacente es GroNLP/hateBERT, un modelo BERT-base preentrenado por el grupo GroNLP de la Universidad de Groninga sobre un corpus específico de lenguaje de odio y contra-discurso. Sobre esa base, el autor entrena dos cabezas de clasificación independientes que se combinan multiplicativamente: una para la presencia de odio y otra para la identificación del objetivo musulmán. Esta descomposición permite, en teoría, separar la intensidad del discurso de odio del colectivo al que se dirige, lo que facilita el análisis y la auditoría de las predicciones.

Los detalles de entrenamiento no están disponibles en la información proporcionada: no se especifica el dataset (aunque el nombre "DTID" y el tag "islamophobia" sugieren un corpus etiquetado de islamofobia), el número de ejemplos, la composición, ni si hubo técnicas de aumento de datos o balanceo de clases. La model card menciona una semilla fija (seed 42) y un umbral de validación calibrado (tau_val = 0,3359), lo que indica una partición de validación para el ajuste del umbral. El manuscrito asociado (Iftikhar, Ayyasamy, Jayapal, UTAR) está en revisión, por lo que la metodología completa no es pública todavía.

## Capacidades

- Clasificación binaria de texto en inglés para detectar discurso de odio (factor de odio).
- Clasificación binaria de texto en inglés para detectar si el objetivo del discurso es la comunidad musulmana (factor de objetivo).
- Puntuación combinada s(x) = p_H(x) · q_Islam(x) con umbral calibrado tau_val = 0,3359.
- Salida de probabilidades por factor, lo que permite umbrales ajustables según la política de moderación.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo de pensamiento (thinking mode), visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Moderación de comentarios en foros y redes sociales: el modelo puede puntuar cada mensaje con la probabilidad combinada de odio dirigido a musulmanes, permitiendo priorizar la revisión humana de los casos con mayor puntuación y reducir la cola de revisión manual.
- Investigación en ciencias sociales y análisis de discurso: la descomposición en dos factores permite estudiar por separado la prevalencia de discurso de odio y la focalización sobre un colectivo concreto en un corpus histórico, algo útil para estudios longitudinales.
- Monitorización de campañas de odio coordinadas: integrado en un pipeline de ingesta, el modelo puede etiquetar grandes volúmenes de texto y ayudar a detectar picos de contenido islamófobo en un periodo determinado.
- Auditoría de sistemas de moderación existentes: al ser un modelo pequeño y de código abierto, puede usarse como clasificador de referencia para comparar con soluciones comerciales y detectar sesgos o puntos ciegos.
- Filtrado previo en conjuntos de datos de entrenamiento: antes de usar un corpus web para entrenar otros modelos, DTID-hateBERT puede marcar ejemplos potencialmente islamófobos para su exclusión o revisión.
- Docencia y experimentación en NLP: por su tamaño reducido y su naturaleza de checkpoint de investigación, es adecuado para prácticas sobre fine-tuning de BERT, calibración de umbrales y evaluación de clasificadores de discurso de odio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta el umbral de validación tau_val = 0,3359, sin métricas de precisión, recall, F1 ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un BERT-base (aproximadamente 440 MB de pesos), y alrededor de 0,5 GB con overhead de activaciones para secuencias cortas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite throughput alto. También funciona en CPU para lotes pequeños.
- Cabe en cualquier GPU consumer, incluidas GTX 1650 o incluso en CPU con latencia aceptable para clasificación por lotes.
- Opciones de despliegue: los checkpoints son ficheros .pt que requieren el código del Space del autor (`dtid/model.py`); no hay pesos en formato safetensors ni GGUF, por lo que no es directamente compatible con llama.cpp, Ollama o vLLM sin conversión previa a un formato estándar de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un BERT-base en GPU moderna se espera del orden de milisegundos por muestra, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DTID-hateBERT | no disponible (base BERT-base) | no disponible | Clasificación de islamofobia (2 factores) | no disponible | Hugging Face, 0 descargas |
| GroNLP/hateBERT | ~110 M (BERT-base) | 512 tokens (típico BERT) | Clasificación de lenguaje de odio | no disponible en la información | Hugging Face, modelo base |
| Modelos de moderación comerciales (p. ej. APIs de moderación) | no disponible | variable | Moderación general multilingüe | propietaria | APIs de pago |

La comparación cuantitativa con alternativas no es posible porque no hay benchmarks publicados para DTID-hateBERT ni datos de rendimiento del modelo base en la información disponible.

## Limitaciones y advertencias

- Modelo en estado experimental: cero descargas, licencia no declarada y manuscrito pendiente de revisión. No apto para producción sin validación adicional.
- Sesgos potenciales: al estar entrenado sobre un corpus específico de islamofobia, puede sobrerreaccionar ante crítica legítima a la religión o infrarrepresentar otras formas de odio; el sesgo del modelo base hateBERT también se hereda.
- Riesgo de alucinación y falsos positivos: como clasificador, puede producir falsos positivos en textos que mencionan el islam en contextos académicos o periodísticos.
- Limitación de idioma: solo inglés; no cubre castellano ni otras lenguas.
- Restricciones de licencia: la licencia no está disponible, por lo que el uso comercial es incierto y debe consultarse con el autor.
- Dependencia del código del Space para la carga de los checkpoints; no hay pipeline estándar de transformers ni pesos en safetensors.
- El umbral tau_val = 0,3359 está calibrado sobre una partición de validación concreta; puede no generalizar a otros dominios.
- La model card indica explícitamente "research use only".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aqsachaudhary57/dtid-hatebert
- Space de demostración: https://huggingface.co/spaces/aqsachaudhary57/dtid-islamophobia-demo
- Modelo base: https://huggingface.co/GroNLP/hateBERT
