# AntonDziuin/AttnDelta-125M

## Resumen

AttnDelta-125M es un modelo de lenguaje causal híbrido de 132,21 millones de parámetros (93,58 M no pertenecientes a embeddings) desarrollado por AntonDziuin y publicado bajo licencia Apache-2.0. Combina una variante polar compleja de atención lineal KDA (3:1 respecto a atención global) con atención global RNoPE con compuertas al estilo Qwen, una topología residual denominada Block Attention Residuals (con N=8 bloques) y convoluciones locales Canon-C. El modelo se ha entrenado desde cero sobre 250,1 millones de tokens del subconjunto sample-10BT de HuggingFaceFW/fineweb-edu.

El interés del modelo es fundamentalmente de investigación: no busca competir en calidad absoluta con modelos de su tamaño, sino servir como banco de pruebas reproducible para arquitecturas de atención lineal híbrida y topologías residuales alternativas. El autor publica un estudio empírico completo con 15 configuraciones (5 brazos de ablación por 3 semillas) y siete checkpoints en BF16 safetensors sin pickle, lo que facilita la reproducibilidad y el análisis comparativo.

La relevancia actual reside en su comportamiento en extrapolación de contexto: entrenado con 2.048 tokens, mantiene perplejidad estable hasta 16K e incluso 32K, mientras que la línea base con Transformer RoPE colapsa en esas longitudes. Esa propiedad, junto con una reducción del 75 % en la caché KV durante la decodificación, lo convierte en un objeto de estudio útil para quienes diseñan modelos de contexto largo con presupuesto reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AttnDeltaModel (block_attnres_kda, escala 125M); híbrida: 9 capas polar-CKDA + 3 capas de atención global RNoPE con compuertas |
| Parametros totales | 132.208.812 (93.575.340 no-embedding + 38.633.472 de tok_emb/lm_head atados) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado con seq_len = 2.048; evaluado hasta 16K (y sonda a 32K) con perplejidad estable |
| Tipos de cuantizacion | No disponible (solo se publican checkpoints BF16 safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, sin pickle, embeddings atados deduplicados) |

Especificaciones adicionales: 12 capas, d_model = 768, 12 cabezas, head_dim = 64; capas de atención global en las posiciones 3, 7 y 11; tokenizador tiktoken GPT-2 BPE con vocab_size = 50.304; Conv corta (k=4) en CKDA y Canon-C (k=4) antes de la FFN SwiGLU.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal híbrido que intercala dos tipos de capa en proporción 3:1. Nueve de las doce capas emplean una variante polar de atención lineal KDA (inspirada en Complex KDA, arXiv:2609.24797) con decaimiento estrictamente positivo y acotado α_t ∈ (e^-1.2, 1) ≈ (0.301, 1.0), rotación de fase 2D θ_t ∈ (-π, π) y β_t ∈ (0, 2); esto contrasta con el α real con signo en [-1, 1] del trabajo original. Las tres capas restantes (3, 7 y 11) usan atención global RNoPE con compuertas de salida al estilo Qwen. La topología residual es Block Attention Residuals con N=8 bloques de profundidad y claves unit-RMS de bloque cacheadas en la versión v1.0.2.

El entrenamiento se realizó desde cero sobre 250,1 millones de tokens de fineweb-edu (sample-10BT), en 1.908 pasos con seq_len = 2.048, usando el optimizador PolarExpressNorMuon (muon_lr = 0.018, adam_lr = 6e-4, qk_clip_tau = 100.0 sin disparos) con enfriamiento WSD 1 - sqrt(prog). Se apoyó en las librerías flash-linear-attention 0.6.1 y cut-cross-entropy 25.9.3. La innovación destacable es la combinación de estado recurrente O(1) en las capas KDA (con buffer convolucional k=4) y caché KV lineal O(T) solo en las tres capas globales, lo que reduce la caché de decodificación en un 75 % frente a un transformer totalmente atencional.

## Capacidades

- Generación de texto causal en inglés, con perplejidad de validación de 32,95 ± 0,18 a 2K y 32,90 ± 0,16 a 4K.
- Razonamiento de contexto largo: perplejidad estable hasta 16K (38,17 ± 1,15) y sonda a 32K con 39,600, sin el colapso que sufre la línea base RoPE.
- Eficiencia de decodificación: caché KV reducida un 75 % gracias a las capas KDA con estado recurrente O(1).
- Capacidad multilingüe: únicamente inglés declarado en la model card.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades especiales: no dispone de modo thinking, visión ni audio; es un modelo de texto puro.
- Reproducibilidad: incluye suite de evaluación y kernels Triton en el repositorio de GitHub asociado.

## Casos de uso

- Investigación en atención lineal híbrida: sirve como referencia reproducible para comparar variantes de KDA polar frente a atención estándar, con cinco brazos de ablación y tres semillas publicadas.
- Estudio de extrapolación de contexto: permite analizar por qué un modelo entrenado a 2K mantiene perplejidad a 16K y 32K mientras un RoPE colapsa, útil para papers sobre longitud de contexto efectiva.
- Prototipado de inferencia de bajo coste: la reducción del 75 % en caché KV lo hace adecuado para experimentos de decodificación en entornos con memoria limitada.
- Benchmark de kernels Triton: su implementación con flash-linear-attention y cut-cross-entropy permite medir rendimiento de kernels lineales en GPUs consumer.
- Educación y docencia: modelo pequeño (132 M) entrenado desde cero en 250 M de tokens, ideal para ilustrar pipelines completos de entrenamiento y evaluación.
- Base para fine-tuning experimental: al ser Apache-2.0 y estar en safetensors BF16, se puede adaptar a tareas concretas de inglés con recursos modestos.
- Validación de topologías residuales: Block Attention Residuals con N=8 puede evaluarse frente a residuales estándar en tareas downstream.

## Benchmarks y rendimiento

Perplejidad de validación de span fijo (131.072 tokens objetivo idénticos, media ± desviación sobre 3 semillas):

| Brazo | Params (M) | 1K PPL | 2K PPL | 4K PPL | 8K PPL | 16K PPL |
|---|---:|---:|---:|---:|---:|---:|
| AttnDelta-125M (block_attnres_kda) | 132,21 | 34,16 ± 0,18 | 32,95 ± 0,18 | 32,90 ± 0,16 | 34,99 ± 0,48 | 38,17 ± 1,15 |
| static4hc_kda | 132,17 | 34,55 ± 0,25 | 33,30 ± 0,25 | 33,28 ± 0,19 | 35,16 ± 0,06 | 38,20 ± 0,42 |
| f3_kda_rnope | 132,17 | 35,04 ± 0,33 | 33,83 ± 0,31 | 33,73 ± 0,21 | 36,02 ± 1,16 | 39,55 ± 2,28 |
| mhc_kda | 132,30 | 35,21 ± 0,32 | 33,98 ± 0,31 | 33,86 ± 0,23 | 36,39 ± 0,42 | 40,42 ± 1,19 |
| e0_baseline (RoPE Transformer) | 123,61 | 35,73 ± 0,10 | 34,53 ± 0,10 | 34,94 ± 0,05 | 39,59 ± 0,30 | 114,85 ± 33,71 |

Sonda adicional a 32K (una semilla, seed 44): AttnDelta-125M obtiene 39,600 PPL y static4hc_kda 39,262, mientras que e0_baseline colapsa a 385,069.

Significación estadística: con n=3 semillas pareadas (df=2) solo 2 de 30 tests principales pasan Holm-Bonferroni (AttnDelta vs E0 a 4K, H30 = 0,0326; AttnDelta vs mHC a 8K, H30 = 0,0459). El autor advierte que los tamaños de efecto grandes son artefactos de muestra pequeña. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,27 GB solo para pesos (132 M × 2 bytes), más caché KV y activaciones; el repo ocupa 1,8 GB por los siete checkpoints.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; A100, H100, RTX 4090, RTX 3090 o superiores son sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en GTX 1660, RTX 3060, RTX 4060 y prácticamente cualquier GPU moderna; también en CPU.
- Opciones de despliegue: PyTorch nativo (librería declarada), con kernels Triton del repositorio GitHub; no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AttnDelta-125M | 132,21 M | Entrenado a 2K, evaluado a 16K/32K | Híbrido KDA polar + atención global RNoPE | Apache-2.0 | Hugging Face + GitHub |
| e0_baseline (RoPE Transformer) | 123,61 M | 2K | Transformer estándar con RoPE | Apache-2.0 | Incluido en el repo |
| static4hc_kda | 132,17 M | 2K | Variante de topología residual estática | Apache-2.0 | Incluido en el repo |
| mhc_kda | 132,30 M | 2K | Variante multi-head complex | Apache-2.0 | Incluido en el repo |

No se dispone de comparación con modelos externos de la misma categoría (por ejemplo, Mamba-130M o GPT-2 small) en la información proporcionada; las alternativas listadas son brazos internos del mismo estudio.

## Limitaciones y advertencias

- Entrenado solo con 250,1 M de tokens, un volumen muy reducido; la calidad general del modelo es propia de un experimento de investigación, no de producción.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Ventana de entrenamiento de 2.048 tokens; la extrapolación a 16K y 32K se evalúa por perplejidad, no por tareas downstream, y la sonda a 32K es de una sola semilla.
- Riesgo elevado de alucinación y de generar contenido incorrecto en dominios especializados, dado el escaso entrenamiento.
- Sesgos no documentados; al entrenar sobre fineweb-edu es probable que herede sesgos del corpus web filtrado, pero no se han publicado análisis al respecto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo no está validado para producción.
- La significación estadística del estudio es limitada (n=3); solo 2 de 30 tests principales pasan corrección Holm-Bonferroni.
- No se documenta soporte para tool calling, agentes ni modo thinking; no debe asumirse.
- El formato de pesos es exclusivamente safetensors BF16; no hay versiones cuantizadas (GGUF, AWQ, GPTQ) publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/AntonDziuin/AttnDelta-125M
- Repositorio GitHub (código, kernels Triton y suite de evaluación v1.0.2): https://github.com/antondziuin/AttnDelta
- Resultados de la sonda a 32K: https://github.com/antondziuin/AttnDelta/blob/main/results/bonus_32k_ppl.json
- Paper Complex KDA (referencia): arXiv:2609.24797
- Paper adicional referenciado en los tags: arXiv:2409.19606
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
