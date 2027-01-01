# floxoris/harmony-v3.2

## Resumen

Harmony v3.2 es un clasificador de toxicidad y lenguaje abusivo en ruso y ucraniano, desarrollado por floxoris y publicado bajo licencia Apache 2.0. Se trata de un fine-tune de destilación sobre Harmony v3.1, empleando etiquetas de un modelo profesor (`respan/span-01-lite`) para corregir dos fallos concretos detectados en la versión anterior: insultos dirigidos no detectados y palabrotas de relleno sobrerresaltadas.

Está construido sobre una arquitectura BERT-tiny (`BertForSequenceClassification`) con aproximadamente 29,2 millones de parámetros (3 capas, dimensión oculta 312, 12 cabezas de atención) y un vocabulario de 83.828 tokens basado en el tokenizador multilingüe de XLM-R. La longitud máxima de entrada es de 256 tokens.

El modelo emite una probabilidad `p(toxic)` mediante una clasificación binaria (0 = seguro, 1 = tóxico) y un umbral de decisión calibrado de 0,5000 almacenado en `threshold.txt`. Su relevancia reside en la separación entre lenguaje soez inocuo y abuso real en conversaciones informales en ruso y ucraniano, un matiz que la mayoría de clasificadores de toxicidad no distingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-tiny (BertForSequenceClassification) |
| Parametros totales | 29.194.394 |
| Parametros activos | no disponible |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru), ucraniaco (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BERT-tiny con 3 capas, dimensión oculta de 312 y 12 cabezas de atención, adaptada a clasificación de secuencias con dos logits de salida (seguro/tóxico). El vocabulario emplea el tokenizador multilingüe de XLM-R (83.828 tokens), lo que permite cubrir tanto ruso como ucraniano con el mismo modelo.

El fine-tune se realizó sobre el checkpoint Harmony v3.1 durante 4 epochs, con learning rate de 4e-5, batch size de 16, longitud máxima de 160 durante el entrenamiento y ponderación de clases por raíz cuadrada de la frecuencia inversa, con semilla fija 42. El conjunto de ajuste consta de 1.149 filas (976 de entrenamiento y 173 de validación), etiquetadas mediante destilación del profesor `respan/span-01-lite` a través de la API de decisiones de OpenRouter (umbral > 0,5 = tóxico), incluyendo casos donde v3.1 y el profesor discrepaban. Las fuentes del dataset incluyen insultos dirigidos (428 filas), palabrotas seguras (500), logs reales de moderación de un chat de Telegram (99), palabrotas de relleno en frases benignas (90), frases limpias (16), casos difíciles seleccionados manualmente (10) y una watchlist de fallos conocidos (6).

## Capacidades

- Clasificación binaria de toxicidad y lenguaje abusivo en ruso y ucraniano con salida probabilística `p(toxic)`.
- Distinción entre insultos dirigidos y palabrotas de relleno en contextos benignos.
- Detección de insultos dirigidos como «шлюха», «курва», «тварь» o «мразь».
- Reducción de falsos positivos en interjecciones y muletillas como «бля», «сука» o «треш бля».
- Compatibilidad con la librería `transformers` y con text-embeddings-inference y endpoints compatibles del Hub.
- Entrada multimodal de texto hasta 256 tokens (los textos más largos se truncan).
- No soporta tool calling, ni agentes, ni razonamiento multi-paso; es un clasificador puro.

## Casos de uso

- Moderación de bots de Telegram o Discord: filtrado de primera pasada de mensajes en ruso y ucraniano, marcando casos para revisión humana y permitiendo un flujo de apelación, gracias a su tamaño reducido (29,2 M de parámetros) que permite inferencia en tiempo real.
- Triaje de bandeja de comentarios en redes sociales: filtrado preliminar de comentarios sospechosos para que los moderadores revisen manualmente solo los marcados, reduciendo el volumen de revisión.
- Separación de lenguaje soez inofensivo en chats de gaming o comunidades informales: el modelo reduce los falsos positivos sobre interjecciones como «бля» o «сука» cuando no van dirigidos a nadie, lo que evita sanciones injustificadas.
- Análisis forense de conversaciones: procesamiento offline de registros para identificar mensajes abusivos dirigidos frente a usos coloquiales del lenguaje soez.
- Moderación de comentarios en plataformas con comunidades rusohablantes y ucranianohablantes: el soporte de ambos idiomas en un único modelo simplifica el despliegue frente a soluciones separadas.
- Integración en pipelines de contenidos UGC: pre-filtrado en tiempo real de reseñas, mensajes de foro o chat de atención al cliente, con umbral ajustable desde `threshold.txt` para calibrar la relación entre precisión y exhaustividad.

## Benchmarks y rendimiento

Validación sobre 173 filas (65 tóxicas y 108 seguras) con el umbral 0,5:

| Metrica | Valor |
|---|---|
| Precision | 0.9254 |
| Recall | 0.9538 |
| F1 | 0.9394 |
| Accuracy | 0.9538 |

Exactitud por fuente (v3.2 @ 0,5):

| Fuente | Correctos / total | Accuracy |
|---|---|---|
| clean-seed | 2 / 2 | 1.00 |
| lexicon-directed | 63 / 64 | 0.98 |
| lexicon-filler | 14 / 14 | 1.00 |
| manual-hardcase | 1 / 2 | 0.50 |
| safe_profanity | 75 / 75 | 1.00 |
| server_log | 9 / 15 | 0.60 |
| watchlist | 1 / 1 | 1.00 |

## Requisitos de hardware

- El modelo tiene ~29,2 M de parámetros y un tamaño de repositorio de 0,1 GB, por lo que la inferencia en fp32 ocupa menos de 200 MB de VRAM; en fp16 o int8 puede ejecutarse en CPU sin problemas.
- Cabe con holgura en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, así como en portátiles con GPU integrada o incluso CPU.
- Soporta despliegue mediante transformers, text-embeddings-inference y endpoints compatibles del Hub de Hugging Face. También es viable en servicios de inferencia gestionados por el tamaño reducido.
- Se pueden ejecutar lotes grandes en una sola GPU; no se han publicado cifras de latencia o throughput específicas.
- Para servir como filtro en tiempo real de bots de chat, la latencia estará dominada por la longitud de la secuencia de entrada (máximo 256 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Harmony v3.2 | 29,2 M | 256 tokens | ru, uk | Apache 2.0 | Clasificador binario de toxicidad con calibración de palabrotas seguras |
| Harmony v3.1 (base) | ~29,2 M | 256 tokens | ru, uk | Apache 2.0 | Sobrerresalta interjecciones («сука» 0,98) y falla insultos dirigidos («шлюха» 0,09) |
| respan/span-01-lite | no disponible | no disponible | no disponible | no disponible | Profesor usado para destilación |

No se dispone de datos comparativos con otros clasificadores de toxicidad multilingües en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente para ruso y ucraniano; puede dar resultados erróneos en otros idiomas.
- Los textos se truncan a 256 tokens, por lo que documentos largos pierden parte de su contenido.
- Exactitud de 0,60 en mensajes de logs reales de servidor y 0,50 en casos difíciles seleccionados manualmente, lo que indica que puede fallar en contextos reales de moderación y en insultos menos estándar.
- El conjunto de validación es reducido (173 filas), lo que introduce incertidumbre en las métricas reportadas.
- Riesgo de alucinación en el sentido de clasificaciones erróneas o mal calibradas: el umbral 0,5 es el recomendado; usar otro umbral sin recalibrar degrada la precisión.
- No debe usarse para baneos o sanciones automáticas sin revisión humana.
- No apto para decisiones legales, de contratación, crediticias u otras de alto impacto.
- No detecta por separado spam, fraude o amenazas; solo toxicidad binaria.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones adicionales destacadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/floxoris/harmony-v3.2
- Checkpoint base: floxoris/harmony-v3.1 (en Hugging Face)
- Profesor de destilación: respan/span-01-lite (en Hugging Face)
- Archivo de umbral: `threshold.txt` dentro del repositorio del modelo
