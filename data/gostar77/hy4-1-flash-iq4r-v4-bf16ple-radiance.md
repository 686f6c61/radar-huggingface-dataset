# gostar77/hy4.1-flash-iq4r-v4-bf16ple-radiance

## Resumen

`gostar77/hy4.1-flash-iq4r-v4-bf16ple-radiance` es una cuantización IQ4R-V4 de alto perfil del modelo MoE `tencent/Hy4.1-flash`, empaquetada en el formato de contenedor nativo del motor de inferencia Radiance (`.rad`). El build preserva intacta la tabla Engram/PLE completa en BF16 (118,02 GiB) y sirve el resto del modelo cuantizado a IQ4R-V4 con expertos en trellis y refit hessiano (`rescale=1`), además de un drafter DFly2.1 cuantizado a `i8` para decodificación especulativa. El contenedor pesa 212,23 GiB en total, de los cuales unos 94,1 GiB corresponden a pesos no-Engram.

El modelo está pensado para despliegues multi-GPU en Radiance (TP2 o TP4), con offload de la tabla Engram desde NVMe mediante `O_DIRECT` + `io_uring`, y permite ventanas de hasta 131.072 tokens con KV cache en BF16. Es relevante porque demuestra que es posible comprimir el tronco y los expertos MoE a ~4 bits por peso manteniendo la tabla Engram sin pérdida, con un KLD frente al BF16 de referencia muy cercano (0,3435 mean / 86,48 % top-1 en tramos largos de 147k tokens) y un rendimiento en decodificación de 160-186 tok/s por stream en TP4 sobre 4× Radeon AI PRO R9700.

Se trata de una contribución comunitaria de un único autor (`gostar77`), sin descargas ni likes en el momento de la ficha, por lo que debe evaluarse como build experimental y verificar la licencia `other` heredada antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (base `tencent/Hy4.1-flash`), con tabla Engram/PLE en BF16 y drafter especulativo DFly2.1 |
| Parametros totales | no disponible (el autor solo reporta tamaño en GiB: 212,09 GiB de pesos totales, ~94,1 GiB no-Engram + 118,02 GiB Engram BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (`max-model-len: 131072`) |
| Tipos de cuantizacion | IQ4R-V4 (tronco `i8 g128 fwht128`, expertos routed en trellis u4/u5, `rescale=1` hessiano), DFly2.1 `i8 g128 fwht128`, BF16 en `blk.0.*`, `attn_kv_a/b`, `index_*`, `output.weight` y Engram completo |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de la model card; no se detallan términos) |
| Formato de pesos | contenedor Radiance `.rad` (`hy4.1-flash-iq4r-v4-bf16ple-df21.rad`), librería `radiance` |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4.1-flash` es un transformer MoE con 41 capas con expertos enrutados (`rescale=1` aplicado a las 41), mecanismo de atención con proyecciones latentes (`attn_q_a`, `attn_q_nope`, `attn_q_rope`, `attn_gate`, `attn_kv_a/b`) y FFN latente (`ffn_latent_in/out`, `ffn_gate_up_shexp/down_shexp`). La tabla Engram/PLE se mantiene en BF16 completo y se sirve desde disco. El build añade un drafter DFly2.1 cuantizado a `i8 g128 fwht128` con corrección de logits en BF16 (`dfly.logit_correct_*`), que activa decodificación especulativa en Radiance.

El proceso de cuantización no es un entrenamiento nuevo: es un pipeline de cuantización post-entrenamiento calibrado con 5,01 M de tokens (`grams-full-v2`, 845 ficheros, ~41 GiB, enriquecido con 300 documentos 3D), con refit hessiano de escalas por fila (`rescale=1`, sin coste en bytes ni en runtime), y una reinversión byte-neutral: cuantizar el drafter a `i8` libera 0,67 GiB que se destinan a subir `ffn_down_exps` de las capas `blk.1..4` de `u4` a `u5`. Se recomienda servir con `RADIANCE_HY4_ENGRAM_EPS=f32`.

## Capacidades

- Generación de texto y razonamiento multiturno con ventana de 131.072 tokens.
- Tool calling y function calling: la benchmark del autor reporta 28 pasos de tool use con `args_acc=1.0`, `name_acc=1.0`, `no_hallucinated_rate=1.0` y `parallel_ok=1.0`.
- Razonamiento agéntico multi-paso (`agentic_tools` 80,0 % en `microBenchmark extreme`).
- Capacidad de programación y ejecución de código (`coding_exec` 71,4 %).
- Matemáticas y ciencias (`math_science` 100 %, 6/6).
- Capacidad multilingüe medida en 2/2 tareas del benchmark.
- Decodificación especulativa integrada mediante drafter DFly2.1 `i8` (hasta `num-speculative-tokens: 4`).
- Soporte de documentos 3D: la calibración incluye 300 documentos específicos de 3D y la evaluación reporta una métrica dedicada `3d512` (KLD 0,1075 / top-1 92,81 %).
- No se mencionan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Atención al cliente automatizada: con 131.072 tokens de contexto y decodificación especulativa (~160-186 tok/s en TP4), puede gestionar conversaciones multi-turno largas con historial extenso sin recortes agresivos.
- Agentes con tool calling en producción: los datos del autor muestran 100 % de acierto en nombre y argumentos en 28 pasos, lo que lo hace apto para orquestadores que encadenan funciones externas con validación estricta de parámetros.
- Asistencia de programación y edición de ficheros: la benchmark `file_edit` alcanza 186 tok/s en TP4 con 55,0 % de acierto, adecuado para asistentes de refactorización iterativa dentro de IDEs o pipelines de CI.
- Generación y validación de JSON estructurado: `json` a 157 tok/s (TP4) con 41,7 % de acierto en el benchmark del autor, útil para extracción de datos y pipelines de integración.
- Procesamiento de documentación técnica extensa (hasta ~147k tokens): el KLD en `long` es 0,3435 mean / 86,48 % top-1 frente al BF16 de referencia, por lo que es viable para resumen y QA sobre contratos, manuales o código fuente completo.
- Análisis de contenido 3D y escenas espaciales: la calibración enriquecida y la métrica `3d512` (top-1 92,81 %) lo orientan a consultas sobre descripciones, metadatos o pipelines de geometría.
- Despliegue en clústeres de GPU de consumo mixto: con `weights-disk-tier: true` y `host-pool-mib: 40960` funciona en TP2 sobre 2× GPUs de 32 GiB, dejando en host-pool lo que no cabe en VRAM.

## Benchmarks y rendimiento

Resultados de `microBenchmark` (modo `extreme`, 58 tareas, 1 semilla `42`, `max_tokens: 131072`, 4× Radeon AI PRO R9700, DFly2.1 `i8`, `ns=4`):

| Metrica | Valor |
|---|---|
| Accuracy | 79,31 % (46/58, 0 cutoffs) |
| Overall Score | 75,28 |
| Tool calling (28 pasos) | 100 % |
| `math_science` | 100,0 % (6/6) |
| `multilingual` | 100,0 % (2/2) |
| `reasoning` | 87,5 % (7/8) |
| `safety` | 83,3 % (5/6) |
| `agentic_tools` | 80,0 % (8/10) |
| `grounding` | 80,0 % (8/10) |
| `coding_exec` | 71,4 % (10/14) |
| `creative` | 0,0 % (0/2, restricción estricta de lipograma) |

KLD frente a la referencia BF16 de `Hy4.1-flash` en el mismo motor:

| Modelo | Total / no-Engram (GiB) | `long` (147k) mean / top-1 | `long 3D` | `win512` mean / top-1 | `wiki512` | `3d512` | `code512` |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este modelo (Engram BF16) | 212,09 / ~94,1 | 0,3435 / 86,48 % | 0,4155 | 0,1111 / 92,87 % | 0,1304 / 91,10 % | 0,1075 / 92,81 % | 0,0948 / 94,75 % |
| `Pearcenator` (Engram FP8) | 155 / ~96 | 0,3704 / 86,20 % | 0,4501 | 0,1179 / 92,60 % | 0,1372 / 90,63 % | 0,1277 / 92,49 % | 0,0880 / 94,74 % |
| `bfexp` (todos los expertos BF16) | ~410 | 0,3415 / 86,65 % | 0,4178 | no disponible | no disponible | no disponible | no disponible |

Throughput declarado:

| Benchmark | TP2 (2× R9700) | TP4 (4× R9700) |
|---|---:|---:|
| `reasoning` | 78,9 tok/s | 181 tok/s |
| `file_edit` | 65,3 tok/s | 186 tok/s |
| `summarization` | 66,7 tok/s | 170 tok/s |
| `code` | 38,4 tok/s | 160 tok/s |
| `json` | 62,0 tok/s | 157 tok/s |
| `prose` | 61,8 tok/s | 134 tok/s |
| Prefill 2025 tok / decode | 1,24k / 54,2 tok/s | 6,69k / ~185 tok/s |
| `conc-2` agregado | 88,4 tok/s | 241 tok/s |

En TP4 con `conc=8`, el autor reporta hasta ~500 tok/s agregados durante la benchmark.

## Requisitos de hardware

- VRAM mínima estimada: ~94,1 GiB para pesos no-Engram más KV cache BF16; la tabla Engram de 118,02 GiB puede residir en disco (`ngram-placement: disk`) o cargarse aparte.
- Configuración TP2 recomendada: 2× GPUs de 32 GiB (por ejemplo Radeon AI PRO R9700) con `host-pool-mib: 40960` para absorber ~30 GiB de expertos que desbordan VRAM.
- Configuración TP4: 4× GPUs de 32 GiB permiten el 100 % de expertos en VRAM, alcanzando 160-186 tok/s por stream.
- No cabe en GPU de consumo individual (24 GiB o menos); se necesitan al menos dos aceleradores de 32 GiB o más, o un único acelerador de 80-96 GiB o superior con soporte de offload a host/disco.
- Requiere el motor Radiance con soporte Hy4.1 DFly2.1 (por ejemplo PR #1734) y los kernels `libr4d,spechub,libavx,libgeneric,libref`.
- Opciones de despliegue: exclusivamente Radiance (`hy4.1-flash-iq4r-v4-bf16ple-df21.rad`); no se proporcionan conversiones a GGUF, vLLM ni Ollama.
- Prefill de 2025 tokens: 1,24k tok/s en TP2 y 6,69k tok/s en TP4; decodificación ~54,2 tok/s (TP2) y ~185 tok/s (TP4).

## Comparativa con modelos similares

| Modelo | Formato | Tamano total / no-Engram | `long` KLD mean / top-1 | `3d512` KLD / top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (`gostar77/hy4.1-flash-iq4r-v4-bf16ple-radiance`) | `.rad` (Radiance) | 212,09 / ~94,1 GiB | 0,3435 / 86,48 % | 0,1075 / 92,81 % | other | Comunitaria, 0 descargas |
| `Pearcenator/Hy4.1-flash-IQR-V4-4.66bpw-RAD` | `.rad` (Radiance) | 155 / ~96 GiB | 0,3704 / 86,20 % | 0,1277 / 92,49 % | no disponible | Comunitaria |
| `bfexp` (referencia interna, todos los expertos BF16) | `.rad` (Radiance) | ~410 GiB | 0,3415 / 86,65 % | no disponible | no disponible | Referencia interna de ablación |
| `tencent/Hy4.1-flash` (base) | no disponible | no disponible | referencia BF16 | referencia | no disponible | Hugging Face |

Frente a la base `Hy4.1-flash` no se han publicado métricas estándar (MMLU, HumanEval, GSM8K) en la información disponible; la comparativa se limita a KLD y throughput del autor.

## Limitaciones y advertencias

- Licencia `other` sin detalle en la model card: es imprescindible verificar los términos de la licencia del modelo base `tencent/Hy4.1-flash` antes de cualquier uso comercial.
- Construcción comunitaria con 0 descargas y 0 likes; sin revisión independiente ni resultados de terceros.
- El formato propietario `.rad` exige Radiance con soporte específico de Hy4.1 DFly2.1; sin esa versión (p. ej. sin el PR #1734) el drafter y parte de los kernels no funcionarán. No hay conversión a GGUF, safetensors ni vLLM publicada.
- El resultado de `creative` (0/2) indica fallo en tareas con restricciones formales estrictas como lipogramas; puede reflejar el benchmark y no una incapacidad general, pero conviene validarlo en casos similares.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el modelo base es de Tencent y su alineación no se describe en esta model card.
- Riesgo de alucinación: el benchmark reporta `no_hallucinated_rate=1.0` solo en tool calling; el resto de tareas (`grounding` 80 %, `agentic_tools` 80 %) muestran errores no despreciables.
- El idioma de entrenamiento de la cuantización se describe como `multilingual` con 2 tareas; no hay evaluación multilingüe amplia que permita garantizar rendimiento fuera del inglés.
- La petición de `host-pool-mib: 40960` implica al menos 40 GiB de RAM del host disponibles para offload, más espacio en NVMe para la tabla Engram de 118 GiB con `O_DIRECT`.
- Los benchmarks del autor usan una sola semilla (`42`) por tarea, por lo que la varianza de las puntuaciones no está caracterizada.
- El SHA256 del contenedor (`d49e17fbf...`) debe verificarse tras la descarga (227,9 GB de repo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gostar77/hy4.1-flash-iq4r-v4-bf16ple-radiance
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Dataset de calibración: https://huggingface.co/datasets/gostar77/hy4.1-flash-iq4r-v4-calibration
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Pull request de soporte DFly2.1 en Radiance (referenciado): PR #1734 del repositorio de Radiance
- Benchmark `microBenchmark` (PR #8): https://github.com/Code000-211/microBenchmark/pull/8
- Historial de ablaciones: `ABLATIONS.md` en el repositorio del modelo
