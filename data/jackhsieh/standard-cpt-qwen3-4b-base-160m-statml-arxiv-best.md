# JackHsieh/standard-CPT.Qwen3-4B-Base.160M.statML-arxiv.best

## Resumen

standard-CPT.Qwen3-4B-Base.160M.statML-arxiv.best es un modelo de lenguaje de 4.022 millones de parametros resultado de un continued pre-training (CPT) sobre Qwen/Qwen3-4B-Base, el checkpoint base de la familia Qwen3. Lo desarrolla el usuario JackHsieh dentro de una linea de experimentos etiquetada como "prestar", orientada a estudiar el efecto del pre-entrenamiento continuado con prediccion de siguiente token convencional (sin modo de razonamiento, "thoughtless") sobre dominios cientificos especializados.

El modelo se entrena sobre la totalidad del split de entrenamiento de un corpus de articulos de estadistica y machine learning de arXiv (160 millones de tokens, documentos de 4096 tokens) con un 10% de replay de DCLM para mitigar el olvido catastrofico. Este checkpoint corresponde a la mejor celda de un barrido de tasa de aprendizaje x replay, seleccionada por la perdida de validacion final sobre un split de test de 20 millones de tokens.

Es relevante como referencia metodologica: documenta de forma reproducible (run de Weights & Biases publico, hiperparametros completos, pesos en fp32) un protocolo de CPT de bajo coste (2704 pasos, 4x H100) sobre un modelo base moderno de 4B. No es un modelo de proposito general ni un instructivo: es un artefacto de investigacion para estudiar adaptacion de dominio y olvido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), derivada de Qwen/Qwen3-4B-Base |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (documentos de entrenamiento de 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32 sin casting) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (copia maestra fp32) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B-Base, un transformer decoder-only denso de 4.022 millones de parametros. El CPT no introduce cambios estructurales: se parte de los pesos del base y se continua el pre-entrenamiento con prediccion de siguiente token estandar, sin etiquetas de razonamiento ni fases de RLHF o DPO. El entrenamiento usa FSDP2 con full-shard, pesos maestros en fp32, computo en bf16 y FlashAttention-2 sobre 4 GPU H100.

Los datos combinan el split de entrenamiento completo de `JackHsieh/statML-arxiv-iid-160M-20M` (160 millones de tokens de articulos de estadistica y ML de arXiv, ventanas i.i.d. de 4096 tokens) con un 10% de replay de `JackHsieh/dclm-replay.seq-4096.tokens-32B`, con reordenacion del corpus principal en cada epoca. La optimizacion emplea AdamW con lr 1e-5, betas 0.9/0.95, eps 1e-8, weight decay 0.01, schedule coseno con 5% de warmup hasta 0, grad clip 1.0, batch de 32 documentos, 2 epocas (2704 pasos) y semilla 0. La perdida de validacion final es de 1.23369 nats/token sobre el split de test de 20 millones de tokens (1.23371 en la celda del barrido).

## Capacidades

- Generacion de texto autoregresiva con prediccion de siguiente token convencional; no dispone de modo de razonamiento ni de etiquetas think, ya que el entrenamiento es explicitamente "thoughtless".
- Modelado de lenguaje especializado en literatura de estadistica y machine learning (arXiv), con vocabulario y distribuciones adaptadas a ese dominio.
- Continuacion y modelado de documentos tecnicos largos de hasta 4096 tokens, el tamano de ventana usado en entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el corpus de entrenamiento es presumiblemente en ingles, pero no se declara cobertura de idiomas.
- No dispone de vision ni audio.
- Al ser un modelo base (no instruct), no esta alineado para seguir instrucciones ni para conversacion.

## Casos de uso

- Investigacion sobre continued pre-training: sirve como punto de partida reproducible para estudiar adaptacion de dominio y olvido catastrofico, dado que el run de W&B y los hiperparametros estan publicados.
- Baseline de perplexity en dominios cientificos: permite medir la perdida de un modelo de 4B sobre texto de estadistica y ML de arXiv y comparar variantes de CPT (tasas de aprendizaje, proporciones de replay).
- Filtrado y puntuacion de corpus cientificos: usar la log-probabilidad por token para priorizar documentos de arXiv afines al dominio estadistico en pipelines de curacion de datos.
- Deteccion de texto anomalo o fuera de distribucion en articulos tecnicos, comparando la perplexity del modelo frente a la de un base generalista.
- Generacion de borradores de texto tecnico en estilo arXiv cuando se necesita un modelo pequeno y de licencia permisiva, aceptando que no sigue instrucciones.
- Ablaciones de receta de entrenamiento: el checkpoint es la mejor celda de un barrido lr x replay, util para contrastar el efecto de cada hiperparametro en la perdida final.
- Fine-tuning posterior supervisado: al ser un base adaptado al dominio, es un punto de partida razonable para SFT en tareas de estadistica o ML, con menor coste que partir de un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion final:

| Metrica | Valor |
|---|---|
| Val loss (split de test de 20M tokens, ultimo paso) | 1.23369 nats/token |
| Val loss (celda del barrido) | 1.23371 nats/token |
| Pasos de entrenamiento | 2704 (2 epocas) |
| Hardware de entrenamiento | 4x H100 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 16 GB solo para pesos, mas activaciones y cache KV; en bf16/fp16, unos 8 GB para pesos.
- GPU recomendadas para entrenamiento o inferencia a escala: H100 o A100 (el entrenamiento se hizo en 4x H100).
- En GPU de consumo: un modelo denso de 4B en bf16 cabe en tarjetas de 12-16 GB (RTX 4070 Ti Super, RTX 4080, RTX 4090); en fp32 requiere 24 GB o mas (RTX 3090/4090).
- Opciones de despliegue: vLLM o TGI para servir en bf16; llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque el repositorio solo publica safetensors en fp32.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| standard-CPT.Qwen3-4B-Base.160M.statML-arxiv.best | 4.022 M | no disponible (4096 en entrenamiento) | CPT de dominio sobre 160M tokens + 10% replay | Apache 2.0 | Hugging Face (51 descargas) |
| Qwen/Qwen3-4B-Base | 4.022 M | no disponible en esta ficha | Pre-entrenamiento generalista de Qwen3 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (instruct) | 4.022 M | no disponible en esta ficha | Base + post-entrenamiento con razonamiento | Apache 2.0 | Hugging Face |

La comparacion con otros modelos CPT de dominio no esta disponible en la informacion proporcionada. Frente a Qwen3-4B-Base, la diferencia es la especializacion en texto de estadistica y ML de arXiv y la ausencia de capacidades de instruccion o razonamiento.

## Limitaciones y advertencias

- No es un modelo instructivo: no sigue instrucciones, no mantiene conversaciones y no esta alineado con preferencias humanas.
- Riesgo alto de alucinacion en generacion abierta, propio de un modelo base sin post-entrenamiento.
- Sesgos conocidos: no documentados; el corpus de arXiv de estadistica y ML puede sobrerrepresentar ciertas subareas, estilos de escritura y autores.
- Limitacion de idioma: no se declara cobertura multilingue; el dominio de entrenamiento es literatura cientifica en ingles.
- Contexto: el entrenamiento usa ventanas de 4096 tokens; no se documenta la longitud de contexto efectiva tras el CPT.
- Entrenamiento corto (2704 pasos, 2 epocas sobre 160M tokens) con lr bajo: la adaptacion es moderada y puede no superar a un base generalista en tareas fuera del dominio estadistico.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo hereda las condiciones del base Qwen3-4B-Base; conviene verificar la licencia del base antes de un despliegue en produccion.
- Pesos publicados en fp32 (16,1 GB de repositorio): el despliegue requiere conversion a bf16 o cuantizacion para ser eficiente.
- Uso previsto de investigacion: no hay garantias de calidad para produccion ni evaluaciones de seguridad publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/standard-CPT.Qwen3-4B-Base.160M.statML-arxiv.best
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de dominio: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de entrenamiento en Weights & Biases: https://wandb.ai/latent-thoughts/prestar/runs/r9m9qb4u
