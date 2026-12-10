# bamnlp/emotionhub-xlmr-base-full-mmemo-writer

## Resumen

MMEmo (writer) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado bajo el identificador `bamnlp/emotionhub-xlmr-base-full-mmemo-writer`. Se trata de un ajuste fino del modelo base XLM-RoBERTa base de Facebook AI, especializado en la deteccion de emociones en textos en ingles procedentes de redes sociales. El modelo forma parte de la iniciativa emotionanalysis.de, que unifica distintos corpus de emociones bajo un formato comun.

El modelo resuelve un problema concreto: la clasificacion multi-etiqueta de emociones, donde un mismo texto puede expresar varias emociones simultaneamente. Para ello asigna una probabilidad independiente a cada una de las nueve etiquetas (anger, disgust, fear, joy, sadness, surprise, trust, none, anticipation) mediante una activacion sigmoide sobre los logits, aplicando despues umbrales calibrados por etiqueta.

Con 278 millones de parametros y un contexto maximo de 512 tokens (aunque el ejemplo de uso trunca a 256), es un modelo ligero y desplegable en hardware modesto. Su relevancia radica en su caracter abierto (licencia CC BY 4.0), su integracion en un ecosistema de evaluacion estandarizado y su enfoque multi-etiqueta con umbrales ajustados, que lo hace adecuado para analisis de sentimiento fino en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 278.050.569 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de XLM-RoBERTa); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa base, un transformer encoder con 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, preentrenado de forma multilingue sobre datos de CommonCrawl. Sobre esta base se anade una cabeza de clasificacion lineal que produce nueve logits, uno por etiqueta de emocion, sobre los que se aplica una sigmoide para obtener probabilidades independientes (enfoque multi-etiqueta).

El ajuste fino se realizo sobre el corpus MMEmo (writer), descrito en Khlyzova, Silberer y Klinger (2022), "On the Complementarity of Images and Text for the Expression of Emotions in Social Media" (WASSA), en el formato unificado de emotionanalysis.de. El entrenamiento se ejecuto con semilla 13. Las etiquetas combinan las emociones compartidas del ecosistema emotionanalysis.de con las etiquetas propias del corpus sin equivalente en el conjunto compartido. El autor reporta un macro-F1 de validacion de 0.449. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion multi-etiqueta de emociones en texto: asigna una probabilidad a cada una de las nueve etiquetas (anger, disgust, fear, joy, sadness, surprise, trust, none, anticipation).
- Prediccion con umbrales calibrados por etiqueta (anger 0.40, disgust 0.50, fear 0.45, joy 0.20, sadness 0.45, surprise 0.30, trust 0.30, none 0.40, anticipation 0.15).
- Fallback alargmax cuando ninguna etiqueta supera su umbral, garantizando al menos una prediccion.
- Procesamiento de lotes con padding y truncamiento configurables.
- No soporta tool calling ni function calling (es un modelo de clasificacion, no generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun la model card, aunque el modelo base XLM-RoBERTa es multilingue.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Moderacion de contenido en redes sociales: clasificar publicaciones en ingles para detectar emociones negativas (anger, disgust, fear, sadness) y priorizar la revision humana. El modelo es ligero y puede procesar grandes volumenes en lote.
- Analisis de sentimiento fino en atencion al cliente: etiquetar tickets o mensajes con las emociones expresadas para enrutarlos al equipo adecuado o detectar clientes frustrados (anger, sadness) frente a satisfechos (joy, trust).
- Monitorizacion de reputacion de marca: procesar menciones en redes sociales y agregar la distribucion de emociones a lo largo del tiempo para detectar picos de disgust o anger asociados a un incidente.
- Investigacion en psicologia computacional: analisis de corpus de texto en ingles con anotacion multi-etiqueta de emociones, aprovechando los umbrales calibrados para estudios reproducibles.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas emocionales debiles sobre grandes corpus de texto en ingles para preentrenar o aumentar modelos posteriores.
- Filtrado de resenas de productos: clasificar resenas en ingles por emocion para segmentar opiniones y detectar resenas con emociones mixtas (por ejemplo, joy y surprise simultaneas).
- Sistemas de alerta temprana en foros: detectar mensajes con fear o sadness en comunidades de soporte para activar intervenciones o recursos de ayuda.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion | 0.449 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento reportado es el macro-F1 de validacion de 0.449 sobre el corpus MMEmo (writer).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.6 GB en float16 (pesos), mas overhead de activaciones y tokenizacion; en la practica cabe en GPUs con 2-4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o GPUs de datacenter (A100, H100) para altos volumenes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas; tambien puede ejecutarse en CPU para volumenes moderados.
- Opciones de despliegue: transformers (nativo), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles, y potencialmente ONNX o TorchScript tras conversion (no documentado en la model card).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-mmemo-writer | 278 M | 512 | en | CC BY 4.0 | Clasificacion multi-etiqueta de emociones |
| FacebookAI/xlm-roberta-base | 278 M | 512 | multilingue | MIT | Modelo base (no ajustado) |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | en | MIT | Clasificacion de emociones (7 clases) |
| bhadresh-savani/bert-base-uncased-emotion | ~110 M | 512 | en | Apache 2.0 | Clasificacion de emociones (6 clases) |

La comparativa se basa en modelos conocidos de la misma categoria; no se dispone de datos de rendimiento comparables directamente con MMEmo (writer) en la informacion proporcionada. La diferencia clave de MMEmo (writer) es su enfoque multi-etiqueta con umbrales calibrados y su integracion en el ecosistema emotionanalysis.de.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta garantizado aunque el modelo base sea multilingue.
- Macro-F1 de validacion de 0.449, relativamente bajo; puede producir falsos positivos y falsos negativos en emociones sutiles o ambiguas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas en textos ironicos, sarcasticos o con emociones mixtas.
- Los umbrales estan calibrados para el corpus MMEmo (writer) y pueden no transferirse bien a otros dominios.
- Entrenado sobre datos de redes sociales; puede heredar sesgos de genero, raza o cultura presentes en dichos datos.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar los papers de los corpus de entrenamiento.
- Longitud de contexto limitada a 512 tokens; textos mas largos deben truncarse, lo que puede perder informacion emocional.
- No es un modelo generativo: no puede explicar sus predicciones ni mantener conversaciones.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-mmemo-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Plataforma emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset MMEmo (writer): https://www.emotionanalysis.de/datasets/#mmemo@writer
- Paper de entrenamiento: Khlyzova, Silberer, Klinger (2022). On the Complementarity of Images and Text for the Expression of Emotions in Social Media. WASSA. https://aclanthology.org/2022.wassa-1.1/
