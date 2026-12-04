# bamnlp/emotionhub-xlmr-base-full-x-envent-experiencer

## Resumen

El modelo `bamnlp/emotionhub-xlmr-base-full-x-envent-experiencer` es un clasificador de emociones multi-etiqueta en ingles desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se construye mediante fine-tuning de `FacebookAI/xlm-roberta-base` sobre el corpus x-enVENT (Troiano et al., LREC 2022), un conjunto de descripciones de eventos anotadas con emociones y valoraciones desde la perspectiva del experimentador. Resuelve la tarea de asignar una o varias emociones a un texto corto, devolviendo una probabilidad independiente por etiqueta tras aplicar una sigmoide sobre los logits.

El modelo cubre 13 etiquetas: las compartidas del proyecto (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none) mas las propias del corpus (anticipation, hope, other, pride). Cada etiqueta tiene un umbral de decision ajustado individualmente, lo que permite un control fino de la precision/recall por emocion. Con 278 millones de parametros y pesos en float16, es un modelo compacto y desplegable en CPU o GPU de consumo.

Su relevancia practica esta en que ofrece una linea base multilingue (XLM-R) afinada sobre un corpus especializado en emociones ligadas a eventos y experimentadores, util para investigacion en analisis emocional y para prototipos de moderacion o analisis de opinion. La validacion reportada es de macro-F1 0,334, un valor modesto que conviene tener presente al evaluar su idoneidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 278.053.645 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-R base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | Pesos publicados en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un encoder transformer de 12 capas y 278 millones de parametros preentrenado de forma multilingue con objetivos enmascarados. Sobre esa base se anade una cabeza de clasificacion (`AutoModelForSequenceClassification`) con 13 salidas, entrenada como problema multi-etiqueta: cada etiqueta se activa de forma independiente mediante sigmoide y umbral especifico, en lugar de una softmax mutuamente excluyente.

El entrenamiento se realizo sobre el corpus x-enVENT (Troiano, Oberlander, Wegge y Klinger, LREC 2022), que contiene descripciones de eventos con anotaciones de emociones y valoraciones desde la perspectiva del experimentador. La model card indica semilla 13 y pesos guardados en float16. No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un clasificador de este tipo). Los umbrales por etiqueta estan ajustados y se distribuyen en `card.json` (por ejemplo, fear 0,30, trust 0,15, surprise 0,25, anticipation 0,50).

## Capacidades

- Clasificacion de emociones multi-etiqueta en textos en ingles, con 13 etiquetas posibles.
- Salida de probabilidades independientes por emocion (sigmoide sobre logits).
- Prediccion con umbrales ajustados por etiqueta y fallback a la emocion mas probable si ninguna supera su umbral.
- Etiquetas cubiertas: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, anticipation, hope, other, pride.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder de clasificacion.
- Capacidad multilingue limitada al ingles en la practica, pese a la base XLM-R.
- Compatible con `text-embeddings-inference` y endpoints compatibles segun los tags del repositorio.
- Sin capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Analisis de sentimiento emocional en resenas y comentarios: clasificar textos cortos de usuarios en ingles y agregar la distribucion de emociones por producto o campana, aprovechando la salida multi-etiqueta para capturar emociones mixtas.
- Moderacion de contenido y deteccion de riesgo: usar las probabilidades de fear, anger o disgust como senal auxiliar para priorizar revisiones humanas en foros o chats.
- Investigacion en psicologia y linguistica computacional: replicar o extender analisis sobre el corpus x-enVENT y comparar anotaciones automaticas con anotaciones humanas de emociones ligadas a eventos.
- Monitorizacion de reputacion de marca: procesar menciones en redes sociales y medir la proporcion de trust, joy o shame_guilt a lo largo del tiempo.
- Enriquecimiento de datasets para entrenamiento: etiquetar automaticamente grandes volumenes de texto en ingles con emociones para preentrenar o filtrar datos de modelos mayores.
- Clasificacion por lotes en pipelines de datos: al ser un modelo de 278 millones de parametros, se puede ejecutar en CPU o GPU de consumo para procesar lotes con `transformers` o `text-embeddings-inference`.
- Deteccion de emociones en encuestas abiertas: extraer emociones de respuestas textuales cortas en estudios de usuario y complementar escalas Likert.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validacion macro-F1 | 0,334 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento reportado es el macro-F1 de validacion de 0,334, que debe interpretarse con cautela por tratarse de una tarea multi-etiqueta con 13 clases y umbrales ajustados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (tamano del repositorio); en float32 rondaria 1,1 GB.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline de text-classification), `text-embeddings-inference` (segun tags), y servidores de inferencia compatibles con endpoints. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano y arquitectura se espera baja latencia en GPU y throughput alto en lotes, pero no hay cifras publicadas.
- Requiere descargar `card.json` del repositorio para obtener las etiquetas y los umbrales ajustados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-x-envent-experiencer | 278 M | 512 tokens | Clasificacion emocional multi-etiqueta (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingue (no afinado para emociones) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificacion emocional (7 clases, en) | MIT | Hugging Face |
| roberta-base-go_emotions (SamLowe) | ~125 M | 512 tokens | Clasificacion emocional multi-etiqueta (28 clases, en) | MIT | Hugging Face |

La comparativa con alternativas populares de clasificacion emocional es orientativa: no se dispone de resultados de benchmarks comparables en la informacion proporcionada para establecer diferencias de rendimiento objetivas. El modelo de BamNLP se distingue por su conjunto de etiquetas especifico del corpus x-enVENT y por los umbrales ajustados por etiqueta.

## Limitaciones y advertencias

- Macro-F1 de validacion bajo (0,334), lo que sugiere dificultad para separar emociones sutiles o poco frecuentes; no es adecuado como unico criterio en decisiones de alto riesgo.
- Entrenado y evaluado solo en ingles; aunque la base XLM-R es multilingue, no hay evidencia de buen rendimiento en otros idiomas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la clasificacion, especialmente con textos ambiguos o sarcasticos.
- Sesgos potenciales derivados del corpus x-enVENT: dominio acotado (descripciones de eventos), posible desequilibrio de clases y sesgos de anotacion.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero exige citar los papers de los corpus de entrenamiento.
- Requiere cargar `card.json` para aplicar correctamente los umbrales; usar un umbral fijo de 0,5 sin ajuste puede degradar el rendimiento.
- El truncamiento a 256 tokens en el ejemplo de uso descarta informacion en textos largos.
- Fecha de creacion del repositorio inusual (2026-11-24) y muy pocas descargas (7); conviene verificar la procedencia y estabilidad del artefacto antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-x-envent-experiencer
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus x-enVENT: Troiano, Oberlander, Wegge, Klinger (2022). x-enVENT: A Corpus of Event Descriptions with Experiencer-specific Emotion and Appraisal Annotations. LREC.
- Organizacion BamNLP: https://huggingface.co/bamnlp
