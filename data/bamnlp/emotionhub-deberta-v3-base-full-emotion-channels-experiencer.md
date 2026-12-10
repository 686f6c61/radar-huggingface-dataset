# bamnlp/emotionhub-deberta-v3-base-full-emotion-channels-experiencer

## Resumen

EmotionHub DeBERTa-v3-base (experiencer) es un clasificador de emociones multietiqueta en ingles desarrollado por BamNLP, el grupo de procesamiento de lenguaje natural de la Universidad de Bamberg. Se construye mediante fine-tuning del modelo encoder `microsoft/deberta-v3-base` sobre el corpus de canales emocionales en fan fiction de Kim y Klinger (2019), en la variante "experiencer" (emociones experimentadas por el narrador o personaje). El modelo resuelve la tarea de asignar, para un texto dado, una probabilidad independiente a cada una de las ocho emociones basicas (anger, disgust, fear, joy, sadness, surprise, trust, anticipation) mediante una cabeza sigmoide de clasificacion multietiqueta.

Con 184,4 millones de parametros y un repositorio de 0,4 GB, es un modelo compacto pensado para inferencia rapida en CPU o GPU consumer. Su relevancia practica reside en que forma parte de la infraestructura unificada de emotionanalysis.de: pesos en float16, umbrales de decision ajustados por etiqueta y un formato de datos comun que permite comparar el rendimiento entre corpus y dominios distintos. La validacion reportada es un macro-F1 de 0,363, una cifra moderada que refleja la dificultad intrinseca de la anotacion emocional multietiqueta en texto literario.

El modelo se publica bajo licencia CC BY 4.0, lo que permite uso comercial con atribucion, y esta etiquetado como compatible con text-embeddings-inference y endpoints de Hugging Face. Es una pieza adecuada para pipelines de analisis de sentimiento fino, moderacion de contenido narrativo o investigacion en psicologia computacional, no para generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabeza de clasificacion multietiqueta sigmoide |
| Parametros totales | 184.428.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de DeBERTa-v3-base; la model card usa truncamiento a 256) |
| Tipos de cuantizacion | Pesos publicados en float16; no se documentan otras cuantizaciones oficiales (compatible con cuantizacion estandar via transformers/bitsandbytes) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, trust, anticipation |
| Umbrales ajustados | anger 0.30, disgust 0.10, fear 0.55, joy 0.60, sadness 0.15, surprise 0.30, trust 0.40, anticipation 0.40 |
| Metrica de validacion | Macro-F1 0.363 |
| Tamano del repositorio | 0.4 GB |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `microsoft/deberta-v3-base`, un encoder transformer con 12 capas, atencion desenredada (disentangled attention) que separa contenido y posicion relativa, y embeddings de tipo BPE entrenados con SentencePiece. Sobre la representacion del token `[CLS]` se anade una cabeza lineal de 8 salidas, una por emocion, y se entrena con perdida de entropia cruzada binaria independiente por etiqueta (equivalente a una sigmoide por logit), lo que permite que un mismo texto active varias emociones simultaneamente.

El entrenamiento se realizo sobre el corpus "Emotion channels in fan fiction" de Kim y Klinger (2019), en la variante *experiencer*, con semilla 13. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de ajuste adicionales; solo indica el corpus fuente y que los datos estan en el formato unificado de emotionanalysis.de. La innovacion tecnica destacable no esta en la arquitectura sino en el diseno de decision: los umbrales por etiqueta estan ajustados y almacenados en `card.json`, de modo que la prediccion final no depende de un umbral global de 0,5 sino de valores calibrados por clase (por ejemplo, 0,10 para disgust frente a 0,60 para joy), lo que compensa el fuerte desbalanceo de frecuencias entre emociones.

## Capacidades

- Clasificacion multietiqueta de emociones: asigna una probabilidad independiente a cada una de las ocho emociones y permite activar varias a la vez.
- Deteccion de emociones basicas en texto narrativo y literario (fan fiction, relatos cortos, dialogos).
- Salida calibrada por umbral: incorpora umbrales ajustados por etiqueta y una regla de respaldo (si ninguna etiqueta supera su umbral, se devuelve la mas probable).
- Procesamiento por lotes con truncamiento configurable (la model card usa `max_length=256`).
- Integracion con el ecosistema transformers y con text-embeddings-inference / endpoints de Hugging Face.
- Capacidad monoetiqueta derivada: si se necesita una sola emocion, basta con tomar el argmax de las probabilidades.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderacion de contenido narrativo: analizar relatos o fan fiction enviados por usuarios para detectar textos con carga emocional negativa intensa (anger, disgust, fear) y priorizar revision humana, aprovechando la clasificacion multietiqueta para no perder senales combinadas.
- Analisis de sentimiento fino en foros y comunidades de escritura: procesar por lotes miles de fragmentos y agregar la distribucion de emociones por autor, hilo o genero literario, gracias al bajo coste de inferencia de un encoder de 184 M de parametros.
- Investigacion en psicologia computacional: usar el modelo como baseline reproducible dentro de la infraestructura emotionanalysis.de, comparando su macro-F1 (0,363) con otros corpus y variantes del mismo banco de pruebas.
- Enriquecimiento de datasets para entrenamiento: etiquetar automaticamente grandes volumenes de texto narrativo con emociones para preentrenar o aumentar datos de modelos generativos con control emocional.
- Deteccion de crisis o malestar en comunidades online: combinar las probabilidades de sadness, fear y anger con reglas de negocio para activar alertas tempranas en plataformas de contenido generado por usuarios.
- Analisis de personajes en guiones o narrativa interactiva: aplicar el modelo por turnos de dialogo para trazar el arco emocional de un personaje a lo largo de una historia, usando la variante *experiencer* para la emocion vivida por el narrador.
- Filtrado previo en pipelines de recomendacion: puntuar resenas o resumenes de obras con su perfil emocional y usarlo como feature en un sistema de recomendacion literaria.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Macro-F1 (validacion) | 0.363 | Corpus Emotion channels in fan fiction (experiencer), semilla 13 |
| MMLU | no disponible | No aplica a un clasificador |
| HumanEval | no disponible | No aplica a un clasificador |
| GSM8K | no disponible | No aplica a un clasificador |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. La unica metrica reportada es el macro-F1 de validacion de 0,363, que debe interpretarse en el contexto de una tarea multietiqueta con ocho clases y fuerte desbalanceo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16 y en torno a 0,8 GB en float32; con overhead de runtime, menos de 2 GB en cualquier configuracion.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona bien en T4, L4, RTX 3060, RTX 4090, A10, A100 y H100 (estas ultimas sobredimensionadas para este tamano).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- CPU: viable para inferencia por lotes; un encoder de 184 M de parametros procesa decenas de textos por segundo en CPU moderna.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints de Hugging Face, ONNX Runtime y cuantizacion con bitsandbytes. No se documenta soporte oficial de llama.cpp u Ollama, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo, se espera latencia de milisegundos por lote corto en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-emotion-channels-experiencer | 184,4 M | 512 tokens | Clasificacion multietiqueta de 8 emociones (en) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base (base sin fine-tuning) | 184,4 M | 512 tokens | Modelo base, requiere fine-tuning para emociones | MIT | Hugging Face |
| Modelos RoBERTa-base fine-tuned para GoEmotions | ~125 M | 512 tokens | Clasificacion de 27 emociones (en) | MIT / variable | Hugging Face |
| Modelos BERT-base fine-tuned para emociones | ~110 M | 512 tokens | Clasificacion monoetiqueta o multietiqueta | Variable | Hugging Face |

La comparacion directa con alternativas de la misma categoria es limitada porque la model card no publica resultados frente a otros modelos. Frente al modelo base `microsoft/deberta-v3-base`, la diferencia es el fine-tuning sobre el corpus de canales emocionales y los umbrales calibrados. Frente a los clasificadores basados en GoEmotions, la diferencia principal es el conjunto de etiquetas (8 emociones basicas frente a 27 categorias finas) y el dominio de entrenamiento (fan fiction frente a comentarios de Reddit).

## Limitaciones y advertencias

- Macro-F1 de validacion de 0,363: el rendimiento es moderado y puede ser insuficiente para aplicaciones de alta precision sin revision humana.
- Entrenado exclusivamente en ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Dominio restringido a fan fiction y narrativa: el rendimiento puede degradarse en generos como texto tecnico, legal o conversacional informal.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la clasificacion, especialmente en textos ironicos o ambivalentes.
- Los umbrales estan ajustados para este corpus concreto; reutilizarlos en otro dominio puede sesgar la prediccion hacia clases sobrerrepresentadas.
- Sesgos potenciales derivados del corpus de fan fiction: vocabulario, demografia de autores y convenciones narrativas propias de esa comunidad.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar los papers del corpus de entrenamiento (Kim y Klinger, 2019) ademas de la licencia del modelo.
- No es un modelo generativo: no admite tool calling, agentes, vision ni razonamiento multi-paso; su uso esta acotado a clasificacion.
- El truncamiento a 256 tokens en los ejemplos de la model card implica que textos mas largos pierden informacion si no se segmentan previamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-emotion-channels-experiencer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Plataforma EmotionHub / emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets (emotion channels, experiencer): https://www.emotionanalysis.de/datasets/#emotion-channels@experiencer
- Paper del corpus (Kim y Klinger, 2019): https://aclanthology.org/W19-3406/
- Organizacion BamNLP en Hugging Face: https://huggingface.co/bamnlp
