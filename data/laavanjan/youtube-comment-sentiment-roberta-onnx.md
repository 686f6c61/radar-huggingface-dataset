# Laavanjan/youtube-comment-sentiment-roberta-onnx

## Resumen

`youtube-comment-sentiment-roberta-onnx` es un clasificador de sentimiento en inglés desarrollado por el usuario Laavanjan, orientado específicamente a comentarios de YouTube. Se construye a partir de `cardiffnlp/twitter-roberta-base-sentiment-latest`, afinado sobre 60.000 comentarios del dataset `AmaanP314/youtube-comment-sentiment`, y se distribuye como un único fichero ONNX cuantizado dinámicamente a 8 bits (125 MB). El modelo forma parte de la extensión de navegador "YouTube Comment Sentiment Analyzer" del mismo autor.

La arquitectura subyacente es RoBERTa-base (transformer encoder con 125 millones de parámetros aproximadamente, aunque el dato exacto no está declarado en la model card), con una cabeza de clasificación de tres clases: `0` negativo, `1` neutro y `2` positivo. La longitud de entrada se trunca a 128 tokens, lo que encaja con la naturaleza corta de los comentarios de YouTube.

Su relevancia radica en que es un ejemplo de despliegue ligero en el navegador o en CPU: el fichero ONNX int8 de 125 MB permite ejecutar inferencia local sin GPU, con un rendimiento declarado de unos 23 segundos por cada 500 comentarios en 2 hilos de CPU (Intel i5-8250U). No obstante, los resultados publicados muestran que el ajuste fino apenas mejora el macro F1 frente al modelo base de Cardiff NLP, aunque sí aumenta el recall de la clase negativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base heredado de `cardiffnlp/twitter-roberta-base-sentiment-latest`) |
| Parametros totales | No disponible de forma explícita (RoBERTa-base tiene aproximadamente 125 M en el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en inferencia) |
| Tipos de cuantizacion | int8 dinámico (ONNX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, 125 MB) + tokenizer JSON |

## Arquitectura y entrenamiento

El modelo es un encoder RoBERTa-base con una cabeza de clasificación de secuencia de tres clases. Hereda los pesos del checkpoint `cardiffnlp/twitter-roberta-base-sentiment-latest` (entrenado por Cardiff NLP sobre tuits) y se ajusta fino sobre 60.000 comentarios de YouTube del dataset `AmaanP314/youtube-comment-sentiment`. El preprocesado indicado en la model card sustituye `@usernames` por `@user` y las URLs por `http` antes de tokenizar, replicando el esquema de entrenamiento. Las entradas se truncan a 128 tokens.

Tras el ajuste fino, el modelo se exporta a ONNX y se cuantiza dinámicamente a 8 bits, reduciendo el peso a 125 MB. No se documenta el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicó algún tipo de optimización adicional (RLHF, DPO, destilación). Tampoco se detalla el proceso de cuantización más allá de la mención a "dynamic int8".

## Capacidades

- Clasificación de sentimiento en tres clases (negativo, neutro, positivo) sobre texto en inglés.
- Diseñado específicamente para comentarios de YouTube, con preprocesado orientado a menciones y enlaces.
- Salida como logits por clase (`0` negativo, `1` neutro, `2` positivo).
- Inferencia local en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No soporta tool calling, ni generación de texto, ni razonamiento multi-paso.
- No tiene capacidades multilingües declaradas: solo inglés.
- No dispone de modo "thinking", visión, audio ni otras modalidades.

## Casos de uso

- Moderación y análisis de sentimiento en comentarios de YouTube: el modelo puede puntuar en lote comentarios de un vídeo y agregar la distribución de sentimiento para detectar oleadas de negatividad, con la ventaja de ejecutarse en CPU y sin salir del dispositivo del usuario.
- Extensión de navegador o plugin de cliente: al ser un ONNX int8 de 125 MB, puede empaquetarse en una extensión y ejecutarse localmente en el navegador o en un servicio ligero, como hace la propia extensión del autor.
- Panel de métricas de comunidad para creadores: procesar los comentarios de los últimos vídeos y generar gráficas de evolución del sentimiento, útil para detectar cambios de percepción tras un cambio de contenido.
- Filtrado previo en pipelines de análisis de audiencia: usar el clasificador como primera etapa para separar comentarios negativos y priorizar su revisión manual o su envío a un modelo mayor.
- Investigación sobre sentimiento en plataformas de vídeo: el modelo y el dataset asociado permiten reproducir experimentos de clasificación de sentimiento en un dominio distinto al de Twitter, con métricas publicadas y partición de evaluación.
- Clasificación en entornos con recursos limitados: portátiles, Raspberry Pi o contenedores pequeños donde no cabe un modelo basado en GPU; el throughput declarado (unos 23 s por 500 comentarios en 2 hilos de i5-8250U) es suficiente para procesos por lotes no interactivos.
- Detección temprana de toxicidad o crisis en comentarios: aunque el modelo no está entrenado para toxicidad, su recall de la clase negativa (0,824) puede servir como señal complementaria en un sistema de alertas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 500 comentarios de vídeos no vistos, etiquetados manualmente (macro F1 con intervalo bootstrap del 95 %):

| Modelo | Macro F1 | Recall clase negativa |
|---|---|---|
| Este modelo (ONNX int8) | 0,771 [0,733–0,807] | 0,824 |
| Mismo modelo, tamaño completo | 0,776 [0,739–0,810] | 0,845 |
| Modelo base Cardiff sin ajuste fino | 0,785 [0,748–0,819] | 0,791 |
| LightGBM + TF-IDF entrenado en Reddit | 0,450 [0,404–0,493] | 0,246 |

Además, sobre 5.000 comentarios de validación etiquetados por el dataset, el modelo obtuvo un macro F1 de 0,763.

Observación relevante: el ajuste fino no mejora de forma clara el macro F1 frente al modelo base de Cardiff NLP (0,771 frente a 0,785), aunque sí aumenta el recall de la clase negativa (0,824 frente a 0,791). La cuantización int8 apenas degrada el rendimiento respecto al modelo en tamaño completo (0,771 frente a 0,776).

## Requisitos de hardware

- VRAM: no requiere GPU; el fichero ONNX int8 ocupa 125 MB y puede ejecutarse en CPU.
- GPU recomendadas: no aplica; cualquier GPU con ONNX Runtime serviría, pero no es el caso de uso previsto.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer, aunque su uso típico es en CPU.
- Despliegue: ONNX Runtime (Python, JavaScript/Web, C++), integrable en extensiones de navegador y servicios ligeros. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un encoder de clasificación.
- Latencia y throughput estimados: aproximadamente 23 segundos para 500 comentarios típicos en 2 hilos de CPU (Intel i5-8250U), según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro F1 (evaluación del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ONNX int8) | ~125 M (base) | 128 tokens | 0,771 | CC BY-SA 4.0 | Hugging Face (ONNX) |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125 M | 128 tokens | 0,785 | CC BY 4.0 | Hugging Face |
| Mismo modelo en tamaño completo (no int8) | ~125 M | 128 tokens | 0,776 | CC BY-SA 4.0 | Hugging Face |
| LightGBM + TF-IDF (Reddit) | No disponible | No disponible | 0,450 | No disponible | No disponible |

La comparativa se limita a los modelos incluidos en la propia model card; no se han publicado comparaciones con otros clasificadores de sentimiento de dominio YouTube en la información disponible.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado en otros idiomas.
- El sarcasmo, los chistes y los comentarios políticos se clasifican mal con frecuencia, según la propia model card.
- Las etiquetas del dataset coinciden con las etiquetas manuales solo en el 75 % de los comentarios, por lo que el modelo ha aprendido parcialmente el estilo de etiquetado del dataset.
- El ajuste fino no mejora el macro F1 frente al modelo base de Cardiff NLP en la evaluación manual; solo mejora el recall de la clase negativa.
- La evaluación se realizó sobre 500 comentarios, una muestra pequeña con intervalos de confianza amplios.
- Licencia CC BY-SA 4.0: obliga a compartir obras derivadas bajo la misma licencia y a atribuir; puede ser restrictiva para uso comercial propietario.
- Entrada truncada a 128 tokens: los comentarios largos pierden información.
- No es un modelo generativo ni un asistente: no admite tool calling, agentes ni razonamiento multi-paso.
- El preprocesado (sustitución de `@usernames` y URLs) debe replicarse en producción para obtener resultados comparables a los publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Laavanjan/youtube-comment-sentiment-roberta-onnx
- Modelo base: https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest
- Dataset de entrenamiento: https://huggingface.co/datasets/AmaanP314/youtube-comment-sentiment
