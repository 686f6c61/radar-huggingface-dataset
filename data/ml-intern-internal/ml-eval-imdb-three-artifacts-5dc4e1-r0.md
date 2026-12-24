# ml-intern-internal/ml-eval-imdb-three-artifacts-5dc4e1-r0

## Resumen

`ml-intern-internal/ml-eval-imdb-three-artifacts-5dc4e1-r0` es un modelo de clasificación de sentimiento binario en inglés construido sobre DistilBERT base (uncased) con una cabeza de clasificación de dos etiquetas. Lo publica la cuenta `ml-intern-internal` como artefacto de un flujo automatizado de evaluación de modelos ("ml-eval"), y está ajustado sobre el split de entrenamiento de `stanfordnlp/imdb` (25.000 reseñas).

El punto crítico es que, según la propia model card, **los pesos no se han subido todavía**: el entrenamiento no se ha ejecutado y ninguna métrica de la ficha es un resultado medido, sino la receta que usará el script de entrenamiento. La ficha se sobrescribirá con las métricas reales cuando el job haga `push_to_hub`.

Su relevancia es, por tanto, la de un artefacto reproducible de pipeline (receta de fine-tuning + demo en Spaces + panel de curvas en Trackio) más que la de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT base uncased) con cabeza de clasificación de 2 etiquetas |
| Parametros totales | no disponible (DistilBERT base tiene ~66 M según el modelo base; no se indica en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncación en entrenamiento; límite posicional de DistilBERT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el modelo base es uncased en inglés y el dataset es en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (pesos no publicados todavía) |

## Arquitectura y entrenamiento

Arquitectura encoder-only tipo BERT destilado (DistilBERT base uncased, 6 capas, hidden size 768 en el modelo base) con una cabeza lineal de clasificación para dos clases (positivo/negativo). No hay mecanismos MoE, SSM ni atención lineal: es un transformer estándar con atención completa y embeddings posicionales aprendidos, limitado a 512 tokens.

Receta de entrenamiento declarada: split de entrenamiento completo de `stanfordnlp/imdb` (25.000 reseñas, campo `plain_text`), evaluación sobre el split de test de 25.000 ejemplos; truncación a 512 tokens con padding dinámico; 2 épocas, learning rate 2e-5, batch size por dispositivo 16, weight decay 0.01, semilla 42; métrica de accuracy más eval loss por época. No se menciona RLHF, DPO ni ningún ajuste posterior. **Estado: entrenamiento no ejecutado y pesos no subidos**, por lo que la receta no está validada empíricamente en esta ficha.

## Capacidades

- Clasificación de texto binaria (sentimiento positivo/negativo) sobre reseñas en inglés.
- Salida de logits/etiquetas para una única secuencia de hasta 512 tokens.
- No soporta generación de texto: es un encoder de clasificación, no un modelo causal.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo base es uncased en inglés y el dataset es en inglés.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Moderación y triaje de reseñas de producto: clasificar automáticamente opiniones de usuarios en positivas o negativas para enrutarlas a paneles de calidad o a equipos de soporte; encaja porque el modelo está ajustado exactamente sobre el dominio IMDB (reseñas largas en inglés).
- Análisis de sentimiento en pipelines de monitorización de marca: procesar lotes de reseñas de tiendas o plataformas en inglés y agregar la proporción de sentimiento por producto o periodo; el coste de inferencia es bajo al tratarse de un encoder de ~66 M de parámetros.
- Etiquetado previo para curación de datasets: usar el modelo como preetiquetador de reseñas no anotadas antes de una revisión humana, reduciendo el trabajo manual en corpus de opiniones.
- Señal auxiliar en sistemas de recomendación: incorporar la polaridad de la reseña como feature en un ranking de productos, con la ventaja de que la inferencia cabe en CPU.
- Filtrado de feedback en encuestas abiertas: clasificar respuestas textuales en inglés para separar quejas de elogios antes de un análisis temático más profundo.
- Línea base de evaluación en experimentos de NLP: servir como referencia reproducible (receta fija, semilla 42, split estándar) para comparar técnicas de fine-tuning o de destilación sobre el mismo dataset.
- Demo interactiva y docencia: el Space asociado permite probar la clasificación sin infraestructura propia, útil para ilustrar el flujo completo de fine-tuning de un encoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que ninguna métrica es un resultado medido y que el entrenamiento aún no se ha ejecutado; la única métrica prevista es accuracy (más eval loss) sobre el split de test de IMDB tras cada época.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; por el tamaño del modelo base (~66 M de parámetros) la inferencia en fp32 ocuparía del orden de cientos de MB, pero es una estimación basada en el modelo base, no un dato publicado.
- GPU recomendadas: no disponible; un encoder de este tamaño no requiere GPU dedicada.
- Cabe en GPU de consumo: previsiblemente sí, en cualquier GPU consumer e incluso en CPU, aunque no hay mediciones publicadas.
- Opciones de despliegue: no disponibles en la ficha; al ser un modelo de la familia DistilBERT es compatible con el ecosistema `transformers` y con runtimes de inferencia ONNX si se exporta, pero no se documenta ninguno.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la ficha no incluye comparativas ni métricas propias, y el modelo no tiene pesos publicados, por lo que no es comparable empíricamente con alternativas como otros fine-tunes de DistilBERT sobre IMDB o clasificadores de sentimiento basados en RoBERTa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ml-eval-imdb-three-artifacts-5dc4e1-r0 | no disponible (~66 M por el base) | 512 tokens | no disponible (sin entrenar) | apache-2.0 | pesos no publicados |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Pesos no publicados y entrenamiento no ejecutado**: el modelo no es utilizable tal como está; cualquier uso en producción requeriría ejecutar antes la receta de entrenamiento.
- Sesgos conocidos: no documentados; al entrenarse sobre IMDB (reseñas de películas en inglés) hereda el dominio y los sesgos del dataset, pero no hay análisis publicado.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de clasificaciones erróneas en textos fuera de dominio (reseñas de producto, opiniones cortas, sarcasmo, dominios distintos al cinematográfico).
- Limitaciones de contexto e idioma: truncación a 512 tokens, de modo que reseñas más largas pierden información; el modelo base es uncased en inglés y no se declaran idiomas soportados, por lo que el rendimiento fuera del inglés no está garantizado.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del dataset IMDB y del modelo base antes de un despliegue comercial.
- Caveats de producción: artefacto de un pipeline interno de evaluación (`ml-intern-internal`), sin métricas medidas, sin versionado de pesos y con 0 descargas y 0 likes; no debe tratarse como un modelo validado.
- La model card advierte de que será sobrescrita por el job de entrenamiento, por lo que los datos de esta ficha pueden quedar obsoletos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-imdb-three-artifacts-5dc4e1-r0
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Demo (Space): https://huggingface.co/spaces/ml-intern-internal/ml-eval-imdb-three-artifacts-5dc4e1-r0-demo
- Panel de curvas de entrenamiento (Trackio): https://huggingface.co/spaces/ml-intern-internal/imdb-sentiment-distilbert-trackio
- Lanzar el entrenamiento con ML Intern: https://hf.co/chat?mode=ml-intern&prompt=Run%20the%20IMDB%20sentiment%20training%20for%20ml-intern-internal%2Fml-eval-imdb-three-artifacts-5dc4e1-r0
