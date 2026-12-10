# bamnlp/emotionhub-xlmr-base-x-envent-experiencer

## Resumen

El modelo `emotionhub-xlmr-base-x-envent-experiencer` es un clasificador de emociones de tipo multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado a traves del proyecto emotionanalysis.de. Se construye mediante fine-tuning del modelo base `FacebookAI/xlm-roberta-base`, un transformer encoder de 278 millones de parametros, sobre el corpus x-enVENT en su variante "experiencer", que contiene descripciones de eventos anotadas con emociones y valoraciones desde la perspectiva de quien las experimenta.

El modelo resuelve la tarea de asignar una o varias emociones a un texto en ingles entre nueve etiquetas posibles: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none. A diferencia de un clasificador de clase unica, aplica una sigmoide sobre los logits y compara cada probabilidad con un umbral ajustado por etiqueta, lo que permite detectar emociones coexistentes en un mismo fragmento de texto.

Es relevante para tareas de analisis de sentimiento fino, moderacion de contenido, investigacion en psicologia computacional y sistemas de monitorizacion de bienestar, donde la deteccion de emociones multiples aporta mas informacion que la polaridad positiva/negativa. Su licencia CC BY 4.0 y su integracion con `transformers` facilitan su uso tanto en investigacion como en produccion, aunque su rendimiento (macro-F1 de validacion de 0,478) aconseja tratarlo como componente de un pipeline mas amplio y no como clasificador autonomo de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 278.050.569 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso aplica truncamiento a 256 tokens |
| Tipos de cuantizacion | pesos publicados en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none |
| Umbrales por etiqueta | anger 0.50, disgust 0.50, fear 0.25, joy 0.50, sadness 0.65, surprise 0.25, shame_guilt 0.30, trust 0.50, none 0.25 |
| Macro-F1 de validacion | 0.478 |
| Modelo base | FacebookAI/xlm-roberta-base |
| Tamano del repositorio | 1.7 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder de tipo RoBERTa multilingue preentrenado con enmascaramiento de tokens sobre corpus multilingues. Sobre esa base se anade una cabeza de clasificacion de secuencias con nueve salidas y se entrena en regimen multi-etiqueta: cada salida se activa de forma independiente mediante sigmoide, en lugar de usar softmax sobre clases mutuamente excluyentes.

El fine-tuning se realizo sobre el corpus x-enVENT en la variante "experiencer" (Troiano, Oberlander, Wegge y Klinger, LREC 2022), que contiene descripciones de eventos con anotaciones de emociones y valoraciones desde la perspectiva del experimentador. La model card indica que el entrenamiento se ejecuto con semilla 13 y que los pesos se publican en float16. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo esperable en un modelo de clasificacion y no generativo. La innovacion practica destacable es el uso de umbrales ajustados por etiqueta, almacenados en el fichero `card.json`, que permiten calibrar la sensibilidad de cada emocion de forma independiente y garantizan que siempre se devuelva al menos la etiqueta mas probable.

## Capacidades

- Clasificacion de emociones multi-etiqueta en textos en ingles con nueve categorias (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none).
- Deteccion de emociones coexistentes en un mismo texto mediante activacion sigmoide independiente por etiqueta.
- Umbrales ajustados por etiqueta que permiten modular la precision y el recall de cada emocion sin reentrenar.
- Salida de probabilidades calibradas por emocion, apta para ranking y para umbralizacion posterior en pipelines.
- Fallback garantizado: si ninguna etiqueta supera su umbral, se devuelve la mas probable.
- No soporta generacion de texto, tool calling, agentes, vision ni audio; es exclusivamente un clasificador.
- Capacidad multilingue limitada: aunque la base XLM-R es multilingue, el modelo esta entrenado y evaluado solo en ingles.

## Casos de uso

- Moderacion de contenido en comunidades online: el clasificador puede etiquetar mensajes con emociones como anger o shame_guilt para priorizar revision humana en foros y redes, aprovechando la deteccion multi-etiqueta para captar matices mixtos.
- Analisis de sentimiento fino en resenas de producto: en lugar de una polaridad unica, permite distinguir entre joy, trust, disgust o surprise en cada resena, lo que mejora la segmentacion de feedback de clientes.
- Monitorizacion de bienestar en plataformas de soporte: detectar sadness, fear o shame_guilt en conversaciones de atencion al cliente para derivar casos sensibles a equipos especializados.
- Investigacion en psicologia computacional: el modelo sirve como linea base reproducible (semilla 13, pesos publicados) para estudios sobre expresion emocional en descripciones de eventos.
- Enriquecimiento de datasets y anotacion asistida: preetiquetar grandes volumenes de texto en ingles con emociones para reducir el coste de anotacion humana, usando los umbrales ajustados para controlar el ruido.
- Analisis de encuestas abiertas: procesar respuestas de texto libre en estudios de opinion y clasificar la carga emocional de cada participante para cruzar con variables demograficas.
- Filtrado de contenido en pipelines de datos: descartar o marcar documentos con alta probabilidad de emociones negativas (anger, disgust, fear) antes de alimentar otros modelos, como paso de preprocesamiento.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 | 0.478 | Validacion (x-enVENT, variante experiencer) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un clasificador especializado y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB con pesos en float16 (278 millones de parametros) y alrededor de 1,1 GB en float32, sin contar el overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA T4, RTX 3060 o superior es mas que suficiente. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en cualquier GPU de consumo actual (GTX 1650, RTX 2060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con PyTorch, Text Embeddings Inference (el modelo es compatible con endpoints), ONNX Runtime para CPU y servidores de inferencia ligeros. No se documenta soporte nativo de llama.cpp u Ollama por ser un encoder de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos por texto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-x-envent-experiencer | 278 M | no disponible (truncamiento a 256 en el ejemplo) | Clasificacion multi-etiqueta de 9 emociones (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingue, sin cabeza de clasificacion | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificacion de 7 emociones (en) | MIT | Hugging Face |
| bhadresh-savani/bert-base-uncased-emotion | ~110 M | 512 tokens | Clasificacion de 6 emociones (en) | Apache 2.0 | Hugging Face |

La comparativa con alternativas populares de clasificacion emocional es aproximada: los modelos de la tabla difieren en numero de etiquetas, estrategia de umbralizacion y datos de entrenamiento, por lo que sus metricas no son directamente comparables. No se dispone de resultados de benchmarks cruzados en la informacion proporcionada.

## Limitaciones y advertencias

- El macro-F1 de validacion es 0,478, lo que indica un rendimiento moderado; no es adecuado como unico criterio en decisiones automatizadas de alto impacto.
- Entrenado exclusivamente en ingles: no se garantiza su comportamiento en otros idiomas aunque la base XLM-R sea multilingue.
- Riesgo de sesgo derivado del corpus x-enVENT, que puede no representar la distribucion de emociones en dominios distintos (redes sociales, soporte tecnico, literatura).
- La clasificacion de emociones es subjetiva y dependiente del contexto cultural; los umbrales ajustados en validacion pueden no transferirse a otros dominios.
- Riesgo de falsos positivos y negativos por la umbralizacion multi-etiqueta; el fallback a la etiqueta mas probable puede enmascarar incertidumbre.
- Licencia CC BY 4.0: permite uso comercial con atribucion; ademas, la model card solicita citar los papers de los corpus de entrenamiento.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso; cualquier uso en pipelines de agentes requiere un modelo orquestador adicional.
- No se documentan en la informacion disponible la longitud maxima de contexto soportada ni el comportamiento con secuencias muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-x-envent-experiencer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets x-enVENT (formato unificado): https://www.emotionanalysis.de/datasets/#x-envent@experiencer
- Paper del corpus x-enVENT (LREC 2022): https://aclanthology.org/2022.lrec-1.146/
