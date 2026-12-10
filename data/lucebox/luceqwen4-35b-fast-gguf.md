# Lucebox/LuceQwen4-35B-Fast-GGUF

## Resumen

LuceQwen4-35B-Fast-GGUF es una compilación afinada en pesos (weight-tuned) del modelo Qwen4-35B-A3B de Alibaba Qwen Team, publicada por Lucebox bajo licencia Apache 2.0. Se distribuye como checkpoints GGUF de dos shards que se cargan directamente en `luce_server` y en `llama.cpp` sin cambios de prompt, plantilla ni runtime. El objetivo declarado es reducir el "overthinking" del modelo base: respuestas finales más cortas con la misma o mejor precisión, lo que se traduce en una aceleración extremo a extremo de 2,62x en las pruebas del autor.

El modelo base es un MoE híbrido de 35B con 3B de parámetros activos, que combina atención lineal Gated DeltaNet con atención QSA, incorpora una tabla PLE de n-gramas de 20,5B de parámetros y un drafter MTP especulativo embebido en `blk.40`. Lucebox solo ajusta la ruta compartida (atención compartida, atención lineal y proyecciones de expertos compartidos), manteniendo bit a bit los 691 expertos MoE enrutados, el drafter MTP, el LM head, el indexador QSA y la tabla PLE del shard 2.

La relevancia práctica es doble: por un lado, demuestra que el ajuste quirúrgico de un subconjunto pequeño de tensores puede recortar un 50,6% los tokens generados con una pérdida de precisión de 0,8 puntos en el conjunto combinado de 130 problemas; por otro, el aumento de la tasa de aceptación del drafter MTP (de 74,67% a 77,63%) eleva la velocidad de decodificación un 18,0% sin tocar el drafter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet (atención lineal) + QSA (atención compartida), con drafter MTP especulativo embebido en `blk.40` y tabla PLE de n-gramas |
| Parámetros totales | 56.376.690.560 (56,38B, según safetensors); el modelo base se denomina 35B |
| Parámetros activos | 3B (MoE con 256 expertos enrutados) |
| Longitud de contexto | Hasta 256K con caché KV `Q8_0` (según nota del build `UD-Q4_K_XL`); no se especifica el máximo nativo del modelo base |
| Tipos de cuantización | `UD-Q4_K_XL` (Q4_K/Q5_K/Q6_K en MoE + Q8_0 en denso/compartido + Q6_K head + Q5_K MTP), `IQ4_NL`, `Q8_0` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards por cuantización) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE híbrido que intercala capas de atención lineal Gated DeltaNet con capas de atención QSA (atención compartida por capas), e incluye una tabla PLE (per-layer embedding) de n-gramas de 20,5B de parámetros que actúa como memoria léxica y un drafter MTP (multi-token prediction) especulativo embebido en la capa `blk.40`. El modelo tiene 40 capas y 256 expertos enrutados.

Lucebox aplica un ajuste quirúrgico únicamente sobre la ruta compartida: las proyecciones de atención compartida (QSA), atención lineal (Gated DeltaNet) y expertos compartidos, en total 250 tensores en PyTorch (220 en GGUF `Q8_0`, 1,39 GiB). El método es DPO anclado por KL orientado a razonamiento conciso, con el objetivo de acortar las cadenas de razonamiento sin degradar la precisión. El resto de tensores se mantiene idéntico al layout oficial Unsloth Dynamic v3.1 `UD-Q4_K_XL`: los 691 expertos MoE, el drafter MTP, el LM head, el indexador QSA y la tabla PLE del shard 2 (10,73 GiB). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional y razonamiento con modo "thinking" controlable mediante `reasoning_effort` (`off`, `low`, `high`); en `off` emite 0 tokens de razonamiento.
- Razonamiento matemático (MATH-500) y resolución de problemas de nivel competición.
- Generación de código y ejecución funcional (HumanEval), con 40/40 en el benchmark sin restricción de tokens en BF16.
- Tool calling / function calling: llamadas simples, paralelas, SQL, edición de ficheros, restricción de no usar herramientas y multi-turno con resultados de herramientas (8/8 en las pruebas del autor).
- Seguimiento de restricciones multi-regla en prompts de sistema largos (12/12 en LongSysPrompt-12).
- Decodificación especulativa integrada mediante el drafter MTP `blk.40`, con tasa de aceptación media del 77,63%.
- Capacidad multilingüe: limitada al inglés según la model card.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 256K tokens con caché KV `Q8_0`, y el modo `reasoning_effort="off"` permite respuestas rápidas sin tokens de razonamiento cuando la latencia prima sobre la precisión.
- Generación de código en producción: soporta tool calling (incluida edición de ficheros y SQL) y HumanEval 40/40 en BF16, lo que permite integrarlo en pipelines de CI/CD para generación y corrección de parches con llamadas a herramientas del entorno.
- Asistentes de razonamiento matemático: MATH-500 al 77,5% con solo 14.245 tokens generados, adecuado para tutores o verificadores donde el coste por consulta importa.
- Despliegue en GPU de consumo: el build `IQ4_NL` (19,28 GiB) cabe en GPUs de 24 GB con la tabla PLE en `mmap` de CPU, lo que habilita prototipos locales de agentes con tool calling.
- Agentes multi-paso con restricciones: LongSysPrompt-12 al 100% con un 57,6% menos de tokens, útil para orquestadores que imponen reglas estrictas de formato y seguridad.
- Servicio de inferencia en AMD ROCm: el benchmark oficial se ejecutó en `luce_server` con ROCm sobre una R9700 de 32 GB, por lo que es una opción validada para estaciones de trabajo AMD.
- Evaluación comparativa de builds: al conservar el shard 2 PLE bit a bit, permite reutilizar el `UD-Q4_K_XL-00002-of-00002.gguf` de Unsloth sin re-descarga, lo que simplifica los A/B tests frente al modelo base.

## Benchmarks y rendimiento

Benchmark en vivo con `luce_server` sobre ROCm, `UD-Q4_K_XL`, caché KV `Q8_0`, MTP `blk.40` activo, `max_concurrency=4`, `reasoning_effort="high"`, `temp=0.0`:

| Benchmark (split test) | Base Qwen4-35B-A3B | LuceQwen4-35B-Fast | Tokens Δ | Aceleración |
|---|---:|---:|---:|---:|
| MATH-500 (0:40) | 32/40 (80,0%) · 23.573 tok · 222,3 s | 31/40 (77,5%) · 14.245 tok · 131,8 s | -39,6% | 1,69x |
| HumanEval (0:40, exec) | 40/40 (100,0%) · 17.875 tok · 275,5 s | 39/40 (97,5%) · 8.507 tok · 87,4 s | -52,4% | 3,15x |
| MMLU-Pro (0:50, 10-way) | 45/50 (90,0%) · 31.440 tok · 454,1 s | 46/50 (92,0%) · 13.227 tok · 143,6 s | -57,9% | 3,16x |
| Combinado (130 problemas) | 117/130 (90,0%) · 72.888 tok · 951,9 s | 116/130 (89,2%) · 35.979 tok · 362,8 s | -50,6% | 2,62x |
| LongSysPrompt-12 | 12/12 (100,0%) · 4.308 tok · 72,4 s | 12/12 (100,0%) · 1.826 tok · 26,3 s | -57,6% | 2,75x |
| ToolCall-8 / EffortModes-6 / Integrity-6 | 19/20 (8/8, 6/6, 5/6) | 19/20 (8/8, 6/6, 5/6) | -23,6% TC | — |

Benchmark sin restricción en BF16 con vLLM (`max_tokens=4096`, sin terminador forzado de thinking):

| Métrica | Base Qwen4-35B-A3B | LuceQwen4-35B-Fast | Delta |
|---|---:|---:|---:|
| Precisión combinada 130 | 107/130 (82,3%, 6 truncados) | 114/130 (87,7%, 40/40 HumanEval) | +5,4 pp |
| Tokens de salida totales (130) | 88.247 (678,8/pregunta) | 44.445 (341,9/pregunta) | -49,6% |
| Aceleración wall-clock (130) | 82,7 s | 41,2 s | 2,01x |
| Preservación de prosa genérica (held-out) | 0,0000 nats / 100,0% | 0,0179 nats KL / 92,8% Top-1 | 16 pasajes no vistos |

Aceptación del drafter MTP: 74,67% → 77,63% (+2,96 pp, 3,445 → 3,555 tok/paso) y decodificación en vivo de 22,53 → 26,59 tok/s por stream con C=4 (+18,0%).

## Requisitos de hardware

- `UD-Q4_K_XL`: 23,02 GiB de tronco + 10,73 GiB de shard PLE; validado en una AMD Radeon R9700 de 32 GB con caché KV `Q8_0` a 256K.
- `IQ4_NL`: 19,28 GiB de tronco + 10,73 GiB de PLE; cabe en GPUs de 24 GB si la tabla PLE se sirve por `mmap` desde CPU.
- `Q8_0`: 35,61 GiB de tronco + 20,27 GiB de PLE; orientado a estaciones de trabajo y sistemas con 64–192 GB de memoria unificada.
- GPU recomendadas: Radeon R9700 (32 GB, ROCm, validada por el autor); para el build `Q8_0`, GPUs o sistemas de memoria unificada con 64 GB o más.
- Despliegue: `luce_server` (backend ROCm) y `llama.cpp`; compatible con endpoints (`endpoints_compatible`). No se mencionan vLLM, TGI ni Ollama para los GGUF, aunque el benchmark BF16 se hizo con vLLM sobre el modelo sin cuantizar.
- Latencia y throughput medidos: 26,59 tok/s por stream con concurrencia 4 en la configuración ROCm indicada; 41,2 s para 130 preguntas en BF16 con vLLM frente a 82,7 s del base.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| LuceQwen4-35B-Fast | 56,38B (nominal 35B) | 3B | hasta 256K (KV Q8_0) | Apache 2.0 | GGUF | Build afinado para razonamiento conciso; 2,62x más rápido que su base en el benchmark del autor |
| Qwen4-35B-A3B (base) | 56,38B (nominal 35B) | 3B | no disponible | Apache 2.0 | safetensors / GGUF (Unsloth) | Punto de partida; 90,0% combinado en el benchmark del autor |
| Unsloth `UD-Q4_K_XL` de Qwen4-35B-A3B | 56,38B (nominal 35B) | 3B | no disponible | Apache 2.0 | GGUF | Layout de cuantización reutilizado por Lucebox; shard 2 PLE bit a bit idéntico |

No se dispone en la información proporcionada de comparaciones con modelos de otros fabricantes de la misma categoría.

## Limitaciones y advertencias

- El ajuste está orientado a razonamiento conciso: la preservación de prosa genérica medida es de 92,8% Top-1 y 0,0179 nats KL, por lo que puede haber deriva estilística en texto libre no técnico.
- En el benchmark en vivo, la precisión combinada baja 0,8 pp respecto al base (89,2% frente a 90,0%), con un fallo adicional en MATH-500 y otro en HumanEval.
- Solo soporta inglés según la model card; no se declaran capacidades multilingües.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de seguridad más allá de los 32 checks extra de seguridad y tool calling del autor.
- El rendimiento reportado (2,62x, 26,59 tok/s) se midió en una configuración concreta (ROCm, `luce_server`, R9700, C=4, `temp=0.0`); no es extrapolable a otros backends o GPUs sin validación.
- El shard PLE de 10,73 GiB debe servirse por `mmap` desde CPU en GPUs de 24 GB; sin ese mecanismo el build `IQ4_NL` no cabe.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B; conviene verificar la model card original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de los resultados del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Lucebox/LuceQwen4-35B-Fast-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de `luce_server`: https://github.com/Luce-Org/lucebox
