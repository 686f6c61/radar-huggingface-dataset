# 11-47/WIUAI-GROK-75M-Adaptive

## Resumen

WIUAI-GROK-75M-Adaptive (v0.7.1) es un modelo de lenguaje causal decoder-only de pequeña escala desarrollado por el usuario 11-47 bajo la denominación Within Us AI (AAMC, Autonomous Adaptive Meta Core). Pese al nombre comercial "75M", el recuento real de parámetros en safetensors es de 98.719.622, es decir, aproximadamente 98,7 millones. Está sincronizado con el tokenizer de Grok-2 (vocabulario de 131.072 tokens) y declara una ventana de contexto de 131.072 tokens mediante escalado YaRN NTK-by-parts de RoPE.

El modelo no se distribuye como un modelo listo para uso en producción: la propia model card lo describe como una base preparada para preentrenamiento de conocimiento, cuyo siguiente paso previsto es la destilación con datasets alineados con Grok 4. El autor indica explícitamente que quien lo utilice debe realizar el preentrenamiento y el entrenamiento posteriores por su cuenta. Por tanto, es relevante como artefacto de investigación y como punto de partida experimental, no como un asistente entrenado.

La arquitectura combina un núcleo transformer pre-norm con GQA y SwiGLU, junto con mecanismos poco habituales en modelos de este tamaño: un bucle de autorrefinamiento siempre activo con parada temprana por confianza, una cabeza de evaluación interna, un meta-controlador autónomo, un banco de memoria rápida persistente y un buffer de replay verificado. Todo ello con licencia Apache 2.0 y pesos en safetensors/PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, pre-norm, GQA + SwiGLU, con bucle de autorrefinamiento, meta-controlador, memoria rápida y replay verificado |
| Parametros totales | 98.719.622 (según safetensors); el nombre comercial indica 75M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K), vía YaRN NTK-by-parts RoPE (original_max_context = 4096, factor = 32,0, rope_theta = 150.000) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors y pytorch_model.bin) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y pytorch_model.bin; tokenizer en tokenizer.tok.json y ficheros fast tokenizer |

## Arquitectura y entrenamiento

El núcleo es un transformer decoder-only con 24 capas pre-norm. Cada capa aplica RMSNorm (eps = 1e-6) antes de una atención GQA con 8 cabezas de consulta, 2 cabezas KV y head_dim de 64, con máscara causal, y antes de un bloque SwiGLU con intermediate_size de 1280. La dimensión oculta es 512. La entrada pasa por token_embedding (vocabulario 131.072, dimensión 256) y una proyección 256→512; la salida se obtiene con output_projection 512→256 y proyección con pesos atados del embedding. Las posiciones se codifican con YaRN NTK-by-parts RoPE (yarn_beta_fast = 32,0, yarn_beta_slow = 1,0, mscale = 0,1 · log(factor) + 1,0), lo que permite extender el contexto desde 4096 hasta 131.072 tokens.

Sobre ese núcleo se añaden varios módulos: un bucle de autorrefinamiento siempre activo (enable_refinement = True, max_refinement_steps = 4) que inyecta un embedding del paso de refinamiento y realimentación recurrente del estado oculto (0,1 · state_refine_proj(prev_hidden)), con parada temprana por muestra cuando la confianza supera meta_threshold o stop_probability > 0,55; una cabeza de evaluación interna (RMSNorm + MLP SiLU 512→256→64→1) entrenada con BCEWithLogitsLoss (peso 0,1) para estimar confianza; un controlador adaptativo (MLP 512→128→2) que decide parar o continuar con penalización por pasos adicionales (peso 0,05); un meta-controlador que emite lr_scale en [0,25; 2,0], meta_threshold en [0,35; 0,90] y replay_ratio en [0,0; 1,0]; un banco de memoria rápida persistente de 256 entradas clave-valor de 512 dimensiones con recuperación top-4 por similitud coseno y escritura verificada; y un buffer de replay verificado de hasta 512 pares (input_ids, labels) con actualización de optimizador que combina pérdida primaria y pérdida de replay, recorte de gradiente a 1,0 y escritura de estados verificados en la memoria.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. La model card indica que el modelo está "preparado para preentrenamiento de conocimiento" y que el siguiente paso previsto es destilación con datasets alineados con Grok 4, lo que sugiere que los pesos publicados no constituyen un modelo conversacional plenamente entrenado.

## Capacidades

- Generación de texto causal autoregresiva (pipeline text-generation).
- Razonamiento iterativo mediante el bucle de autorrefinamiento con hasta 4 pasos y parada temprana por confianza.
- Estimación interna de confianza por token y control adaptativo de cómputo (adaptive compute).
- Memoria rápida persistente con recuperación por similitud coseno top-4, pensada para reutilizar estados verificados.
- Meta-aprendizaje y replay verificado con ajuste dinámico de learning rate y ratio de replay.
- Tokenización compatible con Grok-2 (131.072 tokens).
- Capacidades multilingües: solo inglés declarado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada; el refinamiento interno no equivale a planificación de agentes.
- Visión, audio o modo thinking explícito: no disponible.

## Casos de uso

- Investigación sobre autorrefinamiento en modelos pequeños: el bucle de refinamiento con parada temprana por confianza permite estudiar el equilibrio entre calidad y coste computacional en un modelo de menos de 100M de parámetros.
- Experimentos de contexto largo con YaRN: la ventana declarada de 131.072 tokens con factor 32 permite probar técnicas de extensión de contexto en hardware modesto, aunque la calidad efectiva a esa longitud no está validada en la información disponible.
- Base para preentrenamiento y destilación: tal como indica el autor, sirve como punto de partida para preentrenar conocimiento y después destilar desde modelos de frontera, con el tokenizer de Grok-2 ya integrado.
- Estudio de memorias externas en transformers: el banco de memoria rápida persistente (256 entradas de 512 dimensiones, top-4) es un banco de pruebas para investigar recuperación y escritura verificada en modelos compactos.
- Prototipado de control adaptativo de cómputo: el meta-controlador con lr_scale, meta_threshold y replay_ratio ajustables permite experimentar con políticas de entrenamiento dinámicas.
- Docencia y experimentación en arquitecturas híbridas: combina GQA, SwiGLU, YaRN, cabezas auxiliares y replay en un paquete de 0,4 GB, adecuado para laboratorios con recursos limitados.
- Evaluación de tokenizers de gran vocabulario: permite medir el impacto de un vocabulario de 131.072 tokens en modelos de dimensión oculta 512.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 98,7M de parámetros, en fp32 ocupa aproximadamente 0,4 GB de pesos; en fp16/bf16 unos 0,2 GB; en cuantización de 8 bits unos 0,1 GB y en 4 bits unos 0,05 GB. A ello hay que sumar el estado de activaciones del bucle de refinamiento (hasta 4 pasos), la memoria rápida (256×512 en claves y valores) y el contexto, que con 131.072 tokens puede dominar el consumo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente para los pesos; para contexto largo conviene al menos 16-24 GB (RTX 4090, RTX 3090, A10, L4). Para despliegue en servidor, A100 o H100 no son necesarias por tamaño, pero sí útiles para lotes grandes y contexto máximo.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 8 GB o más para contexto moderado; el contexto completo de 128K requiere más memoria por el coste de atención.
- Opciones de despliegue: al ser un modelo PyTorch con módulos personalizados (refinamiento, memoria, meta-controlador), no es compatible directamente con vLLM, TGI o llama.cpp sin adaptación. La vía natural es cargarlo con transformers/PyTorch y ejecutar forward con los flags del modelo. No se dispone de GGUF publicado.
- Latencia y throughput estimados: no disponibles. El coste por token se multiplica potencialmente por el número de pasos de refinamiento (hasta 4) y por el contexto efectivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WIUAI-GROK-75M-Adaptive | 98,7M (nominal 75M) | 131.072 (YaRN) | Apache 2.0 | Hugging Face, pesos PyTorch | Base para preentrenamiento, sin benchmarks publicados |
| GPT-2 small | 124M | 1024 | MIT | Amplia, múltiples formatos | Modelo de referencia clásico, sin contexto largo ni módulos adaptativos |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | Hugging Face, GGUF, vLLM | Entrenado para uso conversacional, con benchmarks publicados |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face, GGUF, vLLM | Mayor tamaño y contexto nativo amplio, con benchmarks |

La comparación es orientativa: los tres alternativos son modelos entrenados y evaluados, mientras que WIUAI-GROK-75M-Adaptive se presenta como base para preentrenamiento y no publica resultados de benchmarks, por lo que la comparación de rendimiento no está disponible.

## Limitaciones y advertencias

- No es un modelo entrenado para uso directo: la model card indica que el usuario debe realizar el preentrenamiento y el entrenamiento posteriores; los pesos publicados no constituyen un asistente conversacional funcional.
- Ausencia total de benchmarks publicados: no hay evidencia de calidad en MMLU, HumanEval, GSM8K ni tareas similares.
- Riesgo elevado de alucinación y de texto incoherente en uso directo, dado el estado de preentrenamiento.
- Solo inglés declarado; no hay soporte multilingüe verificado.
- La ventana de 131.072 tokens es una capacidad declarada por configuración (YaRN con factor 32 sobre 4096 originales); la calidad efectiva a longitudes extremas no está validada.
- El bucle de refinamiento multiplica el coste computacional (hasta 4 pasos) y puede aumentar la latencia de forma no trivial.
- Los módulos personalizados (memoria rápida, meta-controlador, replay) no son estándar y pueden complicar la exportación a runtimes optimizados como vLLM, TGI o llama.cpp.
- El nombre "75M" no coincide con el recuento real de parámetros (98,7M), lo que puede inducir a error en estimaciones de recursos.
- Licencia Apache 2.0: permite uso comercial, pero el autor solicita que, si se completa un modelo a partir de esta base, se etiquete al modelo base en la release final; se trata de una petición, no de una restricción legal de la licencia.
- Sin descargas ni likes en el momento de la consulta: no hay comunidad ni validación externa del comportamiento del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/11-47/WIUAI-GROK-75M-Adaptive
- Tokenizer de referencia Grok-2: https://huggingface.co/xai-org/grok-2
- Paper de YaRN (NTK-by-parts RoPE scaling): https://arxiv.org/abs/2309.00071
- Paper de GQA (Grouped-Query Attention): https://arxiv.org/abs/2305.13245
- Paper de SwiGLU (GLU Variants Improve Transformer): https://arxiv.org/abs/2002.05202
