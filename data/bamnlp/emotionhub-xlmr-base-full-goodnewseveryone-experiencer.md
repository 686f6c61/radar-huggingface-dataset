# bamnlp/emotionhub-xlmr-base-full-goodnewseveryone-experiencer

## Resumen

EmotionHub XLM-R Base (variante GoodNewsEveryone, rol *experiencer*) es un clasificador de emociones multietiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado en Hugging Face. Se construye mediante ajuste fino del modelo base multilingue FacebookAI/xlm-roberta-base y resuelve la tarea de asignar, a partir de un texto en ingles, una o varias etiquetas emocionales con una probabilidad independiente por etiqueta (activacion sigmoide). Forma parte de la infraestructura del proyecto emotionanalysis.de, que agrupa distintos corpus y roles anotados.

El modelo cubre doce etiquetas: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, love (incluye like), positive anticipation (incluye optimism) y pride. A diferencia de un clasificador de clase unica, emplea umbrales calibrados por etiqueta (por ejemplo, joy 0.65 o sadness 0.75 frente a surprise 0.20), de modo que la decision final no depende de un corte uniforme.

Es relevante para quien necesite analisis emocional fino sobre titulares y textos breves en ingles, con una huella de 278 millones de parametros que cabe en una sola GPU consumer. La validacion reportada es modesta (macro-F1 de 0.351), lo que lo situa como herramienta de senal debil o componente auxiliar mas que como clasificador de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multietiqueta |
| Parametros totales | 278.052.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-R base); la model card usa truncacion a 256 tokens |
| Tipos de cuantizacion | pesos publicados en float16; cuantizacion adicional (int8, GGUF) no documentada |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un encoder XLM-RoBERTa base (12 capas, atencion bidireccional, ~278 M de parametros) con una cabeza lineal de clasificacion superpuesta. La salida no pasa por softmax sino por sigmoide, lo que permite prediccion multietiqueta: cada emocion recibe una probabilidad independiente y se activa si supera su umbral especifico definido en `card.json`.

El ajuste fino se realizo sobre el corpus GoodNewsEveryone (Bostan, Kim y Klinger, 2020, LREC), centrado en titulares de noticias anotados con emociones, roles semanticos y percepcion del lector; la variante *experiencer* corresponde al rol del experimentador de la emocion. El entrenamiento se ejecuto con semilla 13 y los pesos se publican en float16. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (poco probables en un encoder de clasificacion).

## Capacidades

- Clasificacion multietiqueta de emociones en ingles sobre textos breves y titulares.
- Doce etiquetas con umbrales calibrados por clase: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, love (incluye like), positive anticipation (incluye optimism) y pride.
- Salida de probabilidades por etiqueta mediante sigmoide, apta para ranking o filtrado por umbral.
- Fallback integrado: si ninguna etiqueta supera su umbral, se devuelve la mas probable.
- Integracion directa con `transformers` (`AutoModelForSequenceClassification`) y con text-embeddings-inference / endpoints compatibles.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio.
- Capacidad multilingue limitada: aunque el modelo base es multilingue, el ajuste y la evaluacion son solo en ingles.

## Casos de uso

- Monitorizacion de medios: clasificar titulares de noticias en tiempo real para detectar carga emocional (anger, fear, sadness) y construir paneles de tendencia por tematica.
- Analisis de reputacion de marca: procesar menciones y resenas cortas en ingles y agregar la distribucion de emociones (trust, joy, disgust) por producto o campana.
- Moderacion asistida: usar la probabilidad de anger o disgust como senal de priorizacion para revision humana de comentarios, sin decision automatica.
- Investigacion en psicologia computacional: generar variables emocionales a nivel de item para estudios sobre percepcion del lector en corpus periodisticos.
- Enriquecimiento de datasets: etiquetar automaticamente grandes volumenes de texto corto como paso previo a anotacion manual, aprovechando el fallback a la etiqueta mas probable.
- Filtrado de contenido en pipelines de datos: descartar o separar documentos con alta carga de shame_guilt o fear antes de un analisis posterior.
- Componente auxiliar en sistemas RAG o de resumen: aportar una capa de tono emocional a resumenes de noticias o alertas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validacion macro-F1 | 0.351 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla del macro-F1 de validacion indicado en la model card. No se aportan cifras de MMLU, HumanEval, GSM8K ni comparaciones con otros clasificadores.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB en float16 (pesos) y en torno a 1,1 GB en float32; con overhead de activaciones para lotes pequenos, menos de 2 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas; A100/H100 no son necesarias.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, T4, e incluso en CPU para lotes moderados.
- Opciones de despliegue: `transformers` en PyTorch, text-embeddings-inference, endpoints compatibles con Hugging Face; vLLM y llama.cpp no aplican de forma nativa a este encoder de clasificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera inferencia de milisegundos por lote en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-goodnewseveryone-experiencer | 278 M | 512 | Clasificacion emocional multietiqueta (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingue (sin cabeza de tarea) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificacion emocional de clase unica (en) | MIT | Hugging Face |
| SamLowe/roberta-base-go_emotions | ~125 M | 512 | Clasificacion multietiqueta de 28 emociones (en) | MIT | Hugging Face |

Las cifras de rendimiento de los modelos alternativos no se incluyen porque no estan disponibles en la informacion proporcionada; la comparacion se limita a parametros, contexto, tarea y licencia.

## Limitaciones y advertencias

- Macro-F1 de validacion de 0.351: rendimiento bajo, con riesgo alto de falsos positivos y negativos; no apto como unico criterio en decisiones sensibles.
- Entrenado solo con titulares de noticias: puede generalizar mal a otros dominios (redes sociales, conversacion, textos largos).
- Solo ingles: aunque el backbone sea multilingue, no hay evidencia de rendimiento fuera del ingles.
- Umbrales calibrados sobre un corpus concreto; requieren revalidacion si se aplica a otra distribucion de datos.
- Riesgo de sesgo derivado del corpus de noticias y de la anotacion subjetiva de emociones; las etiquetas emocionales son inherentemente ambiguas.
- Licencia CC BY 4.0: permite uso comercial con atribucion; el autor pide citar los papers de los corpus de entrenamiento.
- El modelo devuelve siempre al menos una etiqueta (fallback a la mas probable), lo que puede ocultar casos genuinamente neutros.
- No disponible informacion sobre cuantizaciones optimizadas ni sobre latencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-goodnewseveryone-experiencer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Paper del corpus: Bostan, Kim y Klinger (2020), GoodNewsEveryone: A Corpus of News Headlines Annotated with Emotions, Semantic Roles, and Reader Perception, LREC.
