# Hooshaai/qwen-2.5-0.5b-svd-projection-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-svd-projection-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Hoosha AI, Mohammad Taha Majlesi) ha sustituido quirúrgicamente los bloques de atención de 18 de las 24 capas del decoder por un módulo propio denominado `SVDProjectionAttention`, basado en proyecciones lineales factorizadas mediante SVD. El resultado se ha reentrenado con destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split de validación) para recuperar la perplejidad tras la cirugía.

El interés del modelo no es tanto su calidad final como su valor como banco de pruebas reproducible de atención subcuadrática: documenta una línea base de perplejidad catastrófica tras la cirugía (54523,92) y la recuperación hasta 296,08 tras 411 pasos de destilación en 180,1 segundos, con un pico de 17489 MB de VRAM. Es un artefacto de investigación de 0,5B parámetros, licencia MIT, orientado a experimentación con arquitecturas de atención alternativas dentro del ecosistema NeuralOps, no a despliegue en producción.

El repositorio pesa 0,1 GB y contiene únicamente los pesos de atención modificados (`attention_weights.safetensors`, 55,07 MB), no un checkpoint completo: para usarlo hay que cargar el modelo base `Qwen/Qwen2.5-0.5B` y aplicar después la cirugía y los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atención híbrida: 18/24 capas con `SVDProjectionAttention` (patrón `hybrid_3_1`) y 6/24 capas con atención cuadrática completa en índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | ~0,5B (heredados de Qwen2.5-0.5B; el repo solo almacena 55,07 MB de pesos de atención) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible explícitamente; el entrenamiento usó `seq_len=512`. El modelo base Qwen2.5-0.5B soporta hasta 32768 tokens, pero no se declara para este checkpoint |
| Tipos de cuantizacion | No disponible (los pesos de atención se publican en safetensors; el modelo base admite cuantización estándar de Qwen2.5) |
| Idiomas soportados | Inglés (`en` declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 55,07 MB) + `config.json` + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (14 cabezas de query, 2 cabezas KV, `head_dim=64`, `hidden_size=896`, GQA 14:2) y aplica una cirugía de atención con patrón `hybrid_3_1`: 18 de las 24 capas se reemplazan por `SVDProjectionAttention` mediante `QwenAttentionAdapter`, que expande las cabezas KV 7x cuando es necesario y respeta el contrato de un único `o_proj`. Las 6 capas restantes mantienen atención cuadrática completa como anclas. El módulo `SVDProjectionAttention` implementa atención multi-cabeza con proyecciones lineales factorizadas por SVD; según la model card, soporta causal, bidireccional, cross-attention y GQA nativo, y delega en SDPA cuando es posible. No usa RoPE propio (el rotary queda en el modelo base).

El reentrenamiento se hizo con destilación de conocimiento en dos etapas sobre `wikitext-2-raw-v1`: una etapa 1 de alineación con backbone congelado (125 pasos, 54,4 s, pérdida MSE y coseno por capa con peso 0,25, `lm_head` omitido) y una etapa 2 de destilación de representaciones multicapa (286 pasos, 125,4 s, peso 0,50). En total, 411 pasos en 180,1 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con autocast FP16 y parámetros maestros en FP32, alcanzando un pico de 17489 MB de VRAM. La perplejidad causal pasó de 54523,92 antes de la destilación a 296,08 tras ella.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Atención causal con soporte nativo de GQA y posición rotatoria heredada del backbone.
- El módulo `SVDProjectionAttention` soporta además atención bidireccional y cross-attention a nivel de módulo, aunque el checkpoint se publica para generación causal.
- No se declara soporte de tool calling, function calling ni modo agente específico para este checkpoint.
- No se declara capacidad multilingüe más allá del inglés.
- No se declara visión, audio ni modo de razonamiento extendido.
- Capacidad principal: servir como referencia reproducible de sustitución de atención por SVD con destilación asociada.

## Casos de uso

- Investigación en atención subcuadrática: usar el checkpoint como línea base para comparar `SVDProjectionAttention` frente a atención cuadrática completa bajo el mismo protocolo de destilación en WikiText-2, midiendo perplejidad y coste de recuperación.
- Reproducción de experimentos de cirugía de atención: el repo documenta patrón `hybrid_3_1`, índices de capas ancla y telemetría de destilación, lo que permite replicar el pipeline con `apply_qwen_attention_surgery` y comparar variantes de patrón (por ejemplo, `hybrid_2_1` o `hybrid_4_1`).
- Validación de adaptadores GQA: el `QwenAttentionAdapter` con expansión 7x de cabezas KV y contrato de `o_proj` único sirve para probar compatibilidad de módulos de atención alternativos con arquitecturas GQA como Qwen2.5.
- Benchmarking de eficiencia en hardware modesto: con 0,5B parámetros y pesos de atención de 55 MB, el modelo cabe en GPUs de consumo y permite medir latencia y memoria de módulos de atención alternativos sin infraestructura grande.
- Docencia y prototipado de destilación de conocimiento: la telemetría de dos etapas (alineación con backbone congelado y destilación multicapa) es un ejemplo compacto y medible de recuperación tras una intervención arquitectónica destructiva.
- Evaluación de estabilidad numérica de implementaciones Triton/SDPA: la model card detalla correcciones de fallback en CPU/MPS y gestión de precisión, útil para probar rutas de ejecución en distintos backends.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad (validación) | WikiText-2 (`wikitext-2-raw-v1`, validation) | 296,08 |
| Perplejidad tras cirugía, antes de destilación (Stage 0) | WikiText-2 | 54523,92 |
| Delta de perplejidad por destilación | WikiText-2 | -54227,84 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La perplejidad de 296,08 es muy superior a la del Qwen2.5-0.5B original en WikiText-2, lo que indica que el checkpoint no conserva la calidad del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ronda 1 GB; en cuantización de 4 bits, por debajo de 0,5 GB. El pico de 17489 MB documentado corresponde al entrenamiento con destilación, no a inferencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes con margen amplio.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU/MPS (la model card menciona fallback Triton seguro para CPU/MPS).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` más la cirugía `apply_qwen_attention_surgery`, o la API `neuralops.hub.load_surgeried_model`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto, ya que requiere el módulo de atención personalizado.
- Latencia y throughput: no disponibles. El único dato temporal es el entrenamiento (180,1 s para 411 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-svd-projection-attention-wikitext2 | ~0,5B | No disponible (entrenado a 512) | 296,08 (declarada) | MIT | Hugging Face, requiere NeuralOps |
| Qwen/Qwen2.5-0.5B (base) | 0,49B | 32768 | No disponible en la información | Apache 2.0 (modelo base) | Hugging Face, ecosistema estándar |
| Otros modelos de atención subcuadrática de 0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con alternativas de atención subcuadrática del mismo tamaño no está disponible en la información proporcionada. Frente al modelo base, el checkpoint sacrifica calidad de lenguaje (perplejidad muy alta) a cambio de evaluar una arquitectura de atención alternativa.

## Limitaciones y advertencias

- Perplejidad de 296,08 en WikiText-2: muy lejos de un modelo utilizable en producción; es un artefacto de investigación.
- El repositorio no contiene un checkpoint completo, solo pesos de atención (55,07 MB); sin el modelo base y el código NeuralOps no se puede cargar.
- Dependencia de la librería `neuralops` y de scripts externos (`apply_qwen_attention_surgery`), lo que limita la portabilidad a `transformers` estándar, vLLM o llama.cpp.
- Idioma limitado al inglés declarado; no hay evaluación multilingüe.
- Longitud de contexto efectiva no documentada; el entrenamiento se hizo a 512 tokens, por lo que el comportamiento más allá de esa longitud es incierto.
- Resultados de benchmark no verificados (`verified: false` en el model-index).
- Riesgo de alucinación y sesgos heredados del modelo base Qwen2.5-0.5B, agravados por la degradación de perplejidad.
- Licencia MIT en el checkpoint, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0) que debe respetarse al redistribuir.
- La model card menciona correcciones de fallback y gestión de precisión; conviene revisar la versión de NeuralOps usada para reproducir resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-svd-projection-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
