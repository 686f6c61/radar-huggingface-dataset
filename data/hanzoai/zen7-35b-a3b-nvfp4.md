# hanzoai/zen7-35b-a3b-nvfp4

## Resumen

Zen 7 Base 35B-A3B NVFP4 es la edición de servicio en NVIDIA FP4 del modelo MoE Zen 7 (`35B` parámetros totales, `3B` activos por token), derivado del maestro canónico `zenlm/zen7-35b-a3b`. La distribución de Hanzo AI (`hanzoai`) está pensada para Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`, y empaqueta los pesos en formato NVFP4 de NVIDIA para despliegue en GPUs Blackwell y Hopper.

El modelo emplea una arquitectura híbrida MoE con 40 capas y 256 expertos enrutados, de los cuales 8 están activos por token, con una longitud máxima de 1.048.576 posiciones según `config.json`. Esta combinación de parámetros totales altos con solo 3B activos reduce el coste de inferencia manteniendo capacidad de modelado propia de un modelo mucho mayor.

Su relevancia inmediata es doble: por un lado, es una cuantización de precisión extremadamente baja (FP4) con 124.267 tensores repartidos en 7 shards y 46,9 GB de pesos, lo que permite servir un MoE de 35B en hardware acelerado Blackwell; por otro, incluye etiquetas y documentación orientadas a codificación agéntica y MCP, con pesos complementarios de recurrencia (`extras/zen7_loop_weights.safetensors`). La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida (`qwen4_moe`), 40 capas, 256 expertos enrutados con 8 activos por token, `ple_layer_ids = [2]` |
| Parámetros totales | 35B (según la model card; el dato exacto del recuento no está verificado) |
| Parámetros activos | 3B por token |
| Longitud de contexto | 1.048.576 posiciones máximas (`config.json`) |
| Tipos de cuantización | NVFP4 (FP4 de NVIDIA), más cuantización 8-bit indicada en tags del repo (`8-bit`, `modelopt`) |
| Idiomas soportados | Inglés (`en`), chino (`zh`) y multilingüe según tags |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (7 shards, 124.267 tensores, 46.877.917.132 bytes) + `extras/zen7_loop_weights.safetensors` (24.549.824 bytes) |
| Biblioteca | `transformers` |
| Pipeline | `text-generation` |
| Tamaño del repo | 46,9 GB |
| Modelo base | `zenlm/zen7-35b-a3b-nvfp4` (relación: finetune) |

## Arquitectura y entrenamiento

Arquitectura híbrida de mezcla de expertos: 40 capas, 256 expertos enrutados con 8 activos por token y una capa de embeddings posicionales de tipo PLE (`ple_layer_ids = [2]`). El modelo se acompaña de pesos de recurrencia en `extras/zen7_loop_weights.safetensors`, lo que sugiere un mecanismo de recurrencia o iteración complementario al forward estándar. La longitud máxima declarada en `config.json` es de 1.048.576 posiciones.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO u otro método de alineación. Tampoco se documenta la innovación técnica concreta más allá de la empaquetación NVFP4, la recurrencia y la habilitación de flujos agénticos. Los benchmarks publicados se evalúan en la pista `weight_only` con `HMEM=OFF`, `PLE=OFF` y `TTT=OFF`, es decir, sin herramientas externas y con la primera respuesta sin ayuda, lo que debe tenerse en cuenta al interpretar los resultados.

## Capacidades

- Generación de texto y razonamiento en inglés, chino y multilingüe.
- Codificación agéntica: la model card y los tags enfatizan `agentic-coding`, `mcp` y uso en entornos empresariales y de agentes.
- Capacidades multimodales de entrada: el tag `image-text-to-text` está presente en el repo, aunque la model card se centra en generación de texto.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible, aunque los tags `agentic-coding` y `mcp` apuntan a ello.
- Uso con `transformers` y despliegue vía vLLM y `hanzo-engine`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Pista de evaluación científica SEI v1.0 en dominios de ingeniería, matemáticas, ciencia numérica, ciencia física y sistemas software.

## Casos de uso

- Generación de código en producción: el modelo está etiquetado como `agentic-coding` y puede servir en pipelines de CI/CD para revisar, completar y refactorizar código, apoyándose en su contexto de hasta 1.048.576 posiciones para analizar repositorios grandes.
- Agentes autónomos con MCP: el tag `mcp` indica compatibilidad con el protocolo de contexto de modelos, lo que permite orquestar agentes multi-paso que llaman a herramientas y servicios externos.
- Atención al cliente multilingüe: con soporte de inglés, chino y multilingüe y contexto de un millón de tokens, puede mantener conversaciones largas y multi-turno con historial extenso.
- Copiloto de ingeniería y diseño: la evaluación SEI v1.0 incluye dominios de ingeniería de diseño y ciencia física, por lo que puede asistir en cálculos técnicos y revisiones documentadas.
- Asistente de análisis documental extenso: con 1.048.576 posiciones, puede resumir y extraer información de contratos, informes o bases de conocimiento sin truncar.
- Despliegue empresarial en Hanzo Cloud: la edición está empaquetada para Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`, orientada a servicios gestionados y compatibles con endpoints.
- Cuantización para inferencia en hardware Blackwell: como versión NVFP4, reduce el footprint de peso a 46,9 GB, permitiendo servir un MoE de 35B en GPUs con soporte FP4 de NVIDIA.

## Benchmarks y rendimiento

El único benchmark publicado en la información disponible es la evaluación `weight_only` de SEI v1.0 sobre 179 ítems en 25 familias (`69.75 / 100`):

| Dominio | Ítems | Puntos |
|---|---:|---:|
| Engineering Design | 40 | 17.50 / 20 |
| Mathematics | 35 | 11.56 / 20 |
| Numerical Science | 46 | 12.97 / 20 |
| Physical Science | 34 | 13.56 / 20 |
| Software Systems | 24 | 14.17 / 20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 46,9 GB en NVFP4 (7 shards, 124.267 tensores), por lo que se requiere al menos ~48 GB de memoria efectiva para cargar los pesos; con KV cache y contexto largo la demanda crece significativamente.
- GPUs recomendadas: hardware NVIDIA con soporte FP4, concretamente Blackwell (según tags `blackwell` y `nvfp4`) y Hopper (tag `hopper`) mediante la ruta de cuantización NVIDIA. No se especifican modelos concretos en la model card.
- Uso en GPU de consumo: no se garantiza; las cuantizaciones companion existentes (`zenlm/zen7-35b-a3b-mlx-4bit` y `zenlm/zen7-mini-35b-a3b-GGUF`) son las opciones indicadas para entornos de menor VRAM.
- Despliegue: `vllm serve hanzoai/zen7-35b-a3b-nvfp4 --trust-remote-code` y `hanzo-engine serve -m hanzoai/zen7-35b-a3b-nvfp4 --port 36900`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hanzoai/zen7-35b-a3b-nvfp4 | 35B totales, 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (hanzoai) |
| zenlm/zen7-35b-a3b-nvfp4 | 35B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face (zenlm) |
| zenlm/zen7-coder-35b-a3b-nvfp4 | 35B totales, 3B activos | no disponible | no disponible | Hugging Face (zenlm) |
| zenlm/zen7-cyber-35b-a3b-nvfp4 | 35B totales, 3B activos | no disponible | no disponible | Hugging Face (zenlm) |
| zenlm/zen7-35b-a3b-mlx-4bit | 35B totales, 3B activos | no disponible | no disponible | Hugging Face (zenlm) |
| zenlm/zen7-mini-35b-a3b-GGUF | 35B totales, 3B activos | no disponible | no disponible | Hugging Face (zenlm) |

No se dispone de comparativas con modelos de terceros (por ejemplo, otros MoE de ~35B) en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados se evalúan en pista `weight_only` con `HMEM=OFF`, `PLE=OFF`, `TTT=OFF` y sin herramientas externas; no reflejan el rendimiento con recurrencia o memoria activas.
- El modelo está orientado principalmente a inglés y chino; el soporte multilingüe es genérico y no se detalla por idioma.
- Riesgo de alucinación: no se documentan tasas de alucinación ni evaluación de seguridad en la información disponible.
- La cuantización FP4 reduce la precisión respecto a versiones BF16/FP8; conviene validar en el caso de uso concreto antes de producción.
- El despliegue requiere GPU NVIDIA con soporte FP4 (Blackwell/Hopper) y `--trust-remote-code` en vLLM, lo que implica ejecutar código del modelo.
- Requiere `shasum -a 256 -c SHA256SUMS` para verificación de integridad; los pesos se distribuyen en 8 archivos.
- `base_model: zenlm/zen7-35b-a3b-nvfp4` indica que es un finetune/distribución derivada, no un modelo entrenado desde cero por hanzoai.
- Compatibilidad con GPUs de consumo no garantizada.
- Licencia Apache 2.0 permite uso comercial, pero debe revisarse el archivo `NOTICE` para atribuciones de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/hanzoai/zen7-35b-a3b-nvfp4
- Modelo maestro: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Especialista coder: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Especialista cyber: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Versión MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Versión GGUF mini: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Benchmarks: https://zenlm.io/benchmarks
- Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zoo.network: https://zoo.network
- SHA256SUMS: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/SHA256SUMS
- LICENSE: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/NOTICE
