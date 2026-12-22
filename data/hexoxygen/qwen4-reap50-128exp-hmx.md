# hexoxygen/qwen4-reap50-128exp-hmx

## Resumen

`qwen4-reap50-128exp-hmx` es una cuantización GGUF de un modelo Qwen4-35B-A3B con poda de expertos (REAP50) y formato optimizado para el acelerador Hexagon HTP de Qualcomm. Lo publica el usuario `hexoxygen` sobre el modelo base `anik-jha/Qwen4-35B-A3B-16GB-DFlash-GGUF`, y su objetivo es meter un MoE de 35B parámetros totales (3B activos) en un presupuesto de 5,99 GB, apto para memoria unificada de dispositivos con NPU Hexagon.

La técnica central es REAP50: de los 256 expertos por capa originales se conservan 128 por capa (40 capas × 128 expertos, activando 8), aplicando un recorte por capa en lugar de una puntuación global tipo MAPLE. Los expertos se recomprimen a IQ2_XXS (2,0625 bpw) y Q1_0 (1,125 bpw) en las capas 0-15, mientras que los tensores no expertos pasan de Q8_0 a Q6_K. El resultado es un primer shard de 5,51 GiB que requiere un segundo shard externo con la tabla PLE (11,52 GB, IQ4_NL) para funcionar.

Es relevante porque ilustra una tendencia práctica: modelos MoE grandes comprimidos agresivamente para inferencia local en hardware móvil con NPU, con trade-offs explícitos de calidad frente a tamaño. La licencia Apache 2.0 facilita su reutilización, aunque el modelo base y el segundo shard provienen de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer con componentes SSM y PLE (per-layer token embedding), 40 capas, 256 expertos por capa en el original, 128 tras REAP50, 8 activos |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 31.728 tokens en la configuración HTP documentada; 16.384 en modo CPU |
| Tipos de cuantizacion | IQ2_XXS (2,0625 bpw), Q1_0 (1,125 bpw), Q6_K (6,5625 bpw), IQ4_NL, BF16, F16, F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en 2 shards) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con 35B parámetros totales y 3B activos, con 40 capas y 256 expertos por capa según la nomenclatura del repositorio. Esta variante aplica REAP50, que reduce a 128 expertos por capa mediante puntuación interna por capa (no global, a diferencia de MAPLE). Además de los bloques de atención y MoE, el modelo incluye componentes SSM, un `per_layer_token_embd` (PLE) que actúa como tabla de embeddings por capa, y un `ple_conv1d`. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo original.

La cuantización es una segunda pasada (`--allow-requantize`) sobre un `UD-Q4_K_XL` ya podado: los expertos `ffn_down_exps` y las capas 16-39 de `ffn_gate/up_exps` pasan a IQ2_XXS; las capas 0-15 de gate/up expertos bajan a Q1_0 para caber en 5,99 GB; los 412 tensores no expertos en Q8_0 pasan a Q6_K. Se usó una imatrix específica de 128 expertos (`imatrix_k128_reap50.gguf`) derivada de la original de 256. El shard 1 lleva metadatos de split (`split.no=0`, `split.count=2`) para que llama.cpp lo empareje con el segundo shard.

## Capacidades

- Generación de texto en un MoE con 3B parámetros activos por token.
- Razonamiento y modo "thinking" (el comando de ejemplo usa `--reasoning-budget 1024` y `--no-reasoning-preserve`).
- Soporte de tool calling y plantillas Jinja (`--jinja` en el servidor).
- Ejecución en NPU Hexagon HTP con offload completo (`-ngl 99`) o en CPU pura (`-ngl 0`).
- Capacidades multilingües: no disponible (el repo no lista idiomas).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Inferencia local en dispositivos con NPU Hexagon: el modelo está empaquetado para caber en 5,99 GB y correr en HTP con `-ngl 99`, lo que permite ejecutar un MoE de 35B en smartphones o placas con Snapdragon de gama alta.
- Asistentes de código embebidos: con tool calling, plantilla Jinja y contexto de 31.728 tokens, se puede integrar en editores o CLIs locales que necesiten razonamiento multi-paso sin salir del dispositivo.
- Servidores de desarrollo en portátil con memoria unificada: el modo CPU (`-ngl 0 -c 16384`) permite levantar `llama-server` en equipos sin GPU dedicada para pruebas de prompts y agentes.
- Agentes con presupuesto de razonamiento acotado: el flag `--reasoning-budget 1024` limita el gasto de tokens de "thinking", útil en pipelines donde el coste por consulta debe ser predecible.
- Experimentación con poda de expertos: el repo incluye el script de selección (`selections/qwen4-reap50.json`), la imatrix de 128 expertos y el fichero de tipos por tensor, lo que sirve como referencia reproducible para investigar REAP frente a MAPLE.
- Evaluación de calidad bajo cuantización extrema: útil para medir el impacto de IQ2_XXS y Q1_0 en un MoE, comparando contra el `UD-Q4_K_XL` original antes de decidir si el ahorro de memoria compensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria: primer shard de 5,51 GiB más segundo shard PLE de 11,52 GB (IQ4_NL), total aproximado de 17 GB en disco; en ejecución con mmap el PLE puede quedar en CPU (`-ot per_layer_token_embd=CPU`).
- GPU/NPU recomendadas: NPU Hexagon HTP (Qualcomm) con `-dev HTP0 -ngl 99`; también funciona en CPU pura con `-ngl 0`.
- Consumer GPU: no hay datos específicos; el tamaño del modelo (17 GB entre ambos shards) lo hace apto para GPUs con 16-24 GB de VRAM si se cargan ambos shards, aunque el diseño apunta a memoria unificada con NPU.
- Despliegue: `llama.cpp` (`llama-server`), con soporte de split GGUF y `--ple` para el segundo shard; no se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; la configuración de ejemplo usa `-t 5`, `-c 31728`, `-fa on`, KV cache en f16 y `-np 1`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `hexoxygen/qwen4-reap50-128exp-hmx` | 35B totales / 3B activos, 128 expertos por capa | 31.728 (HTP) | Apache 2.0 | GGUF split 2 shards, 12 GB repo | Optimizado para Hexagon HTP, requiere segundo shard PLE externo |
| `anik-jha/Qwen4-35B-A3B-16GB-DFlash-GGUF` | 35B / 3B, 256 expertos | no disponible | no disponible | GGUF | Modelo base; mayor tamaño (16 GB) y sin poda REAP |
| `AmSach/Qwen4-35B-A3B-MAPLE-GGUF` | 35B / 3B, poda MAPLE | no disponible | no disponible | GGUF | Poda global MAPLE en lugar de REAP por capa; comparte el shard PLE |

## Limitaciones y advertencias

- La cuantización IQ2_XXS (2,0625 bpw) y Q1_0 (1,125 bpw) en expertos introduce pérdida de calidad significativa; las capas 0-15 de gate/up expertos están en Q1_0, el nivel más agresivo.
- El modelo no es autocontenido: sin el segundo shard PLE (`per_layer_token_embd.weight`, IQ4_NL, 11,52 GB) no carga. Ese shard debe obtenerse de otro repositorio y renombrarse manualmente.
- La model card documenta un fallo previo de corrupción por relleno de ceros en el split del primer shard; hay que verificar el SHA256 (`6098ebb6…e2f7`) para no usar la versión antigua.
- La poda REAP50 elimina la mitad de los expertos por capa; no hay benchmarks publicados que cuantifiquen la degradación frente al modelo de 256 expertos.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- La licencia del modelo base y del shard PLE de terceros no está confirmada en la información disponible, aunque este repo declara Apache 2.0.
- El contexto máximo documentado (31.728 tokens) depende de la configuración concreta de llama.cpp y del hardware; en CPU se reduce a 16.384.
- Riesgo de alucinación no evaluado; el autor recomienda temperatura 0.1 y top-k 20 para uso estable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hexoxygen/qwen4-reap50-128exp-hmx
- Modelo base: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-DFlash-GGUF
- Repositorio MAPLE con el shard PLE compartido: https://huggingface.co/AmSach/Qwen4-35B-A3B-MAPLE-GGUF
- llama.cpp (runtime requerido): https://github.com/ggml-org/llama.cpp
