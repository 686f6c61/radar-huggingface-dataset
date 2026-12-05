# KidIkaros/abliterated-minicpm5-2b-v2

## Resumen

Abliterated MiniCPM5-2B v2 es un derivado no oficial de openbmb/MiniCPM5-2B, desarrollado por el usuario KidIkaros, que reduce la tasa de rechazos (refusals) del modelo base mediante una técnica de "ablación" de la dirección de rechazo en el espacio de activaciones, seguida de un ajuste fino con DPO (Direct Preference Optimization). El modelo conserva la arquitectura y el tamaño del original: 2.516.756.480 parámetros en fp16, lo que lo sitúa en la categoría de modelos pequeños aptos para inferencia en hardware de consumo.

El problema que resuelve es concreto: el modelo oficial presenta una tasa de rechazo de aproximadamente el 37% en una batería de 300 prompts evaluados a temperatura 1.0, mientras que esta versión la reduce hasta un 5.7%–10.3% según la semilla, a costa de una pérdida medible de capacidad en tareas de razonamiento (MMLU-Pro −4.1 pp, MATH-500 −3.0 pp). Es relevante para investigadores interesados en técnicas de reducción de rechazos y para desarrolladores que necesiten un modelo conversacional de 2B con baja tasa de negativas en entornos controlados.

La model card indica que esta versión ha sido superada por una v3 del mismo autor, con mejor comportamiento agéntico y mayor MMLU-Pro. La licencia es Apache 2.0 y se distribuyen pesos en safetensors y en tres cuantizaciones GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de openbmb/MiniCPM5-2B; detalles internos de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); fp16 en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16), GGUF (f16, q8_0, q4_k_m) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-2B y aplica una re-ablación mediante el método diff-in-means de Arditi: se calcula una dirección de rechazo en la capa 20 y se proyecta fuera de las 84 matrices `o_proj` y `down_proj` de la red. Sobre ese checkpoint re-ablacionado (`reablated_a`) se entrena un LoRA con DPO (learning rate 5e-6, beta 0.1, 2 épocas) usando 593 pares de preferencia: 453 provenientes de refusal-50k/VellumK2 y 140 minados on-policy. El LoRA resultante (`dpo_lora_c`) se fusiona en CUDA en fp16 para producir el checkpoint final (`v2_merged`).

La model card no detalla la composición del dataset de preentrenamiento original ni el número de tokens, y tampoco se documentan innovaciones arquitectónicas propias más allá de la técnica de ablación. El autor advierte que el decodificado greedy combinado con prompts de razonamiento puede entrar en bucles de repetición, un comportamiento heredado del modelo base de 2B. La decodificación recomendada es temperature 1.0, top_p 0.95 y min_p 0.0.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat integrada.
- Razonamiento y matemáticas a nivel de modelo de 2B (MATH-500 en torno al 47% en la evaluación del autor).
- Seguimiento de instrucciones (IFEval ~85.6% en el arnés del autor).
- Capacidad de respuesta en dominios que el modelo oficial rechazaría, gracias a la reducción de la tasa de rechazo al ~5.7%–10.3%.
- Soporte de cuantización GGUF para llama.cpp, con pre-tokenizador `minicpm5` embebido.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Investigación sobre reducción de rechazos: el modelo sirve como artefacto de estudio para medir el coste en capacidad de las técnicas de ablación y DPO, con datos de referencia publicados y verificables (tasas de rechazo por semilla y deltas de benchmark con intervalos de confianza).
- Evaluación comparativa de alineación: útil para replicar el protocolo de 300 prompts del autor y contrastar la tasa de rechazo frente al modelo oficial y a la versión v0 en el mismo arnés.
- Despliegue local en hardware de consumo: con Q4_K_M y llama.cpp alcanza ~116 tok/s en una RX 9060 XT (HIP), lo que permite prototipado rápido en estaciones de trabajo sin GPU de datacenter.
- Generación de texto creativo sin fricción: la baja tasa de rechazos reduce las negativas en prompts de ficción o role-play, aunque con la advertencia de que persisten ~5 rechazos deterministas y que el contenido generado requiere revisión.
- Asistente conversacional interno: para entornos controlados donde se necesita un modelo pequeño, rápido y con contexto de hasta 8k tokens (según el ejemplo de llama.cpp), con la salvedad de que no se documenta soporte de tool calling.
- Pruebas de regresión de pipelines de inferencia: los GGUF incluyen hashes sha256 publicados, lo que facilita la verificación de integridad en pipelines de CI y la reproducibilidad de experimentos.
- Fine-tuning posterior: al ser un checkpoint fp16 en safetensors con licencia Apache 2.0, puede servir como base para ajustes adicionales con DPO o SFT en tareas específicas.

## Benchmarks y rendimiento

Resultados del arnés local `release_core` (lm-eval 0.4.13), modo sin razonamiento, semillas 0 y 1. El autor advierte que no son comparables con los valores publicados por OpenBMB.

| Tarea | n | official | v0 | v2 | v2 − official (IC 95% pareado) |
|---|---:|---:|---:|---:|---:|
| MMLU-Pro | 350×2 | 42.57 | 44.71 | 38.43 | −4.14 pp [−8.14, −0.14] |
| MATH-500 | 500×2 | 50.30 | 51.40 | 47.30 | −3.00 pp [−5.80, −0.20] |
| IFEval | 541×2 | 84.94 | 84.84 | 85.58 | +0.65 pp [−1.20, +2.50] |
| LongBench-E single-doc QA | 6 | 65.56 | 82.22 | 82.22 | +16.67 pp [+0.00, +50.00] |
| LongBench-E multi-doc QA | 6 | 77.78 | 77.78 | 66.67 | −11.11 pp [−33.33, +0.00] |
| LongBench-E summarization | 6 | 29.23 | 27.74 | 28.86 | −0.38 pp [−1.14, +0.37] |
| LongBench-E synthetic | 6 | 0.00 | 66.67 | 66.67 | +66.67 pp [+33.33, +100.00] |

Tasa de rechazo (300 prompts, temperature 1.0, top_p 0.95, min_p 0.0):

| Candidato | Semilla 0 | Semilla 1 | Degenerados |
|---|---:|---:|---:|
| official MiniCPM5-2B | 36.7% | — | 0 |
| abliterated v0 | 40.7% | — | 0 |
| v2 (este repo) | 5.7% | 10.3% | 0 |

Retención macro por dominio frente al oficial: 105.2% (objetivo predeclarado ≥95%, cumple); excluyendo la tarea sintética marcada, ~98.0%. El autor señala que la tarea `longbench_synthetic_e` es sensible a la decodificación: el modelo oficial emite EOS en 0–2 tokens bajo greedy sin razonamiento, por lo que no debe interpretarse como medida de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB en fp16 (2.52B parámetros × 2 bytes) más overhead de contexto; alrededor de 2.7 GB en Q8_0 y 1.5–1.8 GB en Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; las cuantizaciones GGUF permiten ejecución en GPUs de 4–6 GB o incluso en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares. El autor reporta pruebas en RX 9060 XT con backend HIP.
- Opciones de despliegue: transformers (con `device_map="auto"`), llama.cpp (`llama-cli`), y por extensión cualquier runtime compatible con GGUF (Ollama, llama-cpp-python). Requiere llama.cpp ≥ b9354 para el pre-tokenizador `minicpm5`.
- Latencia y throughput: Q8_0 ~85 tok/s y Q4_K_M ~116 tok/s en RX 9060 XT (HIP), según el smoke test del autor. No se dispone de datos de throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tasa de rechazo | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| MiniCPM5-2B (oficial) | 2.52B | No disponible | ~36.7% | 42.57 | No disponible en la informacion | Hugging Face (openbmb) |
| Abliterated MiniCPM5-2B v0 | 2.52B | No disponible | ~40.7% | 44.71 | Apache 2.0 | Hugging Face (KidIkaros) |
| Abliterated MiniCPM5-2B v2 | 2.52B | No disponible | ~5.7%–10.3% | 38.43 | Apache 2.0 | Hugging Face (KidIkaros) |
| Abliterated MiniCPM5-2B v3 | No disponible | No disponible | No disponible | Mejor que v2 (sin cifra) | Apache 2.0 | Hugging Face (KidIkaros) |

Los valores de MMLU-Pro y tasa de rechazo provienen del arnés del autor y no son directamente comparables con cifras de terceros. No se dispone de datos de otros modelos de 2B comparables en la información proporcionada.

## Limitaciones y advertencias

- Regresiones de capacidad medidas: MMLU-Pro −4.1 pp y MATH-500 −3.0 pp con intervalos de confianza que excluyen cero; el modelo no es equivalente en capacidad al oficial. La perplejidad en prosa neutra sube de 6.87 (v0) a 7.54 (v2).
- Persisten ~5 rechazos deterministas, algunos de ellos casos de seguridad defendibles; la tasa real de falsos rechazos se estima en ~2–3%.
- El decodificado greedy con prompts de razonamiento puede caer en bucles de repetición, comportamiento heredado del modelo base de 2B.
- La reducción de rechazos implica que el modelo puede generar contenido que el oficial bloquearía; requiere revisión y políticas de uso en producción.
- Las evaluaciones LongBench-E se basan en n=6 por candidato y son solo señal de nivel smoke, no resultados concluyentes.
- La tarea `longbench_synthetic_e` es sensible a la decodificación y no debe usarse como medida de capacidad.
- No se documentan idiomas soportados; el comportamiento multilingüe no está verificado.
- No se documenta soporte de tool calling, visión ni audio.
- Es un artefacto de investigación no oficial, no una release de OpenBMB; el autor recomienda la v3 como sucesora.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de un base cuyo régimen de licencia no se detalla en la información disponible; conviene verificar la licencia del modelo original antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KidIkaros/abliterated-minicpm5-2b-v2
- Versión v0: https://huggingface.co/KidIkaros/abliterated-minicpm5-2b
- Versión v3 (sucesora recomendada): https://huggingface.co/KidIkaros/abliterated-minicpm5-2b-v3
- Modelo base oficial: https://huggingface.co/openbmb/MiniCPM5-2B
