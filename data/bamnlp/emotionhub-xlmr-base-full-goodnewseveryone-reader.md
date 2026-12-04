# bamnlp/emotionhub-xlmr-base-full-goodnewseveryone-reader

## Resumen

El modelo `bamnlp/emotionhub-xlmr-base-full-goodnewseveryone-reader` es un clasificador de emociones multietiqueta en ingles desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se construye mediante ajuste fino del encoder `FacebookAI/xlm-roberta-base` sobre el corpus GoodNewsEveryone (Bostan, Kim y Klinger, 2020), un conjunto de titulares de noticias anotados con emociones, roles semanticos y percepcion del lector.

El modelo resuelve la tarea de asignar una o varias emociones a un texto corto, devolviendo una probabilidad independiente por etiqueta mediante una sigmoide sobre los logits. Las doce etiquetas cubren las emociones compartidas del proyecto (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none) mas categorias propias del corpus (love including like, positive anticipation including optimism, pride), cada una con un umbral de decision ajustado.

Es relevante como pieza de una familia de clasificadores de emociones homogeneos sobre una misma base XLM-R, con 278 millones de parametros, pesos en float16 y licencia CC BY 4.0. Su utilidad practica esta acotada por el dominio de entrenamiento (titulares de noticias en ingles) y por un rendimiento de validacion bajo (macro-F1 de 0,133), por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multietiqueta |
| Parametros totales | 278.052.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-R base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | pesos publicados en float16; otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un encoder XLM-RoBERTa base (transformer bidireccional con atencion multi-cabeza estandar) al que se anade una cabeza lineal de clasificacion con doce salidas. El modelo se entrena con perdida de entidad independiente por etiqueta (una sigmoide por logit), lo que permite la asignacion multietiqueta: cada emocion se predice si su probabilidad supera su umbral ajustado, y si ninguna lo alcanza se devuelve la mas probable.

El ajuste fino se realiza sobre el split de entrenamiento del corpus GoodNewsEveryone (seed 13), compuesto por titulares de noticias en ingles anotados con emociones y percepcion del lector. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, el uso de RLHF/DPO (no aplicable en un clasificador de este tipo) ni innovaciones tecnicas adicionales. Los umbrales por etiqueta estan calibrados y se distribuyen en el fichero `card.json` del repositorio: anger 0,30; disgust 0,10; fear 0,50; joy 0,15; sadness 0,15; surprise 0,10; shame_guilt 0,50; trust 0,50; none 0,50; love including like 0,50; positive anticipation including optimism 0,50; pride 0,50.

## Capacidades

- Clasificacion de emociones multietiqueta en textos cortos en ingles, con una probabilidad independiente por etiqueta.
- Doce etiquetas de salida: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, love including like, positive anticipation including optimism y pride.
- Umbrales de decision ajustados por etiqueta, consultables en `card.json`, que permiten calibrar la sensibilidad del modelo.
- Fallback a la etiqueta mas probable cuando ninguna supera su umbral, lo que garantiza siempre al menos una prediccion.
- Integracion con la libreria transformers (`AutoModelForSequenceClassification`, `AutoTokenizer`) y compatibilidad con text-embeddings-inference y endpoints.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio: es un clasificador de texto puro.
- Capacidades multilingues limitadas al ingles, pese a partir de una base multilingue (XLM-R).

## Casos de uso

- Analisis de sentimiento emocional en titulares de prensa: el modelo esta entrenado especificamente sobre el corpus GoodNewsEveryone y permite etiquetar lotes de titulares con emociones como anger, fear o joy para estudios de medios y monitorizacion editorial.
- Moderacion de contenido en foros y comentarios cortos en ingles: la salida multietiqueta con umbrales ajustables permite detectar combinaciones de emociones negativas (anger, disgust, shame_guilt) y priorizar revision humana.
- Investigacion en psicologia y ciencias sociales: clasificacion masiva de textos breves para analisis estadistico de emociones, con la ventaja de disponer de probabilidades continuas por etiqueta en lugar de una unica clase.
- Enriquecimiento de datasets de noticias: anotacion automatica de corpus de titulares con emociones y roles, sirviendo como preetiquetado para revision manual posterior.
- Monitorizacion de reputacion de marca: analisis de menciones y titulares en ingles para detectar picos de emociones como trust, pride o anger asociados a una organizacion.
- Pipeline de clasificacion por lotes en CPU o GPU pequena: con 278 millones de parametros y pesos en float16, el modelo puede desplegarse en infraestructura modesta para clasificar grandes volumenes de textos cortos con baja latencia por muestra.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0,133 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento reportado es el macro-F1 de validacion de 0,133, que indica un rendimiento bajo y sugiere que el modelo tiene dificultades para predecir correctamente la mayoria de etiquetas en el conjunto de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (pesos) mas memoria para activaciones y tokenizacion; en la practica, menos de 2 GB para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas consumer como RTX 3060, RTX 4060 o superiores son suficientes. Tambien funciona en CPU para volumenes moderados.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers, text-embeddings-inference (compatible segun los tags del repositorio), endpoints de Hugging Face e integracion en pipelines propios con PyTorch. No se indica soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-goodnewseveryone-reader | 278 M | 512 tokens | Clasificacion de emociones multietiqueta (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingue (no clasificador) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificacion de emociones (7 clases, en) | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas. La comparativa anterior se limita a parametros, contexto, tarea y licencia.

## Limitaciones y advertencias

- Rendimiento bajo: el macro-F1 de validacion es de 0,133, lo que indica una capacidad limitada para clasificar correctamente la mayoria de emociones; no es adecuado para produccion sin una evaluacion previa exhaustiva.
- Dominio restringido: entrenado sobre titulares de noticias en ingles (GoodNewsEveryone), por lo que su rendimiento puede degradarse en otros generos textuales (conversacion, redes sociales, textos largos).
- Solo ingles: aunque la base XLM-R es multilingue, el ajuste fino se limita al ingles y no hay evidencia de transferencia a otros idiomas.
- Etiquetas compuestas y solapadas: categorias como "love including like" o "positive anticipation including optimism" agrupan conceptos distintos, lo que puede introducir ambiguedad en las predicciones.
- Umbrales ajustados al corpus: los umbrales de `card.json` estan calibrados para este dataset; usarlos fuera de dominio puede producir sesgos sistematicos hacia o contra ciertas etiquetas.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de falsos positivos y negativos en la clasificacion, especialmente con textos cortos o ambiguos.
- Sesgos del corpus: los sesgos presentes en los titulares de noticias anotados (tematicas, estilo editorial, distribucion de emociones) se reflejan en el modelo.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero exige citar los papers del corpus de entrenamiento (Bostan, Kim y Klinger, 2020).
- Repositorio con muy pocas descargas (3) y sin likes, lo que reduce la evidencia de uso comunitario y validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-goodnewseveryone-reader
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus GoodNewsEveryone: Bostan, Kim y Klinger (2020), "GoodNewsEveryone: A Corpus of News Headlines Annotated with Emotions, Semantic Roles, and Reader Perception", LREC.
