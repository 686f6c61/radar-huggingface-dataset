# bamnlp/emotionhub-deberta-v3-base-full-ssec-not-specified

## Resumen

EmotionHub DeBERTa-v3-base (variante SSEC, "not-specified") es un clasificador de emociones multilabel en ingles desarrollado por BamNLP, el grupo de investigacion en procesamiento del lenguaje natural de la Universidad de Bamberg. Se construye sobre `microsoft/deberta-v3-base` mediante fine-tuning supervisado y predice, para un texto dado, una probabilidad independiente por cada una de nueve etiquetas emocionales: anger, disgust, fear, joy, sadness, surprise, trust, none y anticipation.

El modelo resuelve un problema concreto: la clasificacion de emociones de grano fino en texto, donde una misma frase puede expresar varias emociones simultaneamente. A diferencia de un clasificador softmax de clase unica, aplica una sigmoide sobre los logits y umbrales calibrados por etiqueta (por ejemplo, 0.90 para anger y 0.20 para disgust), lo que permite salidas multilabel sin forzar una unica emocion dominante.

Es relevante por su caracter reproducible y abierto: pesos en float16, licencia CC BY 4.0 y un `card.json` que expone etiquetas y umbrales sintonizados, lo que facilita integrarlo en pipelines de analisis de sentimiento y emociones sin reentrenamiento. El modelo es pequeno (184,4 millones de parametros, repo de 0,4 GB) y esta pensado para inferencia en CPU o GPU de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabeza de clasificacion multilabel |
| Parametros totales | 184.429.065 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (limite de DeBERTa-v3-base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | pesos publicados en float16; cuantizacion adicional no especificada |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un encoder transformer con atencion desacoplada y embeddings de posicion relativos, y anade una cabeza de clasificacion sobre el token `[CLS]` con una salida por etiqueta. La activacion final es una sigmoide, de modo que cada emocion recibe una probabilidad independiente en lugar de competir en un softmax. El entrenamiento se realizo con semilla 13 sobre el corpus SSEC (Schuff, Barnes, Mohme, Pado y Klinger, 2017), un conjunto de anotacion de emociones de grano fino sobre un corpus de deteccion de stance y sentimiento presentado en WASSA.

La innovacion practica no esta en la arquitectura sino en el esquema de umbrales por etiqueta: cada emocion tiene un umbral sintonizado (anger 0.90, disgust 0.20, fear 0.70, joy 0.50, sadness 0.45, surprise 0.40, trust 0.75, none 0.10, anticipation 0.30) que se publica en `card.json`. Si ninguna etiqueta supera su umbral, se devuelve la mas probable. El modelo alcanza un macro-F1 de 0,564 en validacion, un valor moderado coherente con la dificultad del etiquetado emocional multilabel.

## Capacidades

- Clasificacion de emociones multilabel en ingles con nueve etiquetas: anger, disgust, fear, joy, sadness, surprise, trust, none y anticipation.
- Asignacion de probabilidad independiente por etiqueta mediante sigmoide, permitiendo detectar varias emociones en un mismo texto.
- Umbrales calibrados por etiqueta para ajustar precision y recall segun la emocion.
- Fallback a la etiqueta mas probable cuando ninguna supera su umbral.
- Integracion directa con la pipeline `text-classification` de transformers y con Text Embeddings Inference (endpoints compatibles).
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Analisis de sentimiento emocional en redes sociales: procesar lotes de tuits o comentarios en ingles y obtener, por publicacion, el conjunto de emociones presentes con sus probabilidades, util para monitorizar reacciones de audiencia.
- Moderacion de comunidades: detectar mensajes con alta probabilidad de anger o disgust (umbrales 0.90 y 0.20 respectivamente) para priorizar revision humana.
- Investigacion en psicologia y ciencias sociales: etiquetar corpus en ingles con emociones de grano fino de forma reproducible, apoyandose en los umbrales publicados para comparar resultados entre estudios.
- Analisis de resenas de producto: extraer emociones como joy, trust o sadness de opiniones de clientes para segmentar feedback y detectar insatisfaccion.
- Monitorizacion de atencion al cliente: clasificar transcripciones o correos en ingles y enrutar casos con fear o sadness hacia equipos especializados.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas emocionales preliminares sobre grandes volumenes de texto en ingles antes de una anotacion humana, reduciendo coste de etiquetado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 (SSEC) | 0,564 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,8 GB en float16; menos de 0,5 GB en cuantizacion int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, RTX 3060, RTX 4090, A100 y H100 sin aprovechar su capacidad completa.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3050 o superiores) y tambien en CPU para lotes pequenos.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (TEI), endpoints compatibles de Hugging Face; vLLM y llama.cpp no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano y arquitectura se espera inferencia de milisegundos por lote en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-ssec-not-specified | 184,4 M | 512 | Clasificacion emocional multilabel (9 etiquetas) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M | 512 | Modelo base (sin cabeza de emociones) | MIT | Hugging Face |
| Modelos de emociones basados en RoBERTa o BERT | no disponible | 512 | Clasificacion emocional | variable | Hugging Face |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado ni evaluado en otros idiomas, por lo que su uso en castellano u otras lenguas no es fiable.
- Macro-F1 de validacion de 0,564, moderado; la precision varia notablemente entre etiquetas y los umbrales deben revisarse para cada dominio.
- Entrenado sobre un unico corpus (SSEC), lo que puede introducir sesgos de dominio y de anotacion propios de ese dataset.
- Riesgo de falsos positivos y negativos en emociones minoritarias como disgust o anticipation, con umbrales muy bajos o altos que requieren calibracion.
- No es un modelo generativo: no razona, no responde preguntas ni sigue instrucciones.
- Uso comercial permitido bajo CC BY 4.0, pero exige atribucion y citar los papers de los corpus de entrenamiento.
- El nombre del repo incluye "not-specified", lo que indica que la configuracion exacta de entrenamiento no esta documentada en detalle.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-ssec-not-specified
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Sitio del grupo: https://www.emotionanalysis.de/
- Paper del corpus SSEC: Schuff, Barnes, Mohme, Pado y Klinger (2017), "Annotation, Modelling and Analysis of Fine-Grained Emotions on a Stance and Sentiment Detection Corpus", WASSA.
