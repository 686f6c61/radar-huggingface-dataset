# mikecovlee/Covariant-0.5B

## Resumen

Covariant-0.5B es un modelo de lenguaje causal de tipo transformer denso desarrollado por mikecovlee, primera entrega publica de la familia Covariant. Su rasgo diferencial es un mecanismo de memoria asociativa denominado N-gram Per-Layer Embeddings (PLE), que anade 1.130 millones de parametros en tablas de busqueda indexadas por unigramas exactos y bigramas/trigramas con hash, impresas con las estadisticas n-gram del corpus de entrenamiento. El tronco transformer denso propiamente dicho tiene 528,6 millones de parametros (42 capas, d=1024), y el checkpoint completo alcanza 1.728.876.808 parametros (3,22 GiB en bf16).

El modelo se entreno desde cero sobre 8.000 millones de tokens en una unica GPU de 24 GB de VRAM (RTX), lo que lo convierte en un caso interesante de entrenamiento de bajo presupuesto con tecnicas de optimizacion modernas (Muon, AdamW y Lion). Su relevancia actual radica en que propone una via alternativa al escalado clasico: en lugar de aumentar el tronco, incorpora memoria estadistica consultable con coste GEMM casi nulo. El contexto es de 2.048 tokens y la licencia es MIT.

Es importante senalar que se trata de un modelo base, no ajustado por instrucciones, y que la implementacion remota incluida solo expone la ruta de scoring/loglikelihood, no `generate()`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (sin MoE) + N-gram PLE (tablas de lookup por capa) |
| Parametros totales | 1.728.876.808 (1,73B); tronco denso: 528.617.728; backbone denso con embeddings: 594.153.728; PLE: 1.134.723.080 |
| Parametros activos | No aplica (modelo denso, sin routing MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (472 tensores), bf16 |

## Arquitectura y entrenamiento

El tronco es un transformer denso de 42 capas con dimension oculta 1024, atencion multi-cabeza con head_dim 64, RoPE con theta=1.000.000, normalizacion RMSNorm pre-norm (epsilon=1e-6) con QK-norm por cabeza y FFN SwiGLU con dimension intermedia 2.731. El vocabulario es de 32.000 tokens con embeddings y lm_head sin atar (untied), tokenizer SentencePiece BPE de 32K (LlamaTokenizer) con plantilla de chat incluida. El componente N-gram PLE (descrito en arXiv:2612.13575, "Many Sites, Rich Gates") anade tablas de lookup por capa indexadas por unigrama exacto y bigramas/trigramas con hash (K=4 cabezas de hash por orden, hash compartido entre capas para direccionamiento contiguo y precargable). Cada sitio aplica un readout con gate por canal sobre el estado oculto: `y = RMSNorm(W_o [GELU(W_g h) ⊙ τ]); h ← h + y`. Las tablas tienen 192.000 filas por orden (bigrama/trigrama), d1=128 y dimension de cabeza 32, y crecen por filas a coste GEMM casi nulo.

El entrenamiento cubre 8.000 millones de tokens en 122.071 pasos de 65.536 tokens cada uno (batch 8 x secuencia 2.048 x acumulacion de gradiente 4), con mezcla de 7 dominios: FineWeb-Edu (40,65%), DCLM (32,52%), FineMath (8,13%), Cosmopedia (8,13%), MegaMath Pro (4,07%), Wikipedia (4,07%) y OpenMathReasoning (2,44%), con enfasis aproximado del 15% en matematicas. Los optimizadores son Muon (momentum ortogonalizado via Newton-Schulz quintico, arXiv:2502.16982) para matrices 2D, AdamW para embeddings, cabeza y normas, y Lion para las tablas PLE (LR 5x, sin weight decay). El LR pico es 0,02 con esquema WSD (warmup de 2.000 pasos, fase estable y decaimiento lineal en el 10% final), weight decay 0,1, pesos y estados de optimizador en bf16, entropia cruzada por chunks y semilla 42.

## Capacidades

- Generacion de texto autoregresiva y calculo de loglikelihood/scoring (ruta implementada en el codigo remoto).
- Modelado de lenguaje y puntuacion de secuencias; util para evaluacion de perplejidad y ranking de candidatos.
- Razonamiento basico y conocimiento general de nivel bajo, coherente con un modelo de 0,5B entrenado con 8B tokens.
- Enfasis en matematicas y contenido educativo por la composicion del dataset (FineMath, MegaMath Pro, OpenMathReasoning, Cosmopedia).
- Soporte multilingue limitado al ingles.
- No incluye tool calling ni function calling.
- No incluye modo de razonamiento explicito (thinking) ni capacidades de vision o audio.
- No esta ajustado por instrucciones (base model): no mantiene conversaciones multi-turno de forma fiable pese a incluir plantilla de chat.
- `generate()` no esta implementado en el codigo remoto incluido; solo se expone la ruta de scoring.

## Casos de uso

- Puntuacion y ranking de candidatos en pipelines de recuperacion: el modelo expone loglikelihood de forma nativa, por lo que puede usarse para reordenar respuestas o documentos generados comparando probabilidades de secuencia.
- Investigacion en arquitecturas con memoria asociativa: sirve como referencia reproducible para estudiar el impacto de tablas N-gram PLE frente a troncos densos de tamano comparable.
- Experimentos de entrenamiento de bajo presupuesto: su receta completa (Muon + AdamW + Lion, WSD, 8B tokens en una GPU de 24 GB) es un punto de partida documentado para replicar en entornos academicos.
- Evaluacion comparativa de modelos pequenos: util como baseline en harnesses tipo lm-evaluation-harness para medir modelos de menos de 2B parametros.
- Generacion de texto de dominio educativo o matematico en modo completado: dado el sesgo del corpus hacia contenido educativo y matematico, puede emplearse para completar fragmentos tecnicos en tareas de investigacion, siempre con revision humana.
- Filtrado de datos sinteticos por perplejidad: la ruta de scoring permite calcular PPL sobre corpus propios para descartar muestras atipicas antes de entrenar otros modelos.
- Prototipado de modelos de lenguaje en ingles en entornos con VRAM limitada: al ocupar 3,22 GiB en bf16, cabe en GPUs de consumo para pruebas de scoring.

## Benchmarks y rendimiento

Perplejidad en shards held-out (nunca usados en entrenamiento):

| Dominio | PPL |
|---|---:|
| Cosmopedia | 9,84 |
| FineMath | 9,94 |
| Wikipedia (ancla val_web, 15,6M tokens) | 10,45 |
| FineWeb-Edu | 13,23 |
| DCLM | 16,96 |
| Geomean (5 dominios) | 12,12 |

Tareas downstream (lm-evaluation-harness 0.4.12, protocolo 0-shot salvo MMLU 5-shot, bf16, batch 16, add_bos_token=False, transformers 4.46.3):

| Tarea | Metrica | Covariant-0.5B | tinymixtral v3.0 | Delta |
|---|---|---:|---:|---:|
| HellaSwag | acc_norm | 0,3596 | 0,335 | +0,025 |
| PIQA | acc | 0,6404 | 0,638 | +0,002 |
| WinoGrande | acc | 0,5209 | 0,515 | +0,006 |
| ARC-Easy | acc | 0,5375 | 0,478 | +0,060 |
| ARC-Challenge | acc_norm | 0,2534 | 0,255 | -0,002 |
| OpenBookQA | acc_norm | 0,3020 | 0,296 | +0,006 |
| LAMBADA | acc | 0,3734 | 0,268 | +0,105 |
| Media 7 tareas | | 0,4267 | 0,3979 | +0,0288 |

La comparacion con tinymixtral v3.0 (MoE disperso de 477,5M totales / 276,1M activos, top-2 de 4 expertos, entrenado con 8,05B tokens) se realizo bajo el mismo protocolo. La comparacion de perplejidad con tinymixtral (15,59) es indicativa, ya que emplea un split de validacion distinto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,22 GiB en bf16 para los pesos completos (1,73B parametros); en fp16 seria practicamente identico. No se documentan versiones cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM libre para bf16; RTX 3090/4090, A100, H100 son sobradas para el modelo.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (por ejemplo RTX 3060, RTX 4060, RTX 4070). El entrenamiento se realizo en una unica GPU de 24 GB, lo que confirma que la inferencia es viable en hardware modesto.
- Opciones de despliegue: transformers 4.x con `trust_remote_code=True` (validado en 4.46.3). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y dado que `generate()` no esta implementado en el codigo remoto, el despliegue se limita a la ruta de scoring/loglikelihood.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 7 tareas lm-eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Covariant-0.5B | 1,73B totales (0,59B backbone denso + 1,13B PLE) | 2.048 | 0,4267 | MIT | Hugging Face |
| tinymixtral v3.0 | 477,5M totales / 276,1M activos (MoE) | No disponible | 0,3979 | No disponible | Hugging Face (mikecovlee/tinymixtral) |
| Modelos densos de ~0,5B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos en la informacion disponible es frente a tinymixtral v3.0, que emplea un presupuesto de tokens similar (8,05B frente a 8,0B) y un tronco de escala comparable. Covariant-0.5B supera a tinymixtral en 6 de las 7 tareas evaluadas, con ventajas destacadas en LAMBADA (+0,105) y ARC-Easy (+0,060).

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no seguir instrucciones de forma fiable y no mantener conversaciones multi-turno, pese a incluir plantilla de chat.
- `generate()` no esta implementado en el codigo remoto incluido; solo funciona la ruta de scoring/loglikelihood. Esto invalida su uso directo en pipelines de generacion sin adaptacion.
- transformers 5.x provoca NaN en el codigo remoto; es obligatorio usar transformers 4.x (validado en 4.46.3).
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ingles: no hay soporte multilingue.
- Riesgo de alucinacion alto por el tamano reducido del tronco (0,5B) y el presupuesto de entrenamiento (8B tokens, muy por debajo de los regimenes de sobreentrenamiento actuales).
- Sesgos derivados del corpus: la mezcla esta dominada por web (FineWeb-Edu 40,65%, DCLM 32,52%), con posible sobrerrepresentacion de contenido educativo y matematico.
- Las tablas PLE almacenan estadisticas del corpus de entrenamiento; pueden reproducir fragmentos memorizados de los datos de origen.
- Licencia MIT: permite uso comercial sin restricciones, pero no hay garantia de idoneidad para produccion.
- Sin datos publicados de latencia, throughput ni cuantizaciones oficiales; el despliegue en produccion requeriria validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikecovlee/Covariant-0.5B
- Modelo de referencia tinymixtral v3.0: https://huggingface.co/mikecovlee/tinymixtral
- Paper N-gram PLE (arXiv:2612.13575, "Many Sites, Rich Gates"): https://arxiv.org/abs/2612.13575
- Paper Muon (arXiv:2502.16982): https://arxiv.org/abs/2502.16982
