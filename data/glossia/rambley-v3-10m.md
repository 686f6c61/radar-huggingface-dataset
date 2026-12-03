# glossia/Rambley-V3-10M

## Resumen

Rambley-V3-10M es un modelo de lenguaje de escala experimental (9.584.280 parámetros, aproximadamente 10M) desarrollado por el usuario glossia y publicado en Hugging Face bajo licencia CC-BY-SA-4.0. Se trata de un modelo base preentrenado desde cero sobre una mezcla de aproximadamente 36.000 millones de tokens compuesta por datos web filtrados, datos matemáticos y datos de elicitación de aprendizaje en contexto (in-context learning). El autor declara explícitamente que el modelo no está pensado para uso práctico y que su motivación fue explorar alternativas al post-entrenamiento; por tanto, debe considerarse un artefacto de investigación sobre arquitectura y entrenamiento a muy pequeña escala, no un modelo de producción.

Arquitectónicamente incorpora varias técnicas poco habituales en modelos de este tamaño: atención con cabezas de consulta virtuales, gating por cabeza, attention sinks aprendidos, un patrón de atención SWA:SWA:GQA con ventana deslizante de 128 tokens, embeddings posicionales HoPE, hyperconnections de identidad y preentrenamiento a nivel de parche durante el 60 % del presupuesto de tokens. La longitud de contexto nativa es de 2048 tokens y el entrenamiento se realizó nativamente en BF16.

Su relevancia actual es acotada y de carácter metodológico: sirve como banco de pruebas reproducible de decisiones arquitectónicas y de optimización (Muon con restricciones de norma Hyperball, AdamW para embeddings y vectores, scheduler AIR) en un régimen de cómputo mínimo. Con 29 descargas y 2 likes en el momento de la consulta, su adopción es marginal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con SwiGLU, Virtual Head Attention (12 cabezas de consulta falsas y 6 físicas), gating por cabeza, attention sinks aprendidos, patrón SWA:SWA:GQA, HoPE, identity hyperconnections y preentrenamiento a nivel de parche |
| Parametros totales | 9.584.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens nativos; ventana deslizante de 128 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con MLPs SwiGLU, entrenado nativamente en BF16. La atención combina Virtual Head Attention con 12 cabezas de consulta falsas y 6 físicas (Ding et al., 2026), gating por cabeza en lugar de por elemento (Qiu et al., 2025) y attention sinks aprendidos en cada cabeza (OpenAI, 2026; LLM-Core Xiaomi, 2026). El patrón de atención es SWA:SWA:GQA, con la última capa forzada a GQA y una ventana deslizante de 128 tokens (Qiao et al., 2026). Los embeddings posicionales son HoPE, aplicados tanto en capas SWA como GQA (Chen et al., 2024), y se emplean identity hyperconnections. El 60 % del presupuesto de tokens de preentrenamiento se realizó a nivel de parche (Shao et al., 2025; Peng et al., 2026).

El corpus de preentrenamiento suma aproximadamente 36.000 millones de tokens y combina HuggingFaceTB/dclm-edu, common-pile/libretexts_filtered, common-pile/youtube_filtered, OpenBMB/UltraData-Math, gvlassis/ClimbMix, IFM/TxT360-v2 y glossia/picl-text. De ClimbMix solo se usaron los clústeres 2, 6, 12 y 15, excluyendo el clúster de matemáticas y la mayor parte de los de STEM; de TxT360-v2 solo se empleó el subconjunto `web-high-nltk-qa`. El autor afirma que, hasta donde sabe, no se introdujo datos sintéticos generados por LLM en el corpus final, salvo posible contaminación procedente de los propios datasets fuente. La optimización usa Muon con LR 0.02 para matrices con restricciones de norma Hyperball (Wen et al., 2026), AdamW con LR 0.002 para embeddings, vectores y normas sin weight decay ni Hyperball, y el scheduler AIR (Yu et al., 2026). No se documenta RLHF, DPO ni ninguna fase de post-entrenamiento.

## Capacidades

- Generación de texto autoregresiva a partir de un prompt, con contexto nativo de 2048 tokens.
- Razonamiento y conocimiento factual muy limitados: los resultados en ARC, HellaSwag y PIQA están próximos o por debajo del azar en varias métricas.
- Capacidad matemática reducida: el corpus de preentrenamiento excluye el clúster de matemáticas de ClimbMix y solo incluye UltraData-Math como fuente específica.
- Aprendizaje en contexto: parte del corpus (glossia/picl-text) está diseñado para elicitar comportamiento de in-context learning, aunque no se documenta su eficacia.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se declara lista de idiomas.
- Capacidades especiales: no dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre arquitecturas de atención: el modelo permite reproducir y ablacionar Virtual Head Attention, gating por cabeza, attention sinks y el patrón SWA:SWA:GQA en un régimen de cómputo mínimo, comparando variantes sobre el mismo corpus.
- Estudio de embeddings posicionales: sirve para evaluar HoPE frente a alternativas en capas SWA y GQA con contexto de 2048 tokens y ventana deslizante de 128.
- Experimentación con optimizadores: al combinar Muon con Hyperball y AdamW con scheduler AIR, es un banco de pruebas para analizar estabilidad y curvas de pérdida en modelos de ~10M.
- Validación de preentrenamiento a nivel de parche: permite medir el efecto de dedicar el 60 % de los tokens a este régimen frente a tokenización convencional.
- Docencia y divulgación: un modelo de 9,58M parámetros es adecuado para explicar el pipeline completo de preentrenamiento (datos, tokenizador, optimizador, evaluación) sin necesidad de infraestructura de GPU de datacenter.
- Pruebas de infraestructura de inferencia: útil para validar pipelines con `custom_code`, carga de safetensors y evaluación con harness en entornos de CI antes de escalar a modelos mayores.
- Reproducción de mezclas de datos: la receta documentada (dclm-edu, libretexts, youtube, UltraData-Math, subconjuntos concretos de ClimbMix y TxT360-v2) permite replicar experimentos de composición de corpus.

## Benchmarks y rendimiento

Resultados publicados por el autor (0-shot, sin filtro):

| Tarea | Métrica | Valor | Stderr |
|---|---|---|---|
| arc_challenge | acc | 0.1613 | ± 0.0107 |
| arc_challenge | acc_norm | 0.2210 | ± 0.0121 |
| arc_easy | acc | 0.3872 | ± 0.0100 |
| arc_easy | acc_norm | 0.3641 | ± 0.0099 |
| hellaswag | acc | 0.2697 | ± 0.0044 |
| hellaswag | acc_norm | 0.2767 | ± 0.0045 |
| piqa | acc | 0.5751 | ± 0.0115 |
| piqa | acc_norm | 0.5724 | ± 0.0115 |

Evaluación adicional del autor:

| Métrica | Valor |
|---|---|
| Raw continuation accuracy | 32,30 % |
| Length-normalized accuracy | 32,20 % |
| Primary (acc_norm) | 32,20 % |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (9,58M parámetros equivalen a unos 19 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer, iGPU e incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte BF16 o FP16 (RTX 2060 o superior, series RTX 30/40, A100, H100); el modelo no requiere aceleradores de datacenter.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en dispositivos de borde.
- Opciones de despliegue: al usar `custom_code` y una arquitectura no estándar, la carga requiere `trust_remote_code=True` con `transformers`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y es probable que estos motores no soporten la arquitectura sin adaptaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| glossia/Rambley-V3-10M | 9.584.280 | 2048 | CC-BY-SA-4.0 | Hugging Face, `custom_code` | Modelo base experimental, sin post-entrenamiento |
| Modelos tipo GPT-2 small | ~124M | 1024 | MIT (según variante) | Amplia | No se dispone de comparación de rendimiento con Rambley en la información proporcionada |
| Modelos tipo Pythia-14M | ~14M | 2048 | Apache-2.0 | Amplia | No se dispone de comparación de rendimiento en la información proporcionada |
| Modelos tipo TinyLlama | ~1,1B | 2048 | Apache-2.0 | Amplia | Categoría de tamaño distinta; comparación no disponible |

No se dispone de datos de benchmarks comparativos con estos modelos en la información proporcionada; la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El propio autor indica que el modelo "no es realmente útil para nada" y que fue un experimento para despejarse del post-entrenamiento; no debe emplearse en producción.
- Rendimiento cercano al azar en varias tareas: HellaSwag acc_norm 0,2767 y ARC-Challenge acc_norm 0,2210, lo que refleja ausencia de conocimiento factual fiable.
- Riesgo elevado de alucinación y de continuaciones incoherentes, dado que no ha recibido alineación, RLHF ni DPO.
- Contexto nativo limitado a 2048 tokens, con ventana deslizante de 128 tokens, lo que restringe tareas de contexto largo.
- Idiomas soportados no documentados; no hay garantía de comportamiento correcto en castellano ni en ningún otro idioma.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero impone atribución y compartir obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- El repo tiene un tamaño de 0,0 GB y requiere `custom_code`; la carga exige `trust_remote_code=True`, lo que implica ejecutar código del autor.
- No se documentan tipos de cuantización ni compatibilidad con motores de inferencia estándar.
- Posible contaminación de los datasets fuente, según admite el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glossia/Rambley-V3-10M
- Código de preentrenamiento: https://code.allura.moe/fizz/lobotomy
- Discord del autor: https://discord.gg/6acXmq3yx2
- Virtual Head Attention (Ding et al., 2026): https://arxiv.org/abs/2610.17959v1
- Headwise gated attention (Qiu et al., 2025): https://arxiv.org/abs/2505.06708v1
- Attention sinks (OpenAI, 2026): https://arxiv.org/abs/2508.10925
- Attention sinks (LLM-Core Xiaomi, 2026): https://arxiv.org/abs/2601.02780
- Sliding window attention (Qiao et al., 2026): https://arxiv.org/abs/2606.15378
- HoPE positional embeddings (Chen et al., 2024): http://arxiv.org/abs/2410.21216v2
- Identity Hyperconnections (涮月亮的谪仙人, 2026): https://zhuanlan.zhihu.com/p/2010852389670908320
- Patch-level pretraining (Shao et al., 2025): https://arxiv.org/abs/2407.12665v3
- Patch-level pretraining (Peng et al., 2026): https://arxiv.org/abs/2605.06546
- Muon con Hyperball (Wen et al., 2026): https://arxiv.org/abs/2606.16899v1
- AIR LR scheduler (Yu et al., 2026): https://arxiv.org/abs/2610.40362
