# bamnlp/emotionhub-deberta-v3-base-x-envent-writer

## Resumen

x-enVENT (writer) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado en Hugging Face bajo el identificador `bamnlp/emotionhub-deberta-v3-base-x-envent-writer`. Se trata de un fine-tuning del modelo base `microsoft/deberta-v3-base` orientado a la deteccion de emociones en descripciones de eventos en ingles, con perspectiva del escritor (writer) como sujeto experimental. Forma parte de la familia EmotionHub del portal emotionanalysis.de.

El modelo resuelve una tarea de clasificacion de texto con 9 etiquetas posibles (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none), empleando una cabeza de clasificacion con activacion sigmoide que asigna una probabilidad independiente a cada emocion. A diferencia de los clasificadores softmax tradicionales, permite que un mismo texto active varias emociones simultaneamente cuando superan umbrales calibrados por etiqueta.

Con 184,4 millones de parametros y un repo de 0,4 GB, es un modelo compacto pensado para inferencia eficiente en CPU o GPU consumer. Su relevancia actual radica en aplicaciones de analisis de sentimiento fino, monitorizacion de contenido y sistemas de moderacion que requieren granularidad emocional mas alla de positivo/negativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 184.429.065 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de DeBERTa-v3-base); en el ejemplo de uso se trunca a 256 |
| Tipos de cuantizacion | no especificados por el autor; pesos en float16 |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DeBERTa-v3-base, un transformer encoder con atencion disentangled y embeddings de posicion relativos, adaptado mediante fine-tuning para clasificacion multi-etiqueta. Sobre el encoder se anade una cabeza lineal que proyecta el vector del token [CLS] a 9 logits, uno por emocion, sobre los que se aplica una sigmoide independiente para obtener probabilidades.

El entrenamiento se realizo sobre el corpus x-enVENT en su variante writer, descrito en Troiano, Oberlander, Wegge y Klinger (2022), presentado en LREC. El dataset contiene descripciones de eventos con anotaciones de emociones y appraisals especificos del experimentador. La semilla de entrenamiento fue 13 y el macro-F1 de validacion alcanzado es 0,674. El autor no documenta en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador). Los umbrales por etiqueta estan calibrados y se distribuyen en el fichero `card.json`: anger 0,80, disgust 0,50, fear 0,65, joy 0,85, sadness 0,50, surprise 0,50, shame_guilt 0,55, trust 0,50, none 0,40.

## Capacidades

- Clasificacion multi-etiqueta de emociones en textos en ingles con 9 categorias.
- Deteccion simultanea de varias emociones en un mismo texto mediante sigmoides independientes.
- Umbrales calibrados por etiqueta que permiten ajustar el trade-off precision/recall segun la aplicacion.
- Fallback a la emocion mas probable cuando ninguna supera su umbral.
- Inferencia rapida sobre textos cortos (hasta 256 tokens en el ejemplo del autor, 512 en el limite del encoder).
- Compatible con `text-embeddings-inference` y `endpoints_compatible` de Hugging Face.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un clasificador, no un modelo generativo).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Monitorizacion de redes sociales: clasificar publicaciones en ingles para detectar emociones negativas (anger, fear, disgust) y activar alertas de moderacion o atencion al cliente en tiempo real.
- Analisis de resenas de producto: identificar la mezcla emocional (joy + trust frente a sadness + anger) en opiniones de usuarios para enriquecer dashboards de customer experience.
- Investigacion en psicologia y linguistica: anotar corpus de descripciones de eventos con emociones del escritor, replicando el esquema x-enVENT para estudios de appraisal.
- Deteccion de crisis en soporte: priorizar tickets que expresan shame_guilt o fear por encima de umbrales calibrados, derivandolos a equipos especializados.
- Analisis de feedback de empleados: procesar encuestas abiertas en ingles para identificar clima emocional por equipos o departamentos.
- Filtrado de contenido en plataformas educativas: detectar textos con alta probabilidad de anger o disgust en foros y aplicar revision humana antes de su publicacion.
- Investigacion de mercado: clasificar transcripciones o comentarios de clientes para segmentar por perfil emocional y cruzar con variables demograficas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0,674 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni cifras de precision, recall o F1 por etiqueta.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,4 GB de pesos mas overhead de activaciones; en la practica, menos de 1 GB para batches pequenos.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, 4060, 4090) e incluso en CPU para cargas moderadas.
- GPU recomendadas para produccion de alto throughput: T4, L4, A10, A100; el modelo es lo suficientemente pequeno como para no requerir GPUs de gama alta.
- Despliegue posible con transformers, Text Embeddings Inference (TEI), vLLM (soporte de clasificacion limitado), o exportacion a ONNX.
- Latencia estimada: milisegundos por texto en GPU; en CPU, del orden de decenas de milisegundos por muestra con batch pequeno.
- El repo incluye pesos en float16; conviene hacer `.float()` antes de la inferencia si se ejecuta en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-x-envent-writer | 184,4 M | 512 | Clasificacion emocional multi-etiqueta (en) | CC BY 4.0 | Hugging Face |
| bamnlp/emotionhub-deberta-v3-base (otras variantes del hub) | ~184 M | 512 | Clasificacion emocional | CC BY 4.0 | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificacion emocional (7 clases, softmax) | MIT | Hugging Face |
| bhadresh-savani/distilbert-base-uncased-emotion | ~67 M | 512 | Clasificacion emocional (6 clases) | Apache 2.0 | Hugging Face |

Las alternativas de la comparativa son modelos conocidos de la comunidad para clasificacion emocional en ingles, pero no se dispone de comparaciones directas de rendimiento con x-enVENT (writer) en la informacion proporcionada. La principal diferencia es que x-enVENT (writer) es multi-etiqueta con umbrales calibrados por emocion, mientras que las alternativas citadas suelen ser multi-clase con softmax.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; su uso en otros idiomas producira resultados poco fiables.
- El macro-F1 de validacion (0,674) indica margen de error considerable; no es adecuado para decisiones criticas sin supervision humana.
- Los umbrales estan calibrados sobre el corpus x-enVENT (writer); pueden requerir recalibracion en dominios distintos.
- Riesgo de sesgo derivado de la composicion del corpus de entrenamiento (descripciones de eventos anotadas por anotadores humanos), no documentada en detalle.
- La etiqueta `none` con umbral 0,40 puede generar falsos negativos en textos con emociones sutiles.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar los papers del corpus de entrenamiento (Troiano et al., 2022).
- Los pesos estan en float16; en CPU conviene convertirlos a float32 para evitar inestabilidades numericas.
- No es un modelo generativo: no debe usarse para tareas de generacion, dialogo o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-x-envent-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Portal emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset x-enVENT (writer): https://www.emotionanalysis.de/datasets/#x-envent@writer
- Paper x-enVENT (LREC 2022): https://aclanthology.org/2022.lrec-1.146/
