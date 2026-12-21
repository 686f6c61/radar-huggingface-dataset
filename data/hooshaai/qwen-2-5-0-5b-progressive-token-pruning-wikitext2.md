# Hooshaai/qwen-2.5-0.5b-progressive-token-pruning-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-progressive-token-pruning-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atencion del decoder por un mecanismo de atencion subcuadratico denominado Progressive Token Pruning (PTP v2), perteneciente al registro `ATTENTION_REGISTRY` del proyecto NeuralOps. El objetivo es reducir el coste computacional de la atencion (seleccionando un subconjunto de tokens clave/valor en lugar de atender a toda la secuencia) manteniendo la calidad del modelo base mediante destilacion de conocimiento en dos etapas sobre WikiText-2.

El modelo conserva la arquitectura base Qwen2.5-0.5B (transformer causal con 24 capas, 14 cabezas de consulta, 2 cabezas KV, `head_dim=64` y `hidden_size=896`), pero intercala capas con atencion cuadratica completa como anclas en los indices `[3, 7, 11, 15, 19, 23]` siguiendo un patron `hybrid_3_1`. Tras la cirugia, la perplejidad en validacion de WikiText-2 paso de 58.69 (baseline zero-shot post-cirugia) a 15.61 tras 345 pasos de destilacion, lo que demuestra que el mecanismo de pruning puede recuperar gran parte de la calidad del modelo original.

Es relevante ahora porque ejemplifica una linea de investigacion activa: la sustitucion modular de bloques de atencion en modelos ya entrenados para reducir complejidad sin reentrenar desde cero, con telemetria reproducible y pesos publicados en safetensors. No obstante, se trata de un artefacto de investigacion con evaluacion limitada a perplejidad en un unico dataset en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5) con atencion hibrida: 18/24 capas con Progressive Token Pruning (PTP v2) y 6/24 capas de atencion cuadratica completa en indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0.5B (heredados de Qwen/Qwen2.5-0.5B; no se especifica el recuento exacto tras la cirugia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso `seq_len=512`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 163.48 MB) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen2.5-0.5B` y aplica una cirugia de atencion con patron `hybrid_3_1`: 18 de las 24 capas del decoder se sustituyen por el modulo `ProgressiveTokenPruning` mediante el `QwenAttentionAdapter`, que mapea las proyecciones originales (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) con expansion automatica de cabezas KV 7x y contrato de un unico `o_proj`. Las 6 capas restantes mantienen atencion cuadratica completa como anclas.

El mecanismo PTP v2 funciona en cinco pasos: puntuar cada token con una red de puntuacion por capa; forzar la retencion del primer token (BOS/CLS); seleccionar `k = ceil(L * keep_ratio)` tokens (en modo causal, primer token mas los ultimos `k-1`, lo que evita fuga de futuro y perdida de claves en el paso 0); calcular atencion sobre el conjunto reducido de claves/valores; y devolver la forma original `(B, L, D)`. Si no hay pruning (`k == L`) y no hay cache, se usa la ruta rapida SDPA.

El entrenamiento consistio en destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`): Stage 1 (alineamiento con backbone congelado, 104 pasos, 54.4 s, `lm_head` bypassado, MSE y coseno por capa con peso 0.25) y Stage 2 (destilacion de representaciones multicapa, 241 pasos, 125.5 s, MSE y coseno con peso 0.50). En total, 345 pasos en 180.1 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 15063 MB en FP16 autocast con parametros maestros en FP32. La perplejidad causal paso de 58.69 (Stage 0) a 15.61 (final), un delta de -43.08.

## Capacidades

- Generacion de texto causal autoregresiva en ingles, heredada de Qwen2.5-0.5B.
- Soporte de atencion causal, bidireccional y cross-attention segun el perfil del modulo (`supports_causal`, `supports_bidirectional`, `supports_cross_attention`: Yes).
- No soporta GQA nativo (`supports_gqa`: No) ni Rotary Position de forma nativa (`supports_rope`: N/A); el adaptador gestiona la expansion de cabezas KV.
- Operador de atencion personalizado (`is_custom_attention`: Yes).
- Capacidad de pruning progresivo de tokens con seleccion top-k y modo causal seguro.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint sirve como referencia reproducible para evaluar PTP v2 frente a atencion cuadratica completa en un modelo de 0.5B, con telemetria de destilacion y pesos publicados.
- Experimentos de cirugia modular de atencion: permite validar el flujo `apply_qwen_attention_surgery` y el adaptador `QwenAttentionAdapter` sobre Qwen2.5-0.5B antes de escalar a modelos mayores.
- Benchmarking de perplejidad en WikiText-2: util como baseline para comparar tecnicas de pruning de tokens o destilacion de representaciones con la misma configuracion (`seq_len=512`, `topk=64`).
- Prototipado educativo de destilacion en dos etapas: la telemetria detallada (pasos, tiempos, VRAM, deltas de perplejidad) facilita reproducir el pipeline en entornos academicos.
- Evaluacion de eficiencia computacional: permite medir el ahorro de atencion en secuencias largas frente al modelo base, aunque no se publican cifras de throughput.
- Generacion de texto en ingles en entornos de recursos limitados: al ser un modelo de 0.5B con pesos de 163 MB, puede ejecutarse en GPU de consumo para pruebas de generacion, siempre que se acepte la ausencia de evaluaciones de calidad mas alla de perplejidad.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| WikiText-2 Validation Perplexity | Salesforce/wikitext (`wikitext-2-raw-v1`, split validation) | 15.61 |

Telemetria de destilacion declarada por el autor:

| Metrica / Etapa | Valor | Notas |
|---|---:|---|
| Pre-KD Causal PPL (Stage 0) | 58.69 | Baseline zero-shot post-cirugia en `wikitext-2-raw-v1` |
| Post-KD Causal PPL | 15.61 | Perplejidad final de validacion |
| Delta de perplejidad | -43.08 | Delta negativo indica recuperacion |
| Stage 1 (alineamiento con backbone congelado) | 104 pasos (54.4 s) | `lm_head` bypassado; MSE y coseno por capa (0.25) |
| Stage 2 (destilacion de representaciones multicapa) | 241 pasos (125.5 s) | MSE y coseno por capa (0.50) |
| Pasos y tiempo totales | 345 pasos / 180.1 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| Pico de VRAM en GPU | 15063 MB | FP16 autocast con parametros maestros en FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto de pesos ocupa 163.48 MB (`attention_weights.safetensors`) y el modelo base Qwen2.5-0.5B en FP16 requiere aproximadamente 1 GB de VRAM, aunque no se confirma en la informacion proporcionada.
- Pico de VRAM durante el entrenamiento (destilacion): 15063 MB en FP16 autocast con parametros maestros en FP32.
- GPU recomendadas: no disponible; el entrenamiento se ejecuto con un pico de ~15 GB de VRAM, compatible con GPUs de 16 GB o superiores (por ejemplo, RTX 4090, A100, H100), aunque no se especifica el modelo exacto usado.
- Cabe en GPU de consumo: probablemente si para inferencia dado el tamano de 0.5B, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: la model card documenta carga mediante `neuralops.hub.load_surgeried_model` y mediante `transformers` + `apply_qwen_attention_surgery` + carga de `attention_weights.safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-progressive-token-pruning-wikitext2 | 0.5B | no disponible | PPL WikiText-2 val: 15.61 | MIT | Hugging Face (68 descargas, 0 likes) |
| Qwen/Qwen2.5-0.5B (modelo base) | 0.5B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas de 0.5B con atencion subcuadratica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos en la informacion proporcionada; la unica referencia directa es el modelo base Qwen2.5-0.5B, cuyo rendimiento en WikiText-2 no se incluye en la model card.

## Limitaciones y advertencias

- Evaluacion muy limitada: solo se reporta perplejidad en WikiText-2 en ingles; no hay resultados en tareas downstream (razonamiento, codigo, matematicas, QA).
- El resultado de 15.61 de perplejidad esta marcado como `verified: false` en el `model-index`; son datos declarados por el autor y no verificados de forma independiente.
- Idioma: solo ingles (`en`); no se documenta soporte multilingue.
- La carga requiere codigo externo (`apply_qwen_attention_surgery` del repositorio NeuralOps o `neuralops.hub`); no es un checkpoint estandar cargable directamente con `AutoModelForCausalLM.from_pretrained` sin aplicar la cirugia.
- El modulo no soporta GQA nativo ni Rotary Position de forma nativa; el adaptador realiza expansion 7x de cabezas KV, lo que puede afectar a la eficiencia y a la fidelidad respecto al modelo base.
- Longitud de contexto no documentada; el entrenamiento uso `seq_len=512`, por lo que el comportamiento en contextos largos no esta validado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; al derivar de Qwen2.5-0.5B, hereda los sesgos del modelo base, pero no se documentan.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse por separado.
- Repositorio con muy baja adopcion (68 descargas, 0 likes) y creado en 2026; no hay evidencia de mantenimiento ni de soporte de la comunidad.
- La model card hace referencia a un `repo_id` distinto (`tahamajs/...`) en los ejemplos de codigo, lo que puede indicar inconsistencia en la publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-progressive-token-pruning-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
