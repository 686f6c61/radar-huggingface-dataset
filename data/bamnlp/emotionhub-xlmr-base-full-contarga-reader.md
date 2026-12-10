# bamnlp/emotionhub-xlmr-base-full-contarga-reader

## Resumen

El modelo `bamnlp/emotionhub-xlmr-base-full-contarga-reader` es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) dentro del ecosistema emotionanalysis.de. Se trata de un ajuste fino (fine-tuning) del modelo base `FacebookAI/xlm-roberta-base` sobre el corpus ContArgA (reader), orientado a la deteccion de emociones en textos argumentativos en ingles. El modelo resuelve el problema de identificar simultaneamente multiples emociones presentes en un mismo texto, devolviendo una probabilidad independiente por emocion mediante una activacion sigmoide sobre los logits.

Con 278 millones de parametros (arquitectura XLM-RoBERTa base), el modelo se posiciona como una solucion ligera y desplegable en infraestructura modesta, adecuada para tareas de analisis emocional en produccion con requisitos de latencia bajos. Es relevante en el contexto de la investigacion en analisis de emociones y argumentacion, ya que forma parte de la familia EmotionHub, que unifica etiquetas de emociones compartidas entre distintos corpus.

El modelo emplea umbrales de decision ajustados por emocion (por ejemplo, 0.10 para surprise y 0.45 para shame_guilt), lo que permite calibrar la sensibilidad del clasificador segun la emocion. Su licencia CC BY 4.0 facilita el uso comercial con atribucion, si bien el rendimiento reportado (macro-F1 de validacion de 0.435) indica que se trata de un modelo especializado y experimental mas que de un clasificador de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 278.051.338 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-RoBERTa base; la model card usa truncacion a 256) |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto multi-etiqueta (emociones) |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, pride, relief |
| Umbrales ajustados | anger 0.20, disgust 0.20, fear 0.20, joy 0.15, sadness 0.30, surprise 0.10, shame_guilt 0.45, trust 0.20, pride 0.25, relief 0.25 |
| Macro-F1 (validacion) | 0.435 |
| Tamano del repo | 0.6 GB |
| Modelo base | FacebookAI/xlm-roberta-base |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa base, un transformer encoder con 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, preentrenado de forma multilingue sobre datos de CommonCrawl. Sobre esta base se anade una cabeza de clasificacion con 10 salidas (una por emocion) y se ajusta mediante fine-tuning supervisado sobre el corpus ContArgA (reader). La funcion de perdida es de tipo sigmoide por etiqueta (multi-label), de modo que cada emocion se predice de forma independiente con su propio umbral ajustado.

El corpus de entrenamiento es ContArgA (reader), presentado en Greschner, Weber y Klinger (2026) en LREC, centrado en la evaluacion de argumentos contextualizados. El entrenamiento se realizo con semilla 13 y los pesos se publican en float16. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables tipicamente a un clasificador de este tipo). La innovacion principal reside en la unificacion de etiquetas de emociones compartidas del ecosistema emotionanalysis.de con etiquetas propias del corpus, y en el ajuste individual de umbrales por emocion para compensar el desbalance de clases.

## Capacidades

- Clasificacion de emociones multi-etiqueta: devuelve una probabilidad independiente por cada una de las 10 emociones.
- Deteccion simultanea de multiples emociones en un mismo texto (por ejemplo, joy y trust a la vez).
- Umbrales calibrados por emocion para controlar la sensibilidad de cada etiqueta.
- Procesamiento de textos en ingles con truncacion configurable (la model card usa 256 tokens).
- Salida determinista y ligera, apta para integracion en pipelines de inferencia por lotes.
- No soporta tool calling ni function calling (es un clasificador, no un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles segun la model card, pese a partir de un modelo base multilingue.

## Casos de uso

- Analisis de sentimiento emocional en redes sociales: el modelo puede procesar lotes de tuits o comentarios en ingles y etiquetar emociones como anger, joy o sadness, util para monitorizacion de reputacion de marca con latencia baja gracias a sus 278M de parametros.
- Investigacion en argumentacion: integrado en estudios sobre el corpus ContArgA para analizar la carga emocional de argumentos, ya que fue entrenado especificamente sobre ese dominio.
- Moderacion de contenido: deteccion de emociones negativas intensas (anger, disgust, fear) en foros y comunidades para priorizar revision humana, usando los umbrales ajustados para reducir falsos positivos en shame_guilt (0.45).
- Analisis de opinion de productos: clasificacion de resenas en ingles para extraer emociones asociadas a la experiencia de compra (joy, trust, relief) y alimentar dashboards de customer experience.
- Filtrado y enriquecimiento de datasets: etiquetado automatico de grandes volumenes de texto en ingles para construir corpus anotados emocionalmente, aprovechando el formato safetensors y la compatibilidad con text-embeddings-inference.
- Investigacion academica en psicologia computacional: estudio de la coocurrencia de emociones (por ejemplo, pride y relief) en textos argumentativos, gracias a la naturaleza multi-etiqueta del modelo.
- Deteccion de crisis en atencion al cliente: identificacion de mensajes con sadness o fear en tickets de soporte para escalado prioritario, con despliegue en CPU o GPU consumer.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validacion) | 0.435 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8G u otros) en la informacion disponible. El unico dato de rendimiento reportado es el macro-F1 de validacion de 0.435, que debe interpretarse en el contexto de una tarea multi-etiqueta con 10 clases y umbrales ajustados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.6 GB en float16 (pesos) y en torno a 1.1 GB en float32; el pico de memoria depende del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en NVIDIA T4, RTX 3060, RTX 4090, A100 y H100 para despliegues de alto throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (etiqueta endpoints_compatible), vLLM no aplica (no es generativo), llama.cpp no aplica (no hay GGUF), TGI no aplica directamente para clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por lote en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-contarga-reader | 278M | 512 | Clasificacion multi-etiqueta (10 emociones) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278M | 512 | Modelo base (representaciones) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82M | 512 | Clasificacion multi-clase (7 emociones) | MIT | Hugging Face |
| bhadresh-savani/distilbert-base-uncased-emotion | ~67M | 512 | Clasificacion multi-clase (6 emociones) | Apache 2.0 | Hugging Face |

La comparativa con alternativas de la misma categoria muestra que este modelo ofrece 10 etiquetas y salida multi-etiqueta, frente a los clasificadores multi-clase mas comunes (una sola emocion por texto). Su tamano es mayor que las alternativas destiladas, lo que puede implicar mayor coste computacional pero potencialmente mejor cobertura de emociones complejas como shame_guilt o pride. No se dispone de comparaciones directas de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento moderado: macro-F1 de validacion de 0.435, lo que indica precision limitada y riesgo de errores en produccion sin validacion adicional.
- Entrenado unicamente en ingles; aunque el modelo base es multilingue, la model card declara solo `en`, por lo que el rendimiento en otros idiomas no esta garantizado.
- Sesgos potenciales derivados del corpus ContArgA (textos argumentativos de un dominio especifico), lo que puede reducir la generalizacion a otros generos textuales.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos/negativos en la clasificacion, especialmente en emociones con umbrales bajos (surprise 0.10) o altos (shame_guilt 0.45).
- Limitacion de contexto a 512 tokens; la model card recomienda truncar a 256, por lo que textos largos pierden informacion.
- Licencia CC BY 4.0 permite uso comercial con atribucion, pero exige citar los papers de los corpus de entrenamiento (Greschner, Weber y Klinger, 2026).
- El modelo devuelve al menos la emocion mas probable si ninguna supera su umbral, lo que puede forzar una etiqueta en textos neutros.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-contarga-reader
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus (LREC 2026): https://aclanthology.org/2026.lrec-main.659/
- Datos en formato unificado: https://www.emotionanalysis.de/datasets/#contarga@reader
- Plataforma emotionanalysis.de: https://www.emotionanalysis.de/
