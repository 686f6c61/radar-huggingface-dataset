# adrianrob/qwen3-500m-evon

## Resumen

Qwen3-500M (EVON) es un modelo de lenguaje de 522,3 millones de parámetros derivado de la familia Qwen3, publicado por el usuario adrianrob en Hugging Face. No se trata de un modelo nuevo entrenado desde cero con una arquitectura propia, sino de un checkpoint de Qwen3 preentrenado mediante EVON, un optimizador bayesiano aproximado implementado sobre Megatron-LM. El objetivo del experimento es demostrar que un optimizador de segundo orden con estimación de covarianza (EVON) puede igualar o superar ligeramente a AdamW en un régimen de entrenamiento controlado.

El modelo se entrenó durante 80 tokens por parámetro (aproximadamente 41,8 mil millones de tokens) sobre FineWeb-Edu 350BT con secuencias de 512 tokens y un schedule WSD con un 30 por ciento de decaimiento. El checkpoint incluye no solo los pesos, sino también el estado posterior completo de EVON en `optimizer.pt`, lo que permite realizar muestreo de la posterior y promediado bayesiano de modelos (BMA) en inferencia.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible para investigadores interesados en optimizadores bayesianos aplicados a modelos transformer a escala de 500M, y permite comparar directamente pesos medios frente a BMA calibrado sobre las mismas tareas de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), entrenado con Megatron-LM |
| Parámetros totales | 522.260.992 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint Megatron-LM), `optimizer.pt`, `training_state.json`, `rng_state_rank*.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuración pequeña (522,3M de parámetros) y se entrenó con la implementación `evon-megatron` del repositorio team-approx-bayes. El optimizador EVON (`evon_adam`) emplea un prior dividido con blanqueamiento (`evon_split_prior_whiten`), actualización de covarianza por lotes (`samebatch4+declrcov`), weight decay de 1.5e-8, tamaño efectivo de muestra de 4.0e10, tasa de aprendizaje de covarianza de 7.2e-4 y una inicialización de Hessiano de 2.5e-6.

El preentrenamiento se realizó sobre FineWeb-Edu 350BT con `total_batch_size=4096`, `sequence_length=512` y 80 tokens por parámetro. Se usó un schedule Warmup-Stable-Decay (WSD) con fracción de decaimiento del 30 por ciento. El checkpoint conserva el estado posterior bayesiano completo, lo que habilita el promediado bayesiano de modelos (BMA) mediante muestreo de la posterior con temperatura calibrada (`T* = 1.1229`) y 128 muestras.

## Capacidades

- Generación de texto autoregresiva propia de un modelo Qwen3 de 500M.
- Razonamiento básico y respuesta a preguntas de opción múltiple evaluadas en MARS-M.
- Evaluación de verosimilitud de secuencias (útil para scoring y ranking).
- Muestreo de la posterior bayesiana y BMA en inferencia gracias al estado de `optimizer.pt`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (tokenizer Cosmo2, idiomas no declarados).
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Investigación en optimizadores bayesianos: reproducir el entrenamiento EVON frente a AdamW sobre FineWeb-Edu y comparar curvas de pérdida y métricas posteriores.
- Evaluación de BMA en modelos pequeños: usar el estado de `optimizer.pt` para muestrear la posterior y medir la ganancia de calibración frente a los pesos medios.
- Baseline de referencia para modelos Qwen3 de 500M: punto de comparación controlado en experimentos de scaling o de ajuste fino.
- Scoring de texto y filtrado de datasets: calcular verosimilitudes por token para clasificar o filtrar contenido educativo.
- Destilación y experimentos de inicialización: partir de un checkpoint con pesos ya entrenados en un corpus educativo de calidad.
- Estudio de schedules WSD: analizar el efecto del decaimiento del 30 por ciento sobre la convergencia en modelos de 500M.

## Benchmarks y rendimiento

| Métrica | Pesos medios | EVON BMA@128 (T* = 1.1229) |
|---|---:|---:|
| FineWeb-Edu validation loss (T80) | 2.5388 | 2.5380 (-0.000781 nats) |
| MARS-M 8 tareas, two-shot macro accuracy | 52.46% | 52.44% (+0.50% vs 500M AdamW) |
| MARS-M 6 tareas, accuracy normalizada | 59.67% | 59.61% (+0.06% vs 500M AdamW) |
| MARS-M 8 tareas, NLL medio de elección | 4.0370 | 4.0348 (-0.0023 BMA; -0.1018 vs AdamW) |

La pérdida de validación registrada en 16 GPUs fue 2.5383; la evaluación BMA en 1 GPU reporta 2.5380.

## Requisitos de hardware

- VRAM estimada: el checkpoint en safetensors ocupa aproximadamente 1 GB en fp32 (522M parámetros); en bf16/fp16 alrededor de 1,05 GB. El repositorio completo (23,7 GB) incluye `optimizer.pt` con el estado de covarianza, que es el que domina el tamaño.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en precisión reducida; A100/H100 para reproducir el entrenamiento completo.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, incluso con margen para el contexto de 512 tokens.
- Opciones de despliegue: el checkpoint está en formato Megatron-LM, por lo que requiere conversión a Hugging Face Transformers para usar vLLM, TGI o llama.cpp. El BMA requiere cargar `optimizer.pt` y muestrear la posterior, lo que no está soportado por los motores de inferencia estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Qwen3-500M (EVON) | 522M | 512 | Apache 2.0 | Optimizador bayesiano, BMA disponible |
| Qwen3-0.6B | ~600M | 32k (típico en Qwen3) | Apache 2.0 | Modelo oficial de la familia, contexto mayor |
| SmolLM2-360M | 360M | 8k | Apache 2.0 | Alternativa pequeña de Hugging Face |
| Pythia-410M | 410M | 2k | Apache 2.0 | Baseline de investigación con checkpoints intermedios |

Los datos de rendimiento de los modelos comparables no están disponibles en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de 522M parámetros: capacidad de razonamiento y conocimiento factual muy limitada frente a modelos de mayor escala.
- Contexto de solo 512 tokens, insuficiente para conversaciones largas o documentos extensos.
- Idiomas soportados no declarados; el tokenizer Cosmo2 está orientado a inglés, por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinación elevado por el tamaño reducido y el corpus de preentrenamiento (FineWeb-Edu).
- No se han publicado evaluaciones de sesgo, toxicidad ni seguridad.
- El checkpoint está en formato Megatron-LM; requiere conversión para su uso con herramientas estándar de Hugging Face.
- El BMA requiere cargar el estado de covarianza de `optimizer.pt` (23,7 GB de repositorio) y no es compatible con motores de inferencia convencionales.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías de calidad para producción.
- Modelo de investigación sin descargas ni validación externa en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-500m-evon
- Repositorio del optimizador: https://github.com/team-approx-bayes/evon-megatron
- Tokenizer: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
