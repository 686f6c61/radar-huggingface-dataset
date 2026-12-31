# JackHsieh/standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best

## Resumen

El modelo `standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best` es un ajuste fino por continuación de preentrenamiento (continue pre-training, CPT) de `Qwen/Qwen3-4B-Base`, publicado por JackHsieh como parte del estudio de investigación TRIP (Thoughtful Prediction for Data-Efficient Pretraining). Se ha entrenado sobre una ventana de 40 millones de tokens del dominio stat.ML procedente del conjunto arXiv, con un 10 % de documentos de replay de DCLM para mitigar el olvido catastrófico.

El modelo cumple la función de referencia (baseline) en el estudio: representa el CPT estándar, sin predicción aumentada por pensamiento. Su relevancia radica en servir de punto de comparación reproducible para evaluar técnicas de preentrenamiento eficiente en datos, y en ofrecer un checkpoint Qwen3 de 4.022.468.096 parámetros ya adaptado al dominio de estadística y aprendizaje automático.

La arquitectura subyacente es la de Qwen3-4B-Base (transformer denso) con pesos en safetensors, licencia Apache 2.0 y tamaño de repositorio de 16,1 GB. Todos los detalles hiperparamétricos del ajuste están documentados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Base), sin innovaciones adicionales declaradas |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (usada en entrenamiento; el modelo base Qwen3-4B-Base soporta ventanas mayores) |
| Tipos de cuantizacion | no disponible (solo safetensors en bfloat16/float32 según repo) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Base`, un transformer denso de 4.022.468.096 parámetros. El ajuste consiste en un CPT estándar (sin etiquetas think en el objetivo de entrenamiento) sobre `train[:9728]` de `JackHsieh/statML-arxiv.train-160M.test-20M`, una ventana de 40 millones de tokens de artículos arXiv de stat.ML, mezclada con un 10 % de documentos de replay de `JackHsieh/dclm-replay.32B-tokens`.

Los hiperparámetros reportados son: learning rate 3e-6, 2 épocas (676 pasos), AdamW (β = 0,9 / 0,95; ε = 1e-8; weight decay 0,01), schedule coseno con 5 % de warmup, gradient clipping 1,0, batch size de 32 documentos, longitud de secuencia 4.096 y seed 0. La selección de learning rate, proporción de replay y épocas se realizó sobre la NLL de validación (Apéndice A.6 del paper). El resultado de validación es NLL 1,2388 nats por token. El run de entrenamiento está disponible en W&B con el identificador `qmnvlea6`.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen3-4B-Base tras el CPT.
- Especialización de dominio en estadística y aprendizaje automático (stat.ML) gracias al corpus de artículos arXiv utilizado.
- Conversación multi-turno y uso con pipelines `text-generation` (tag `conversational`).
- Compatible con inferencia por `text-generation-inference` y endpoints de Hugging Face (`endpoints_compatible`).
- Ajuste relativamente ligero sobre el modelo base, por lo que conserva las capacidades generales de Qwen3-4B-Base en razonamiento y generación de código, aunque no se han publicado evaluaciones específicas de estas habilidades en la model card.
- No se declara soporte explícito de tool calling, function calling, agentes, visión o audio en la información disponible.

## Casos de uso

- Generación de resúmenes de artículos de estadística y machine learning: el CPT sobre stat.ML arXiv mejora la familiaridad con terminología, notación y estructura de papers en este dominio.
- Escritura asistida de pasajes técnicos en prosa estadística (derivaciones de estimadores, definiciones de modelos probabilísticos), usando el modelo como base afinada para lenguaje de dominio.
- Completado de secciones de metodología o experimentos en manuscritos, con NLL de validación de 1,2388 nats por token como referencia de calidad de modelado.
- Construcción de pipelines de investigación reproducibles: el modelo actúa como baseline en comparativas de CPT eficiente en datos, según la metodología del paper TRIP.
- Experimentos académicos sobre olvido catastrófico: el checkpoint sirve como punto de referencia frente a variantes del mismo estudio con objetivos alternativos.
- Servido en producción ligera de inferencia: 4.022 millones de parámetros y formato safetensors estándar lo hacen adecuado para despliegues con TGI o transformers, con una ventana de 4.096 tokens suficiente para documentos técnicos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la métrica interna de validación: NLL de 1,2388 nats por token sobre el split de validación de stat.ML-arxiv.

| Metrica | Valor |
|---|---|
| Validation NLL (stat.ML arXiv) | 1,2388 nats/token |
| Benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 8 GB para los 4.022 parámetros, más overhead de KV cache (ventana 4.096).
- GPU recomendadas: A100 40/80 GB, H100 o equivalentes para serving de mayor batch; RTX 4090 (24 GB) suficiente para inferencia en precisión nativa con lotes moderados.
- Consumibles: encaja en GPUs de consumo con 12 GB o más si se cuantiza (aunque el repo no publica cuantizaciones GGUF/AWQ/GPTQ listas).
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag declarado) y endpoints de Hugging Face (`endpoints_compatible`). Para llama.cpp u Ollama habría que generar la cuantización GGUF por cuenta del usuario.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best | 4.022.468.096 | 4.096 en entrenamiento | stat.ML arXiv | apache-2.0 | Hugging Face (296 descargas) |
| Qwen/Qwen3-4B-Base (modelo base) | ~4B | mayor que 4.096 | General / inglés y multilingüe | apache-2.0 | Hugging Face, ampliamente desplegado |
| Variantes TRIP del mismo estudio | 4B (misma base) | 4.096 | stat.ML arXiv | apache-2.0 | Repositorio del autor (no listadas en la ficha) |

Rendimiento comparativo: no disponible. La comparativa con variantes TRIP corresponde al paper arXiv:2612.05253 (§5.1), pero la ficha no proporciona cifras concretas.

## Limitaciones y advertencias

- Modelo afinado solo para inglés (`language: en`); el rendimiento multilingüe no está garantizado tras el CPT.
- La ventana usada durante el CPT es de 4.096 tokens; documentos más largos quedan truncados salvo que se amplíe en la configuración de inferencia.
- El CPT puede inducir olvido de capacidades generales del modelo base; no hay evaluaciones públicas en la model card que lo cuantifiquen.
- Es un checkpoint de investigación (baseline del paper TRIP) con 0 likes y 296 descargas: no existe validación comunitaria ni soporte del autor declarado.
- No se han publicado evaluaciones de tool calling, agentes o razonamiento multi-paso para esta versión.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-4B-Base el usuario debe cumplir también las condiciones del modelo base.
- Riesgo de alucinación estándar de modelos de 4B finetuneados en un dominio específico: no se ha medido formalmente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Paper TRIP: https://arxiv.org/abs/2612.05253
- Dataset de entrenamiento stat.ML arXiv: https://huggingface.co/datasets/JackHsieh/statML-arxiv.train-160M.test-20M
- Dataset de replay DCLM: https://huggingface.co/datasets/JackHsieh/dclm-replay.32B-tokens
- Run de W&B: https://wandb.ai/latent-thoughts/prestar/runs/qmnvlea6
