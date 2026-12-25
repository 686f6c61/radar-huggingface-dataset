# 0xRowdy/LFM2.5-8B-A1B-EXL3

## Resumen

LFM2.5-8B-A1B-EXL3 es una cuantización en formato EXL3 (ExLlamaV3) del modelo MoE LiquidAI/LFM2.5-8B-A1B, publicada por el usuario 0xRowdy. El modelo base es un transformer MoE de 24 capas (2 densas y 22 MoE con 32 expertos por capa y top-4), 128.000 tokens de vocabulario y 128K de contexto nativo, empaquetado en BF16 con 15,77 GiB. La cuantización reduce el peso a 4,61 GiB (4,0 bpw) o 3,65 GiB (3,0 bpw) manteniendo las proyecciones críticas (short-conv, atención Q/K/V/O y `lm_head`) a 6,0 bpw.

El autor acompaña la cuantización con una auditoría de divergencia KL frente al profesor BF16, planes de poda REAP reutilizables y evaluaciones de recuperación de aguja en contexto largo (hasta 64K verificado) y de tool calling nativo. Es relevante porque documenta de forma reproducible el compromiso fidelidad/tamaño/velocidad en GPUs de consumo (RTX 5090 32 GB), y porque concluye que cuantizar antes de podar supera a podar antes de cuantizar en MoE de 32 expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Lfm2MoeForCausalLM`), 24 capas: 2 densas + 22 MoE, 32 expertos/capa, top-4, 6 capas de atención completa + 18 short-conv |
| Parametros totales | 2.472.831.424 (metadatos Hub); el modelo base se describe como 8B-A1B (8B totales, ~1B activos) |
| Parametros activos | ~1B (según nomenclatura A1B del modelo base) |
| Longitud de contexto | 128K nativo; recuperación verificada hasta 64K en las pruebas del autor |
| Tipos de cuantizacion | EXL3 (ExLlamaV3): 4,0 bpw y 3,0 bpw en expertos MoE; 6,0 bpw en short-conv, Q/K/V/O y `lm_head`; 5,0 bpw en MLP densas; `embed_tokens` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (hereda la del modelo base LiquidAI/LFM2.5-8B-A1B) |
| Formato de pesos | safetensors (EXL3 / exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 24 capas, de las cuales 2 son densas y 22 son capas MoE con 32 expertos y enrutamiento top-4. Combina 6 capas de atención completa con 18 capas de convolución corta (short-conv), lo que reduce el coste de atención en secuencias largas. Vocabulario de 128.000 tokens y contexto nativo de 128K. El checkpoint BF16 ocupa 15,77 GiB.

La cuantización EXL3 se realizó con ExLlamaV3 1.5.1 sobre un contenedor atestado de TabbyAPI, con asignación de precisión diferenciada (`-hb 6 -hq`): 6,0 bpw para proyecciones sensibles, 5,0 bpw para MLP densas, BF16 para embeddings y 4,0 o 3,0 bpw para los bloques de expertos enrutados. La calibración REAP usó 363 secuencias y 208.391 tokens observados en 5 dominios (systems, code, tool, math, science), con 704/704 slots MoE observados y 0 slots muertos. Se auditó la divergencia KL forward frente al profesor BF16 con log-softmax en FP64 y bootstrap de 2.000 muestras (seed=0), y se incluyen planes de poda deterministas (k28, k27, k24 en variantes massmax, balanced, global y freq-global) junto con una auditoría de especialización por dominio.

## Capacidades

- Generación de texto y razonamiento en modo thinking (el autor menciona etiquetas think y recomienda `max_new_tokens=512` para evitar truncarlas).
- Tool calling / function calling nativo: 5/6 aciertos en la prueba de restraint del autor (con un fallo por `gpu_index=0` frente a `1`).
- Recuperación de aguja en contexto largo: PASS verificado a 8K, 32K y 64K; FAIL en 120K (límite declarado por el autor).
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.
- Razonamiento multi-paso y uso como agente: soportado por el modelo base, aunque no hay evaluación específica publicada en la información disponible.

## Casos de uso

- Servicio de inferencia en una sola GPU de consumo: el checkpoint de 4,0 bpw (4,61 GiB) cabe en RTX 5090 32 GB con KV cache FP16 a 128K y ofrece 463,7–471,0 tok/s de decodificación, adecuado para servir el modelo en local con TabbyAPI/ExLlamaV3.
- Recuperación sobre documentos largos: el modelo pasa pruebas de aguja a 64K, por lo que puede usarse para preguntas y respuestas sobre contratos, informes o bases de código extensas dentro de ese límite.
- Asistentes con tool calling: el 5/6 en restraint y el soporte nativo de function calling permiten integrarlo en agentes que consultan APIs o ejecutan herramientas, con la cautela del fallo observado en el parámetro `gpu_index`.
- Evaluación de cuantizaciones y poda MoE: los planes REAP y las observaciones incluidas en `reap_observations/` permiten a investigadores reproducir escaleras de poda (k28, k27, k24) sin repetir pasadas de observación en BF16.
- Despliegue con presupuesto de VRAM ajustado: la variante de 3,0 bpw (3,65 GiB) ofrece 507,1 tok/s con KL 0,1071 y 85,92% de acuerdo top-1, útil cuando prima la velocidad y el espacio frente a la fidelidad.
- Generación de código y matemáticas en pipelines locales: el corpus de calibración cubre code, math y systems, y el modelo base está orientado a tareas de razonamiento; puede integrarse en flujos de autocompletado o revisión con contexto largo.
- Investigación sobre especialización de expertos: la auditoría de dominio (`domain_specialization_audit.json`) permite analizar qué expertos son especialistas (por ejemplo L18.E05 con 14,4% de masa en science) y diseñar podas selectivas.

## Benchmarks y rendimiento

| Checkpoint / comparación | Tamano safetensors | KL forward medio (nats) | IC 95% bootstrap | Acuerdo top-1 | Decode RTX 5090 |
|---|---:|---:|---|---:|---:|
| Alineación cross-engine (EXL3 FP16 vs PyTorch BF16) | 15,77 GiB | 0,01557 | [0,01258, 0,01867] | 95,02% | — |
| EXL3 4,0 bpw (`-hb 6 -hq`) vs BF16 | 4,61 GiB | 0,05289 | [0,04585, 0,06016] | 90,31% | 463,7–471,0 tok/s |
| EXL3 4,0 bpw vs EXL3 FP16 | 4,61 GiB | 0,05096 | [0,04453, 0,05772] | 90,36% | 463,7–471,0 tok/s |
| EXL3 3,0 bpw (`-hb 6 -hq`) vs BF16 | 3,65 GiB | 0,10713 | [0,09453, 0,11949] | 85,92% | 507,1 tok/s |
| REAP-massmax k27 (15,6%) BF16 vs original | 13,52 GiB | 0,21597 | [0,19379, 0,23667] | 81,32% | — |
| REAP-k27 + EXL3 4,0 bpw vs original | 4,04 GiB | 0,22896 | [0,20532, 0,25117] | 80,23% | 469,2 tok/s |
| REAP-k27 + EXL3 4,0 bpw vs k27 BF16 | 4,04 GiB | 0,05012 | [0,04410, 0,05587] | 90,28% | — |

Pruebas de aguja y tool calling (KV cache FP16, `max_seq_len=131072`, greedy):

| Checkpoint | 8K | 32K | 64K | 120K | Prefill 32K–64K | Tool calling + restraint |
|---|---|---|---|---|---:|---|
| EXL3 4,0 bpw | PASS | PASS | PASS | FAIL | 27,8–30,8K tok/s | 5/6 |
| EXL3 3,0 bpw | PASS | PASS | PASS | FAIL | 27,8–30,9K tok/s | 5/6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 4,61 GiB de pesos en la variante 4,0 bpw y 3,65 GiB en la 3,0 bpw; a esto hay que sumar la KV cache (FP16 en las pruebas del autor) y el overhead del runtime.
- GPU recomendada: NVIDIA RTX 5090 32 GB (Blackwell SM120), plataforma usada para todas las mediciones.
- Cabe en GPU de consumo: sí, con 4,61 GiB o 3,65 GiB de pesos cabe en GPUs de 8 GB o más, aunque el contexto de 128K con KV cache FP16 exige más memoria.
- Opciones de despliegue: ExLlamaV3 1.5.1+cu132.torch2.11.0 y TabbyAPI (contenedor `ghcr.io/0xsero/tabbyapi-exl3`). El formato EXL3 no es compatible con llama.cpp, Ollama ni vLLM en la información disponible.
- Rendimiento medido: 463,7–471,0 tok/s (4,0 bpw), 507,1 tok/s (3,0 bpw) y prefill de 27,8–30,9K tok/s en 32K–64K sobre RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KL vs BF16 / acuerdo top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-EXL3 4,0 bpw | 4,61 GiB (EXL3) | 128K | 0,05289 / 90,31% | other | Hugging Face |
| LFM2.5-8B-A1B-EXL3 3,0 bpw | 3,65 GiB (EXL3) | 128K | 0,10713 / 85,92% | other | Hugging Face |
| REAP-k27 + EXL3 4,0 bpw | 4,04 GiB | 128K | 0,22896 / 80,23% vs original | other | Incluido en el bundle |
| LiquidAI/LFM2.5-8B-A1B (BF16) | 15,77 GiB | 128K | referencia | other | Hugging Face |

El autor concluye que EXL3 3,0 bpw domina a REAP-k27 + EXL3 4,0 bpw en fidelidad (KL 2,14× menor) y velocidad (507,1 frente a 469,2 tok/s), por lo que recomienda cuantizar antes de podar en MoE de 32 expertos. No hay comparación con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Licencia "other": hereda las condiciones de LiquidAI/LFM2.5-8B-A1B; es necesario revisar los términos del modelo base antes de uso comercial.
- El modelo falla la prueba de aguja a 120K pese al contexto nativo de 128K; el autor lo declara como límite honesto.
- Tool calling con 5/6 aciertos: hay un fallo observado en el parámetro `gpu_index` (0 frente a 1) que conviene validar en producción.
- La cuantización 3,0 bpw reduce el acuerdo top-1 al 85,92% y multiplica por dos la KL respecto a 4,0 bpw; para tareas sensibles a fidelidad se recomienda 4,0 bpw.
- El formato EXL3 solo funciona con ExLlamaV3/TabbyAPI; no hay soporte en llama.cpp, Ollama o vLLM según la información disponible.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe.
- Requiere `max_new_tokens=512` o superior para no truncar el bloque de etiquetas think en modo razonamiento.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/0xRowdy/LFM2.5-8B-A1B-EXL3
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Contenedor TabbyAPI EXL3: ghcr.io/0xsero/tabbyapi-exl3@sha256:0f83e6198dc3be2561652d8df2525a7d1a69733e12fc8e25cbc5bc319a8a3ad1
- Toolkit de auditoría: 0xSero/model-toolkit (kl-divergence, reap-pruning, evidence) y 0xSero/moe-compress (referenciados en la model card, sin URL directa en la información disponible)
