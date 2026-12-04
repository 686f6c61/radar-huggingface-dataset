# bamnlp/emotionhub-deberta-v3-base-full-x-envent-writer

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-full-x-envent-writer` es un clasificador de emociones multietiqueta en ingles desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se construye mediante fine-tuning del modelo base `microsoft/deberta-v3-base` sobre el corpus x-enVENT (writer), un conjunto de descripciones de eventos con anotaciones de emociones y valoraciones especificas del experimentador. El resultado es un modelo de 184,4 millones de parametros que emite una probabilidad independiente por cada una de las 11 etiquetas de emocion disponibles.

La relevancia practica del modelo reside en su enfoque multietiqueta: a diferencia de un clasificador de emocion de clase unica, permite que un mismo texto active varias emociones simultaneamente (por ejemplo, sorpresa y alegria), lo que se ajusta mejor a la ambiguedad emocional real en textos breves. Incluye umbrales de decision ajustados por etiqueta, lo que permite calibrar la sensibilidad del modelo segun la emocion objetivo.

Se trata de un modelo de nicho, con un unico idioma soportado (ingles) y un rendimiento de validacion moderado (macro-F1 de 0,613), orientado a tareas de analisis emocional en investigacion y en aplicaciones de procesamiento de lenguaje natural donde se requiera granularidad emocional fina sobre textos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3, variante base) |
| Parametros totales | 184.430.603 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite de DeBERTa-v3; el ejemplo de uso trunca a 256) |
| Tipos de cuantizacion | Pesos en float16; cuantizacion adicional no documentada (compatible con text-embeddings-inference) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, hope, other |
| Tamano del repo | 0.4 GB |
| Modelo base | microsoft/deberta-v3-base |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura DeBERTa-v3 en su variante base, un transformer encoder con atencion desacoplada y embeddings de posicion relativos mejorados respecto a DeBERTa original. Sobre la cabeza de clasificacion se aplica una activacion sigmoide que produce una probabilidad independiente por cada una de las 11 etiquetas, configurando un problema de clasificacion multietiqueta en lugar de multiclase.

El fine-tuning se realizo sobre el corpus x-enVENT (writer), descrito en Troiano, Oberlander, Wegge y Klinger (2022), un conjunto de descripciones de eventos con anotaciones de emociones y valoraciones especificas del experimentador, presentado en LREC. El entrenamiento se ejecuto con semilla 13 y los pesos se distribuyen en float16. El modelo incorpora umbrales de decision ajustados por etiqueta (anger 0,60; disgust 0,65; fear 0,70; joy 0,65; sadness 0,35; surprise 0,15; shame_guilt 0,50; trust 0,50; none 0,20; hope 0,50; other 0,50), almacenados en el fichero `card.json` junto con la lista de etiquetas. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de emociones multietiqueta sobre texto en ingles: devuelve una probabilidad por emocion y activa todas aquellas que superan su umbral ajustado.
- Deteccion de 11 etiquetas: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, hope y other.
- Manejo de textos sin carga emocional clara mediante la etiqueta `none`.
- Fallback al argmax cuando ninguna etiqueta supera su umbral, garantizando al menos una prediccion.
- Procesamiento por lotes (batch) con padding y truncamiento configurables.
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Analisis de sentimiento emocional en resenas de productos: el modelo permite detectar combinaciones de emociones (por ejemplo, decepcion y enfado) en resenas breves, aprovechando la salida multietiqueta para priorizar casos criticos en paneles de atencion al cliente.
- Monitorizacion de redes sociales: clasificacion por lotes de publicaciones cortas en ingles para identificar emociones como miedo o esperanza en contextos de crisis, con umbrales ajustables segun la sensibilidad requerida.
- Investigacion en psicologia y linguistica computacional: etiquetado automatizado de corpus de descripciones de eventos, alineado con el esquema de anotacion x-enVENT, para estudios sobre appraisal y emocion.
- Moderacion de comunidades: deteccion de mensajes con carga emocional negativa (anger, disgust, fear) como senal de alerta en foros y plataformas, integrado en pipelines de pre-filtrado.
- Analisis de encuestas abiertas: procesamiento de respuestas cortas en ingles para extraer el perfil emocional agregado de una poblacion, usando la probabilidad por etiqueta como variable continua.
- Enriquecimiento de datasets para entrenamiento: generacion de etiquetas emocionales auxiliares sobre grandes volumenes de texto corto en ingles, que luego alimentan modelos generativos o sistemas de recomendacion.
- Investigacion de mercado: analisis de reacciones emocionales ante campanas o lanzamientos a partir de comentarios en ingles, con la ventaja de capturar emociones mixtas en un mismo texto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validacion) | 0,613 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-1 GB en float16 para los pesos; en la practica, menos de 2 GB incluyendo activaciones y tokenizador para lotes pequenos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien funciona en CPU para volumenes moderados.
- Cabe holgadamente en GPU consumer, incluso en tarjetas con 4-6 GB de VRAM.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (etiqueta `text-embeddings-inference` presente), endpoints compatibles de Hugging Face; no se documenta soporte explicito para vLLM, llama.cpp u Ollama (formatos GGUF no disponibles en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en milisegundos por lote en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-x-envent-writer | 184,4 M | 512 tokens | Clasificacion emocional multietiqueta (11 etiquetas, en) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M | 512 tokens | Modelo base encoder (fine-tuneable) | MIT | Hugging Face |
| Alternativas de clasificacion emocional en ingles | no disponible | no disponible | Clasificacion de emociones | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados comparativos de rendimiento frente a otros clasificadores emocionales, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Rendimiento de validacion moderado (macro-F1 de 0,613), lo que implica una precision limitada en produccion, especialmente en etiquetas poco frecuentes.
- Entrenado exclusivamente en ingles; su uso con otros idiomas no esta soportado y producira predicciones poco fiables.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la clasificacion, agravado por umbrales ajustados manualmente que pueden no generalizar a dominios distintos del corpus x-enVENT.
- Sesgos potenciales derivados del corpus de entrenamiento (descripciones de eventos con anotaciones especificas del experimentador), que pueden no representar la distribucion emocional de otros dominios.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar los papers de los corpus de entrenamiento segun indica el autor.
- El contexto maximo de 512 tokens limita el analisis a textos cortos; el ejemplo de la model card trunca a 256 tokens.
- La etiqueta `none` con umbral bajo (0,20) puede activarse con facilidad, afectando a la interpretacion de textos con emocion leve.
- Modelo de nicho con muy pocas descargas y sin likes en el momento de la consulta, lo que reduce la validacion comunitaria y el soporte disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-x-envent-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Paper del corpus x-enVENT: Troiano, Oberlander, Wegge, Klinger (2022), "x-enVENT: A Corpus of Event Descriptions with Experiencer-specific Emotion and Appraisal Annotations", LREC.
