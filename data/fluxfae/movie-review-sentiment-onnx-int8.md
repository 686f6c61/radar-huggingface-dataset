# FluxFae/movie-review-sentiment-onnx-int8

## Resumen

Movie Review Sentiment — DistilRoBERTa ONNX INT8 es un modelo de clasificación binaria de sentimiento (negativo/positivo) para críticas de cine, desarrollado por FluxFae. Se trata de un ajuste fino de `distilroberta-base` sobre el corpus ACL-IMDB, exportado a formato ONNX y cuantizado a INT8 para inferencia exclusiva en CPU. El modelo resuelve el problema de servir un clasificador de sentimiento con calidad cercana a un transformer completo en entornos sin GPU, como el tier gratuito de Hugging Face Spaces.

La relevancia del modelo reside en su pipeline de calidad medible: no solo reporta precisión, sino que aplica puertas de calidad (gates) reproducibles que verifican la ventaja sobre una línea base TF-IDF, la paridad tras la cuantización y la robustez conductual ante perturbaciones. El artefacto final ocupa 190,34 MB (frente a 313,42 MB en fp32) con una pérdida de F1 de solo 0,000267 respecto al modelo PyTorch.

Arquitectura transformer encoder (RoBERTa de 6 capas, ~82M parámetros), contexto máximo de 256 tokens, licencia MIT y soporte únicamente para inglés. Es un modelo pequeño, determinista y orientado a producción de bajo coste, no un modelo generativo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, 6 capas), exportado a ONNX opset 14 |
| Parámetros totales | ~82M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (max sequence length) |
| Tipos de cuantización | INT8 dinámica (dynamic INT8 quantization) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_int8.onnx`); repo de 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `distilroberta-base`, un transformer encoder de 6 capas y ~82M parámetros destilado de RoBERTa. Sobre él se aplica una cabeza de clasificación de secuencia binaria (`negative`=0, `positive`=1). El ajuste fino se realizó durante 3 épocas con longitud máxima de 256 tokens, batch de 32 en entrenamiento y 64 en evaluación, learning rate 2e-5 con warmup lineal y precisión bf16 sobre una NVIDIA GeForce RTX 5070 Laptop GPU. El tiempo de entrenamiento fue de 294,67 s (~5 min).

Los datos provienen del corpus ACL-IMDB, con un split de 22.500 / 2.500 / 25.000 reseñas (entrenamiento / validación estratificada al 10% / test). El mejor F1 de validación fue 0,918725. La exportación a ONNX se hizo con opset 14 y cuantización INT8 dinámica, reduciendo el tamaño un 39,27% (de 313,42 MB a 190,34 MB). No se menciona uso de RLHF ni DPO; es un ajuste fino supervisado estándar. La innovación destacable no está en la arquitectura sino en el pipeline de evaluación: puertas de calidad reproducibles (`--gates-only`) que permiten re-verificar un artefacto liberado sin GPU, incluyendo pruebas metamórficas, direccionales y adversarias.

## Capacidades

- Clasificación binaria de sentimiento (negativo/positivo) sobre texto en inglés.
- Especializado en reseñas de películas (dominio ACL-IMDB).
- Inferencia exclusiva en CPU mediante ONNX Runtime, sin requisito de GPU.
- Throughput de 42,9 reseñas/s en CPU monohilo; ~19 ms de media por reseña.
- Robustez medida ante perturbaciones de formato: inyección de HTML `<br />`, cambio de mayúsculas alternado, eliminación de puntuación, expansión de espacios, transposición de caracteres y sufijos añadidos (tasa de invariancia 0,9533).
- Sensibilidad direccional a la negación (tasa 0,9833 sobre 60 casos generados).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un clasificador, no un modelo generativo.
- Multilingüe: no; solo inglés.

## Casos de uso

- Moderación y análisis de reseñas cinematográficas: clasificar automáticamente reseñas de usuarios en positivas o negativas para agregar puntuaciones de sentimiento en plataformas de cine, con ~19 ms por reseña en CPU.
- Enrutamiento de atención al cliente en productos de streaming: derivar comentarios negativos a un equipo de soporte y positivos a marketing, aprovechando la baja latencia en instancias CPU gratuitas.
- Análisis de opinión a escala en pipelines de datos: procesar lotes de decenas de miles de reseñas (42,9/s) sin coste de GPU, adecuado para informes periódicos de percepción de títulos.
- Clasificación en el edge o en contenedores ligeros: el artefacto INT8 de 190 MB cabe en entornos con poca memoria y sin acelerador, integrándose vía ONNX Runtime en servicios FastAPI.
- Investigación en robustez de NLP: servir como caso de estudio reproducible de evaluación metamórfica y adversaria, con métricas persistidas y puertas de calidad re-ejecutables en CI.
- Filtrado previo en sistemas de recomendación: etiquetar sentimiento de reseñas para ponderar señales de valoración antes de alimentar un motor de recomendación, con la ventaja de que el modelo es determinista y barato de escalar horizontalmente.

## Benchmarks y rendimiento

Evaluación sobre 25.000 reseñas de test retenidas de ACL-IMDB (balance 50/50):

| Modelo | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| TF-IDF + Logistic Regression (baseline) | 0,903680 | 0,901432 | 0,906480 | 0,903949 |
| DistilRoBERTa fine-tuned (PyTorch) | 0,927120 | 0,918220 | 0,937760 | 0,927887 |
| DistilRoBERTa ONNX INT8 (servido) | 0,926760 | 0,916856 | 0,938640 | 0,927620 |

Matriz de confusión ONNX INT8: TP 11.733 · FP 1.064 · FN 767 · TN 11.436.

Rendimiento de servicio (CPU monohilo, tier gratuito de HF Spaces):

| Métrica | Valor |
|---|---|
| Throughput | 42,9 reseñas/s |
| Reseña individual, media | 19,05 ms |
| Reseña individual, p50 | 21,62 ms |
| Evaluación completa de 25k | 582,78 s |

Puertas de calidad conductual (404 casos, 383 superados, tasa 0,9480):

| Suite | Casos | Superados | Tasa | Umbral | Veredicto |
|---|---|---|---|---|---|
| Invariancia metamórfica | 300 | 286 | 0,9533 | ≥ 0,85 | PASS |
| Negación direccional | 60 | 59 | 0,9833 | ≥ 0,85 | PASS |
| Adversaria | 44 | 38 | 0,8636 | ≥ 0,75 | PASS |

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia exclusiva en CPU. El artefacto INT8 ocupa 190,34 MB en disco y una huella de memoria en RAM del orden de cientos de MB.
- GPU recomendadas: no aplica para el artefacto servido; el ajuste fino se realizó en una RTX 5070 Laptop. Para reentrenamiento basta una GPU consumer con bf16.
- Cabe en cualquier CPU consumer y en el tier gratuito de Hugging Face Spaces; no necesita GPU.
- Opciones de despliegue: ONNX Runtime (principal), FastAPI como capa de servicio, contenedor Docker para HF Spaces. Compatible con `text-embeddings-inference` y `endpoints_compatible` según los tags del repo.
- Latencia y throughput medidos: 19,05 ms de media por reseña, 21,62 ms p50, 42,9 reseñas/s en CPU monohilo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (IMDB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DistilRoBERTa ONNX INT8 (este) | ~82M | 256 | 0,927620 | MIT | ONNX, CPU |
| DistilRoBERTa fine-tuned (PyTorch) | ~82M | 256 | 0,927887 | MIT | PyTorch |
| TF-IDF + Logistic Regression | no disponible | no disponible | 0,903949 | no disponible | sklearn |
| RoBERTa-base fine-tuned | ~125M | 512 | no disponible en la información | MIT | PyTorch |

La comparativa se limita a los modelos reportados en la model card; no se dispone de datos de otros clasificadores de sentimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Sensibilidad a mayúsculas: es la debilidad dominante; 10 de 21 fallos conductuales provienen de la mutación de mayúsculas alternadas, que puede invertir la predicción. No debe usarse donde las mayúsculas porten señal.
- Dificultad con concesiones y contrastes: 6 de 40 reseñas con marcadores de contraste (`but`, `despite`, `however`, `although`, `though`, `unfortunately`) se clasifican mal; el modelo tiende a ponderar la primera señal fuerte en reseñas mixtas.
- Dominio restringido: entrenado solo en reseñas de cine en inglés; el rendimiento fuera de ese dominio no está garantizado.
- Solo inglés: no soporta otros idiomas.
- Contexto limitado a 256 tokens: reseñas más largas se truncan, lo que puede perder información relevante.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de clasificación errónea en textos ambiguos o irónicos.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la procedencia y atribución descrita en la model card (sección de provenance, licensing and attribution, truncada en la información disponible).
- El artefacto ONNX no está versionado en git; se reconstruye mediante el pipeline, lo que exige reproducir el proceso para obtener los pesos exactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FluxFae/movie-review-sentiment-onnx-int8
- Pipeline de entrenamiento: `src/ml_movie_data/sentiment/train_sentiment.py` (referenciado en la model card)
- Servicio FastAPI: `src/ml_movie_data/sentiment/app.py` (referenciado en la model card)
- HF Space Docker: `spaces/sentiment/` (referenciado en la model card)
- Métricas: `artifacts/sentiment/sentiment_metrics.json` (referenciado en la model card)
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- Corpus ACL-IMDB: no disponible enlace directo en la información proporcionada
