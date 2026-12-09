# bamnlp/emotionhub-deberta-v3-base-full-x-envent-experiencer

## Resumen

El modelo `emotionhub-deberta-v3-base-full-x-envent-experiencer` es un clasificador de emociones multietiqueta en inglés desarrollado por BamNLP (Universidad de Bamberg), dentro del proyecto emotionanalysis.de. Se trata de un ajuste fino de `microsoft/deberta-v3-base` (184 millones de parámetros) sobre el corpus x-enVENT en su variante "experiencer", que contiene descripciones de eventos con anotaciones de emoción y valoración desde la perspectiva de quien experimenta el evento.

El modelo resuelve un problema concreto de la psicología computacional y el análisis de texto: dado un enunciado breve en inglés, devuelve una probabilidad independiente para cada una de 13 etiquetas emocionales (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, anticipation, hope, other, pride), aplicando umbrales ajustados por etiqueta. Es relevante para investigadores que necesitan detección fina de emociones más allá de las seis básicas, incluyendo estados como esperanza, orgullo o culpa.

Es un modelo compacto (0,4 GB en fp16), orientado a clasificación de secuencias con `transformers`, y su uso previsto es la inferencia por lotes o como componente en pipelines de análisis emocional. La validación macro-F1 reportada es de 0,469, lo que sitúa su rendimiento en un rango moderado, coherente con la dificultad del corpus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder con atención disentangled y embedding de posición relativa) |
| Parametros totales | 184.432.141 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | pesos publicados en float16; no se documentan cuantizaciones GGUF/INT8 |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tarea | clasificación de texto multietiqueta (13 emociones) |
| Modelo base | microsoft/deberta-v3-base |
| Umbrales por etiqueta | anger 0.40, disgust 0.50, fear 0.55, joy 0.50, sadness 0.45, surprise 0.15, shame_guilt 0.30, trust 0.50, none 0.25, anticipation 0.50, hope 0.40, other 0.50, pride 0.50 |
| Macro-F1 (validación) | 0,469 |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder DeBERTa-v3 en configuración base, con 184 millones de parámetros y las innovaciones propias de DeBERTa-v3: atención disentangled (dos vectores por token, contenido y posición) y embedding de posición relativa, además de una cabeza de clasificación multietiqueta con activación sigmoide sobre los logits (una probabilidad independiente por emoción, no softmax).

El ajuste fino se realizó sobre el corpus x-enVENT (Troiano, Oberländer, Wegge, Klinger, 2022, LREC), en la variante "experiencer", con semilla 13. El corpus contiene descripciones de eventos con anotaciones específicas del experimentador de la emoción y valoraciones. Las etiquetas entrenadas combinan las compartidas del proyecto emotionanalysis.de con las propias del corpus (hope, pride, other, none). No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO. Los pesos se publican en float16 y el modelo incluye un `card.json` con las etiquetas y los umbrales ajustados.

## Capacidades

- Clasificación de texto multietiqueta en inglés con 13 emociones: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, anticipation, hope, other, pride.
- Salida de una probabilidad independiente por etiqueta mediante sigmoide, permitiendo que varias emociones se activen simultáneamente.
- Aplicación de umbrales ajustados por etiqueta para la decisión final, con fallback a la etiqueta más probable si ninguna supera su umbral.
- Análisis de enunciados breves y descripciones de eventos con perspectiva del experimentador.
- Integrable en `transformers` (`AutoModelForSequenceClassification` + `AutoTokenizer`) y compatible con text-embeddings-inference y endpoints.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: es un clasificador, no un modelo generativo.

## Casos de uso

- Análisis de opiniones y reseñas: clasificar comentarios de usuarios en inglés para detectar emociones como frustración, satisfacción o culpa, útil en paneles de experiencia de cliente donde interesa ir más allá del sentimiento positivo/negativo.
- Investigación en psicología computacional: etiquetar corpus de descripciones de eventos con emociones específicas del experimentador (esperanza, orgullo, culpa), replicando el esquema de anotación de x-enVENT.
- Moderación de contenido sensible: detectar señales de shame_guilt, fear o sadness en textos de soporte o foros para derivar a revisión humana, usando la naturaleza multietiqueta para no perder matices.
- Enriquecimiento de datasets: generar etiquetas emocionales auxiliares en pipelines de anotación previa a revisión manual, aprovechando que el modelo es pequeño (0,4 GB) y se puede ejecutar en CPU o GPU modesta.
- Análisis de conversaciones de atención al cliente: procesar transcripciones en inglés por turnos para medir la evolución emocional y priorizar casos con alta carga de disgust o anger.
- Investigación en narrativa y eventos: analizar textos donde el narrador es el experimentador de la emoción, por ejemplo diarios o testimonios, para estudiar patrones de valoración emocional.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validación, x-enVENT experiencer) | 0,469 |
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en float16, aproximadamente 0,4 GB de pesos más overhead de activaciones; con batch pequeño cabe en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM; incluso en CPU es viable.
- Opciones de despliegue: `transformers` (PyTorch), text-embeddings-inference, endpoints de Hugging Face; no se documentan pesos GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera alta velocidad en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-x-envent-experiencer | 184 M | no disponible (ejemplo a 256 tokens) | Multietiqueta, 13 emociones, en | CC BY 4.0 | Hugging Face |
| bamnlp (otras variantes emotionhub) | ~184 M | no disponible | Multietiqueta, esquemas de etiquetas variables | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens (modelo base) | Clasificación general / NLU | MIT | Hugging Face |

No se dispone en la información proporcionada de comparativas con otros clasificadores de emociones (por ejemplo, modelos basados en RoBERTa o GoEmotions) con métricas equiparables.

## Limitaciones y advertencias

- Rendimiento moderado: macro-F1 de 0,469 en validación indica que la detección de emociones individuales es imperfecta, especialmente en etiquetas poco frecuentes.
- Sesgos del corpus: entrenado solo con x-enVENT (variante experiencer), por lo que puede generalizar mal a otros dominios, registros o géneros textuales.
- Solo inglés: no soporta otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación; los umbrales ajustados son específicos del corpus y pueden no transferirse bien.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es necesario citar los papers del corpus de entrenamiento (x-enVENT, LREC 2022) y respetar la atribución.
- Contexto limitado: el ejemplo de uso trunca a 256 tokens; textos más largos pueden perder información relevante.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso; su uso debe limitarse a clasificación.
- Para producción, conviene validar los umbrales en el dominio objetivo y monitorizar la calibración de probabilidades.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-x-envent-experiencer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto emotionanalysis.de (Universidad de Bamberg): https://www.emotionanalysis.de/
- Dataset x-enVENT (formato unificado): https://www.emotionanalysis.de/datasets/#x-envent@experiencer
- Paper x-enVENT: Troiano, Oberländer, Wegge, Klinger (2022), LREC: https://aclanthology.org/2022.lrec-1.146/
