# balllvin/Marauder-Sentiment-Decision-v1

## Resumen

Marauder-Sentiment-Decision-v1 es un clasificador de texto de tipo encoder bidireccional, desarrollado por el usuario balllvin, especializado en una única tarea: determinar la postura y el tono personal del autor de un post de X (Twitter) sobre un sector de mercado (macro y renta variable), clasificándolo como bajista (-1), neutral (0) o alcista (+1). No evalúa el impacto implícito de un titular aislado, sino la actitud expresada por quien escribe: miedo, sarcasmo, hype, convicción o simple reporte factual.

El modelo parte de answerdotai/ModernBERT-base, un encoder de aproximadamente 149,6 millones de parámetros, y se ha afinado sobre datos financieros de X con una ventana máxima de 256 tokens. Se distribuye bajo licencia Apache 2.0, es únicamente en inglés y está empaquetado para MLX (Apple Silicon), con pesos safetensors y soporte de cuantización FP16 e INT8.

Su relevancia radica en el enfoque de etiquetado: usa un modelo profesor (BSD-1.0-Flash) para adjudicar la postura del autor y contrasta titulares neutros frente a reacciones con emojis o jerga, lo que le permite superar a encoders de tamaño similar en pruebas adversariales y en datos fuera de distribución temporal. Está pensado para pipelines de análisis de sentimiento financiero en tiempo real sobre Apple Silicon, donde reporta hasta 581,8 posts por segundo en FP16 con MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (ModernBERT-base) |
| Parametros totales | 149.607.171 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | FP16 y INT8 (MLX); safetensors en BF16/FP16 para PyTorch |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; runtime MLX nativo y transformers (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional ModernBERT-base de unos 149,6 millones de parámetros con una longitud máxima de 256 tokens, afinado como clasificador de secuencia de tres clases. El entrenamiento se articula en torno a un pipeline de refinamiento con un modelo profesor, BSD-1.0-Flash (balllvin/BS-D-1.0-Flash), que adjudica la postura del autor bajo una rúbrica explícita. Primero se puntuaron 146.455 posts históricos con un modelo local (d1-omni en MLX 8-bit) y se auditó una muestra estratificada de 1.000 casos con el profesor; el profesor se validó con un 97,22% (70/72) en el conjunto adversarial gold_stance_72.

Los conjuntos se separaron sin fuga temporal: entrenamiento con fecha menor o igual a 2026-09-19 (39.548 filas, incluyendo 4.448 adjudicaciones del profesor, 600 pares de contraste titular frente a reacción y 34.500 filas de regularización de vocabulario histórico), calibración con 600 posts entre 2026-09-20 y 2026-09-30, y evaluación con 1.157 posts entre 2026-10-01 y 2026-12-05 (600 de OOD temporal, 400 de desacuerdo difícil y 157 de la API en vivo de X). Tras diagnosticar errores de calibración iniciales del encoder, el peso del vocabulario de consenso se redujo de 0,45 a 0,08, de modo que el 86,5% de la masa de gradiente proviniera de adjudicaciones puras del profesor y pares de contraste. Se aplicó escalado de temperatura con T = 0,947526 en calibration.json. El formato de entrada es "Sector: {SECTOR} | {texto limpio}", con eliminación de menciones y URLs pero preservando cashtags, números, porcentajes, emojis y jerga.

## Capacidades

- Clasificación de sentimiento financiero de tres clases (-1 bajista, 0 neutral, +1 alcista) centrada en la postura del autor, no en el impacto del titular.
- Clasificación por sector: cubre 12 sectores macro y de renta variable mediante el prefijo "Sector: {SECTOR}".
- Manejo de jerga, emojis (🚀, 🔥, 💀, 📉), cashtags ($NVDA) y cifras tras la normalización de entrada.
- Distinción entre titulares neutros y reacciones del autor, gracias a los pares de contraste del entrenamiento.
- Inferencia de alta velocidad en Apple Silicon mediante MLX nativo con mx.compile y agrupación por buckets.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso: es un clasificador de una sola tarea.

## Casos de uso

- Monitorización de sentimiento en tiempo real sobre X: el modelo clasifica posts financieros a 581,8 posts/s en FP16 con MLX (M5 Pro), lo que permite procesar flujos de la API v2 con latencia de 71,64 ms por lote de 18 posts.
- Señalización por sector en mesas de trading: al prefijar "Sector: {SECTOR}", se puede agregar el sentimiento por sector y construir indicadores de postura agregada de la comunidad.
- Filtrado de ruido en boletines de noticias: distingue titulares neutros de reacciones con opinión, útil para separar hechos de comentario en agregadores financieros.
- Análisis de reacción a anuncios macro (decisiones de tipos, datos de inflación): detecta si la comunidad interpreta la noticia como alcista o bajista a partir del tono del autor.
- Investigación de mercado conductual: permite estudiar la relación entre la postura expresada en X y movimientos de precio posteriores, con cortes temporales limpios.
- Despliegue en portátiles Apple Silicon para prototipado: el modelo carga en 0,160 s en FP16 y 0,171 s en INT8, lo que facilita iteración local sin GPU dedicada.
- Moderación y curación de datasets financieros: sirve como etiquetador auxiliar para construir corpus de sentimiento con una rúbrica explícita y reproducible.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto heldout_stance_v3 y pruebas asociadas:

| Modelo | Motor | heldout Acc / F1 | temporal_ood Acc | hard_disagreement Acc | live_xapi_anon Acc | gold_stance_72 Acc / F1 | Titular pos/neg Acc | Gate conductual |
|---|---|---|---|---|---|---|---|---|
| d1-omni-600M (mlx_8bit+adapter) | MLX 8-bit | 0,4875 / 0,4846 | 0,5400 | 0,3825 | 0,5541 | 0,7222 / 0,6822 | 0,2500 / 0,3333 | — |
| jhu-clsp/ettin-encoder-32m | Colab BF16 | 0,5972 / 0,5964 | 0,6067 | 0,5850 | 0,5924 | 0,8194 / 0,8073 | 0,5833 / 0,5000 | 11/13 |
| jhu-clsp/ettin-encoder-68m | Colab BF16 | 0,6258 / 0,6238 | 0,6267 | 0,6350 | 0,5987 | 0,8333 / 0,8313 | 0,7500 / 0,6667 | 11/13 |
| answerdotai/ModernBERT-base (sin refinar) | Colab BF16 | 0,6448 / 0,6423 | 0,6583 | 0,6350 | 0,6178 | 0,8750 / 0,8737 | 0,7500 / 0,7500 | 11/13 |
| Marauder-Sentiment-Decision-v1 | MLX FP16 | 0,6863 / 0,6740 | 0,7100 | 0,6675 | 0,6433 | 0,9583 / 0,9582 | 1,0000 / 1,0000 | 13/13 |
| Marauder-Sentiment-Decision-v1 | MLX INT8 | 0,6897 / 0,6783 | 0,7150 | 0,6700 | 0,6433 | 0,9583 / 0,9582 | 1,0000 / 1,0000 | 13/13 |

Rendimiento en Apple M5 Pro (64 GB):

| Runtime / precisión | Carga (s) | Throughput heldout | Lote real b=18 | Lote real b=128 | Posts cortos (n=600) | Paridad vs PyTorch (máx. Δprob) |
|---|---|---|---|---|---|---|
| d1-omni-600M (mlx_8bit+adapter) | 0,251 | 95,0 posts/s | 230,34 ms | 1.301,40 ms | — | línea base |
| PyTorch MPS FP16 | 0,239 | 131,9 posts/s | 121,24 ms | 915,16 ms | — | referencia |
| MLX FP16 nativo (mx.compile) | 0,160 | 581,8 posts/s | 71,64 ms | 291,65 ms | 1.430,8 posts/s (13,08 ms b18) | 0,000246 |
| MLX INT8 nativo (mx.compile) | 0,171 | 557,2 posts/s | 74,46 ms | 310,53 ms | 1.475,3 posts/s (13,22 ms b18) | 0,002647 (agr. 1,000 vs FP16) |

## Requisitos de hardware

- VRAM estimada: el modelo completo en FP16 ocupa aproximadamente 0,3 GB (149,6 M de parámetros); en INT8, unos 0,15 GB. El repositorio pesa 0,6 GB.
- GPU recomendadas: Apple Silicon (M5 Pro validado en la model card) para el runtime MLX; para PyTorch, cualquier GPU con al menos 1 GB de memoria libre basta, incluidas RTX 3060, RTX 4090, A100 y H100.
- Cabe holgadamente en GPU de consumo; incluso en CPU es viable por su tamaño reducido.
- Opciones de despliegue: MLX nativo con mx.compile (recomendado en Apple Silicon), transformers con PyTorch (MPS/CUDA/CPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 581,8 posts/s en FP16 y 557,2 posts/s en INT8 sobre M5 Pro; 71,64 ms por lote de 18 posts en FP16; paridad numérica con PyTorch de 0,000246 de diferencia máxima de probabilidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | heldout Acc / F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marauder-Sentiment-Decision-v1 | 149,6 M | 256 | 0,6863 / 0,6740 (FP16) | apache-2.0 | Hugging Face |
| answerdotai/ModernBERT-base (sin refinar) | ~149 M | 8192 (arquitectura base) | 0,6448 / 0,6423 | apache-2.0 | Hugging Face |
| jhu-clsp/ettin-encoder-68m | 68 M | no disponible | 0,6258 / 0,6238 | no disponible | Hugging Face |
| jhu-clsp/ettin-encoder-32m | 32 M | no disponible | 0,5972 / 0,5964 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado en otros idiomas, por lo que su uso en castellano u otras lenguas no está respaldado.
- Ventana de contexto de 256 tokens: posts más largos se truncan y pueden perder la señal de postura.
- Dominio restringido a finanzas y a X: el rendimiento en otros foros, prensa formal u otros sectores no está validado.
- Riesgo de alucinación de etiqueta: al ser un clasificador, puede asignar postura a textos ambiguos o sarcásticos; la accuracy global en heldout es 0,6863, lejos de la perfección.
- Sesgo de origen en los datos: entrenado sobre posts históricos de X y adjudicaciones de un modelo profesor, hereda los sesgos de esa fuente y del profesor.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre el cumplimiento de las políticas de la API de X.
- No dispone de tool calling, agentes ni multimodalidad; no debe emplearse para tareas generativas.
- El calibrado de temperatura (T = 0,947526) es específico del conjunto de calibración; puede requerir recalibración en dominios distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/Marauder-Sentiment-Decision-v1
- Modelo profesor BSD-1.0-Flash: https://huggingface.co/balllvin/BS-D-1.0-Flash
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Comparativa ettin-encoder-32m: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Comparativa ettin-encoder-68m: https://huggingface.co/jhu-clsp/ettin-encoder-68m
