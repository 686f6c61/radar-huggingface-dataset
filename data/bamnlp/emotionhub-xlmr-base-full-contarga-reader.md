# bamnlp/emotionhub-xlmr-base-full-contarga-reader

## Resumen

El modelo `emotionhub-xlmr-base-full-contarga-reader` es un clasificador de emociones multietiqueta desarrollado por BamNLP (Universidad de Bamberg) dentro del ecosistema EmotionHub de emotionanalysis.de. Se construye mediante fine-tuning del encoder multilingüe FacebookAI/xlm-roberta-base sobre el corpus ContArgA (Greschner, Weber y Klinger, 2026), un conjunto de argumentos contextualizados anotados con emociones. El modelo resuelve la tarea de asignar una o varias emociones a un texto corto, devolviendo una probabilidad independiente por cada etiqueta mediante una sigmoide sobre los logits.

La relevancia de esta ficha es acotada pero concreta: se trata de un modelo de 278 millones de parámetros, con contexto de 512 tokens, entrenado exclusivamente en inglés y publicado bajo licencia CC BY 4.0, lo que permite uso comercial con atribución. Su valor reside en la combinación de etiquetas compartidas del ecosistema EmotionHub (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, pride, relief) con umbrales de decisión ajustados por etiqueta, un detalle poco habitual que mejora el control de precisión frente a un umbral global de 0,5.

No es un modelo generativo ni un LLM: es un clasificador de secuencias que requiere un pipeline de `text-classification` con post-procesado manual (sigmoide y umbrales). Su macro-F1 de validación es 0,435, un valor moderado que refleja la dificultad del corpus y la naturaleza multietiqueta con etiquetas raras. Está pensado para integrarse en analítica de opinión, investigación en psicología computacional y anotación asistida, no para conversación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 278.051.338 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-RoBERTa base; el ejemplo de uso trunca a 256) |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto multietiqueta (10 emociones) |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, pride, relief |
| Umbrales ajustados | anger 0.20, disgust 0.20, fear 0.20, joy 0.15, sadness 0.30, surprise 0.10, shame_guilt 0.45, trust 0.20, pride 0.25, relief 0.25 |
| Macro-F1 (validación) | 0.435 |
| Tamano del repo | 0.6 GB |
| Libreria | transformers |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer XLM-RoBERTa base con una cabeza de clasificación de secuencias (`AutoModelForSequenceClassification`) que emite 10 logits, uno por emoción. Sobre esos logits se aplica una sigmoide independiente por etiqueta, lo que convierte el problema en multietiqueta en lugar de multiclase: un texto puede activar varias emociones simultáneamente. La decisión final combina umbrales por etiqueta (ajustados y almacenados en `card.json`) con una regla de respaldo que selecciona la emoción más probable si ninguna supera su umbral.

El entrenamiento se realizó mediante fine-tuning sobre el corpus ContArgA (reader), con semilla 13, según la model card. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (improcedentes en un clasificador de este tipo). Los pesos se publican en float16. La innovación técnica destacable no está en la arquitectura, sino en el esquema de umbrales por etiqueta, que permite calibrar de forma asimétrica emociones con distinta frecuencia y dificultad (por ejemplo, shame_guilt con umbral 0,45 frente a surprise con 0,10).

## Capacidades

- Clasificación multietiqueta de emociones en texto inglés: devuelve una probabilidad por cada una de las 10 etiquetas.
- Detección de emociones con umbrales calibrados por etiqueta, con regla de respaldo a la etiqueta más probable.
- Procesamiento de textos cortos y medios (argumentos, opiniones, mensajes) hasta el límite de contexto del encoder.
- Integración nativa con `transformers` y con `text-embeddings-inference` / endpoints compatibles.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente.
- No soporta visión ni audio.
- Multilingüe limitado: aunque el modelo base XLM-RoBERTa es multilingüe, el fine-tuning y la evaluación se declaran solo para inglés.

## Casos de uso

- Análisis de opinión emocional en reseñas y redes sociales: el modelo etiqueta cada mensaje con una o varias emociones (por ejemplo, joy y trust en una reseña positiva), permitiendo agregar métricas emocionales por producto o campaña.
- Moderación de contenido sensible: la detección de anger, disgust o fear con umbrales bajos (0,20) sirve como señal temprana para priorizar revisión humana en foros y comentarios.
- Investigación en psicología computacional y análisis del discurso: el esquema multietiqueta con etiquetas como shame_guilt, pride o relief encaja en estudios sobre argumentación y appraisal emocional, donde una misma intervención puede evocar emociones mixtas.
- Anotación asistida (human-in-the-loop): el modelo preetiqueta grandes volúmenes de texto en inglés y los anotadores corrigen, reduciendo el coste de construir corpus emocionales.
- Monitorización de satisfacción en soporte al cliente: clasificar tickets y conversaciones por emoción para enrutar casos con sadness o anger elevados a agentes especializados.
- Análisis de campañas de marketing y comunicación: medir la respuesta emocional a mensajes persuasivos (trust, surprise, pride) en tests A/B de copy.
- Filtrado y enriquecimiento de datasets para entrenar modelos generativos: usar las etiquetas emocionales como metadatos en pipelines de curación de datos.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Macro-F1 (validación) | 0.435 | Corpus ContArgA (reader), 10 etiquetas, umbrales ajustados |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se ofrecen comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (278 M de parámetros); en float32, alrededor de 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA T4, L4 o RTX 3060 es más que suficiente. Para lotes grandes, A10G o A100 aportan margen.
- Cabe holgadamente en GPU de consumo: RTX 3050, RTX 3060, RTX 4060, GTX 1660 y superiores.
- Opciones de despliegue: `transformers` (PyTorch), `text-embeddings-inference` (compatible según tags), endpoints de Hugging Face, y exportación a ONNX para servir con `optimum`. No se documenta soporte GGUF/llama.cpp en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 278 M de parámetros y secuencias de 256 tokens, se espera un throughput alto en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-contarga-reader | 278 M | 512 | Multietiqueta, 10 emociones, inglés | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base (base sin fine-tuning) | 278 M | 512 | Representaciones generales multilingües | MIT | Hugging Face |
| `j-hartmann/emotion-english-distilroberta-base` | ~82 M | 512 | Multiclase, 7 emociones, inglés | Apache 2.0 (según su card) | Hugging Face |
| `cardiffnlp/twitter-roberta-base-emotion` | ~125 M | 512 | Multiclase, 4 emociones, inglés | No disponible en la información | Hugging Face |

La comparación con los dos clasificadores de emociones citados es orientativa: no se dispone en la información proporcionada de sus métricas para contrastar con el macro-F1 de 0,435. La principal diferencia cualitativa de este modelo es el conjunto ampliado de 10 etiquetas con umbrales por etiqueta y el enfoque multietiqueta, frente a los esquemas multiclase de 4 o 7 emociones de las alternativas.

## Limitaciones y advertencias

- Rendimiento moderado: un macro-F1 de 0,435 en validación indica margen de error considerable, especialmente en etiquetas poco frecuentes (pride, relief, shame_guilt).
- Solo inglés: aunque el encoder base es multilingüe, el fine-tuning se declara únicamente para `en`; no hay garantías de calidad en castellano u otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos: la salida es probabilística y depende de umbrales ajustados a un corpus concreto, que pueden no transferirse a otros dominios.
- Sensibilidad al dominio: entrenado sobre argumentos del corpus ContArgA; el rendimiento puede degradarse en textos conversacionales, informales o de otros géneros.
- Contexto limitado a 512 tokens; el ejemplo oficial trunca a 256, lo que puede perder información en documentos largos.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar los papers de los corpus de entrenamiento según indica la model card.
- Desbalance de etiquetas: los umbrales asimétricos (de 0,10 a 0,45) reflejan distinta frecuencia y dificultad; modificarlos sin revalidar altera la precisión y el recall de forma significativa.
- Advertencia de producción: requiere post-procesado manual (sigmoide y umbrales desde `card.json`); usar directamente `argmax` sin umbrales cambia el comportamiento previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-contarga-reader
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Plataforma EmotionHub / emotionanalysis.de: https://www.emotionanalysis.de/
- Referencia del corpus: Greschner, Weber, Klinger (2026), "Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus", LREC.
- Organización BamNLP: https://huggingface.co/bamnlp
