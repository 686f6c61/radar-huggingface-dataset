# fredstrey/Bertimbau-sentiment

## Resumen

BERTimbau-sentiment es un modelo de clasificación de sentimiento en tres clases (negativo, neutro, positivo) para textos informales en portugués de Brasil sobre tecnologia, carrera en TI e inteligencia artificial. Lo desarrolla fredstrey en el marco de un proyecto de iniciación científica de la UNINTER, y parte del modelo base neuralmind/bert-large-portuguese-cased (BERTimbau large), ajustado en todas sus capas sobre aproximadamente 42.000 posts y comentarios de las comunidades r/brdev y r/datasciencebr de Reddit, con cobertura entre 2022 y 2026.

El modelo resuelve un problema concreto y poco cubierto: el análisis de sentimiento en jerga técnica brasileña, con emojis, gírias y referencias a herramientas de desarrollo, un dominio donde los clasificadores genéricos de portugués rinden peor. Con 334 millones de parámetros y una ventana de 256 tokens, es un encoder compacto pensado para inferencia económica y análisis agregado de conversaciones, no para generación de texto.

Su relevancia actual radica en que ofrece una alternativa afinada y ligera frente a modelos zero-shot multilingües, con métricas publicadas sobre una base de test de 7.499 textos y una licencia MIT que permite uso comercial. Es, sin embargo, un modelo de nicho con etiquetas silver generadas automáticamente, lo que condiciona la interpretación de sus resultados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERTimbau large, cased) |
| Parámetros totales | 334.399.491 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | Portugués (pt), específicamente portugués de Brasil informal |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un BERT large cased para portugués (BERTimbau) con 334 millones de parámetros, ajustado en todas las capas como clasificador de secuencias con tres etiquetas de salida. El ajuste fino se realizó durante 3 épocas con AdamW, tasa de aprendizaje 1e-5, weight decay 0,01, warmup lineal del 10%, batch de 16 y precisión mixta fp16, sobre una única NVIDIA T4 en Google Colab (aproximadamente 25 minutos por época). Se conservó la época con mejor F1-macro en validación.

Los datos de entrenamiento proceden del archivo Arctic Shift de Reddit: posts y comentarios de primer nivel de r/brdev y r/datasciencebr entre enero de 2022 y noviembre de 2026, filtrados para excluir contenido eliminado, de moderación y duplicados, con longitud entre 5 y 500 tokens. La muestra final es de unos 50.000 textos estratificados por trimestre y tipo (39.100 de r/brdev y 10.900 de r/datasciencebr). Las etiquetas se generaron automáticamente mediante la API de OpenAI con una instrucción calibrada contra anotación humana, por lo que son rótulos silver y no anotación humana directa. La distribución resultante es muy desbalanceada: 19% negativo, 73% neutro y 8% positivo. La división emplea 42.496 textos para entrenamiento (10% de ellos para validación) y 7.499 para test, estratificados por etiqueta y comunidad. El preprocesamiento normaliza enlaces a `[link]`, bloques de código a `[código]`, menciones a `@usuario`, elimina líneas citadas y reduce repeticiones largas, manteniendo caja, puntuación, emojis y gírias.

## Capacidades

- Clasificación de sentimiento en tres clases (negativo, neutro, positivo) con probabilidades por clase mediante `top_k=None`.
- Análisis del tono del autor en textos informales de comunidades técnicas en portugués de Brasil.
- Manejo de jerga técnica, emojis, gírias y referencias a herramientas de desarrollo, al haberse entrenado sobre ese registro.
- Procesamiento de textos de hasta 256 tokens, adecuado para posts y comentarios breves.
- Integración con el pipeline `text-classification` de transformers y con text-embeddings-inference (endpoints compatibles).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking: es un encoder de clasificación, no un modelo generativo.
- Capacidad multilingüe limitada al portugués; no se ha evaluado en otros idiomas.

## Casos de uso

- Monitorización de sentimiento en comunidades técnicas: ingestar posts y comentarios de foros o servidores de Discord y agregar el tono por trimestre o por tema para detectar cambios de humor hacia herramientas y lenguajes.
- Análisis de opinión sobre herramientas de IA para desarrollo: clasificar menciones a asistentes de código o frameworks y calcular la proporción de sentimiento positivo frente a negativo por herramienta.
- Investigación académica sobre comunidades de TI: usar el clasificador como etiquetador de bajo coste en corpus brasileños de tecnología, aprovechando su licencia MIT y su huella de memoria reducida.
- Escucha social para empresas de software: procesar reseñas y comentarios en portugués de Brasil sobre productos dirigidos a desarrolladores y priorizar quejas con tono negativo.
- Moderación asistida y triaje: ordenar comentarios por intensidad de sentimiento negativo para que los moderadores revisen primero los hilos con mayor frustración, sin automatizar decisiones.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas de sentimiento a escala sobre corpus de Reddit y combinarlas con otras señales para construir clasificadores o sistemas de recomendación de contenido.
- Análisis de satisfacción en soporte técnico comunitario: clasificar respuestas de usuarios en foros de ayuda para medir si las soluciones propuestas se perciben como útiles o frustrantes.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la base de test de 7.499 textos (etiquetas de la API):

| Métrica | Valor |
|---|---|
| F1-macro | 0,778 |
| Acurácia | 0,860 |
| F1 negativo | 0,726 |
| F1 neutro | 0,910 |
| F1 positivo | 0,696 |

Comparación en la misma base de test:

| Modelo | F1-macro |
|---|---|
| TF-IDF + Naive Bayes | 0,479 |
| BERTweet-PT zero-shot (pysentimiento/bertweet-pt-sentiment) | 0,626 |
| BERTweet-PT ajustado (2 últimas capas) | 0,738 |
| BERTimbau-sentiment (este modelo) | 0,778 |

La distribución prevista (17,7% negativo, 74,5% neutro, 7,8% positivo) se aproxima a la real (19,1%, 73,2%, 7,7%). El error más frecuente es clasificar sentimientos suaves de uno u otro polo como neutro; las confusiones entre polos opuestos son raras (58 de 7.499). Estas métricas miden la concordancia con los rótulos de la API, no con anotación humana.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,3-1,5 GB para los pesos (334 millones de parámetros); en fp16, aproximadamente 0,7 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter (A100, H100) para despliegues de alto throughput.
- También funciona en CPU para volúmenes moderados, dado el tamaño reducido del modelo y la longitud máxima de 256 tokens.
- Opciones de despliegue: pipeline de transformers, text-embeddings-inference (el repo declara endpoints compatibles), y exportación estándar a ONNX o cuantización mediante las utilidades de transformers; no se documenta soporte específico de llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1-macro en la base del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BERTimbau-sentiment | 334 M | 256 tokens | 0,778 | MIT | Hugging Face |
| pysentimiento/bertweet-pt-sentiment (zero-shot) | No disponible | No disponible | 0,626 | No disponible en la información | Hugging Face |
| BERTweet-PT ajustado (2 últimas capas) | No disponible | No disponible | 0,738 | No disponible en la información | No disponible |
| TF-IDF + Naive Bayes (línea base) | No aplica | No aplica | 0,479 | No aplica | Implementación propia |

La comparación se limita a los datos publicados por el autor; no se dispone de métricas de otros clasificadores de sentimiento en portugués sobre la misma base de test.

## Limitaciones y advertencias

- Rótulos silver: el modelo reproduce el criterio de la instrucción usada para etiquetar con la API, incluidos sus errores; la validación humana disponible es pequeña.
- Relatos sin emoción explícita de eventos claramente buenos o malos ("me han despedido", "me han ascendido") tienden a clasificarse como neutro, porque el criterio de etiquetado atiende al tono del autor.
- El sarcasmo corto y la ironía dependiente de contexto pueden salir como neutro: el modelo solo ve el comentario, no el post al que responde.
- Dominio restringido a portugués de Brasil informal en comunidades de tecnología; no se ha evaluado en noticias, reseñas de productos ni redes como X/Twitter.
- Desbalanceo de clases: los positivos son solo el 8% del entrenamiento y es la clase con menor F1 (0,696), lo que aumenta los falsos negativos en esa categoría.
- Cobertura temporal irregular: en 2024-2026 los comentarios de r/brdev proceden de un mes por trimestre.
- Ventana de 256 tokens: los textos más largos se truncan, con posible pérdida de información relevante.
- Licencia MIT permite uso comercial, pero el modelo está pensado para análisis agregado; no se recomienda para decisiones individuales sobre personas.
- Los datos de entrenamiento no se distribuyen con el modelo por contener textos de usuarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fredstrey/Bertimbau-sentiment
- Modelo base BERTimbau large: https://huggingface.co/neuralmind/bert-large-portuguese-cased
- Archivo Arctic Shift de Reddit: https://github.com/ArthurHeitmann/arctic_shift
- Modelo de comparación BERTweet-PT: https://huggingface.co/pysentimiento/bertweet-pt-sentiment
