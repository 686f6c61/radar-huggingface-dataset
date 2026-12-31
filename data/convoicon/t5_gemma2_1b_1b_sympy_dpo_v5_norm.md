# convoicon/t5_gemma2_1b_1b_sympy_dpo_v5_norm

## Resumen

El modelo `t5_gemma2_1b_1b_sympy_dpo_v5_norm` es un modelo encoder-decoder T5Gemma 2 de aproximadamente 2.115 millones de parámetros (1B encoder + 1B decoder, según la nomenclatura 1B-1B), desarrollado por el usuario convoicon como fine-tuning del checkpoint `convoicon/t5_gemma2_1b_1b_sympy`. Su tarea es traducir problemas matemáticos en lenguaje natural (inglés o vietnamita) a código SymPy ejecutable, mediante un prompting estructurado con campos de tarea e idioma.

Sobre el modelo base se ha aplicado un post-entrenamiento con DPO Seq2Seq offline con normalización por longitud más RPO/NLL (variante M: token-mean log-probabilities), con β=13.0, λ_NLL=0.1 y LoRA r=16/α=32 fusionado, entrenado sobre un dataset de 858 pares verificados. Es relevante como caso de estudio de alineación por preferencias en modelos Seq2Seq pequeños especializados en matemáticas, y como alternativa compacta (entre 1.28 y 3.24 GB de pesos en GPU según cuantización) para pipelines de resolución simbólica.

El autor indica explícitamente que, para producción, se prefiera la variante S (`dpo_v5_sum`, con 282/592) frente a esta variante M (279/592), reservando esta última para ablaciones de DPO con normalización de longitud. El modelo soporta bilingüe inglés-vietnamita y se distribuye con licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma 2 encoder-decoder (transformer encoder-decoder) |
| Parametros totales | 2.115.977.456 (aprox. 1B encoder + 1B decoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (bf16_fused, bf16_lmq8), q8_0_cal (AWQ), mixed Q4K+Q8_0, q8_0 calibrado |
| Idiomas soportados | en, vi |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (repo de 4.3 GB; también pesos cuantizados para el motor Rust con Candle) |

## Arquitectura y entrenamiento

La arquitectura es T5Gemma 2, un modelo encoder-decoder derivado de la familia Gemma 2, con encoder y decoder de aproximadamente 1B parámetros cada uno. El modelo base `convoicon/t5_gemma2_1b_1b_sympy` proporciona el punto de partida; sobre él se aplica un post-entrenamiento DPO offline para seq2seq con normalización de longitud (`LENGTH_NORMALIZE=True`), β=13.0, λ_NLL=0.1 y LoRA r=16/α=32 fusionado en los pesos finales.

El ajuste del β se justifica por la presión de preferencia en log-probabilidades medias por token: con `avg_target_tokens = 126.28`, se aplica la regla β_norm = clamp(round(0.1 × 126.28), 4, 20) = 13.0. Los datos de DPO corresponden a la versión "Data v5" con 858 pares verificados. El script de entrenamiento reproducible se encuentra en el repositorio `github.com/eleluong/t5_gemma2_sympy` (`train_t5gemma2_dpo.py`, con `--mode lora --length-normalize --beta 13.0 --nll-weight 0.1 --lr 1e-5 --epochs 1 --grad-checkpointing`). El autor publica la comparación A/B frente a la variante S (`dpo_v5_sum`) bajo el identificador `4307c957`.

## Capacidades

- Generación de código SymPy a partir de descripciones en lenguaje natural, mediante prompts con cabecera estructurada `[task: sympy_solve | lang: en]` o equivalente en vietnamita.
- Resolución simbólica de problemas matemáticos expresados en texto (por ejemplo, coeficientes de expansiones polinomiales).
- Soporte bilingüe inglés-vietnamita (`en`, `vi`).
- Generación texto-a-texto en modo encoder-decoder (`text2text-generation`), con `max_new_tokens` configurable (los ejemplos usan 384).
- Inferencia determinista con `temperature=0.0` / `do_sample=False` en los ejemplos de la model card.
- Compatible con `transformers` (`AutoModelForSeq2SeqLM`, `AutoTokenizer`) y con el motor propio en Rust basado en Candle (`t5gemma2-model`, `t5gemma2-serve`), con features para Metal y CUDA.
- Soporte de cuantización Q8 calibrada (AWQ) y mixta Q4K+Q8_0 en el motor Rust.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Traducción de enunciados matemáticos a SymPy en pipelines de resolución simbólica: el modelo recibe el problema con la cabecera `[task: sympy_solve | lang: xx]` y devuelve código SymPy ejecutable; el resultado debe validarse siempre en un sandbox aislado con timeout (`scripts/sympy_verifier.py`).
- Generación asistida de ejercicios de álgebra: a partir de un enunciado en inglés o vietnamita se obtiene el script SymPy de resolución para incluirlo en plataformas educativas o cuadernos interactivos.
- Prototipado de motores de matemáticas simbólicas: por su tamaño compacto (1.28–3.24 GB en GPU), cabe en GPUs de consumo y permite iterar localmente con llama.cpp-like o con el motor Rust propio.
- Investigación en alineación por preferencias: la variante M (token-mean log-probabilities) sirve como ablación controlada frente a la variante S (sum-logp) en estudios de DPO con normalización de longitud para seq2seq.
- Evaluación de cuantización: el modelo permite comparar bf16, Q8 calibrada y mixed Q4K+Q8_0 en métricas de sintaxis y ejecución, útil para decidir el compromiso precisión-memoria-latencia en producción.
- Fine-tuning posterior bilingüe en entornos vietnamita-inglés: al estar condicionado por el campo `lang` del prompt, puede reutilizarse como base para tareas matemáticas específicas del dominio en ambos idiomas.

## Benchmarks y rendimiento

Evaluados sobre `benchmark_v3.jsonl` (CUDA, batch size 64, n=592; subconjunto mecánico n=490):

| Config | Pass@1 (n=592) | Mech (n=490) | Syntax / Exec | Pesos en GPU | TTFT | Decode |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `bf16_fused` | 273 (46.1%) | 55.7% | 99.0% / 83.5% | 3.24 GB | 386 ms | 818.5 tok/s |
| `bf16_lmq8` | 279 (47.1%) | 56.9% | 99.2% / 84.5% | 2.97 GB | 403 ms | 816.0 tok/s |
| `q8_0_cal` (AWQ) | 279 (47.1%) | 56.9% | 99.4% / 84.1% | 1.74 GB | 834 ms | 625.8 tok/s |
| `mixed` (Q4K+Q8_0) | 275 (46.5%) | 56.1% | 99.6% / 81.8% | 1.28 GB | 873 ms | 655.7 tok/s |

En la comparación A/B (`4307c957`), esta variante M alcanza 279/592 (56.9% mech) en `q8_0_cal`/`bf16_lmq8`, con +4 frente a `1b_sft` y 273/592 en `bf16_fused`, por detrás de la variante S (`dpo_v5_sum`, 282/592).

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1.28 GB (mixed Q4K+Q8_0) y 3.24 GB (bf16), según las cifras de pesos publicadas para el motor Rust; añadir memoria para activaciones y KV cache del decoder.
- GPU recomendadas: el autor mide sobre CUDA (no se especifica el modelo de GPU); el motor admite features `cuda` y `metal` (Apple Silicon).
- Cabe en GPU de consumo: sí, cualquier GPU con al menos ~4–6 GB de VRAM en bf16 y ~2–3 GB en cuantizaciones Q8/Q4.
- Opciones de despliegue: motor Rust propio (`t5gemma2-serve`, basado en Candle), `transformers` en PyTorch (`AutoModelForSeq2SeqLM`), y endpoints compatibles (`endpoints_compatible` en los tags del Hub).
- Latencia y throughput publicados (CUDA, bs=64): TTFT de 386 ms (bf16_fused) a 873 ms (mixed); decodificación de 818.5 tok/s (bf16_fused) a 625.8 tok/s (q8_0_cal) y 655.7 tok/s (mixed).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento comparable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `convoicon/t5_gemma2_1b_1b_sympy_dpo_v5_norm` (este) | 2.115.977.456 | no disponible | 279/592 Pass@1, 56.9% mech | gemma | Hugging Face (repo de 4.3 GB) |
| `convoicon/t5_gemma2_1b_1b_sympy_dpo_v5_sum` (variante S) | no disponible (misma base T5Gemma 2 1B-1B) | no disponible | 282/592 (recomendada para producción) | gemma | Hugging Face |
| `convoicon/t5_gemma2_1b_1b_sympy` (base SFT) | no disponible (misma base T5Gemma 2 1B-1B) | no disponible | 275/592 (279 con +4 en q8_0_cal, según nota A/B) | gemma | Hugging Face |

No se han encontrado en la información proporcionada otros modelos comparables fuera de la propia familia `t5_gemma2_1b_1b_sympy`.

## Limitaciones y advertencias

- El propio autor recomienda la variante S (`dpo_v5_sum`) para producción y esta variante M solo para ablaciones de DPO con normalización de longitud.
- El código SymPy generado debe ejecutarse siempre en un sandbox aislado con timeout (`scripts/sympy_verifier.py`); la tasa de ejecución correcta publicada es del 81.8%–84.5% según cuantización, por lo que existe un porcentaje no trivial de salidas no ejecutables o incorrectas.
- La tasa de sintaxis válida (~99%) no garantiza corrección semántica: Pass@1 se sitúa en 46.1%–47.1% sobre n=592.
- Idiomas limitados a inglés y vietnamita; no se garantiza comportamiento correcto en otros idiomas.
- La longitud de contexto no está documentada, lo que limita el diseño de prompts largos.
- La licencia es Gemma Terms of Use: el uso comercial está sujeto a los términos de Google, no es una licencia permisiva tipo Apache/MIT.
- La model card no documenta sesgos conocidos, pero al estar entrenado con un dataset reducido (858 pares verificados) es esperable un dominio de aplicación acotado a problemas del estilo de Data v5.
- Los números de benchmark provienen del autor y de un único archivo de evaluación (`benchmark_v3.jsonl`), medidos sobre hardware CUDA no especificado.
- El modelo base es un fine-tune de un checkpoint de la comunidad, por lo que su procedencia y composición de datos originales no están detalladas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/convoicon/t5_gemma2_1b_1b_sympy_dpo_v5_norm
- Modelo base: https://huggingface.co/convoicon/t5_gemma2_1b_1b_sympy
- Variante S (`dpo_v5_sum`): https://huggingface.co/convoicon/t5_gemma2_1b_1b_sympy_dpo_v5_sum
- Repositorio de código y cuadernos: https://github.com/eleluong/t5_gemma2_sympy
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
