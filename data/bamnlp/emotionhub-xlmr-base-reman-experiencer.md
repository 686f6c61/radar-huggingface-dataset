# bamnlp/emotionhub-xlmr-base-reman-experiencer

## Resumen

REMAN (experiencer) es un clasificador de emociones multietiqueta desarrollado por BamNLP (Universidad de Bamberg), publicado bajo el identificador `bamnlp/emotionhub-xlmr-base-reman-experiencer`. Se trata de un ajuste fino del modelo base `FacebookAI/xlm-roberta-base` orientado a la deteccion de emociones en textos en ingles, con ocho etiquetas posibles: anger, disgust, fear, joy, sadness, surprise, trust y none.

El modelo resuelve la tarea de clasificacion de emociones en formato multietiqueta: en lugar de asignar una unica emocion dominante, devuelve una probabilidad independiente por emocion mediante una sigmoide sobre los logits, y aplica umbrales calibrados por etiqueta para decidir que emociones estan presentes. Esta formulacion refleja que un mismo texto puede expresar varias emociones simultaneamente.

Con 278 millones de parametros (arquitectura XLM-RoBERTa base), pesos en float16 y un tamano de repositorio de 0,6 GB, es un modelo ligero y facil de desplegar. Su relevancia practica radica en su integracion en el ecosistema EmotionHub de emotionanalysis.de y en su uso como componente de analisis emocional en pipelines de NLP, aunque su rendimiento medido (macro-F1 de validacion de 0,501) indica que debe tratarse como un clasificador de proposito especifico y no como una solucion generalista de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multietiqueta |
| Parametros totales | 278.049.800 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-RoBERTa base; en el ejemplo de uso se trunca a 256) |
| Tipos de cuantizacion | Pesos publicados en float16; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder multilingue preentrenado, al que se anade una cabeza de clasificacion sobre la representacion del token especial de clasificacion. La salida se interpreta con una funcion sigmoide, generando una probabilidad independiente por cada una de las ocho etiquetas, lo que configura un esquema multietiqueta en lugar de una clasificacion softmax de clase unica.

El ajuste fino se realizo sobre el corpus REMAN (experiencer), descrito en Kim y Klinger (2018), "Who Feels What and Why? Annotation of a Literature Corpus with Semantic Roles of Emotions" (COLING), en el formato unificado de emotionanalysis.de. La model card indica que el entrenamiento uso la semilla 13 y que se calibraron umbrales por etiqueta (anger 0,45; disgust 0,60; fear 0,60; joy 0,65; sadness 0,15; surprise 0,50; trust 0,15; none 0,15), almacenados en el fichero `card.json` del repositorio. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador de este tipo).

## Capacidades

- Clasificacion de emociones multietiqueta en ingles con ocho categorias: anger, disgust, fear, joy, sadness, surprise, trust y none.
- Asignacion de probabilidad independiente por emocion mediante sigmoide sobre los logits.
- Aplicacion de umbrales calibrados por etiqueta para la decision final, con recuperacion de la emocion mas probable cuando ninguna supera su umbral.
- Procesamiento de lotes de textos con tokenizacion y truncado configurables (ejemplo a 256 tokens).
- Integracion nativa con la libreria transformers y compatibilidad con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un clasificador, no un modelo generativo.
- No dispone de capacidades de vision, audio ni generacion de texto.
- Capacidad multilingue limitada al ingles, pese a partir de un modelo base multilingue.

## Casos de uso

- Analisis de sentimiento emocional en resenas de producto: el modelo permite detectar combinaciones de emociones (por ejemplo, joy y trust, o anger y disgust) en cada resena, lo que aporta una senal mas rica que una simple polaridad positiva o negativa.
- Monitorizacion de reputacion de marca en redes sociales: clasificacion por lotes de menciones en ingles para agregar la distribucion de emociones a lo largo del tiempo y detectar picos de anger o fear ante incidentes.
- Moderacion de comunidades y foros: identificacion de mensajes con alta probabilidad de anger o disgust como senal auxiliar para priorizar la revision humana, sin automatizar la decision final.
- Analisis de literatura y narrativa: el corpus de entrenamiento (REMAN) proviene de anotacion de roles semanticos de emociones en textos literarios, por lo que el modelo encaja en estudios de emociones en ficcion y analisis de personajes.
- Investigacion en psicologia computacional y linguistica: generacion de variables dependientes emocionales en experimentos con corpus en ingles, gracias a su licencia permisiva y a su tamano reducido.
- Enriquecimiento de datasets y etiquetado asistido: preanotacion de grandes volumenes de texto en ingles para su posterior revision, usando los umbrales calibrados como filtro de confianza.
- Componente en pipelines de atencion al cliente: clasificacion de transcripciones o tickets en ingles para enrutar casos con emociones negativas hacia agentes especializados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion | 0,501 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones cuantitativas con modelos alternativos. El unico dato de rendimiento reportado es el macro-F1 de validacion de 0,501 sobre el conjunto de validacion del corpus REMAN.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (tamano del repositorio) y alrededor de 1,1 GB en float32; el modelo completo en precision nativa ocupa en torno a 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en tarjetas de gama de entrada como GTX 1650, RTX 3050 o superiores.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (referencia), text-embeddings-inference, endpoints compatibles de Hugging Face, y despliegue en CPU con PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un encoder de 278 millones de parametros, el throughput por lotes en GPU moderna es alto, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-reman-experiencer | 278 M | 512 tokens | Clasificacion emocional multietiqueta (8 etiquetas, en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingue (masked LM) | MIT | Hugging Face |
| Modelos de analisis de emociones basados en RoBERTa base | ~125 M | 512 tokens | Clasificacion emocional (varia) | Varia | Hugging Face |

No se dispone en la informacion proporcionada de resultados comparativos de rendimiento frente a alternativas concretas de clasificacion emocional. La comparacion con xlm-roberta-base es estructural (mismo backbone), no de rendimiento en la tarea.

## Limitaciones y advertencias

- Rendimiento moderado: el macro-F1 de validacion de 0,501 indica una precision limitada, especialmente en etiquetas con pocos ejemplos o alta ambiguedad; no debe usarse como unico criterio en decisiones sensibles.
- Sesgos del corpus: el entrenamiento se basa en un corpus literario anotado (REMAN), por lo que el dominio y el estilo pueden no transferir bien a otros generos como redes sociales, lenguaje coloquial o textos tecnicos.
- Solo ingles: aunque el modelo base es multilingue, el ajuste fino se realizo unicamente con datos en ingles; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de falsos positivos y negativos: los umbrales calibrados son especificos del dominio de validacion; fuera de el, la calibracion puede degradarse y requerir reajuste.
- Limitacion de contexto: ventana maxima de 512 tokens; textos mas largos deben truncarse o dividirse, lo que puede perder informacion emocional relevante.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar las publicaciones de los corpus de entrenamiento (Kim y Klinger, 2018) segun indica la model card.
- No es un modelo generativo: no admite instrucciones, tool calling ni razonamiento; cualquier expectativa de ese tipo es inadecuada.
- Advertencia de produccion: conviene validar el modelo sobre datos propios antes de desplegarlo y monitorizar la deriva de la distribucion de emociones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-reman-experiencer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper de REMAN (Kim y Klinger, 2018): https://aclanthology.org/C18-1114/
- Datos REMAN en formato unificado: https://www.emotionanalysis.de/datasets/#reman@experiencer
- Plataforma EmotionHub: https://www.emotionanalysis.de/
