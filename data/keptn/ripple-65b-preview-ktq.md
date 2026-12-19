# keptn/ripple-65b-preview-ktq

## Resumen

Ripple-65B-Preview KTQ-v1 (DFlash2 Bundled) es una cuantización de tercera generación del modelo base `ricursiveAI/Ripple-65B-Preview`, publicada por el usuario keptn. Se trata de un modelo denso de 65.000 millones de parámetros con arquitectura `RicursiveForCausalLM` de 80 capas y atención híbrida deslizante/global NoPE en proporción 4:1, con una ventana de contexto nativa de 2 millones de tokens. La cuantización emplea el esquema KTQ-v1 (Knapsack Trellis Quant) con asignación de bits por tallo mediante Fisher bidireccional `H_out`, disponible en una escalera de seis niveles entre 2,875 y 6,000 bits por peso.

El paquete está diseñado específicamente para GPUs AMD RDNA 4 (Radeon RX 9070 de 16 GiB y Radeon AI PRO R9700 de 32 GiB) sobre el runtime Radiance con el plugin radiance-ktq. Cada contenedor `.rad` incluye el borrador especulativo oficial DFlash2 (profundidad 15), que según el autor proporciona una aceleración de decodificación de entre 2,8x y 3,7x. La relevancia actual reside en que ofrece una alternativa de despliegue de un modelo de 65B con contexto de 2M en hardware AMD de consumo y gama profesional, con pérdidas de fidelidad muy bajas respecto a BF16 (KL media de 0,000330 en el nivel m600).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RicursiveForCausalLM, transformer denso de 80 capas con atención híbrida deslizante/global NoPE 4:1 |
| Parametros totales | 65B (modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2M tokens nativos (modelo base); pools KV en vivo de 105.984 a 1,9M tokens según tier y configuración |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant) en niveles m287, m312, m412, m450, m500 y m600 (2,875 a 6,000 bpw) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.rad` (formato propietario de Radiance); repo de 228,3 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 80 capas con atención híbrida que alterna capas deslizantes y globales en proporción 4:1, sin codificación posicional (NoPE). La cuantización KTQ-v1 aplica una asignación de bits por tallo basada en Fisher bidireccional `H_out`, con bases `K2.5` a `K6.0` y post-procesados `post.swj` y `post.c9`. Cada contenedor incluye el borrador especulativo DFlash2 (profundidad 15) para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card proporcionada solo describe la cuantización y no el entrenamiento original.

## Capacidades

- Generación de texto autoregresiva con contexto nativo de hasta 2M tokens.
- Decodificación especulativa integrada mediante DFlash2 (profundidad 15, aceleración declarada de 2,8x a 3,7x).
- Atención híbrida deslizante/global NoPE 4:1, orientada a eficiencia en contextos largos.
- Cuantización con pérdida mínima: Top-1 de 99,34% frente a BF16 en el tier m600 y 97,14% en el tier m312.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Inferencia de contexto largo en una sola GPU de 32 GB: el tier m312 (26,94 GiB) permite servir el modelo en una Radeon AI PRO R9700 con un pool KV de 105.984 tokens con DFlash2 activo, adecuado para análisis de documentos extensos y resúmenes de repositorios completos.
- Despliegue en hardware AMD de consumo: el tier m287 (25,08 GiB) cabe en dos RX 9070 de 16 GiB en TP2 o en una R9700, permitiendo ejecutar un modelo de 65B en GPUs RDNA 4 sin depender de CUDA.
- Servicio de alta fidelidad en 2x R9700: el tier m450 (37,14 GiB) ofrece un Top-1 de 98,93% y KL media de 0,001110 con un pool KV de 524.288 tokens a concurrencia 8, apto para atención al cliente multi-turno con historial largo.
- Generación de código y razonamiento en pipelines internos: el tier m500 (40,86 GiB) alcanza un Top-1 de 99,07% y KL media de 0,000660, con un pool KV de más de 600.000 tokens en 2x 32 GB, adecuado para asistentes de código con contexto de proyecto completo.
- Evaluación de fidelidad de cuantización: la escalera de seis tiers con métricas KL publicadas (CSV `measurements/kl.csv`) permite a investigadores medir el impacto de la cuantización sobre el modelo base y elegir el punto de equilibrio precisión/memoria.
- Investigación sobre decodificación especulativa: el bundle DFlash2 incluido en cada contenedor sirve como banco de pruebas para estudiar el rendimiento de borradores especulativos de profundidad 15 en hardware RDNA 4 con ROCm.
- Despliegue con contexto de hasta 1,9M tokens: el tier m600 en 4x 32 GB ofrece un pool KV de 1,9M tokens, útil para tareas de recuperación sobre corpus masivos o análisis de series de documentos muy largas.

## Benchmarks y rendimiento

Datos de fidelidad de cuantización frente a BF16 (referencia `ricursiveAI/Ripple-65B-Preview`, PPL = 1,8793) medidos sobre MT-Bench (160 documentos, 40.638 posiciones, vocabulario completo de 100.352 tokens) en RDNA 4 (R9700) con Radiance 2.7.0 y ktq-2.7.0-r0.6.3:

| Modelo | Tamano `.rad` | KV | TP | KL media | Top-1 | PPL |
|---|---:|---|---:|---:|---:|---:|
| BF16 (referencia) | 121,00 GiB | bf16 | 1 | 0,000000 | 100,00% | 1,8793 |
| ktq-v1-m600-dflash2 | 48,28 GiB | bf16 | 2 | 0,000317 | 99,35% | 1,8778 |
| ktq-v1-m600-dflash2 | 48,28 GiB | i8 | 2 | 0,000330 | 99,34% | 1,8780 |
| ktq-v1-m500-dflash2 | 40,86 GiB | bf16 | 2 | 0,000645 | 99,07% | no disponible |

Rendimiento de decodificación declarado por el autor (BetterBench):

| Tier | Tamano | Top-1 vs BF16 | KL media | Decode |
|---|---:|---:|---:|---:|
| m312 | 26,94 GiB | 97,14% | 0,006562 | 50,1 t/s (300 W) |
| m450 | 37,14 GiB | 98,93% | 0,001110 | 78,1 t/s (300 W) |
| m500 | 40,86 GiB | 99,07% | 0,000660 | 83,2 t/s (230 W) |
| m600 | 48,28 GiB | 99,34% | 0,000330 | 78,3 t/s (230 W) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estática en vivo por tarjeta (Radiance 2.7.0, DFlash2 activo, KV i8, `token_embd.weight` en RAM del host): 23,87 GiB (m600, TP2), 20,16 GiB (m500, TP2), 18,30 GiB (m450, TP2), 16,91 GiB (m412, TP2), 25,97 GiB (m312, TP1) y 24,12 GiB (m287, TP1).
- GPU objetivo: AMD RDNA 4, concretamente Radeon RX 9070 (16 GiB) y Radeon AI PRO R9700 (32 GiB).
- Configuraciones admitidas: 1x 32 GB (m312, m287), 2x 32 GB en TP2 o 4x 16 GB (m412, m450, m500, m600), y 4x 32 GB para contexto de hasta 1,9M tokens con m600.
- No cabe en GPUs de consumo con menos de 16 GiB; el tier mínimo (m287, 25,08 GiB) requiere una R9700 o dos RX 9070 en TP2.
- Despliegue: runtime Radiance con plugin radiance-ktq (versión ktq-2.9.0-r0.6.10 o superior); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 50,1 y 83,2 tokens por segundo según tier en BetterBench a 230-300 W, con aceleración especulativa DFlash2 de 2,8x a 3,7x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Formato |
|---|---|---|---|---|---|
| Ripple-65B-Preview KTQ-v1 (m600) | 65B denso | 2M nativos | Apache 2.0 | AMD RDNA 4 (2x 32 GB) | `.rad` (48,28 GiB) |
| Ripple-65B-Preview BF16 (base) | 65B denso | 2M nativos | Apache 2.0 | Multi-GPU, 121 GiB | Safetensors/BF16 |
| Alternativas de 65-70B en cuantización estándar | 65-70B | variable | variable | NVIDIA/AMD | GGUF, GPTQ, AWQ |

No se dispone de datos de modelos comparables de terceros en la información proporcionada; la única referencia directa es el propio modelo base sin cuantizar, que ocupa 121,00 GiB frente a los 48,28 GiB del tier m600 con una pérdida de Top-1 de 0,65 puntos porcentuales.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: el tier m312 pierde 2,86 puntos porcentuales de Top-1 respecto a BF16 (97,14% frente a 100%) y multiplica por 20 la KL media respecto al tier m600.
- El formato `.rad` y el runtime Radiance son específicos del ecosistema del autor; no hay interoperabilidad declarada con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- El soporte está orientado exclusivamente a GPUs AMD RDNA 4 con ROCm; no se documenta funcionamiento en NVIDIA ni en GPUs AMD anteriores.
- El modelo base está en estado "Preview"; no se documenta si es una versión final o sujeta a cambios.
- No se dispone de información sobre sesgos, idiomas soportados, riesgo de alucinación ni capacidades de tool calling del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el borrador DFlash2 provienen de `ricursiveAI`, cuyas condiciones adicionales no se detallan en la información disponible.
- El repositorio ocupa 228,3 GB, por lo que la descarga completa requiere espacio en disco considerable aunque solo se use un tier.
- El contexto efectivo en producción está limitado por el pool KV en vivo, que varía entre 105.984 tokens (m312 en 1x 32 GB) y 1,9M tokens (m600 en 4x 32 GB), muy por debajo de los 2M nativos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/ripple-65b-preview-ktq
- Modelo base: https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- Borrador DFlash2: https://huggingface.co/ricursiveAI/Ripple-65B-Preview-DFlash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Configuración de servicio TP2: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/ripple-65b-tp2.yaml
