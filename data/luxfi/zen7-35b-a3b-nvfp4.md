# luxfi/zen7-35b-a3b-nvfp4

## Resumen

`luxfi/zen7-35b-a3b-nvfp4` es la edicion Lux Network del modelo Zen 7 Base 35B-A3B en cuantizacion NVFP4, una variante derivada del maestro canonico `zenlm/zen7-35b-a3b-nvfp4` y publicada por el usuario `luxfi`. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, disenado para servir en nodos L0/L1 de Lux Network con atestacion post-cuantica e inferencia verificable on-chain.

El modelo emplea una arquitectura hibrida MoE de 40 capas con 256 expertos enrutados y 8 activos por token, con una ventana de contexto maxima declarada de 1.048.576 posiciones en `config.json`. Su formato de pesos es NVFP4, orientado a GPU NVIDIA Blackwell y Hopper, y el repositorio ocupa 46,9 GB en 7 shards de safetensors mas un fichero de pesos de recurrencia complementario.

Su relevancia inmediata es acotada: se publico el 1 de enero de 2027 con 0 descargas y 0 likes, y no dispone de benchmarks estandar (MMLU, HumanEval, GSM8K). El autor solo reporta una evaluacion propia en el track `weight_only` de SEI v1.0 con una puntuacion global de 69,75/100 sobre 179 items.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (40 capas, 256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]`) |
| Parametros totales | 35B (segun nombre del modelo y model card) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 posiciones maximas (`config.json`) |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA); tambien existe edicion MLX 4-bit del linaje Zen 7 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7 shards, 124.267 tensores, 46.877.917.132 bytes) + `extras/zen7_loop_weights.safetensors` |

## Arquitectura y entrenamiento

La model card describe una arquitectura MoE hibrida con 40 capas, 256 expertos enrutados y 8 expertos activos por token, lo que da lugar a los 3B parametros activos sobre 35B totales. Incluye `ple_layer_ids = [2]` (PLE, probablemente embeddings posicionales aprendidos o capa de expansion de posicion) y una ventana maxima de 1.048.576 posiciones. Tambien distribuye un fichero separado de pesos de recurrencia (`zen7_loop_weights.safetensors`, 24,5 MB) que sugiere mecanismos de computo iterativo o recurrentes sobre la pila principal.

Los detalles de entrenamiento —numero de tokens, composicion del dataset, uso de RLHF o DPO— no estan disponibles en la informacion proporcionada. La cuantizacion NVFP4 se aplico con NVIDIA ModelOpt (tag `modelopt`) y esta pensada para servirse en Blackwell y Hopper. El modelo se etiqueta como `agentic-coding` y `mcp`, lo que indica soporte previsto de flujos de agentes y protocolo MCP.

## Capacidades

- Generacion de texto conversacional en ingles, chino y multilingue.
- Razonamiento tecnico y cientifico en dominios de ingenieria, matematicas, ciencia numerica, ciencia fisica y sistemas software (segun la evaluacion SEI v1.0 del propio autor).
- Orientacion a coding agentico: la model card incluye los tags `agentic-coding` y `mcp`.
- Capacidad multimodal image-text-to-text segun los tags del repositorio, aunque la `pipeline_tag` declarada es `text-generation`.
- Compatible con endpoints (`endpoints_compatible`).
- Modo de cuantizacion 8-bit/FP4 con `modelopt`.
- Etiquetas think: la model card no documenta un modo de razonamiento explicito con etiquetas think, pero la arquitectura recurrente (`zen7_loop_weights.safetensors`) sugiere bucles de computo interno.

## Casos de uso

- Inferencia verificable on-chain en nodos Lux Network: el modelo esta empaquetado especificamente para nodos L0/L1 con atestacion post-cuantica; se usaria como endpoint de inferencia cuyo resultado se registra y verifica en la cadena.
- Servicio de codigo agentico en pipelines propios: los tags `agentic-coding` y `mcp` indican que se puede conectar a herramientas via MCP; encaja en agentes que planifican y ejecutan cambios sobre repositorios.
- Asistencia tecnica multilingue (ingles/chino): para bases de clientes mixtas, con respuestas en contexto largo.
- Analisis de documentacion extensa gracias a los 1.048.576 tokens de contexto declarados; util para revision de repositorios completos o corpus normativos.
- Generacion de cuadernos y calculos cientificos: la evaluacion SEI v1.0 del autor muestra rendimiento no trivial en matematica (11,56/20) y ciencia numerica (12,97/20), lo que lo hace apto para asistencia de laboratorio pero con revision humana obligada.
- Servicio de inference local en GPU Blackwell/Hopper con cuantizacion FP4 para reducir huella frente a un equivalente BF16.

## Benchmarks y rendimiento

La model card solo publica una evaluacion propia en el track `weight_only` de SEI v1.0 (`HMEM=OFF`, `PLE=OFF`, `TTT=OFF`, sin herramientas externas, primera respuesta sin asistencia), sobre 179 items en 25 familias, con puntuacion global de 69,75/100:

| Dominio | Items | Puntos |
|---|---:|---:|
| Engineering Design | 40 | 17,50 / 20 |
| Mathematics | 35 | 11,56 / 20 |
| Numerical Science | 46 | 12,97 / 20 |
| Physical Science | 34 | 13,56 / 20 |
| Software Systems | 24 | 14,17 / 20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, GPQA, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 46,9 GB en pesos NVFP4, por lo que se requiere al menos ~48 GB de VRAM para cargar los pesos completos sin offload; la memoria adicional para KV cache con 1M de contexto sera significativamente mayor.
- GPU recomendadas: NVIDIA Blackwell (serie B100/B200/RTX 50) y Hopper (H100/H200) por el soporte nativo de NVFP4 con ModelOpt.
- GPU consumer: no cabe en GPU consumer convencionales; solo es viable en modelos con 48 GB o mas (por ejemplo RTX PRO o configuraciones multi-GPU con tensor parallelism).
- Opciones de despliegue: `hanzo-engine serve -m luxfi/zen7-35b-a3b-nvfp4 --port 36900` (propuesta por el autor) y `vllm serve luxfi/zen7-35b-a3b-nvfp4 --trust-remote-code`. No hay indicios de conversiones GGUF oficiales para esta variante; el linaje Zen 7 cuenta con una edicion GGUF separada (`zenlm/zen7-mini-35b-a3b-GGUF`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `luxfi/zen7-35b-a3b-nvfp4` | 35B totales / 3B activos | 1.048.576 | SEI v1.0 69,75/100 (sin benchmarks estandar) | Apache-2.0 | Hugging Face, 0 descargas |
| `zenlm/zen7-35b-a3b-nvfp4` | 35B / 3B | 1.048.576 | No publicados aqui | Apache-2.0 | Hugging Face, modelo base |
| `zenlm/zen7-coder-35b-a3b-nvfp4` | 35B / 3B | No disponible | No publicados | Apache-2.0 | Hugging Face, edicion especialista |
| `zenlm/zen7-35b-a3b-mlx-4bit` | 35B / 3B | No disponible | No publicados | Apache-2.0 | Hugging Face, formato MLX |
| `zenlm/zen7-mini-35b-a3b-GGUF` | ~35B / 3B | No disponible | No publicados | Apache-2.0 | Hugging Face, formato GGUF |

Comparacion con modelos de otros fabricantes no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks externos ni evaluaciones independientes; la unica metrica reportada (SEI v1.0) es una prueba propia con metodologia especifica del autor.
- La `pipeline_tag` declarada es `text-generation`, mientras los tags incluyen `image-text-to-text`; la capacidad multimodal no esta documentada y no debe asumirse.
- El contexto de 1.048.576 posiciones esta declarado en `config.json` pero no hay evidencia publica de calidad de recuperacion a esa longitud.
- La cuantizacion NVFP4 puede afectar a precision numerica y a razonamiento matematico; los valores SEI en matematica (11,56/20) son los mas bajos del track.
- Requiere GPU Blackwell u Hopper para aprovechar FP4; el despliegue en hardware anterior exige conversiones no oficiales.
- El modelo declara `--trust-remote-code` en el quickstart de vLLM: hay codigo de modelado personalizado que debe revisarse antes de ejecutarse en produccion.
- Uso comercial permitido por Apache-2.0, pero la distribucion Lux Network con "verifiable on-chain inference" puede introducir dependencias de la infraestructura del autor.
- Riesgo de alucinacion no evaluado publicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luxfi/zen7-35b-a3b-nvfp4
- Modelo base canonico: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Zen 7 base: https://huggingface.co/zenlm/zen7-35b-a3b
- Edicion coder: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Edicion cyber: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Edicion MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Edicion GGUF: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- SHA256SUMS: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/NOTICE
- Benchmarks: https://zenlm.io/benchmarks
- Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo y https://zoo.network
- Lux Network: https://lux.network
