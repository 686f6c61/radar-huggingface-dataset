# bamnlp/emotionhub-deberta-v3-base-x-envent-experiencer

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-x-envent-experiencer` es un clasificador de emociones de tipo multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto EmotionHub, accesible a traves de emotionanalysis.de. Se trata de un ajuste fino de `microsoft/deberta-v3-base` orientado a la deteccion de emociones en descripciones de eventos en ingles, con un enfoque especifico en la perspectiva del experimentador (la persona que vive la emocion).

El modelo resuelve el problema de la clasificacion emocional granular: en lugar de asignar una unica etiqueta, devuelve una probabilidad independiente por cada una de las ocho emociones (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust) mas una clase `none`, aplicando umbrales ajustados por clase para decidir que emociones estan presentes en el texto.

Es relevante para tareas de analisis de sentimiento fino, investigacion en psicologia computacional y sistemas que necesitan interpretar el estado emocional del autor de un texto. Con 184,4 millones de parametros y un contexto de 512 tokens, es un modelo compacto y desplegable en hardware modesto, aunque su rendimiento medido (macro-F1 de 0,474 en validacion) lo situa como una herramienta de investigacion mas que como un clasificador de produccion de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base), clasificacion multi-etiqueta con cabeza sigmoide |
| Parametros totales | 184.429.065 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite de DeBERTa-v3); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | Pesos en float16; compatible con cuantizacion estandar (int8, int4) via librerias de inferencia, no documentada por el autor |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none |
| Umbrales ajustados | anger 0,25; disgust 0,50; fear 0,65; joy 0,50; sadness 0,50; surprise 0,20; shame_guilt 0,25; trust 0,50; none 0,40 |
| Modelo base | microsoft/deberta-v3-base |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo parte de DeBERTa-v3-base, un encoder transformer que introduce atención desenredada (disentangled attention) y una variante mejorada del mecanismo de embedding posicional, con un total de 184,4 millones de parametros. Sobre el encoder se anade una cabeza de clasificacion multi-etiqueta que aplica una sigmoide sobre los logits, produciendo una probabilidad independiente por cada una de las nueve clases (ocho emociones mas `none`). La decision final se toma comparando cada probabilidad con un umbral especifico por etiqueta almacenado en `card.json`; si ninguna supera su umbral, se devuelve la emocion con mayor probabilidad.

El ajuste fino se realizo sobre el corpus x-enVENT (experiencer), descrito en Troiano, Oberlander, Wegge y Klinger (2022), "x-enVENT: A Corpus of Event Descriptions with Experiencer-specific Emotion and Appraisal Annotations" (LREC). Se trata de un corpus de descripciones de eventos con anotaciones de emociones y valoraciones desde la perspectiva del experimentador. El autor indica que el entrenamiento se ejecuto con semilla 13. No se documentan en la informacion disponible el numero de ejemplos de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un clasificador de este tipo).

## Capacidades

- Clasificacion multi-etiqueta de emociones en textos en ingles: devuelve probabilidad por cada una de las ocho emociones mas la clase `none`.
- Deteccion de emociones desde la perspectiva del experimentador, es decir, de la persona que experimenta el evento descrito.
- Aplicacion de umbrales ajustados por clase para calibrar la decision final.
- Manejo de entradas de hasta 512 tokens (el ejemplo oficial trunca a 256).
- Salida de probabilidades interpretables, apta para umbrales personalizados o ranking de emociones.
- Integracion con el ecosistema Hugging Face Transformers mediante `AutoModelForSequenceClassification`.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles, segun las etiquetas del repositorio.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Analisis de sentimiento fino en resenas de producto: el modelo permite distinguir entre emociones como joy, anger o disgust en cada resena, lo que aporta senal mas rica que un simple positivo/negativo para priorizar quejas o detectar productos bien valorados.
- Monitorizacion de redes sociales y foros: clasificar mensajes en ingles por emocion para detectar picos de anger o fear en conversaciones publicas, con la ventaja de que el modelo es pequeno y puede procesar lotes grandes en CPU o GPU modesta.
- Investigacion en psicologia computacional: analizar corpus de descripciones de eventos y extraer la distribucion emocional del experimentador, aprovechando que el modelo fue entrenado especificamente sobre el corpus x-enVENT.
- Moderacion de contenido asistida: usar la probabilidad de shame_guilt, anger o disgust como senal auxiliar para enrutar mensajes a revision humana, combinando los umbrales ajustados con reglas de negocio.
- Analisis de encuestas abiertas: procesar respuestas de texto libre en ingles y agregar la emocion predominante por segmento de usuarios, con truncado a 256 tokens suficiente para respuestas breves.
- Enriquecimiento de datasets para otros modelos: generar etiquetas emocionales multi-etiqueta como caracteristica adicional en pipelines de clasificacion, recomendacion o analisis de clientes.
- Sistemas de atencion al cliente con enrutamiento emocional: detectar frustracion (anger, disgust) en el primer mensaje del usuario para escalar a un agente humano, aunque el alcance se limita a textos en ingles y a una ventana de 512 tokens.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 en validacion | 0,474 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), ya que se trata de un clasificador de emociones y no de un modelo generativo. El unico dato de rendimiento reportado por el autor es el macro-F1 de validacion de 0,474, que debe interpretarse con cautela dado el caracter multi-etiqueta y desbalanceado del problema.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,4 GB para los pesos (184 millones de parametros), mas overhead de activaciones y tokenizacion; en la practica cabe en menos de 1 GB.
- En float32: alrededor de 0,75 GB de pesos, tambien holgado en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, T4, A10 o A100 son mas que suficientes. Tambien funciona en CPU con latencia aceptable para lotes pequenos.
- Cabe en GPU consumer sin problema, incluidas GTX 1650, RTX 3050 o integradas con suficiente memoria compartida.
- Opciones de despliegue: Transformers (PyTorch), Text Embeddings Inference (TEI), endpoints compatibles de Hugging Face, ONNX Runtime y llama.cpp no aplica (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU y moderado en CPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-x-envent-experiencer | 184,4 M | 512 | Clasificacion multi-etiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| bamnlp/emotionhub-deberta-v3-base (variantes del proyecto EmotionHub) | ~184 M | 512 | Clasificacion de emociones (en) | CC BY 4.0 | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificacion de emociones (7 clases) | MIT/Apache (segun variante) | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 | Modelo base, sin ajuste de emociones | MIT | Hugging Face |

La comparativa se limita a modelos de la misma familia o categoria; no se dispone de resultados de benchmarks comparativos publicados en la informacion proporcionada para establecer diferencias cuantitativas de rendimiento entre ellos.

## Limitaciones y advertencias

- Rendimiento limitado: el macro-F1 de validacion de 0,474 indica una precision moderada; no es adecuado como unico criterio en aplicaciones de alta exigencia.
- Solo ingles: el modelo no soporta otros idiomas, por lo que su uso en textos en castellano u otras lenguas producira resultados poco fiables.
- Ventana de contexto de 512 tokens: textos mas largos deben truncarse, lo que puede perder informacion emocional relevante.
- Umbrales ajustados sobre un corpus especifico: los umbrales por clase estan calibrados para x-enVENT y pueden no transferirse bien a otros dominios; se recomienda recalibrarlos con datos propios.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion, especialmente en clases poco representadas como shame_guilt o disgust.
- Sesgos potenciales derivados del corpus de entrenamiento (descripciones de eventos anotadas por anotadores concretos), no documentados en detalle en la informacion disponible.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar los papers del corpus x-enVENT segun indica el autor.
- Modelo de investigacion con pocas descargas (8) y sin likes: no hay evidencia de validacion externa ni de uso en produccion.
- No soporta tool calling, agentes ni razonamiento multi-paso; su uso esta acotado a clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-x-envent-experiencer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto EmotionHub: https://www.emotionanalysis.de/
- Paper del corpus x-enVENT: Troiano, Oberlander, Wegge, Klinger (2022), "x-enVENT: A Corpus of Event Descriptions with Experiencer-specific Emotion and Appraisal Annotations", LREC (referencia citada en la model card; no se proporciona URL directa en la informacion disponible).
