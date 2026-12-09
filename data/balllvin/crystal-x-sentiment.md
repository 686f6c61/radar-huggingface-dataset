# balllvin/crystal-x-sentiment

## Resumen

Crystal X Sentiment (publicado en el repositorio como Marauder-Sentiment-Decision-v1) es un encoder bidireccional de clasificación de texto afinado a partir de answerdotai/ModernBERT-base, con unos 149,6 millones de parámetros y una longitud máxima de 256 tokens. Lo desarrolla el usuario balllvin y resuelve una tarea muy concreta: clasificar la postura y el tono personal del autor de un post sobre mercados financieros en tres clases (-1 bajista, 0 neutral, +1 alcista), en lugar de estimar el impacto de un titular de forma aislada.

El modelo es texto puro, solo inglés, y está pensado para el análisis de sentimiento de publicaciones de X (Twitter) repartidas en 12 sectores macro y de renta variable. Su interés práctico está en la calibración: incorpora temperature scaling (T = 0,947526) y un pipeline de destilación desde un modelo profesor (BSD-1.0-Flash) con pares de contraste, lo que le permite distinguir un titular factual de una reacción emocional del autor, un error típico de los clasificadores de sentimiento genéricos.

La relevancia actual viene de su eficiencia: se distribuye con pesos en MLX y safetensors, corre con cuantización INT8 sin pérdida apreciable de precisión y alcanza más de 550 posts por segundo en un Apple M5 Pro, lo que lo hace apto para procesamiento masivo de flujos de redes sociales en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (ModernBERT-base) |
| Parametros totales | 149.607.171 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | FP16 y INT8 (MLX); BF16 en PyTorch |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX y transformers) |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un encoder transformer bidireccional con atención de secuencia completa y sin componente generativo: la cabeza de clasificación produce directamente una de las tres clases de sentimiento. La ventana de 256 tokens es suficiente para posts de X, que rara vez superan ese límite, y el preprocesado normaliza la entrada con el prefijo `Sector: {SECTOR} | {texto limpio}`, eliminando menciones y URLs pero preservando cashtags, números, porcentajes, emojis y jerga.

El entrenamiento se hizo en tres fases documentadas. Primero se puntuaron 146.455 posts históricos con un modelo local y se auditó una muestra estratificada de 1.000 casos con el profesor BSD-1.0-Flash bajo la rúbrica de postura del autor. Después se validó al profesor con un 97,22% de acierto (70/72) en un conjunto adversarial de 72 pruebas. Finalmente se construyeron particiones sin fuga temporal (entrenamiento hasta 2026-09-19, calibración y evaluación desde 2026-09-20) con 39.548 filas de entrenamiento, 600 de calibración y 1.157 de evaluación retenida. Un detalle técnico destacable es el ajuste del peso del regularizador de consenso, reducido de 0,45 a 0,08 para que el 86,5% de la masa de gradiente proviniera de adjudicaciones puras del profesor y de pares de contraste entre titulares y reacciones.

## Capacidades

- Clasificación de sentimiento en tres clases (-1 bajista, 0 neutral, +1 alcista) según la postura del autor, no según el impacto implícito de la noticia.
- Distinción entre titular factual y reacción emocional, incluyendo sarcasmo, crítica, hype y jerga financiera.
- Interpretación de emojis con carga direccional (🚀, 🔥, 💀, 📉) como señal de sentimiento.
- Procesamiento de cashtags ($NVDA) y de cifras, porcentajes y datos de mercado sin perder el contexto.
- Clasificación específica por sector mediante el prefijo de entrada, con cobertura de 12 sectores macro y de renta variable.
- Salida calibrada con temperature scaling, apta para umbrales de decisión ajustados.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un clasificador de una sola tarea.

## Casos de uso

- Monitorización de sentimiento en X por sector: el modelo clasifica en tiempo real el tono de los posts de cada sector (oro, energía, tecnología) usando el prefijo de sector, lo que permite construir índices de sentimiento agregados con una latencia de milisegundos por lote.
- Señalización para estrategias cuantitativas: la salida calibrada en tres clases se puede integrar en un pipeline que combine el sentimiento del autor con datos de precio, usando los umbrales de probabilidad ajustados por temperature scaling para filtrar ruido.
- Filtrado de titulares frente a opinión: al distinguir titulares neutrales de reacciones, sirve para separar flujo informativo de flujo opinativo en un feed, algo que los clasificadores genéricos confunden entre el 67% y el 75% de las veces según la model card.
- Análisis de comunidades de inversión: procesamiento por lotes de históricos de cuentas para medir la evolución del tono de un autor concreto a lo largo del tiempo, con throughput superior a 550 posts por segundo en hardware Apple Silicon.
- Moderación y curación de contenido financiero: detección de posts con carga emocional extrema (pánico, hype) para etiquetado o revisión humana, aprovechando la clase neutral como filtro de contenido factual.
- Investigación académica sobre comportamiento de mercado: clasificación masiva de corpus de X con particiones temporales documentadas, útil para estudios de eventos donde la postura del autor es la variable dependiente.
- Enrutado en pipelines de datos alternativos: etiquetado previo de posts antes de enviarlos a modelos generativos mayores, reduciendo coste computacional al resolver la clasificación con un encoder de 149M en lugar de un modelo grande.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto heldout_stance_v3 (1.157 posts) y subconjuntos:

| Modelo | Motor | Heldout Acc / F1 | Temporal OOD Acc | Hard disagreement Acc | Gold 72 Acc / F1 | Titulares pos/neg Acc |
|---|---|---|---|---|---|---|
| d1-omni-600M | MLX 8-bit | 0,4875 / 0,4846 | 0,5400 | 0,3825 | 0,7222 / 0,6822 | 0,2500 / 0,3333 |
| ettin-encoder-32m | BF16 | 0,5972 / 0,5964 | 0,6067 | 0,5850 | 0,8194 / 0,8073 | 0,5833 / 0,5000 |
| ettin-encoder-68m | BF16 | 0,6258 / 0,6238 | 0,6267 | 0,6350 | 0,8333 / 0,8313 | 0,7500 / 0,6667 |
| ModernBERT-base sin afinar | BF16 | 0,6448 / 0,6423 | 0,6583 | 0,6350 | 0,8750 / 0,8737 | 0,7500 / 0,7500 |
| Crystal X Sentiment | MLX FP16 | 0,6863 / 0,6740 | 0,7100 | 0,6675 | 0,9583 / 0,9582 | 1,0000 / 1,0000 |
| Crystal X Sentiment | MLX INT8 | 0,6897 / 0,6783 | 0,7150 | 0,6700 | 0,9583 / 0,9582 | 1,0000 / 1,0000 |

Rendimiento en Apple M5 Pro (64 GB): carga en 0,160 s en FP16 nativo MLX, 581,8 posts/s en el conjunto heldout (6,1 veces más que d1-omni), 71,64 ms por lote real de 18 posts y 291,65 ms por lote de 128. La paridad frente a PyTorch MPS FP16 es de 0,000246 de diferencia máxima de probabilidad, y la cuantización INT8 mantiene una concordancia de 1,000 con FP16.

## Requisitos de hardware

- VRAM estimada: unos 0,3 GB en FP16 y unos 0,15 GB en INT8 para los pesos; el consumo real en inferencia es de pocos cientos de MB con lotes pequeños.
- GPU recomendadas: cualquier GPU moderna sirve; en Apple Silicon funciona de forma nativa con MLX (probado en M5 Pro de 64 GB). En CUDA, una RTX 4090 o una A100 están sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, e incluso en CPU para lotes moderados.
- Opciones de despliegue: MLX (recomendado por el autor, con mx.compile y buckets), PyTorch con transformers (AutoModelForSequenceClassification), y exportación a otros runtimes de encoder; no se documenta soporte de vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput: 13,08 ms por lote de 18 posts y 1.430,8 posts/s en posts cortos con MLX FP16; 291,65 ms por lote de 128 posts reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Heldout F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal X Sentiment | 149,6M | 256 | 0,6740 (FP16) | Apache 2.0 | Hugging Face, MLX y safetensors |
| ModernBERT-base sin afinar | 149,6M | 8192 (nativo) | 0,6423 | Apache 2.0 | Hugging Face |
| ettin-encoder-68m | 68M | 8192 | 0,6238 | No disponible en la informacion | Hugging Face |
| ettin-encoder-32m | 32M | 8192 | 0,5964 | No disponible en la informacion | Hugging Face |

La comparación es directa porque los cuatro son encoders de clasificación evaluados sobre el mismo conjunto. Crystal X Sentiment gana en la tarea específica de postura del autor y en titulares (1,0000 de acierto frente a 0,75 del ModernBERT sin afinar), pero pierde la ventana de contexto larga de ModernBERT y ettin (8192 tokens frente a 256), lo que lo limita a posts cortos.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Ventana de 256 tokens: los textos largos se truncan y pueden perder la señal de sentimiento.
- Dominio estrecho: está especializado en finanzas y en el estilo de X; su comportamiento en prensa formal, foros o correo puede degradarse.
- Riesgo de alucinación de etiqueta: al ser un clasificador, siempre asigna una de las tres clases, incluso ante entradas ambiguas o fuera de dominio; conviene aplicar umbrales de confianza.
- Sesgos de los datos: entrenado sobre posts históricos de X y adjudicaciones de un modelo profesor, puede heredar sesgos de estilo, jerga y demografía de esa plataforma.
- Dependencia de la rúbrica del autor: la noción de "postura del autor" es subjetiva y está definida por el desarrollador; usos con otra definición de sentimiento requerirán reetiquetado.
- Licencia Apache 2.0: permite uso comercial, pero no hay garantías del autor ni auditoría externa; el modelo tiene 32 descargas y 0 likes, por lo que la validación comunitaria es mínima.
- Los resultados de benchmarks provienen de la propia model card, sin replicación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/crystal-x-sentiment
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Modelo profesor citado: https://huggingface.co/balllvin/BS-D-1.0-Flash
- Repositorio alternativo citado en la model card: https://huggingface.co/balllvin/Marauder-Sentiment-Decision-v1
