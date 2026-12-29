# aliasocracy/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-Flare-GB10-TP2

## Resumen

WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-Flare-GB10-TP2 es un core de ejecución nativo de Hyperflare para dos NVIDIA DGX Spark (arquitectura `gb10` / `sm_121`), con tensor-parallel `TP=2` sobre ConnectX-7 RoCEv2. Lo publica el usuario `aliasocracy` y deriva de `deepseek-ai/DeepSeek-V4.1-Flash-1214` (543,6B de parámetros totales según la model card) combinado con una cuantización mediante códec BVT v3.3 y un banco MoE PAIR8K de 2.600 bpw (164,53 GiB).

La relevancia del artefacto no está en un entrenamiento nuevo, sino en el empaquetado: cifra el modelo para caber en dos DGX Spark (380,0 GiB almacenados, 96,62 GiB por rango en dispositivo), añade un sidecar de steering de 33 capas con ajuste en caliente por petición (`core_parameters.steering_scale` de 0,0 a 1,0), soporte de visión en cuatro vías y decodificación especulativa MTP-7. La revisión v4.1 incorpora un chunk de prefill de 8.192 tokens, políticas de atención asimétrica sobre RoCEv2 y kernels específicos para SM121, con ganancias declaradas del 18-22% en prefill en frío y del 23,9% en decodificación a 128K con concurrencia 1.

El repositorio tiene el peso de los artefactos en la rama `gb10`; la rama `main` solo contiene la model card, las tarjetas de rendimiento en PNG y `publisher.json`. El contexto declarado alcanza 1.048.576 tokens con un pool de KV en VRAM de 12,33 millones de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de DeepSeek-V4.1-Flash-1214: MoE con esqueleto no-MoE QAD v2.2 y mecanismo de atención MLA; runtime Hyperflare sobre SM121 |
| Parametros totales | 543,6B (modelo base DeepSeek-V4.1-Flash-1214) |
| Parametros activos | No disponible de forma explicita; el banco MoE ocupa 164,53 GiB en 2.600 bpw sobre 40 capas |
| Longitud de contexto | 1.048.576 tokens (chunk de prefill de 8.192 tokens) |
| Tipos de cuantizacion | PAIR8K 2.600 bpw (banco MoE), BVT v3.3, MXFP8 en el draft head MTP, MXFP4 en los expertos draft, FP8 en el head Markov, BF16 en embeddings y MLA |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (payload firmado con Ed25519 en la rama `gb10`) |

## Arquitectura y entrenamiento

El modelo parte de `deepseek-ai/DeepSeek-V4.1-Flash-1214` y de `jcartu/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-TP2-FLARE-gb202`, del cual el esqueleto no-MoE de 543,6B se declara bit-exacto. Sobre esa base se aplica el códec BVT v3.3 (`eidonix`) y el banco MoE PAIR8K de Festr a 2.600 bpw sobre las 40 capas, más la tabla Engram del base 1214 (188,8 GiB) almacenada en NVMe con caché unificado de 1 GiB y prefetch con lookahead.

No hay entrenamiento nuevo documentado: las modificaciones son de inferencia y de control. Destacan el sidecar de steering DUO v3 de 33 capas (capas 4 a 36) aplicado con `inplace=True` y aislado por prefijo en lotes concurrentes mixtos, la decodificación especulativa MTP-7 con anchos adaptativos 1..8 (`speculative_token_capacity = 64`, `graph_budget = 48`), y los parches de kernel para SM121: `WsFc1`/`WsFc2` en pipeline con salida de ruta FP16 consciente de L2, GEMV de LM head con `split_k=2`, indexador DSA, MLA Split-KV en H24 y embeddings BF16 vectorizados. El runtime declara 147 grafos por rango y compatibilidad con Flare v0.7.6+ y v0.7.10+ (ABI-15 de RoCE Proxy).

## Capacidades

- Generación de texto y razonamiento de contexto largo, hasta 1.048.576 tokens con chunk de prefill de 8.192.
- Capacidad multimodal con visión en cuatro vías; la model card reporta 4 OCR concurrentes en 1.129 ms.
- Decodificación especulativa MTP-7 con anchos adaptativos 1..8 y modo sin MTP (`--include-no-mtp`, `--mtp-draft-tokens 0`).
- Steering por petición en caliente mediante `core_parameters.steering_scale` entre 0,0 (modelo base sin modificar) y 1,0 (WARMIND-1214), sin recarga.
- Servicio concurrente de hasta 16 peticiones con pool de KV en VRAM pura de 12,33 millones de tokens (14,09 millones sin MTP).
- Ajuste de la tabla Engram en disco NVMe con caché en memoria.
- Soporte de tool calling, agentes y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente con conversaciones largas: el pool de KV en VRAM de 12,33 millones de tokens permite mantener muchas sesiones activas a la vez en dos DGX Spark, con aislamiento de prefijos en lotes mixtos.
- Procesamiento de documentos extensos: el contexto de 1.048.576 tokens y el chunk de prefill de 8.192 permiten ingerir expedientes completos o codebases enteros sin trocear y sin recomputar el prefill.
- Digitalización masiva con OCR: el modo de visión en cuatro vías procesa cuatro documentos concurrentes en 1.129 ms, adecuado para pipelines de extracción de datos por lotes.
- Ajuste de comportamiento por cliente sin reentrenar: `steering_scale` entre 0,0 y 1,0 permite desplegar una sola instancia con distinto grado de estilo o persona por petición.
- Inferencia distribuida en periferia: diseñado para dos DGX Spark con ConnectX-7 RoCEv2, encaja en despliegues en oficina o laboratorio sin rack de centro de datos.
- Prototipado de agentes de reasoning con concurrencia 16: la combinación de MTP-7 y 147 grafos por rango sostiene 239,3 tok/s con concurrencia 16 y 158,3-163,1 tok/s con concurrencia 8 según la model card.
- Evaluación comparativa de cuantizaciones: al ser bit-exacto con la versión v4.0 en el esqueleto no-MoE, sirve para medir el efecto de los kernels y del steering de forma aislada.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni similares. Los datos disponibles son de rendimiento de inferencia sobre el runtime Flare con dos DGX Spark:

| Metrica | Valor declarado | Variacion frente a v4.0 |
|---|---|---|
| Prefill en frio, 128K | 6.530 tok/s | +18-22% |
| Prefill en frio, 686K | 6.318 tok/s | +18-22% |
| Decodificacion C=16 | 239,3 tok/s | +12,1% |
| Decodificacion C=8 | 158,3 / 163,1 tok/s | +15,9% |
| Decodificacion C=1, 128K | 54,0 tok/s | +23,9% |
| OCR de 4 vias concurrente | 1.129 ms | -27,8% |
| Pool de KV en VRAM (con MTP-7) | 12.327.936 tokens (96.312 paginas) | 2,75x frente a gb202 |
| Pool de KV en VRAM (sin MTP) | 14.094.080 tokens (110.110 paginas) | - |
| Arranque en caliente | 28,0 s (29,0 s sin MTP) | - |

No se han publicado resultados de benchmarks de calidad de modelo en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo declarado: 2x NVIDIA DGX Spark (`gb10`, `sm_121`, 48 SMs) con doble enlace 200GbE ConnectX-7 RoCEv2 (`--roce-ring`, `--no-dcp`).
- Huella almacenada: 380,0 GiB totales; 96,62 GiB fijos por rango en dispositivo y 432,5 MiB de host mapeado.
- No cabe en GPU de consumo: el banco MoE de 164,53 GiB y el esqueleto de 543,6B en BPW bajo exigen la memoria unificada de dos DGX Spark; no hay cuantizaciones de consumo publicadas.
- Almacenamiento auxiliar: tabla Engram en NVMe con `--embedding-table-storage disk`, caché de fila unificado de 1 GiB y prefetch con lookahead.
- Despliegue: runtime Flare v0.7.6+ o v0.7.10+ (ABI-15 de RoCE Proxy). Para los 16 slots hay que pasar `--max-concurrency 16`; en builds recientes de Flare `main`, usar `--kv-cache-limit memory` para reservar el pool completo de 12,33 millones de tokens.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles. El formato de payload y las recetas de kernel son específicos de SM121 y de Flare.
- Latencia y throughput: según los datos de la sección de benchmarks, suministrados por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-Flare-GB10-TP2 | 543,6B (base DeepSeek-V4.1-Flash-1214) | 1.048.576 | MIT | Core de inferencia para 2x DGX Spark, sin benchmarks de calidad publicados |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | No disponible | Modelo base del que se cuantiza y empaqueta |
| jcartu/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-TP2-FLARE-gb202 | 543,6B | 1.048.576 (heredado) | No disponible | Version anterior orientada a gb202; el pool de KV de esta ficha es 2,75x mayor |
| Modelos comparables de terceros | no disponible | no disponible | no disponible | No se han encontrado alternativas equivalentes en la informacion proporcionada |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha; el autor es un usuario individual y no un laboratorio con proceso de publicación revisado.
- La model card se presenta como un core de runtime de un fork de modelo base; conviene verificar de forma independiente las cifras de rendimiento, la compatibilidad de ABI y la integridad de las firmas Ed25519.
- No hay datos publicados de calidad (benchmarks de razonamiento, código o matemáticas) ni de idiomas soportados.
- La cuantización a 2.600 bpw en el banco MoE y el codec BVT son esquemas agresivos; se desconoce la pérdida de calidad frente al modelo base.
- El steering DUO modifica el comportamiento del modelo y no es un ajuste neutral: su efecto sobre la factualidad y los sesgos no está documentado.
- La inferencia está acoplada a SM121, a Flare y a la red RoCEv2; portar este payload a otra arquitectura o a otro runtime no está contemplado en la documentación.
- La licencia MIT declarada aplica a este repositorio; conviene comprobar las condiciones de la licencia del modelo base DeepSeek y del artefacto intermedio de `jcartu`, cuyo modelo base no declara licencia en la información disponible.
- Riesgo de alucinación y sesgos: no cuantificados ni evaluados en la documentación disponible.
- El arranque de 28,0 s y la huella de 380,0 GiB hacen inviable un despliegue efímero en entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/aliasocracy/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-Flare-GB10-TP2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base intermedio: https://huggingface.co/jcartu/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-TP2-FLARE-gb202
- Rama con el payload: https://huggingface.co/aliasocracy/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-Flare-GB10-TP2/tree/gb10
- Tarjeta de lanzamiento: `assets/warmind-1214-v41-bvt33-pair8k-duo-tp2-release-card.png` (relativa al repositorio)
- Tarjeta de ganancias: `assets/warmind-1214-v41-bvt33-pair8k-duo-tp2-gains-card.png` (relativa al repositorio)
- Referencias citadas en la model card: recetas `recipes#756`, `recipes#696`, `recipes#530`, `recipes#743`, `recipes#712`; `flashinfer#788`, `#745`, `#746`, `#671`, `#603`; Flare `#1351`, `#1416`, `#1434` (sin URL directa en la informacion proporcionada)
