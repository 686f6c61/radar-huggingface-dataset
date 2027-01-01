# Asystemoffields/Kvark-Sparkle-2.2-35B-A3B-StrataMoE

## Resumen
Kvark-Sparkle-2.2-35B-A3B-StrataMoE es un paquete de cuantización GGUF publicado por Asystemoffields sobre el modelo base Egzakta/Kvark-Sparkle-2.2-35B-A3B, a su vez un fine-tune de Qwen/Qwen4-35B-A3B orientado a agentes de programación. El modelo es un MoE con 56,38B parámetros totales (incluida una tabla de embeddings por capa de 160M filas) y aproximadamente 3B parámetros activos, con 1M de contexto nativo y una cabeza MTP-3 integrada para decodificación especulativa.

La relevancia de este repositorio no está en los pesos en sí, sino en el formato empaquetado: un par "spine" + archivo `.v2.stmoe` de 36,62 GB en total (un único archivo de menos de 50 GB) que permite ejecutar el modelo en un portátil con 8 GB de RAM y sin GPU dedicada, manteniendo una reconstrucción sin pérdidas de las cuantizaciones Q4_K, Q5_K y Q6_K originales. El autor reporta 4,6–4,70 tok/s en decodificación y 15,04 tok/s en prefill en un Ryzen 5 7530U con NVMe Gen3, con 0 MiB de crecimiento de swap.

Es un ejemplo de optimización de inferencia centrada en I/O y en memoria de solo lectura, orientada a escenarios donde la VRAM o incluso la RAM son la restricción principal, no el cómputo.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer con Gated DeltaNet, routers, expertos compartidos y cabeza MTP-3 integrada); cuantización StrataMoE v4 de 3 planos sin duplicación |
| Parámetros totales | 56,38B (incluye tabla per_layer_token_embd de 160.003.584 filas × 128) |
| Parámetros activos | ~3B (top-8 de 256 expertos por capa; 41 capas MoE) |
| Longitud de contexto | 1M nativo (recomendado --ctx 4096 en 8 GB de RAM) |
| Tipos de cuantización | Q4_K, Q5_K, Q6_K, IQ4_NL; spine en Q8_0; cuantización de caché KV `-ctk q8_0 -ctv q8_0` |
| Idiomas soportados | en, sr, hr, bs, bg, mk, sl |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (`.spine.gguf` + `.v2.stmoe`); librería llama.cpp |

## Arquitectura y entrenamiento
El modelo base Qwen/Qwen4-35B-A3B es un transformer Mixture-of-Experts con 41 capas MoE de 256 expertos cada una y enrutamiento top-8, complementado con capas Gated DeltaNet y expertos compartidos. El fine-tune de Egzakta está ajustado para coding agents e incorpora una cabeza MTP-3 (multi-token prediction de 3 tokens) de 38,4 MiB en `blk.40`, que permite decodificación especulativa sin pesos de draft adicionales.

El repositorio de cuantización reorganiza los pesos en tres zonas: un "Resident Spine" de 2,94 GiB en RAM (930 tensores en Q8_0: atención, DeltaNet, routers, expertos compartidos, embeddings y lm_head), expertos enrutados en zona 1 (123 tensores, 20,44 GiB, en MSB-Q4_K/Q5_K/Q6_K con planos de bits progresivos Base+P1+P0) y la tabla PLE/Engram en zona 3 (10,73 GiB en IQ4_NL) servida desde NVMe mediante O_DIRECT + io_uring con una caché de páginas de 64 MiB. El mapeo se hace por `GGML_OP_GET_ROWS`. También se aplica rollback O(1) de DeltaNet (`rs_replay`) y una compuerta de confianza `MissStop` sobre la tasa de fallo del borrador especulativo.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO o técnicas de alineamiento en la información proporcionada.

## Capacidades
- Generación de texto en inglés y en lenguas eslavas del sur (serbio, croata, bosnio, búlgaro, macedonio, esloveno).
- Razonamiento y generación de código orientados a agentes de programación (el fine-tune está ajustado como coding-agent).
- Decodificación especulativa con la cabeza MTP-3 integrada (`--spec mtp`), con gating `MissStop` que descarta borradores de baja confianza.
- Modo de razonamiento configurable con `--reasoning-budget` (en los benchmarks se ejecuta con `--reasoning-budget 0`).
- Ejecución multihilo con llama.cpp en CPU AVX2 y caché de contexto cuantizada.
- Reconstrucción sin pérdidas de los pesos cuantizados en modo `exact` (100% bit-exacto, bits medios 4,00).
- No se documenta soporte de tool calling/function calling, visión, audio ni multimodalidad en la información disponible.

## Casos de uso
- **Agentes de programación en portátiles sin GPU**: ejecutar un modelo MoE de 56B con ajuste para coding-agents en un equipo de 8 GB de RAM usando la decodificación especulativa MTP-3 (+24,3% de velocidad en generación real de código, según el autor), suficiente para tareas de asistencia puntual en editor.
- **Asistentes de código locales con privacidad**: el paquete completo cabe en 36,62 GB y no necesita servicios externos, idóneo para entornos donde el código no puede salir de la máquina; el modelo tiene 1M de contexto nativo para repositorios grandes, aunque en 8 GB de RAM habrá que limitar `--ctx` a 4096.
- **Servidores sin GPU dedicada con NVMe rápido**: el diseño StrataMoE descarga el tráfico de expertos a NVMe (142–387 MiB/tok según modo), por lo que puede desplegarse en nodos de CPU con almacenamiento Gen3/Gen4 para cargas de baja concurrencia.
- **Evaluación y benchmarking de cuantizaciones**: el par spine+stmoe permite comparar los modos `adaptive`, `exact` y `bitaudit` sobre el mismo modelo sin repacking local, útil para estudios de compromiso precisión/velocidad.
- **Investigación sobre offload de embeddings por capa**: la tabla PLE de 160 millones de filas servida bajo demanda es un caso de estudio concreto para técnicas de memoria virtual de pesos y cachés acotadas (`0 MiB` de page-cache del sistema operativo según el autor).
- **Procesamiento multilingüe en eslavo del sur**: para textos en serbio, croata, bosnio, búlgaro, macedonio o esloveno en entornos con pocos recursos, aunque el ajuste del modelo está orientado a código e inglés.

## Benchmarks y rendimiento
Datos publicados por el autor, medidos en un Dell Inspiron 14 7435 2-in-1 (Ryzen 5 7530U, 8 GiB LPDDR4X / 7,03 GiB utilizables, sin dGPU, NVMe KIOXIA BG5 Gen3 x4, Linux, `-t 6 -ctk q8_0 -ctv q8_0 --reserve 900`).

`llama-bench` (pp128 + tg64, r=2):

| Modo | pp128 (prefill) | tg64 (decode) | Bits medios | Base Hit | NVMe/tok | PLE I/O | Swap Δ |
|---|---:|---:|---:|---:|---:|---:|---:|
| adaptive (recomendado, 0 expertos omitidos) | 15,04 ± 1,01 t/s | 4,70 ± 0,10 t/s | 2,65b | 64,9% | 142,1 MiB | 166,2 ms (8.322 lookups) | 0 MiB |
| exact (100% sin pérdidas, 4/5/6b) | 15,00 ± 0,96 t/s | 2,82 ± 0,10 t/s | 4,00b | 53,9% | 387,4 MiB | 169,2 ms | 0 MiB |

Generación real de código (`llama-cli`, `--ctx 4096 --temp 0 --reasoning-budget 0`):

| Configuración | Prompt | Decode | Speedup | NVMe/tok | Pasos (160 tokens) |
|---|---:|---:|---:|---:|---:|
| adaptive baseline (M=1) | 6,4 t/s | 3,7 t/s | 1,00× | 219,6 MiB | 162 |
| adaptive + MTP-3 (`--spec mtp`, MissStop ON) | 6,2 t/s | 4,6 t/s | +24,3% | 166,5 MiB (-24,2%) | 56 (2,86 tok/paso) |
| bitaudit + MTP-3 | 5,7 t/s | 4,1 t/s | +10,8% | 184,8 MiB | 56 |
| exact baseline → + MTP-3 | 6,1 → 5,6 t/s | 2,7 → 3,1 t/s | +14,8% | 418,7 → 338,4 MiB | 130 → 43 (2,98 tok/paso) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- **VRAM/RAM mínima**: 8 GB de RAM sin GPU dedicada según el autor; el spine residente ocupa 2,94 GiB, por lo que en equipos de 8 GB conviene `--ctx 4096 --reserve 900` y cerrar aplicaciones pesadas.
- **Almacenamiento**: 36,62 GB para el par spine+stmoe (3,15 GB + 33,47 GB); NVMe Gen3 x4 es el mínimo práctico dado el tráfico de 142–387 MiB/tok.
- **GPU recomendadas**: no especificadas en la información disponible; el diseño está orientado a CPU con offload a NVMe y no se documentan curvas de VRAM para A100, H100 o RTX 4090.
- **Cabe en GPU de consumo**: no hay datos; con 56,38B totales en Q4_K/Q5_K/Q6_K (20,44 GiB solo en expertos) requeriría GPUs de gama alta o trabajo intensivo de offload a host, algo no medido por el autor.
- **Opciones de despliegue**: llama.cpp (librería declarada), `llama-bench`, `llama-cli`; requiere StrataMoE v4+ con soporte de MSB-Q5_K. Otros runtimes como vLLM, Ollama o TGI no son compatibles con el formato `.stmoe` según la información disponible.
- **Latencia y throughput**: prefill 15,04 t/s y decode 4,70 t/s en `adaptive` tg64; 4,6 t/s en generación real de código con MTP-3; 2,82 t/s en modo `exact`.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Asystemoffields/Kvark-Sparkle-2.2-35B-A3B-StrataMoE | 56,38B totales / ~3B activos | 1M | Apache-2.0 | GGUF + `.stmoe` | 4,7 t/s decode en 8 GB RAM (según autor) |
| Egzakta/Kvark-Sparkle-2.2-35B-A3B-GGUF (UD-Q4_K_XL) | 56,38B totales | 1M | Apache-2.0 | GGUF estándar | No disponible; requiere RAM/VRAM proporcional al tamaño completo |
| Qwen/Qwen4-35B-A3B | 35B (modelo base) | no disponible | no disponible | no disponible | No disponible |
| Qwen/Qwen4-35B-A3B | 35B (modelo base) | no disponible | no disponible | no disponible | No disponible |

No hay datos públicos de comparación de calidad frente a otros MoE de tamaño similar en la información disponible.

## Limitaciones y advertencias
- El modelo solo cubre inglés y lenguas eslavas del sur; no hay soporte documentado de español ni de otros idiomas.
- En los benchmarks no se reportan métricas de calidad (MMLU, HumanEval); las cifras publicadas son exclusivamente de velocidad, memoria y tráfico de I/O.
- Los números de rendimiento provienen de una única máquina (Ryzen 5 7530U, 8 GB, NVMe Gen3) y de un único autor; no están replicados de forma independiente.
- El modo `adaptive` usa 2,65 bits medios por peso, lo que implica pérdida de precisión frente a `exact` (4,00 bits); para cargas sensibles conviene `exact`, a costa de 2,82 t/s frente a 4,70 t/s.
- La ejecución exige StrataMoE v4 o superior; llama.cpp estándar no puede leer el archivo `.v2.stmoe` (el spine por sí solo está marcado `stratamoe.spine_only = true`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado y actualizado en minutos, lo que reduce la evidencia comunitaria sobre su reproducibilidad.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B tiene su propia licencia que debe verificarse antes de producción (dato no disponible aquí).
- Riesgo de alucinación no cuantificado; no se declara ninguna evaluación de sesgos.
- En máquinas de 8 GB, requiere cerrar aplicaciones pesadas para evitar fallos de memoria; el autor documenta 0 MiB de crecimiento de swap, pero no publica varianza en condiciones de carga competitiva.

## Enlaces
- Hugging Face: https://huggingface.co/Asystemoffields/Kvark-Sparkle-2.2-35B-A3B-StrataMoE
- Runtime y código StrataMoE v4: https://github.com/asystemoffields/stratamoe
- Pesos de origen en GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B-GGUF
- Modelo base del fine-tune: https://huggingface.co/Egzakta/Kvark-Sparkle-2.2-35B-A3B
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
