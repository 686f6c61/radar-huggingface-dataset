# EduardGM/stable-latentmoe-pp-full-minigolfo-s101

## Resumen
`stable-latentmoe-pp-full-minigolfo-s101` es un checkpoint de lenguaje causal desarrollado por EduardGM dentro de las reglas de "Parámetro Golfo — Minigolfo", un marco de experimentación que limita el entrenamiento a un presupuesto de `<= 3,00e17` FLOPs y a las primeras 500.000 filas del dataset `rubenfb23/parametro-golfo-train`. El modelo emplea una arquitectura MoE latente denominada LatentMoE++ (`ℓ=160`, doble subespacio y 128 expertos) con 18 capas, `d=640`, GQA `8/4`, atención lineal con Canon-A/C, XSA, GatedAttn, ValueRes y mecanismos auxiliares como ROSA y SplineKAN-7.

El modelo contiene 604.701.866 parámetros totales y 96.509.354 activos, una ventana de contexto de `T=1000` tokens y soporte para castellano, catalán, gallego y euskera. Su interés radica en ser un experimento reproducible y de bajo coste (1,6446 h en una NVIDIA B200, 83.724 tok/s, 60,04 GiB de VRAM pico) que explora estrategias de MoE latente con enrutamiento fino y técnicas de atención alternativa.

La relevancia ahora es fundamentalmente como referencia metodológica y de investigación: no es un modelo de propósito general compitiendo con LLMs de producción, sino un checkpoint de ablación que documenta arquitectura, presupuesto de FLOPs, datos y métricas BPB held-out con detalle auditable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con LatentMoE++ (MoE latente, 18 capas, `d=640`, GQA 8/4) |
| Parametros totales | 604.701.866 |
| Parametros activos | 96.509.354 |
| Longitud de contexto | 1.000 tokens (`T=1000`) durante entrenamiento |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se citan formatos GGUF/quant) |
| Idiomas soportados | Castellano (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura LatentMoE++ combina un transformer causal de 18 capas con un MoE latente de dimensión `ℓ=160` (`α=4`), dos subespacios `2 × 64` expertos con `top-6` y permutación alterna bloque/intercalada, y rango de escritura `320`. Incluye doble RMSNorm (`R(W_down x)` y `Pre-W_up R(M) * g_i` con ganancia radial acotada), SplineKAN-7 a ancho completo (`m=384`, `shared=1024`), *Global Exact Language-Weighted Quantile Balancing* (`λ=0,5`, `aux_weight=0`), máscara anti-fantasma (`σ >= 1e-6`), atención D1 *Latent-Key AttnRes* sobre valores U-Net completos y aislamiento del momento lento de AdEMAMix en routers y puertas. La atención usa GQA `8/4` (`Q=512`, `KV=256`), Canon-A/C `k=8`, XSA, GatedAttn y ValueRes; también incorpora `lex_v6` con 10 tablas `262k×96`, PLE `r=48`, ROSA en dos profundidades (`L0` y `L9`) y puntero multicapa de 4 cabezas con salida adaptativa `suffix_discount_v5`.

El entrenamiento se realizó sobre las primeras 500.000 filas de `rubenfb23/parametro-golfo-train` (commit `afaac338583a34e7437504a26f2bfb12f7424285`), sin filas repetidas, con ventana `T=1000`, tokenizador `spanislm-16k-baseline`, `B=50` (`micro=25`), 10.000 pasos y semilla 101. Se ejecutó en 1× NVIDIA B200 (Modal), 1,6446 h, 83.724 tok/s y 60,04 GiB de VRAM pico. Los FLOPs auditados son `2,9787 × 10¹⁷`, por debajo del límite de `3,00 × 10¹⁷` con margen del +0,71 %.

## Capacidades
- Generación de texto causal en castellano, catalán, gallego y euskera.
- Modelado de lenguaje de dominio amplio limitado al corpus Parámetro Golfo (aproximadamente 500 M tokens vistos).
- Soporte de ventana de contexto de 1.000 tokens únicamente.
- Enrutamiento MoE en espacio latente con dos subespacios y `top-6` por token.
- Capacidades de atención experimental (Canon-A/C, XSA, GatedAttn, ValueRes, Latent-Key AttnRes).
- Puntero multicapa de 4 cabezas y mecanismos `lex_v6`/PLE.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito.
- Etiquetas `think`: no mencionadas en la información disponible.

## Casos de uso
- Investigación de arquitecturas MoE latentes: el checkpoint permite reproducir ablaciones sobre tamaño de subespacios, número de expertos y estrategias de equilibrado (`Quantile Balancing`) comparando frente a los checkpoints intermedios `ck_010` a `ck_100`.
- Evaluación de atención alternativa en modelos pequeños: útil para medir el impacto de Canon-A/C y XSA frente a atención estándar en un presupuesto fijo de FLOPs.
- Punto de partida para planes de escala: el repo publica checkpoints a 50 M, 125 M, 250 M, 375 M y 500 M tokens, lo que permite extrapolar curvas de pérdida BPB frente a cómputo.
- Tokenización multilingüe con `spanislm-16k-baseline`: sirve para validar cobertura y eficiencia del tokenizador en es/ca/gl/eu sobre corpus held-out.
- Experimentos de destilación o continuar preentrenamiento: como modelo causal de 96,5 M parámetros activos, es viable afinar con recursos modestos para tareas de generación restringida en las cuatro lenguas.
- Estudio de técnicas de regularización del router (máscara anti-fantasma, `router_no_slow_mom`): útil para diagnosticar colapso de expertos en MoEs pequeños.

## Benchmarks y rendimiento
Resultados de `evals/bpb_heldout` v1.2 (`lm-eval==0.4.13`, `prefix_token_id=1`, FP32). Se reportan BPB (bits per byte) por idioma y ponderado, no benchmarks tipo MMLU/HumanEval/GSM8K.

| Checkpoint | Tokens | ES (40 %) | CA (20 %) | GL (20 %) | EU (20 %) | BPB ponderado | Δ vs baseline (`1,1688`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `ck_010` | 50 M | 1,1211 | 1,2491 | 1,3072 | 1,4259 | 1,2449 | −0,6094 (−32,86 %) |
| `ck_025` | 125 M | 1,0025 | 1,1147 | 1,1723 | 1,2787 | 1,1141 | −0,2987 (−21,14 %) |
| `ck_050` | 250 M | 0,9434 | 1,0378 | 1,0960 | 1,1862 | 1,0414 | −0,2236 (−17,68 %) |
| `ck_075` | 375 M | 0,9164 | 1,0016 | 1,0591 | 1,1445 | 1,0076 | −0,1900 (−15,87 %) |
| `ck_100` (EMA) | 500 M | 0,8988 | 0,9785 | 1,0355 | 1,1154 | 0,9854 | −0,1834 (−15,69 %) |
| `ck_100_raw` | 500 M | 0,8984 | 0,9779 | 1,0348 | 1,1148 | 0,9848 | −0,1840 (−15,74 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Inferencia en precisión nativa (FP32/BF16): el modelo tiene 604,7 M de parámetros totales; en BF16 requiere aproximadamente 1,2 GB de pesos, aunque el estado de activación del MoE y tablas `lex_v6` pueden añadir overhead.
- Entrenamiento de referencia: 1× NVIDIA B200 con 60,04 GiB de VRAM pico (batch total 50, micro 25) durante 1,6446 h.
- GPU recomendadas para inferencia: cualquier GPU consumer con >= 4 GB de VRAM en BF16/FP16; cabe holgadamente en RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100.
- Opciones de despliegue: al publicarse en safetensors, es directo cargarlo con `transformers` si el código del repo `cervanteslabs/parametro-golfo` define la arquitectura; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se reporta 83.724 tok/s en B200.

## Comparativa con modelos similares
No se han publicado comparativas oficiales con otros modelos. Los puntos de referencia más cercanos son los propios checkpoints intermedios de la misma familia (ver tabla de benchmarks) y el baseline con BPB ponderado `1,1688`. Como alternativas externas del mismo orden de magnitud no hay datos comparables en la información proporcionada.

| Modelo | Params totales | Params activos | Contexto | BPB ponderado (es/ca/gl/eu) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| `stable-latentmoe-pp-full-minigolfo-s101` (ck_100 EMA) | 604,7 M | 96,5 M | 1.000 | 0,9854 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `ck_050` (misma familia) | no disponible | no disponible | 1.000 | 1,0414 | Apache 2.0 | Hugging Face |
| `ck_075` (misma familia) | no disponible | no disponible | 1.000 | 1,0076 | Apache 2.0 | Hugging Face |
| Baseline Parámetro Golfo | no disponible | no disponible | 1.000 | 1,1688 | no disponible | no disponible |

## Limitaciones y advertencias
- Ventana de contexto muy corta (`T=1000` tokens), insuficiente para la mayoría de aplicaciones conversacionales o de generación de código en producción.
- Presupuesto de entrenamiento limitado a 500.000 filas y `<= 3,00e17` FLOPs: el modelo es un checkpoint de investigación, no un LLM listo para uso general.
- Riesgo de alucinación alto en dominios fuera del corpus Parámetro Golfo; no se documenta RLHF, DPO ni ajuste de instrucciones.
- Idiomas acotados a es, ca, gl y eu; no hay datos de calidad en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero no se indica auditoría de sesgos ni de seguridad.
- El repo ocupa 14,5 GB pese a los 604,7 M de parámetros, lo que sugiere múltiples checkpoints u otros artefactos; verificar qué ficheros se descargan antes de servir en producción.
- No se documentan integraciones listas con librerías estándar de inferencia (`transformers`, vLLM, llama.cpp), por lo que el despliegue requiere usar el código del repo `cervanteslabs/parametro-golfo`.
- Métricas reportadas (BPB) no son directamente comparables con benchmarks estándar tipo MMLU o HumanEval.

## Enlaces
- Hugging Face: <https://huggingface.co/EduardGM/stable-latentmoe-pp-full-minigolfo-s101>
- Dataset de entrenamiento: <https://huggingface.co/datasets/rubenfb23/parametro-golfo-train>
- Repositorio de código: <https://github.com/cervanteslabs/parametro-golfo/commit/c38f435ac40564107323ba45c63c2e111360b19c>
- Directorio experimental: `experimentos/latent-moe/` dentro del repositorio anterior.
