# Beling86/NemoChonk-Nano-95B-A7B-Derisked-MXFP4-W8A8

## Resumen

NemoChonk-Nano-95B-A7B-Derisked-MXFP4-W8A8 es una cuantizacion del modelo base Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked, publicada por el usuario Beling86 el 27 de diciembre de 2026. Se trata de un transformer de tipo mixture-of-experts (MoE) con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token, derivado de la familia Mistral. El checkpoint ocupa 52,351 GiB repartidos en 12 shards de 4,50 GiB o menos, lo que permite servirlo en una unica GPU Ampere SM80 de 64 GiB (NVIDIA CMP 170HX).

La aportacion tecnica principal es una receta de cuantizacion mixta: los 59.392 pesos de expertos enrutados se conservan en MXFP4 nativo (sin tocar, con escalas UE8M0), mientras que las 258 capas lineales del tronco se cuantizan a W8A8 INT8 mediante rotacion ortogonal por bloques Hadamard H_256 y GPTQ con Cholesky secuencial en Triton. Frente a la variante v1 con SmoothQuant y GPTQ, el autor reporta reducciones de KL media del 36,9 % y de la cola p99.9 del 52,9 % con el mismo tamano de checkpoint. La torre de vision (3,11 GiB, 276 tensores) se ha eliminado, por lo que el modelo es solo texto.

Es relevante ahora porque demuestra una via practica para ejecutar modelos MoE de casi 100.000 millones de parametros en hardware SM80 sin soporte nativo de MXFP4, usando el runtime Humming para los expertos y parches para vLLM que aplican la rotacion Hadamard en `_MistralW8A8Int8LinearMethod.apply`. El vocabulario completo es de 262.144 tokens y el modelo se publica como cuantizacion de pesos "derisked", pensada para evaluacion de despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con backbone hibrido (GDP: causal_conv1d + chunk_gated_delta_rule con num_householder=3 + RMSNormGated group_size=64; DSA NoPE MQA; 3-token MTP) |
| Parametros totales | 95B (nominal; 59.392 pesos MXFP4 de expertos enrutados) |
| Parametros activos | A7B, aproximadamente 7.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (expertos enrutados), W8A8 INT8 (258 lineales del tronco), W8A16 g128 pack-quantized INT8 (output.weight / LM head) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Shards de safetensors en 12 ficheros (<= 4,50 GiB cada uno), con params.json |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 28 capas de backbone y 1 capa MoE adicional de MTP (multi-token prediction de 3 tokens). Combinando un mixer de convolucion causal + gated delta rule (FLA `chunk_gated_delta_rule` con 3 transformaciones de Householder) con atencion MQA NoPE (DSA indexers), no es un transformer autoregresivo clasico sino un hibrido entre SSM y atencion. Los expertos enrutados usan cuantizacion MXFP4 nativa procedente del entrenamiento original (QAT), con escalas UE8M0, y se mantienen bit-exactos en esta cuantizacion (`KL = 0.000` en expertos enrutados).

Esta version concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento del checkpoint Derisked. La calibracion se realizo con 48 secuencias de 512 tokens (24.576 tokens) en modo block-sequential con el WideResidualConnection de 3 flujos exactos. Los 258 lineales del tronco se rotan con bloques Hadamard H_256 (alpha=0,0, sin distorsion SmoothQuant; divide exactamente 3072, 1536, 4096, 768 y 12288 sin padding) y se redondean con GPTQ Cholesky secuencial fusionado en Triton (block_size=128, damp_frac=0,01). Embebidos, routers, indexers DSA, `w_beta`, `w_decay`, `conv1d`, normas, `shared_experts.w2`, `ffn.ffn.w2` y `routed_expert_down_proj` se mantienen en BF16 como escudo de precision.

## Capacidades

- Generacion de texto y razonamiento autoregresivo con backbone hibrido SSM + MQA.
- Multi-token prediction (MTP) de 3 tokens, util para decodificacion especulativa.
- Vocabulario de 262.144 tokens que sugiere cobertura multilingue amplia, aunque el author no detalla que idiomas soporta.
- Razonamiento, codigo y matematicas: heredados del modelo base, sin resultados publicados que lo cuantifiquen en esta cuantizacion.
- Capacidades de vision: no, la torre de vision (3,11 GiB, 276 tensores) fue eliminada expresamente.
- Tool calling / function calling: no se menciona en la model card.
- Comportamiento agente y multi-step: no se menciona de forma explicita.
- Thinking mode o etiquetas think: no se menciona en la model card.
- No soporta audio.

## Casos de uso

- Despliegue en una unica CMP 170HX SM80: es el caso de uso literalmente marcado por el autor. Un MoE de 95B/A7B en 52,351 GiB cabe en 64 GiB de VRAM con margen para KV cache, siempre que se aplique el parche `mxfp4_routed_experts.py` y se ejecute el runtime Humming.
- Evaluacion de benchmarks de cuantizacion: la ficha incluye metricas de KL divergencia sobre 24 x 512 posiciones con PPL de referencia 3,690, lo que permite medir el coste real de la compresion frente al checkpoint BF16/MXFP4 sin cuantizar.
- Experimentacion con rotacion Hadamard en produccion: el parche para vLLM lee `hadamard_block_size: 256` del `params.json`, es no-op si recibe 0 y es compatible con CUDA graphs, lo que permite alternar entre versiones rotada y no rotada dentro del mismo pipeline.
- Servedores con vLLM en Ampere de 80 GB: los parches admiten tanto A100 como CMP 170HX; la cuantizacion de `output.weight` a W8A16 g128 ahorra 0,738 GiB de VRAM para KV cache.
- Generacion de codigo y asistente tecnico offline: al ser solo texto y con un LM head cuantizado a INT8, puede integrarse en entornos sin salida a internet donde no se necesita vision.
- Investigacion sobre outliers y outliers de activacion: las metricas p90/p95/p99/p99.9 KL permiten comparar estrategias (SmoothQuant vs Hadamard) y publicar analisis reproducibles sobre el mismo modelo base.

## Benchmarks y rendimiento

Resultados de KL divergencia sobre vocabulario completo (262.144) en FP32, evaluados sobre `24 x 512` (12.264 posiciones) disjuntas de retencion, con PPL profesor de 3,690:

| Metrica | v1 (SmoothQuant + GPTQ) | v2-H256 (esta release) | Delta vs v1 |
|---|---:|---:|---:|
| Checkpoint | 53,089 GiB | 53,089 GiB | 0,000 GiB |
| Mean KL (±SEM) | 0,003124 ± 0,000121 | 0,001973 ± 0,000069 | -36,9 % |
| Median KL | 0,000722 | 0,000397 | -45,0 % |
| p90 / p95 / p99 KL | 0,00728 / 0,01138 / 0,03005 | 0,00480 / 0,00755 / 0,02235 | -25,6 % (p99) |
| p99.9 / Max KL | 0,16028 / 0,97579 | 0,07548 / 0,43206 | -52,9 % / -55,7 % |
| Top-1 Agreement | 98,06 % | 98,14 % | +0,08 pp |
| Perplejidad (ref → cuant.) | 3,690 → 3,694 | 3,690 → 3,694 | 0,000 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible. Tampoco hay comparativa con otros modelos externos en la model card.

## Requisitos de hardware

- VRAM de inferencia: 52,351 GiB de pesos. Con una CMP 170HX de 64 GiB quedan aproximadamente 11,6 GiB para KV cache en array de 262.144 tokens y buffers de activacion.
- GPU objetivo declarada: NVIDIA CMP 170HX (Ampere SM80, 64 GiB). El parche de vLLM se verifico en SM80 en produccion.
- GPUs de gama alta con sm80 o superior: A100 80 GB, H100 80 GB admiten el checkpoint sin problemas de espacio; en A100 40 GB no cabe.
- Consumidor: no cabe en RTX 4090 24 GB ni en RTX 4080 ni similares. No se informa de ninguna ruta de descarga en 24 GB (GGUF o equivalente) en la informacion disponible.
- Despliegue: vLLM con el parche `vllm_patches/mxfp4_routed_experts.py` y runtime Humming para los expertos MXFP4. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este (NemoChonk-Nano-95B-A7B W8A8 MXFP4) | 95B totales / A7B | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, 35 descargas, 0 likes | Solo texto, cuantizado, requiere Humming y parche vLLM en SM80 |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B totales / A7B | no disponible | no disponible | HF (modelo base) | Multimodal, 59,00 GiB, incluye torre de vision |
| Literatura Mistral-20B/80B (referencia de familia) | 7B–80B | no disponible | Mistral licencia comercial / Apache | HF | Adoptan transformer MoE clasico, licencias distintas, pero no comparten receta Hadamard |

No se han identificado en la model card otros modelos de 95B/A7B o cuantizaciones W8A8 comparables con la misma receta.

## Limitaciones y advertencias

- El modelo es una cuantizacion, no un checkpoint entrenado: los errores de cuantizacion son irreducibles (KL medio 0,001973 y p99.9 0,07548), por lo que no debe usarse como sustituto de un checkpoint BF16 cuando se exige fidelidad alta.
- Solo texto: la torre de vision fue eliminada (276 tensores), por lo que no admite entradas de imagen.
- Requiere un parche de vLLM especifico y el runtime Humming para ejecutar los expertos MXFP4 en SM80; sin ellos, la carga en GPU no es posible tal cual.
- La licencia `mistral-5-ecosystem-open-weight-license` con `license: other` debe revisarse (LICENSE.md del repo) antes de uso comercial; no es Apache 2.0 ni MIT.
- El autor no publica los idiomas soportados; el vocabulario de 262.144 tokens es indicativo pero insuficiente para garantizar cobertura multilingue.
- Disponibilidad baja: 35 descargas y 0 likes en el momento de la ficha, y creado el 27 de diciembre de 2026. Es un artefacto reciente con poca validacion de la comunidad.
- Riesgo de alucinacion: no hay datos de evaluacion de tarea en la informacion disponible. El control de KL no garantiza calidad factual ni seguimiento de instrucciones.
- Peticiones de hardware: no cabe en GPU de consumo; requiere >= 64 GiB de VRAM con el checkpoint completo.
- No hay comparativa oficial con otros modelos ni números de MMLU, HumanEval o GSM8K; cualquier estimacion razonada de calidad respecto al modelo base debe validarse experimentalmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beling86/NemoChonk-Nano-95B-A7B-Derisked-MXFP4-W8A8
- Modelo base: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Guia de despliegue: `how_to_serve.md` (en el repositorio del modelo)
- Parche vLLM: `vllm_patches/mxfp4_routed_experts.py` (en el repositorio del modelo)
- Licencia: `LICENSE.md` (en el repositorio del modelo)
