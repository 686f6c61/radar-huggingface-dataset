# bamnlp/emotionhub-xlmr-base-crowd-envent-writer

## Resumen

emotionhub-xlmr-base-crowd-envent-writer es un clasificador de emociones multietiqueta en ingles desarrollado por BamNLP (Universidad de Bamberg), publicado en Hugging Face bajo el identificador `bamnlp/emotionhub-xlmr-base-crowd-envent-writer`. Se trata de un ajuste fino (fine-tuning) del modelo base `FacebookAI/xlm-roberta-base` orientado a la deteccion de emociones en texto, con un total de 278.050.569 parametros y pesos almacenados en float16.

El modelo resuelve la tarea de clasificacion multi-label de emociones: asigna una probabilidad independiente a cada una de nueve etiquetas (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none) mediante una sigmoide sobre los logits. La prediccion final se determina comparando cada probabilidad con umbrales ajustados por etiqueta, lo que permite que un mismo texto active varias emociones simultaneamente.

Es relevante porque forma parte del ecosistema emotionanalysis.de, que unifica distintos corpus de emociones bajo un formato comun, y porque emplea umbrales calibrados por clase en lugar de un esquema de clasificacion simple. Su tamano moderado y su base XLM-R lo hacen desplegable en infraestructura convencional para tareas de analisis emocional en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multietiqueta |
| Parametros totales | 278.050.569 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de XLM-RoBERTa base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura XLM-RoBERTa base, un transformer encoder con 278 millones de parametros, adaptado mediante ajuste fino para clasificacion de secuencias multietiqueta. La cabeza de clasificacion produce un logit por cada una de las nueve etiquetas y se aplica una sigmoide para obtener probabilidades independientes por emocion.

El entrenamiento se realizo sobre el corpus crowd-enVent en su variante "writer", procedente del trabajo de Troiano, Oberlander y Klinger (2023), "Dimensional Modeling of Emotions in Text with Appraisal Theories", publicado en Computational Linguistics 49(1). El modelo se entreno con la semilla 13 y los pesos se publican en float16. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no disponibles). Una innovacion operativa destacable es el uso de umbrales ajustados por etiqueta (anger 0.75, disgust 0.55, fear 0.40, joy 0.70, sadness 0.25, surprise 0.50, shame_guilt 0.30, trust 0.15, none 0.50), almacenados en `card.json`, que calibran la decision por clase.

## Capacidades

- Clasificacion multietiqueta de emociones en texto en ingles con nueve categorias: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.
- Asignacion de una probabilidad independiente por emocion mediante sigmoide sobre los logits.
- Prediccion basada en umbrales calibrados por etiqueta, con respaldo a la emocion mas probable si ninguna supera su umbral.
- Manejo de textos con truncamiento configurable (ejemplo a 256 tokens, contexto maximo de 512).
- Integracion con la libreria transformers y con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (no disponibles).
- Capacidad multilingue limitada al ingles segun la model card, pese a partir de una base multilingue.

## Casos de uso

- Moderacion de comunidades en linea: el modelo puede puntuar publicaciones y comentarios en ingles para detectar emociones negativas (anger, disgust, fear) y priorizar revision humana cuando las probabilidades superan los umbrales configurados.
- Analisis de sentimiento emocional en redes sociales: clasificar grandes volumenes de tuits o posts en ingles asignando etiquetas emocionales multiples, util para estudios de opinion y campanas.
- Investigacion en psicologia y linguistica computacional: analisis de corpus con anotacion emocional multietiqueta, aprovechando la calibracion por umbrales para replicar esquemas de anotacion.
- Atencion al cliente: enrutar tickets en ingles segun la emocion detectada (por ejemplo, anger o sadness) hacia equipos especializados o flujos de escalado.
- Monitorizacion de reputacion de marca: procesar resenas y menciones en ingles para cuantificar la distribucion de emociones (trust, joy, disgust) a lo largo del tiempo.
- Analisis de feedback de producto: clasificar encuestas abiertas en ingles y agrupar respuestas por perfil emocional para priorizar mejoras.
- Deteccion de contenido de riesgo: identificar textos con shame_guilt o fear como senal complementaria en sistemas de bienestar digital, siempre con supervision humana.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion | 0.621 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 para los pesos (278 millones de parametros); en float32, alrededor de 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 3060 o T4 son suficientes.
- Cabe holgadamente en GPU de consumo (GTX 1660, RTX 2060, RTX 3050 y superiores).
- Opciones de despliegue: transformers, text-embeddings-inference, endpoints compatibles; tambien es viable exportar a ONNX o usar llama.cpp no aplica (no es un modelo generativo). vLLM y TGI no estan orientados a clasificacion de secuencias de este tipo en su configuracion estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en milisegundos por lote en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-crowd-envent-writer | 278 M | 512 | Clasificacion emocional multietiqueta (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingue (no clasificador) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificacion emocional (en) | Apache 2.0 | Hugging Face |

La comparativa con alternativas especificas de clasificacion emocional multietiqueta calibrada por umbrales no esta disponible en la informacion proporcionada. El modelo base XLM-RoBERTa se incluye como referencia arquitectonica y j-hartmann como alternativa funcional conocida, aunque sus datos no proceden de la informacion facilitada y deben verificarse.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza un rendimiento adecuado en otros idiomas pese a la base multilingue XLM-R.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y negativos en la clasificacion, especialmente en textos ambiguos o ironicos.
- El macro-F1 de validacion es 0.621, lo que indica un rendimiento moderado; conviene validar en el dominio objetivo antes de produccion.
- Los umbrales estan ajustados para el corpus crowd-enVent (writer) y pueden no transferir bien a otros dominios; se recomienda recalibrar.
- Sesgos potenciales derivados del corpus de entrenamiento (anotaciones subjetivas, posible desequilibrio de clases) no estan documentados en la model card.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar los papers de los corpus de entrenamiento segun indica el autor.
- El truncamiento a 256 tokens en el ejemplo puede perder informacion en textos largos; el maximo real es 512 tokens.
- Sin soporte de tool calling, agentes ni modalidades adicionales; es un clasificador puro, no un modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-crowd-envent-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Portal emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets (crowd-envent writer): https://www.emotionanalysis.de/datasets/#crowd-envent@writer
- Paper de referencia: Troiano, Oberlander, Klinger (2023), Computational Linguistics 49(1): https://doi.org/10.1162/coli_a_00461
