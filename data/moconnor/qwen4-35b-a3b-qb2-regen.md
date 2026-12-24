# moconnor/qwen4-35b-a3b-qb2-regen

## Resumen

`moconnor/qwen4-35b-a3b-qb2-regen` no es un modelo nuevo, sino un paquete de despliegue ("bundle" v6 de `tt-model-manager`) que empaqueta un motor de inferencia en C++20 bare-metal (`tt-lab`) para ejecutar Qwen/Qwen4-35B-A3B sobre hardware Tenstorrent Blackhole QuietBox 2 (2× p300c, 4 chips, 480 núcleos Tensix activos). El modelo base, Qwen4-35B-A3B, es un transformer multimodal con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, con combinación de Gated DeltaNet y atención dispersa QSA, ventana de contexto de 1M tokens y torre de visión de alta resolución (1024×1024).

La relevancia del paquete reside en que elimina por completo la pila de software habitual para inferencia en aceleradores: sin Python, sin PyTorch, sin TT-Metal, sin Docker ni compilación JIT en el host. Incluye firmware BRISC/TRISC/ERISC1 embebido, decodificación especulativa MTP-3/1 adaptativa (y DFlash2+SAM opcional), un pool de KV paginado en zero-copy con 3,75M tokens y 64 snapshots de prefijo GDN, y un servidor compatible con la API de OpenAI en el puerto 20000.

El autor reporta 386 tok/s por usuario en decodificación con contexto de 8K en configuración por defecto (529 tok/s en el modo DFlash2) y resultados de evaluación de calidad cercanos o superiores a las referencias publicadas (AIME 2025 96,7 %, GPQA Diamond 88,9 %, SWE-100 78,0-83,0 %). La licencia del paquete es Apache-2.0 y las cuantizaciones BFP8/TTQ están precomputadas en un repositorio de pesos separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet + atención dispersa QSA, con torre de visión ViT (según el autor) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (MoE, según nombre del modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M) configurada por defecto |
| Tipos de cuantizacion | BFP8 / TTQ pre-cuantizado en hardware Tenstorrent (repositorio `moconnor/Qwen4-35B-A3B-QB2-ttq`, ~42 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Bundle v6 de `tt-model-manager` con pesos pre-cuantizados separados; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parámetros totales y 3B activos, que combina capas de atención Gated DeltaNet (GDN) con atención dispersa QSA (según un ejemplo de prompt del propio README en el que se menciona "how Gated DeltaNet and sparse QSA combine in Qwen4"). Adicionalmente dispone de una torre de visión de 480 núcleos (en la implementación de Tenstorrent) que procesa imágenes hasta 1024×1024 con `smart_resize`, con una correlación de Pearson (PCC) de 0,999766 y 69,8 ms para codificar una imagen 224×224.

El paquete `regen` no modifica los pesos: es un motor de ejecución bare-metal en C++20 que carga un único volcado de GDDR6 (30,81 GiB por chip, carga en frío de 8,6 s) sobre 480 núcleos Tensix. Incorpora decodificación especulativa MTP-3/1 adaptativa sin pesos drafter externos, y puede activarse DFlash2+SAM (TP=4 en el dispositivo) derivado de `RadixArk/Qwen4-35B-A3B-Dflash2`. El motor expone un servidor OpenAI-compatible con batching continuo B=1..8, un pool de KV paginado por Copy-on-Write de 3,75M tokens con página de 512 tokens, 64 snapshots de prefijo GDN, JSON Schema Draft 2020-12 ejecutado por un PDA en el dispositivo, tool calling en XML de Qwen4, `logprobs` exactos sobre 248.320 vocabulario, y AGPD/A GPD: DVFS prefill a 1.100 MHz y decode a 1.350 MHz con power gates ARC CSM a 1 kHz.

No se dispone de datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento de cadena larga (Thinking ON en las evaluaciones reportadas).
- Razonamiento matemático avanzado: AIME 2025 al 96,7 % (29/30).
- Razonamiento científico y de dominio: GPQA Diamond al 88,9 % (176/198).
- Generación y resolución de código en repositorios reales: 78-83 % en SWE-100 Verified con `mini-swe-agent` + `swebench`.
- Capacidad de visión multimodal: 76,5 % en MMMU-Pro (200 problemas, 10 opciones) y tower de visión a 1024×1024.
- Tool calling / function calling: llamadas en XML (`qwen4`) sin ordenar; verificado con `tt-model check --tools`.
- Salidas estructuradas: JSON Schema Draft 2020-12 estricto mediante PDA en el dispositivo (16/16 en suite en vivo).
- Decodificación especulativa: MTP-3/1 adaptativa por defecto y DFlash2+SAM opcional.
- Multilingüe: no se especifican idiomas en la información proporcionada.
- Precisión determinista: `T=0` con invarianza bit-exacta por batch.
- `logprobs` exactos sobre vocabulario de 248.320 tokens.

## Casos de uso

- Servicio de chat con contexto de 1M tokens: el paquete permite atender conversaciones con instrucciones y material de referencia muy extensos (1.048.576 tokens) mediante el pool de KV de 3,75M tokens y 64 snapshots de prefijo, sin resúmenes forzados.
- Atención al cliente automatizada multi-turno con batching continuo B=1..8: la configuración por defecto admite 8 usuarios concurrentes con 386-529 tok/s por usuario en decodificación a 8K de ISL, lo que hace viable una cola de servicio interna en una única QuietBox 2.
- Agentes de programación autónoma: el 78-83 % en SWE-100 Verified con `mini-swe-agent` sugiere viabilidad en tareas de resolución de issues, con tool calling en XML de Qwen4 para invocar comandos y parches en un pipeline de CI/CD.
- Generación de JSON estricto contra esquemas: el PDA en dispositivo implementa Draft 2020-12 con 16/16 en la suite en vivo; útil para extracción de datos estructurados desde documentos o respuestas de modelos en pipelines ETL.
- Análisis de documentos con imágenes: la torre de visión 1024×1024 y `smart_resize` permiten extraer información de capturas de pantalla, tablas o diagramas dentro de un flujo de RAG multimodal, con encode en 69,8 ms para 224×224 y 33,5 minutos para 200 problemas complejos en MMMU-Pro.
- Razonamiento matemático y científico batch: con `max_tokens` de 65.536 a 81.920 y `reasoning_effort=high`, el paquete completa los 30 problemas de AIME en 5,6 minutos (940,5 tok/s agregados) y los 198 de GPQA en 29,5 minutos (1.025,7 tok/s agregados), apto para evaluación o tutoría interna.
- Decodificación de baja entropía de usuario único: el modo DFlash2+SAM alcanza 529-565 tok/s en 1K-32K, adecuado para tareas interactivas de código y matemáticas donde la latencia importa más que el throughput agregado.
- Ahorro energético en producción: DVFS a 1.100 MHz en prefill y 1.350 MHz en decode con power gates por núcleo permite perfiles de consumo medidos de 664-738 W a placa completa, relevante en despliegues con presupuesto térmico o eléctrico.

## Benchmarks y rendimiento

Rendimiento y calidad reportados por el autor en hardware físico QuietBox 2 (4 chips, `T=1.0`, `top_p=0.95`, `top_k=20`, Thinking ON, `C=8`, prefix cache OFF). Las cifras de referencia proceden de las comparaciones publicadas en la model card.

| Suite | QuietBox 2 MTP-3/1 (por defecto) | Referencia | Notas |
|---|---:|---:|---|
| AIME 2025 (30) | 96,7 % (29/30, 5,6 min) | 96,7 % | `max_tokens=65536`, 940,5 tok/s agregados, 0 errores |
| GPQA Diamond (198) | 88,9 % (176/198, 29,5 min) | 86,9 % (card) / 88,4 % | `max_tokens=81920`, `reasoning_effort=high`, 1.025,7 tok/s |
| SWE-100 Verified | 78,0 % (78/100) | 75,0 % | Con `--dflash2`: 83,0 % (83/100) |
| MMMU-Pro Vision (200) | 76,5 % (153/200, 33,5 min) | 79,5 % | 10 opciones, 16K cap, `smart_resize` 1024×1024 |
| OpenRouter AutoExacto | 61/61 (100,0 %) | >= 96,0 % | `T=0.0`, 7 categorías al 100 %, hit de `prompt_cache_key` 91,5 % |
| JSON Schema en vivo | 16/16 (100,0 %) | 16/16 | Esquemas estrictos Draft 2020-12, 98,5 % CoW tail hit |
| 480c Vision Tower | PCC 0,999766 | >= 0,998 | `69,8 ms` para encode 224×224, cache EXACT |

Throughput en configuración 8K ISL, `B=1..8` (SPEED-Bench low_entropy, caché en frío 0 %, `max_tokens=1024`):

| Config | B=1 E2E / Dec (tok/s) | B=2 Agg (E2E) | B=4 Agg (E2E) | B=8 Agg (E2E) | Potencia de placa | tok/s/$1K (B=1..8) |
|---|---:|---:|---:|---:|---:|---:|
| QuietBox 2 MTP-3/1 (por defecto) | 386,0 / 484,9 | 407,3 (199,9) | 565,2 (147,7) | 691,9 (91,3) | 664-738 W | 38,3-69,2 |
| QuietBox 2 DFlash2+SAM (opcional) | 407,1 / 537,4 | 426,2 (206,2) | 532,4 (141,7) | 611,2 (81,2) | 685-719 W | 38,6-61,1 |

Velocidad de decodificación (batch 1) por longitud de contexto (tok/s/usuario y TTFT p50 entre paréntesis):

| Config | 1K | 2K | 8K | 16K | 32K | 64K | 128K |
|---|---:|---:|---:|---:|---:|---:|---:|
| MTP-3/1 (por defecto) | 399,5 (0,10 s) | 439,4 (0,15 s) | 429,3 (0,54 s) | 455,2 (1,08 s) | 473,9 (2,25 s) | 443,5 (4,80 s) | 430,1 (10,56 s) |
| DFlash2+SAM (opcional) | 529,4 (0,11 s) | 554,5 (0,17 s) | 527,2 (0,56 s) | 411,1 (1,11 s) | 565,9 (2,27 s) | 441,5 (4,80 s) | 463,0 (10,53 s) |

## Requisitos de hardware

- VRAM: no aplica en el sentido GPU; requiere 4 chips Tenstorrent Blackhole (2× p300c) con un volcado compartido de GDDR6 de 30,81 GiB por chip.
- GPU/accelerador recomendado: Tenstorrent Blackhole QuietBox 2 (2× p300c, 4 chips, 480 núcleos Tensix activos). Precio de referencia turnkey: 9.999 USD.
- Consumer GPU: no procede; el paquete no está pensado ni probado para GPU NVIDIA/AMD. No se indica en la información una ruta GGUF para GPUs de consumo.
- Host: >= 32 GiB de RAM para la tabla BFP8 PLE con mmap; KMD >= 2.11.0; no requiere Docker, Python, PyTorch, TT-Metal ni SFPI toolchain.
- Consumo: 664-738 W a placa completa (medido con el medidor `tt_board_2x_p300c`).
- Carga en frío: 8,6 s para el volcado de pesos; `tt-model pull ... --with-weights` descarga ~42 GB de pesos pre-cuantizados más un bundle de ~20 MB.
- Opciones de despliegue: `tt-model-manager` v6 (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`). Servidor compatible con API de OpenAI en `http://127.0.0.1:20000`, con opciones `--users 8 --context 1048576 --mtp 3 --vision`, `-- --dflash2` para el modo especulativo opcional y `--host 0.0.0.0` para exponer en LAN.
- Latencia y throughput: ver tablas de benchmarks (TTFT p50 de 0,10 s a 1K y 10,56 s a 128K en batch 1; 386-529 tok/s por usuario en decodificación a 8K).
- No cabe en una GPU de consumo; no se han publicado requisitos cuantificados en VRAM porque el destino es hardware Tenstorrent dedicado.

## Comparativa con modelos similares

No se dispone de datos de tiempo de ejecución del modelo base Qwen4-35B-A3B en GPUs o de paquetes comparables en la información proporcionada. La siguiente tabla recoge solo los datos de los modelos citados explícitamente en la model card como referencias o componentes:

| Modelo | Parámetros | Contexto | Rendimiento reportado en la card | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M (configurado en este paquete) | Referencias: AIME 96,7 %, GPQA 86,9 % (card), SWE-100 75,0 % | no disponible | Hugging Face (enlace en la card) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos (mismo base) | no disponible | Mejora SWE-100 de 78,0 % a 83,0 % y decodificación a 1K de 399,5 a 529,4 tok/s en QuietBox 2 | no disponible | Hugging Face |
| QuietBox 2 MTP-3/1 (este paquete) | 35B totales / 3B activos | 1M | AIME 96,7 %, GPQA 88,9 %, SWE-100 78,0 %, MMMU-Pro 76,5 % | Apache-2.0 | Hugging Face + `tt-model-manager` v6 |

Otras alternativas de la misma categoría no se han identificado en la información disponible.

## Limitaciones y advertencias

- El paquete está atado a hardware Tenstorrent Blackhole QuietBox 2 (2× p300c, 4 chips) y a KMD >= 2.11.0; no es portable a GPUs convencionales sin recorrer otra ruta no documentada en esta card.
- Los pesos son específicos de Tenstorrent (BFP8/TTQ, 30,81 GiB por chip, ~42 GB de descarga) y no se ofrecen en formatos estándar como safetensors ni GGUF.
- El repositorio Hugging Face del paquete ocupa 0,0 GB por sí solo: sin `--with-weights` no se puede ejecutar; los pesos viven en otro repositorio.
- La ficha de idiomas no está declarada en la información del modelo; no hay garantías documentadas sobre cobertura lingüística distinta del inglés.
- Todos los benchmarks de calidad se han medido con Thinking ON, `T=1.0`, `top_p=0.95`, `top_k=20` y C=8, y con prefix cache OFF; otras configuraciones pueden cambiar resultados.
- El modo DFlash2+SAM es opcional y sacrifica throughput agregado a B=4 y B=8 (532,4 y 611,2 tok/s frente a 565,2 y 691,9) a cambio de mayor velocidad en batch 1 de baja entropía.
- Riesgo de alucinación inherente a un modelo de lenguaje de 35B/3B activos: no se han publicado evaluaciones de hallucination o factuality en la card.
- Los números de rendimiento miden únicamente las cargas SPEED-Bench low_entropy y las suites de calidad listadas; no hay datos de latencia de cola (p95/p99) ni de degradación ante batches mayores.
- El límite de 1M de contexto está avalado por la configuración del pool de KV, pero las mediciones de decodificación a 128K usan `max_tokens` limitado y no garantizan calidad de atención en todo el rango.
- La licencia Apache-2.0 del paquete cubre el código y los artefactos empaquetados; la licencia del modelo base debe verificarse por separado antes de un uso comercial en producción.

## Enlaces

- Hugging Face: https://huggingface.co/moconnor/qwen4-35b-a3b-qb2-regen
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo drafter opcional: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pesos pre-cuantizados: https://huggingface.co/moconnor/Qwen4-35B-A3B-QB2-ttq
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- Código fuente incluido: `extra_code/qwen4_regen/` dentro del repositorio del paquete
