# adrianrob/qwen3-500m-muon

## Resumen

Qwen3-500M (Muon Polar Express) es un modelo de lenguaje de 522,3 millones de parámetros desarrollado por el usuario adrianrob, construido sobre la arquitectura Qwen3 y entrenado desde cero con el optimizador Muon (variante Polar Express) en lugar del habitual AdamW. El modelo se ha preentrenado durante 80 tokens por parámetro sobre el corpus FineWeb-Edu 350BT, lo que equivale a aproximadamente 41.800 millones de tokens de entrenamiento efectivos. Su interés reside en ser una reproducción a pequeña escala que permite comparar empíricamente el rendimiento de Muon frente a AdamW en un mismo presupuesto de cómputo.

El modelo se distribuye como checkpoint crudo de Megatron-LM (formato `llama-train`), no como un modelo listo para usar con `transformers`, e incluye el estado del optimizador y del entrenamiento. Está pensado para investigadores que quieran estudiar dinámicas de optimización, no para despliegue en producción. La licencia es Apache 2.0 y el tokenizador empleado es `HuggingFaceTB/cosmo2-tokenizer`.

La relevancia actual es metodológica: los resultados publicados en la model card muestran mejoras marginales pero consistentes de Muon frente a AdamW en tareas de dos disparos (two-shot) del benchmark MARS-M, con una reducción de la pérdida de elección media (NLL) de 0,1373 puntos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, implementación Megatron-LM) |
| Parámetros totales | 522.260.992 (522,3 M) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento); contexto nativo de Qwen3 no especificado en la información disponible |
| Tipos de cuantización | No disponible (solo se publican pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponible (tokenizador cosmo2, predominantemente inglés por FineWeb-Edu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint crudo Megatron-LM / `llama-train`), más `optimizer.pt`, `training_state.json`, `rng_state_rank*.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 densa (transformer decoder-only con atención causal estándar), implementada en el fork `evon-megatron` del proyecto `team-approx-bayes`. El entrenamiento se realizó con el optimizador Muon en su variante Polar Express (`muon_polar`), con un tamaño de batch total de 4096, learning rate de 0,005084, momentum de 0,9422 y weight decay de 0,075. Se entrenaron 80 tokens por parámetro (unas 41.800 millones de tokens) sobre FineWeb-Edu 350BT con longitud de secuencia de 512 y un schedule WSD (warmup-stable-decay) con fracción de decaimiento del 30%.

La innovación principal es el uso de Muon, un optimizador basado en ortogonalización de actualizaciones mediante iteración de Newton-Schulz (aquí en la aproximación Polar Express), que sustituye a AdamW en las matrices de pesos. El paquete incluye el estado completo del optimizador y del entrenamiento, lo que permite reanudar o analizar el proceso. No se menciona en la información disponible ninguna fase de RLHF, DPO o instrucción tuning: es un modelo exclusivamente preentrenado.

## Capacidades

- Modelo base de lenguaje: genera texto por continuación, sin ajuste de instrucciones ni formato conversacional.
- Capacidad de modelado de lenguaje medida en pérdida de validación sobre FineWeb-Edu (2,5308 a 80 TPP).
- Razonamiento de sentido común y conocimiento factual limitado evaluado vía MARS-M en modo two-shot (sin fine-tuning).
- Capacidades multilingües: no documentadas; el corpus FineWeb-Edu es mayoritariamente inglés.
- No incluye tool calling, function calling ni soporte de agentes.
- No incluye modo de razonamiento extendido ni etiquetas think.
- No soporta visión, audio ni modalidades adicionales.

## Casos de uso

- Investigación sobre optimizadores: comparar directamente Muon Polar Express frente a AdamW en un presupuesto controlado de 80 TPP, usando el checkpoint AdamW de referencia del mismo autor y los resultados MARS-M publicados.
- Reproducción de experimentos a escala: el estado del optimizador y del entrenamiento incluidos permiten reanudar el preentrenamiento o extenderlo a más tokens por parámetro con el mismo schedule WSD.
- Estudio de dinámicas de entrenamiento: analizar la evolución de pesos y actualizaciones ortogonalizadas gracias a los archivos `optimizer.pt` y `rng_state_rank*.json`.
- Base para fine-tuning de tareas concretas: al ser un modelo de 522 M con licencia Apache 2.0, sirve como punto de partida para ajuste supervisado en tareas de clasificación o generación restringida, siempre que se acepte su ventana de 512 tokens.
- Evaluación de benchmarks de dos disparos: el modelo está calibrado para evaluaciones tipo MARS-M, útil para replicar protocolos de evaluación con pocos ejemplos.
- Docencia y divulgación: ejemplo manejable (5,4 GB de repo) para explicar pipelines de Megatron-LM, tokenizadores y optimizadores modernos en cursos de entrenamiento de LLM.
- Ablaciones de tokenizador: al usar `cosmo2-tokenizer` sobre FineWeb-Edu, permite estudiar el efecto del vocabulario en modelos pequeños.

## Benchmarks y rendimiento

| Métrica | Valor | Comparación |
|---|---:|---|
| FineWeb-Edu validation loss (T80) | 2,5308 | No disponible frente a AdamW |
| MARS-M 8 tareas, two-shot macro accuracy | 52,41 % | +0,47 % vs 500M AdamW |
| MARS-M 6 tareas, normalized accuracy | 59,66 % | +0,12 % vs 500M AdamW |
| MARS-M 8 tareas, mean choice NLL | 3,9992 | −0,1373 vs 500M AdamW |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en fp16/bf16: aproximadamente 1,1 GB solo para pesos; en fp32, unos 2,1 GB.
- VRAM para reanudar entrenamiento: el repositorio ocupa 5,4 GB, incluyendo `optimizer.pt`; se requiere al menos una GPU con 16-24 GB para entrenar con batch razonable a 512 tokens.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB en adelante) basta para inferencia; para entrenamiento, A100 40/80 GB o H100 si se replica el batch de 4096.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4090 y similares para inferencia.
- Despliegue: al ser un checkpoint crudo de Megatron-LM, requiere conversión a formato `transformers` (Hugging Face) antes de usar vLLM, TGI o llama.cpp; no hay GGUF publicado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Qwen3-500M Muon (este) | 522 M | 512 (entrenamiento) | Apache 2.0 | Preentrenado con Muon, checkpoint Megatron crudo |
| Qwen3-0.6B (Alibaba) | ~600 M | 32.768 (nativo) | Apache 2.0 | Modelo oficial con post-entrenamiento e instrucciones |
| SmolLM2-360M (Hugging Face) | 360 M | 8.192 | Apache 2.0 | Preentrenado y ajustado, formato transformers listo |
| Pythia-410M (EleutherAI) | 410 M | 2.048 | Apache 2.0 | Suite de investigación con checkpoints intermedios |

No se dispone de comparaciones directas de rendimiento entre este modelo y las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente preentrenado: no sigue instrucciones, no mantiene formato conversacional y puede producir continuaciones incoherentes o repetitivas.
- Ventana de contexto efectiva de 512 tokens, muy inferior a la de modelos Qwen3 oficiales; no apto para documentos largos.
- Sesgos y alucinaciones: al entrenarse sobre FineWeb-Edu (texto educativo filtrado en inglés), hereda sesgos del corpus y puede generar afirmaciones factuales incorrectas con fluidez.
- Idiomas: no hay evidencia de capacidades multilingües; el uso en castellano no está validado.
- Formato de distribución: el checkpoint está en formato Megatron-LM crudo, lo que exige scripts de conversión antes de usarlo con `transformers`, vLLM o llama.cpp; no hay GGUF ni cuantizaciones publicadas.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K): no se puede evaluar su calidad general frente a modelos equivalentes.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de ajuste de instrucciones y de evaluaciones de seguridad desaconseja su uso directo en producción orientada a usuario final.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni informes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adrianrob/qwen3-500m-muon
- Repositorio de entrenamiento `evon-megatron`: https://github.com/team-approx-bayes/evon-megatron
- Tokenizador `HuggingFaceTB/cosmo2-tokenizer`: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
