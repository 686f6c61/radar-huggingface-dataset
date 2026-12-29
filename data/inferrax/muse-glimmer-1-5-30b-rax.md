# Inferrax/Muse-Glimmer-1.5-30B-rax

## Resumen

Muse-Glimmer-1.5-30B-rax es un checkpoint empaquetado en formato `.rax` v1 del modelo Muse Glimmer 1.5 30B, publicado por Inferrax para su ejecución en Apple Silicon mediante el runtime Inferrax (implementado en Rust sobre Metal). Se trata de un transformer denso de 52 capas con atención deslizante y global, cuantizado de forma nativa en 4 bits afín y acompañado de un modelo borrador DFlash2 (`block_size=16`) que se adjunta automáticamente para decodificación especulativa.

El problema que resuelve es la inferencia de un modelo de 30B con contexto largo (hasta 1M de posiciones declaradas en arquitectura, 131K en los benchmarks publicados) en memoria unificada de Macs de 24 GiB en adelante. El autor reporta mejoras de entre +19% y +53% en prefill y de +18% y +73% en decode frente a Apple MLX 0.32.5 NAX con DFlash2, con un pico de 17,33 GiB a 131K usando caché KV INT8.

Es relevante ahora porque propone un stack alternativo a MLX para modelos de 30B en Apple Silicon, con caché de prefijo en SSD persistente entre reinicios (TTFT de 29,84 s a 0,65 s en un prompt de 24.344 tokens) y verificación de integridad SHA-256 por shard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` / `muse_glimmer_text`: transformer denso de 52 capas con atención deslizante + global |
| Parametros totales | No disponible de forma explícita (denominación comercial "30B"; `hidden_size=6656`, `intermediate=19.968`, `vocab=202.048`) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131K en benchmarks y configuración recomendada; `1M` de posición máxima declarada en arquitectura |
| Tipos de cuantizacion | 4-bit afín nativo (`g64` en el backbone de texto) + SmoothQuant (`alpha=0.45`) W4I8 NAX para prefill largo; caché KV opcional en INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rax` v1 (alineado a 256 bytes, SHA-256 verificado por shard): 5 shards `model-00001-of-00005.rax` a `model-00005-of-00005.rax` + `manifest.rax.json` |

Datos adicionales del empaquetado: 2.872 tensores en total (718 BF16, 1.436 F16, 718 U32); tamaño del repositorio de 21,40 GiB (16,21 GiB en los 5 shards `.rax` y 5,16 GiB del asistente DFlash2). El repositorio de Hugging Face ocupa 23,0 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 52 capas con `hidden_size=6656`, dimensión intermedia de 19.968 y vocabulario de 202.048 tokens, combinando capas de atención deslizante con capas de atención global. Los pesos se almacenan en precisión 4-bit afín nativa con agrupación `g64` en el backbone de texto, y el pipeline aplica SmoothQuant con `alpha=0.45` para la ruta W4I8 NAX orientada a prefill largo. El checkpoint incluye un asistente de especulación DFlash2 de 5 capas, con `block_size=16`, montado sobre las capas `[1, 13, 25, 37, 49]` y adjuntado automáticamente al servir.

El checkpoint se acompaña de optimizaciones de runtime: decodificación con un único command buffer (`1 wait/tok`), caché KV INT8, y caché de prefijo persistente en SSD con verificación CRC32C que no consume RAM en reposo. El autor reporta una divergencia casi nula frente a Apple MLX (`0.00001` KLD medio en FP16 y `0.00016` en INT8 en decode, 100% de acuerdo Top-1, PPL 20,368 frente a 20,370) y paridad bit-exacta SHA-256 entre modo Plain y DFlash2. No hay información disponible sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Contexto largo: evaluado con prueba de aguja (needle) al 100% de acierto en las 6 longitudes probadas, de 30 tokens a 131K.
- Decodificación especulativa integrada mediante el asistente DFlash2, con paridad bit-exacta respecto al modo denso sin borrador.
- Servicio de API compatible con el endpoint `/v1/chat/completions`.
- Lanzadores de agentes de una sola orden para `claude`, `opencode`, `codex`, `xerxes` y `hermes`.
- Caché de prefijo persistente en disco entre reinicios del servidor.
- Ejecución en Apple Silicon sobre Metal 4.1 NAX con memoria unificada.
- No se documentan capacidades de visión, audio ni tool calling nativo en la información disponible.

## Casos de uso

- Asistente de código en local en un Mac: el modelo sirve como backend de CLI de agentes de programación mediante `inferrax launch codex` o `inferrax launch claude`, con 131K de contexto para manejar repositorios completos y caché de prefijo en SSD para evitar recalcular el prompt entre sesiones.
- Atención al cliente multi-turno: las conversaciones largas se benefician de la ventana de 131K y de la caché de prefijo persistente, que reduce el TTFT de 29,84 s a 0,65 s en prompts de 24.344 tokens tras reiniciar el servidor.
- Procesamiento de documentos extensos en local: resúmenes y extracción sobre contratos o informes de decenas de miles de tokens caben en 22,6–24,4 GiB en Macs de 32–36 GiB usando caché KV INT8 y DFlash2.
- Desarrollo de aplicaciones sobre API OpenAI-compatible: el endpoint `/v1/chat/completions` permite sustituir un backend remoto por un servidor local en `127.0.0.1:8080` sin cambiar el código cliente.
- Evaluación de modelos con contexto largo: la prueba de aguja al 100% en 6 longitudes hasta 131K lo hace utilizable en validaciones de recuperación de información dentro del contexto.
- Despliegue de bajo coste en flotas de Macs: la memoria pico de 14,5–17,3 GiB en modo denso permite ejecutarlo en equipos de 24 GiB (M2–M5), con arranque en frío de 1,68 s.

## Benchmarks y rendimiento

Medidos por el autor en Apple M5 Max (GPU de 40 núcleos, CPU de 18 núcleos, 64 GiB de memoria unificada, macOS 27.3, Metal 4.1 NAX), compilación release, decodificación greedy y 0 B de swap.

| Contexto | MLX 0.32.5 NAX Plain (pp / tg, tok/s) | Inferrax Plain FP16 (pp / tg, tok/s) | MLX 0.32.5 NAX + DF2 (pp / tg, tok/s) | Inferrax DF2 FP16 (pp / tg, tok/s) | Ganancia DF2 vs MLX (pp / tg) |
|---|---:|---:|---:|---:|---:|
| Arranque | 2,67 s | 1,68 s | 4,09 s | 4,0–7,6 s | — |
| 30 tok | 230,5 / 28,75 | 371,1 / 32,12 (14,5 GiB) | 299,6 / 64,99 | 323,5 / 85,85 (22,6 GiB) | +8,0% / +32,1% |
| 4K (4.117) | 915,5 / 27,88 | 1.187,8 / 30,78 (15,1 GiB) | 781,9 / no disponible | no disponible | no disponible |

Otros resultados declarados en la model card:

| Metrica | Valor |
|---|---|
| Decode a 4K | 87,5 tok/s (base), 95,3 tok/s con caché KV INT8 |
| Decode a 131K | 68,7 tok/s frente a 39,6 tok/s de MLX (+73,3%) |
| Memoria pico a 131K con `--kv-cache int8` | 17,33 GiB (-2,86 GiB frente a la línea base, 0 B swap) |
| TTFT en prompt de 24.344 tokens | 29,84 s en frío / 0,65 s tras reinicio (45,6×) |
| KLD medio en decode | 0,00001 (FP16) / 0,00016 (INT8) |
| Acuerdo Top-1 | 100% |
| Perplejidad | 20,368 (Inferrax) frente a 20,370 (MLX) |
| Paridad SHA-256 Plain == DFlash2 | 100% bit-exacta |
| Prueba de aguja (`ORCHID-7492-QUARTZ`) | 100% en 6 longitudes (30 a 131K) |

No se han publicado resultados de benchmarks de conocimiento o razonamiento (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: 14,5–17,3 GiB de pico en Macs de 24 GiB con `--no-draft --kv-cache int8 --max-model-len 65k`; 22,6–24,4 GiB en Macs de 32–36 GiB con DFlash2 y 131K; 23,9–26,0 GiB en Macs de 48–128 GiB con `--cc 2`.
- Hardware objetivo: Apple Silicon exclusivamente (M2–M5, y Macs Pro, Max y Ultra); requiere GPU con soporte Metal 4.1 NAX. No se documenta soporte para GPU NVIDIA, AMD ni CPU.
- Cabe en equipos de consumo tipo Mac de 24 GiB en modo denso; no hay datos de ejecución en GPU de consumo discretas.
- Despliegue: servidor y CLI propios de Inferrax (`inferrax serve`, `inferrax chat`, `inferrax inspect`), con compilación mediante `cargo build --release --locked`. No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque en frío de 1,68 s en modo denso; 87,5 tok/s en decode a 4K y 68,7 tok/s a 131K en M5 Max de 64 GiB; ganancia de prefill de +19% a +53% frente a MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-rax | No disponible (denominación 30B; `hidden_size=6656`) | 131K validado / 1M declarado | Apache-2.0 | Inferrax (Apple Silicon, Metal) | `.rax` v1 en 5 shards |
| Muse Glimmer 1.5 30B en MLX 0.32.5 NAX + DFlash2 | Mismo modelo base | Sin dato explícito en la información | Apache-2.0 | MLX | No disponible en la información |
| Otras alternativas de 30B denso con contexto largo | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa con datos en la información proporcionada es frente a Apple MLX ejecutando el mismo modelo base: Inferrax reporta +8,0% a +53% en prefill y +18% a +73% en decode según el contexto, con 100% de acuerdo Top-1. No hay modelos comparables de terceros documentados en la fuente.

## Limitaciones y advertencias

- El checkpoint es propietario del runtime Inferrax: el formato `.rax` v1 y las optimizaciones (NAX, DFlash2, SmoothQuant) solo son utilizables desde ese servidor, con dependencia de Metal y Apple Silicon.
- Repositorio recién creado (28 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta: sin validación independiente de la comunidad.
- Todos los benchmarks proceden del propio autor y de una única configuración de hardware (M5 Max de 64 GiB, macOS 27.3, Metal 4.1 NAX, greedy); no hay mediciones reproducibles por terceros.
- Licencia Apache-2.0 permite uso comercial, pero el código de Inferrax se distribuye mediante un repositorio de GitHub que la propia model card advierte que puede ser privado y requerir `HF_TOKEN`.
- No se documentan idiomas soportados ni datos de entrenamiento, por lo que el comportamiento multilingüe y los sesgos no son evaluables.
- Riesgo de alucinación no cuantificado: la prueba de aguja al 100% mide recuperación dentro del contexto, no corrección factual.
- La posición máxima declarada es 1M, pero las pruebas y la configuración recomendada se limitan a 131K; no hay datos de rendimiento por encima de ese valor.
- En Macs de 24 GiB es obligatorio desactivar el borrador (`--no-draft`) y limitar el contexto a 65K, lo que elimina la ganancia de decodificación especulativa.
- El tiempo de arranque con DFlash2 es variable (4,0–7,6 s), superior al modo denso.

## Enlaces

- Hugging Face: https://huggingface.co/Inferrax/Muse-Glimmer-1.5-30B-rax
- Repositorio del runtime Inferrax: https://github.com/erfanzar/inferrax
- Logo: https://huggingface.co/Inferrax/Muse-Glimmer-1.5-30B-rax/resolve/main/assets/logo-dark.png
- Resumen animado de benchmarks: https://huggingface.co/Inferrax/Muse-Glimmer-1.5-30B-rax/resolve/main/assets/bench-muse.gif
- Gráfica de escalado de prefill y decode: https://huggingface.co/Inferrax/Muse-Glimmer-1.5-30B-rax/resolve/main/assets/bench-muse-dark.png
