# glossia/Rambley-V3-50M

## Resumen

Rambley-V3-50M es un modelo de lenguaje de ~49,7 millones de parámetros desarrollado por el usuario glossia y publicado en Hugging Face bajo licencia CC-BY-SA-4.0. Se trata de un modelo base (no instruido) preentrenado desde cero sobre una mezcla de aproximadamente 36 000 millones de tokens de datos web filtrados, matemáticas y datos de elicitación de aprendizaje en contexto. No incorpora, según el autor, datos sintéticos generados por LLM en el corpus final, salvo posible contaminación de las fuentes originales.

El modelo es relevante como experimento de arquitectura: combina atención con ventana deslizante (SWA) de 128 tokens, atención GQA, virtual head attention, gated attention por cabeza, attention sinks aprendidos, embeddings posicionales HoPE, hyperconnections de identidad y un esquema de preentrenamiento a nivel de parche durante el 60 % del presupuesto de tokens. Todo ello con una longitud de contexto nativa de 2048 tokens y entrenamiento en BF16.

No obstante, el propio autor expresa insatisfacción con los resultados, y los benchmarks publicados sitúan al modelo por debajo de modelos de tamaño comparable en tareas de razonamiento y comprensión. Es un modelo de investigación, útil para estudiar arquitecturas alternativas a pequeña escala, no para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con SWA (ventana 128), GQA, virtual head attention, gated attention por cabeza, attention sinks aprendidos, HoPE, hyperconnections de identidad |
| Parametros totales | 49 718 600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens nativos |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con una pila de capas que alterna patrones de atención SWA:SWA:GQA, con la última capa forzada a GQA. La ventana deslizante es de 128 tokens. Incorpora virtual head attention con 16 cabezas de consulta "falsas" y 8 físicas (Ding et al., 2026), gated attention por cabeza en lugar de por elemento (Qiu et al., 2025), attention sinks aprendidos en cada cabeza (OpenAI, 2026; LLM-Core Xiaomi, 2026) y embeddings posicionales HoPE tanto en capas SWA como GQA (Chen et al., 2024). Los MLP son SwiGLU. Se añaden hyperconnections de identidad.

El entrenamiento se realizó en BF16 nativo (el autor descarta FP8 por sobrecarga de rendimiento) sobre ~36 000 millones de tokens. El 60 % del presupuesto de tokens se dedicó a preentrenamiento a nivel de parche (Shao et al., 2025; Peng et al., 2026). Los optimizadores son Muon con LR 0,02 para matrices con restricciones de norma Hyperball (Wen et al., 2026) y AdamW con LR 0,002 para embeddings, vectores y normas, sin weight decay ni Hyperball. El scheduler es AIR (Yu et al., 2026). Los datos provienen de dclm-edu, libretexts_filtered, youtube_filtered, UltraData-Math, ClimbMix (solo clústeres 2, 6, 12 y 15, excluyendo matemáticas y la mayor parte de STEM), TxT360-v2 y picl-text. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva básica a partir de contexto de hasta 2048 tokens.
- Razonamiento de sentido común limitado (HellaSwag acc_norm 0,3359; PIQA acc_norm 0,6366).
- Resolución de preguntas de opción múltiple de nivel elemental (ARC-Easy acc_norm 0,4436; ARC-Challenge acc_norm 0,2423).
- Capacidad muy limitada de recuperación en contexto largo: en babilong a 0k obtiene 0,4864 de accuracy media, pero cae a 0,1235 a 2k y a 0,0258 a 8k.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles; no se especifican idiomas.
- No es un modelo instruido: no sigue instrucciones de forma fiable sin ajuste adicional.

## Casos de uso

- Investigación de arquitecturas eficientes: el modelo sirve como banco de pruebas para evaluar virtual head attention, gated attention por cabeza, attention sinks y HoPE en un transformer de ~50M, comparando con variantes ablacionadas.
- Estudio de preentrenamiento a nivel de parche: permite analizar el efecto de dedicar el 60 % del presupuesto de tokens a esta técnica frente a preentrenamiento token a token.
- Experimentos con optimizadores Muon + Hyperball y scheduler AIR: útil para reproducir y medir estabilidad de entrenamiento en modelos pequeños.
- Generación de texto de dominio general a pequeña escala: puede emplearse en demos locales de completado de texto donde la calidad no sea crítica y el coste computacional sea mínimo.
- Fine-tuning educativo: su tamaño (~50M) permite ajustarlo en una sola GPU consumer para tareas concretas (clasificación, completado de dominio) y estudiar el efecto de la licencia CC-BY-SA.
- Evaluación de degradación en contexto largo: los resultados de babilong a 0k, 2k y 8k lo convierten en un caso de estudio sobre cómo decae el rendimiento al superar la ventana nativa.
- Baseline en pipelines de investigación de scaling laws: al ser reproducible con código y datos públicos, sirve como referencia de un modelo de 50M entrenado con ~36B tokens.

## Benchmarks y rendimiento

| Tarea | Version | n-shot | Metrica | Valor | Stderr |
|---|---|---|---|---|---|
| arc_challenge | 1 | 0 | acc | 0,2116 | ±0,0119 |
| arc_challenge | 1 | 0 | acc_norm | 0,2423 | ±0,0125 |
| arc_easy | 1 | 0 | acc | 0,4949 | ±0,0103 |
| arc_easy | 1 | 0 | acc_norm | 0,4436 | ±0,0102 |
| hellaswag | 1 | 0 | acc | 0,3021 | ±0,0046 |
| hellaswag | 1 | 0 | acc_norm | 0,3359 | ±0,0047 |
| piqa | 1 | 0 | acc | 0,6496 | ±0,0111 |
| piqa | 1 | 0 | acc_norm | 0,6366 | ±0,0112 |

Resultados de contexto largo (babilong_longctx, 2-shot, acc):

| Longitud | Media | qa1 | qa2 | qa3 | qa4 | qa5 |
|---|---|---|---|---|---|---|
| 0k | 0,4864 | 0,4150 | 0,3153 | 0,1582 | 0,8929 | 0,6507 |
| 2k | 0,1235 | 0,0620 | 0,0871 | 0,1854 | 0,0641 | 0,2192 |
| 8k | 0,0258 | 0,0100 | 0,0320 | 0,0410 | 0,0150 | 0,0310 |

Otras metricas del autor: accuracy de continuación cruda 36,50 %; accuracy normalizada por longitud 36,40 %.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~100 MB para pesos (49,7M × 2 bytes), más overhead de activaciones y KV cache; en la práctica cabe en cualquier GPU con 1-2 GB libres.
- En cuantización de 8 bits: ~50 MB de pesos; en 4 bits: ~25 MB. No se publican ficheros GGUF, por lo que la cuantización requeriría conversión manual.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso CPU es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer y en dispositivos de borde.
- Opciones de despliegue: requiere `trust_remote_code=True` por el código custom (`rambley_v2`); compatible con transformers. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por tamaño, la inferencia es de milisegundos por token en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Rambley-V3-50M | 49,7M | 2048 | CC-BY-SA-4.0 | Arquitectura experimental; benchmarks débiles (HellaSwag acc_norm 0,3359) |
| Pythia-70M | 70M | 2048 | Apache-2.0 | Modelo base estándar de referencia para scaling; ampliamente evaluado |
| GPT-2 small | 124M | 1024 | MIT | Referencia histórica; mayor tamaño y contexto menor |
| SmolLM-135M | 135M | 2048 | Apache-2.0 | Entrenado con más tokens y mejores resultados en tareas de sentido común |

No se dispone de datos de benchmarks de los modelos comparados en la información proporcionada para establecer una comparación numérica directa; la tabla recoge solo parámetros, contexto y licencia.

## Limitaciones y advertencias

- Rendimiento bajo en benchmarks estándar: HellaSwag acc_norm 0,3359 y ARC-Challenge acc_norm 0,2423, por debajo de lo esperable en modelos de tamaño similar mejor entrenados.
- Degradación severa en contexto largo: la accuracy media en babilong cae de 0,4864 a 0k a 0,0258 a 8k, muy por debajo de la ventana nativa de 2048 tokens.
- No es un modelo instruido: no sigue instrucciones ni mantiene diálogos multi-turno de forma fiable.
- Riesgo alto de alucinación y de generación incoherente, coherente con su tamaño y con la insatisfacción declarada por el autor.
- Sesgos: no documentados, pero al entrenarse sobre web filtrada y datasets como dclm-edu y ClimbMix, es probable que herede sesgos de esas fuentes.
- Idiomas: no se especifican; no se garantiza soporte multilingüe.
- Licencia CC-BY-SA-4.0: permite uso comercial pero obliga a compartir obras derivadas bajo la misma licencia y a atribuir; revisar compatibilidad antes de integrar en productos propietarios.
- Requiere `trust_remote_code=True` por el código custom `rambley_v2`, lo que implica ejecutar código del autor.
- No apto para producción sin fine-tuning y evaluación exhaustiva.
- El autor advierte que no está satisfecho con el resultado; tratar los benchmarks como referencia de un experimento, no de un modelo listo para uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glossia/Rambley-V3-50M
- Código de preentrenamiento: https://cgit.allura.moe/fizz/lobotomy
- Mezcla de datos de entrenamiento: https://code.allura.moe/fizz/lobotomy/src/commit/6353a73f483823eee6db1750e6a3b2fdb57e53f0/libs/data/lobotomy/data/mixes/rambley_16k/pretrain_v2.txt
- Discord del autor: https://discord.gg/6acXmq3yx2
- Virtual Head Attention (Ding et al., 2026): https://arxiv.org/abs/2610.17959v1
- Headwise gated attention (Qiu et al., 2025): https://arxiv.org/abs/2505.06708v1
- Attention sinks (OpenAI, 2026): https://arxiv.org/abs/2508.10925
- Attention sinks (LLM-Core Xiaomi, 2026): https://arxiv.org/abs/2601.02780
- SWA (Qiao et al., 2026): https://arxiv.org/abs/2606.15378
- HoPE (Chen et al., 2024): http://arxiv.org/abs/2410.21216v2
- Hyperconnections de identidad (涮月亮的谪仙人, 2026): https://zhuanlan.zhihu.com/p/2010852389670908320
- Patch-level pretraining (Shao et al., 2025): https://arxiv.org/abs/2407.12665v3
- Patch-level pretraining (Peng et al., 2026): https://arxiv.org/abs/2605.06546
- Muon + Hyperball (Wen et al., 2026): https://arxiv.org/abs/2606.16899v1
- AIR LR scheduler (Yu et al., 2026): https://arxiv.org/abs/2610.40362
