# bamnlp/emotionhub-xlmr-base-deisear-writer

## Resumen

Emotionhub-xlmr-base-deisear-writer es un clasificador de emociones multietiqueta para texto en alemán, desarrollado por el grupo BamNLP de la Universidad de Bamberg y publicado en el marco del proyecto emotionanalysis.de. El modelo se basa en XLM-RoBERTa base (FacebookAI/xlm-roberta-base) afinado sobre el corpus deISEAR (variante writer), un corpus de emociones centrado en eventos validado mediante crowdsourcing y presentado en ACL 2019 por Troiano, Padó y Klinger.

El problema que resuelve es la detección de emociones en texto alemán con un enfoque multietiqueta: en lugar de asignar una única emoción, el modelo emite una probabilidad independiente para cada una de las seis emociones del esquema (ira, asco, miedo, alegría, tristeza y vergüenza/culpa), aplicando umbrales ajustados por clase. Esto es relevante para tareas de análisis de sentimiento fino en alemán, donde los clasificadores tradicionales de polaridad no capturan matices emocionales.

Técnicamente, el modelo cuenta con 278.048.262 parámetros (tamaño real según safetensors), pesos en float16 y una ventana de contexto heredada de XLM-RoBERTa base. Alcanza un macro-F1 de validación de 0,775 y se distribuye con licencia CC BY 4.0, lo que permite su uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa base para clasificacion de secuencias (AutoModelForSequenceClassification) |
| Parametros totales | 278.048.262 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de XLM-RoBERTa base; el ejemplo de uso usa max_length=256) |
| Tipos de cuantizacion | float16 (pesos publicados en fp16) |
| Idiomas soportados | aleman (de) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un afinamiento de XLM-RoBERTa base, un codificador transformer multilingue preentrenado con aprendizaje enmascarado sobre 100 idiomas. Sobre el codificador se situa una cabeza de clasificacion con seis salidas (una por emocion). La inferencia no usa softmax sobre el conjunto completo, sino una funcion sigmoide independiente sobre cada logit, lo que permite el comportamiento multietiqueta: cada emocion recibe una probabilidad propia y se predice si alcanza su umbral ajustado (ira 0,40; asco 0,50; miedo 0,35; alegria 0,50; tristeza 0,50; verguenza_culpa 0,60). Si ninguna emocion supera su umbral, se devuelve la mas probable como minimo.

El entrenamiento se realizo sobre el corpus deISEAR en su variante writer, con semilla 13. deISEAR es un corpus centrado en eventos construido por crowdsourcing y validado para aleman e ingles (Troiano, Pado y Klinger, ACL 2019). No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni sobre el uso de tecnicas como RLHF o DPO (no aplicables a este tipo de modelo clasificador). La model card no documenta innovaciones arquitectonicas adicionales.

## Capacidades

- Clasificacion de emociones multietiqueta en texto aleman: hasta seis emociones simultaneas por texto (anger, disgust, fear, joy, sadness, shame_guilt).
- Salida probabilistica por emocion mediante sigmoide sobre los logits, con umbrales ajustados por clase almacenados en card.json.
- Garantia de salida: si ninguna emocion supera su umbral, el modelo devuelve siempre la emocion mas probable.
- Compatibilidad con la libreria transformers (AutoTokenizer y AutoModelForSequenceClassification) y con text-embeddings-inference segun sus etiquetas.
- Entrada truncada a 256 tokens en el ejemplo oficial de uso.
- No genera texto, no razona, no soporta tool calling, agentes ni capacidades multimodales: es exclusivamente un clasificador de secuencias.

## Casos de uso

- Analisis de emociones en opiniones de clientes en aleman: clasificar resenas de productos o servicios para detectar ira o asco y priorizar tickets de atencion al cliente.
- Monitorizacion de redes sociales en aleman: procesar tweets o comentarios para medir la prevalencia de miedo o tristeza en conversaciones sobre temas concretos.
- Investigacion en linguistica computacional: usar el modelo como linea base reproducible (semilla 13 documentada) en estudios sobre expresion emocional en aleman.
- Deteccion de contenido emocionalmente sensible: identificar textos con verguenza/culpa o miedo en plataformas de moderacion o bienestar digital.
- Enriquesimiento de datasets de dialogo: anotar automaticamente turnos de conversacion en aleman con etiquetas emocionales para entrenar chatbots mas sensibles al tono.
- Analisis de texto literario o de prensa: clasificar parrafos de articulos o narrativa alemana por emocion dominante, aprovechando el enfoque multietiqueta para parrafos con emociones mixtas.
- Integracion en pipelines ETL de analisis de texto: desplegarlo con transformers o text-embeddings-inference para anotacion masiva por lotes.

## Benchmarks y rendimiento

La model card publica un unico dato de validacion:

| Metrica | Valor |
|---|---|
| Macro-F1 (validacion) | 0,775 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros clasificadores de emociones en aleman.

## Requisitos de hardware

- VRAM estimada para inferencia: con 278 millones de parametros en float16, el modelo ocupa en torno a 0,6 GB de pesos (tamano del repositorio); con margen para activaciones y tokenizador, menos de 2 GB de VRAM son suficientes.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 3060 o superior es mas que suficiente.
- Consumer GPUs: cabe con holgura en practicamente cualquier GPU con 4 GB de VRAM o mas; tambien es ejecutable en CPU, dado su tamano reducido.
- Despliegue: transformers (codigo de ejemplo en la model card), text-embeddings-inference (indicado en etiquetas) y endpoints compatibles de Hugging Face (endpoints_compatible). No hay informacion sobre soporte para vLLM, llama.cpp u Ollama (formato GGUF no disponible).
- Latencia y throughput: no disponible; al ser un encoder de 278 millones de parametros con entradas de hasta 256 tokens, la inferencia por lote es de milisegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-deisear-writer | 278 M | Clasificacion de emociones multietiqueta (6 clases) | aleman | CC BY 4.0 | Macro-F1 validacion 0,775; umbrales ajustados por clase |
| EmoRoBERTa (cardiffnlp/xlm-roberta-base emociones) | no disponible | Clasificacion de emociones | multilingue/aleman | no disponible | Basado tambien en XLM-R base; no disponible en la informacion proporcionada |
| Modelos de sentimiento de GermanSentiment (oliverguhr/german-sentiment-bert) | ~110 M (bert-base) | Sentimiento (polaridad, no emociones) | aleman | no disponible | Distincion entre polaridad y emociones finas |

Nota: la comparativa se limita a modelos conceptualmente cercanos conocidos; la informacion de la fuente no incluye alternativas concretas contrastadas, por lo que algunas celdas indican "no disponible".

## Limitaciones y advertencias

- Restringido a texto en aleman; no es adecuado para otros idiomas pese a la base multilingue de XLM-RoBERTa, ya que solo fue afinado con datos alemanes.
- Macro-F1 de 0,775 deja margen de error: aproximadamente una cuarta parte de las decisiones de etiqueta pueden ser incorrectas, especialmente en clases con umbrales altos como shame_guilt (0,60).
- El esquema de seis emociones es cerrado: no detecta emociones fuera de anger, disgust, fear, joy, sadness y shame_guilt.
- El corpus deISEAR se construyo a partir de relatos de eventos escritos por participantes de crowdsourcing, por lo que el rendimiento puede degradarse en dominios muy distintos (redes sociales, lenguaje tecnico, dialogo coloquial).
- Riesgo de sesgo heredado del corpus de crowdsourcing y del preentrenamiento de XLM-RoBERTa; no hay documentacion de auditoria de sesgos.
- No es un modelo generativo: no produce texto ni explica sus predicciones; solo emite probabilidades por clase.
- Licencia CC BY 4.0 permite uso comercial, pero exige atribucion y la model card pide citar los articulos de los corpus de entrenamiento (Troiano, Pado y Klinger, ACL 2019).
- Los pesos estan en float16; el ejemplo oficial convierte el modelo a float32 con `.float()` antes de la inferencia en CPU, algo a tener en cuenta al desplegar.

## Enlaces

- Model card: https://huggingface.co/bamnlp/emotionanalysis.de (proyecto) — referencia principal: https://www.emotionanalysis.de/
- Repositorio del modelo: https://huggingface.co/bamnlp/emotionhub-xlmr-base-deisear-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus de entrenamiento: Troiano, Pado, Klinger (2019), "Crowdsourcing and Validating Event-focused Emotion Corpora for German and English", ACL (referenciado en la model card; no se dispone de enlace directo en la informacion proporcionada)
