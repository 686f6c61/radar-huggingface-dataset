# lonestar108/Qwen4-35B-A3B-Primorial-Gauge-Q4K-GGUF

## Resumen

`Qwen4-35B-A3B-Primorial-Gauge-Q4K-GGUF` es un checkpoint GGUF v3 cuantizado del modelo `Qwen4-35B-A3B` (`qwen4exp`), publicado por el usuario `lonestar108` y derivado del bundle `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` bajo licencia Apache-2.0. Se trata de un modelo híbrido de 41 bloques que combina Recurrent DeltaNet-SSM, atención GQA con Sparse-Indexer y un MoE de 256 expertos con Top-8, más un proyector de visión BF16 para entrada de imagen y texto.

El valor diferencial de este repositorio no es el modelo base, sino el post-procesado aplicado con el toolkit `SurfaceOS` (`primorial-llm`) de Primorial Systems: una cirugía de gauge sobre las normas QK y M-RoPE de las 11 capas de atención completa, y un reempaquetado selectivo de 352 matrices `Q8_0` a `Q4_K`. El resultado es un bundle un 2,3 % más pequeño (35,27 GB frente a 36,09 GB) con una reducción de la asimetría de canales en `attn_k_norm` de 538,0x a 229,5x, pensada para mejorar la estabilidad cuando se activa cuantización de KV-cache en contextos largos de hasta 1.048.576 tokens.

Es relevante ahora porque permite ejecutar un modelo MoE multimodal de ~56.400 millones de parámetros totales en LM Studio y `llama.cpp` sin parches personalizados, con soporte nativo de Metal, CUDA, Vulkan y CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Recurrent DeltaNet-SSM + GQA con Sparse-Indexer Attention + MoE de 256 expertos Top-8; 41 bloques, 11 de atención completa/MTP |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 35B activos según el nombre del modelo (A3B); no se detalla el desglose por capa |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | `Q4_K` en proyecciones internas, `IQ4_NL` en la tabla PLE, `Q8_0` preservado en tensores sensibles, `BF16` en el proyector de visión; soporta KV-cache `Q4_0` y `Q8_0` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (dos shards: 22,84 GB + 11,52 GB) más `mmproj-BF16.gguf` (861 MB) |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` (`qwen4exp`) emplea una arquitectura híbrida de 41 bloques que alterna capas de estado recurrente DeltaNet-SSM con capas de atención GQA provistas de un Sparse-Indexer. El bloque de mezcla de expertos es un MoE de 256 expertos con enrutamiento Top-8, y el modelo incorpora además una tabla de embeddings por capa de 3-gramas con 16 buckets primos (`per_layer_token_embd.weight`, forma `[128, 160, 003, 584]`, cuantizada en `IQ4_NL`). Las 11 capas de atención completa y MTP (`blk.3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 40`) usan `head_dim = 256` con `rope.dimension_count = 64` y aplican `attn_q_norm.weight` y `attn_k_norm.weight` en FP32 antes del M-RoPE parcial y del almacenamiento en KV-cache.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La información disponible describe únicamente el post-procesado aplicado sobre el checkpoint ya entrenado, que no modifica el entrenamiento sino los pesos en formato GGUF: se pliegan gauges isotrópicos 4-tupla sobre los planos rotados de M-RoPE `[0..64)` y gauges exactos por coordenada sobre las dimensiones no rotadas `[64..256)`, con una deriva máxima de `4,77e-7` en el producto escalar `Q^T K` en FP32. Además, 352 matrices `Q8_0` de proyecciones internas de feed-forward, hyper-connection (`hc_*`) y puertas SSM se reconvierten a `Q4_K` bit-exacto (144 bytes por 256 pesos), preservando `output.weight`, `attn_k.weight`, `attn_v.weight`, `ssm_beta_alpha`, los routers FP32 `ffn_gate_inp` y todos los tensores de los 256 expertos MoE.

## Capacidades

- Generación de texto conversacional y razonamiento en contextos de hasta 1.048.576 tokens.
- Procesamiento multimodal de imagen y texto mediante el proyector `mmproj-BF16.gguf` (pipeline `image-text-to-text`).
- Ejecución nativa en LM Studio y `llama.cpp` con backend Metal (Apple Silicon), CUDA, Vulkan y CPU, sin parches de C++.
- Compatibilidad con cuantización de KV-cache `Q4_0` y `Q8_0` en sesiones largas de 128k a 1M tokens, con asimetría de canales reducida en `attn_k_norm`.
- Parámetros de muestreo recomendados por los metadatos de `qwen4exp`: `temperature = 1.0`, `top_p = 0.95`, `top_k = 20`.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).
- Modo de razonamiento explícito (etiquetas think) o soporte de audio: no disponible.

## Casos de uso

- Asistente conversacional de contexto largo en local: el modelo puede mantener sesiones de 128k a 1M tokens en LM Studio con KV-cache cuantizada, gracias a la cirugía de gauge que reduce la asimetría de canales en `attn_k_norm` de 538,0x a 229,5x y evita que los bloque de escala de 32 elementos se saturen.
- Análisis de documentos extensos con imagen: al combinar el proyector de visión BF16 con la ventana de 1M tokens, permite ingerir informes, capturas o diagramas junto a texto largo en una sola pasada.
- Despliegue en equipos de memoria unificada de 36, 48, 64 o 128 GB: el bundle de 35,27 GB (821,3 MB menos que el baseline) deja más margen de memoria para el KV-cache y el proyector de visión en Apple Silicon.
- Inferencia en CPU y GPUs de gama media mediante `llama.cpp` o LM Studio: el formato GGUF v3 con cuantización `Q4_K` e `IQ4_NL` está pensado para ejecutarse sin CUDA obligatoria.
- Prototipado de pipelines multimodales en investigación: el repositorio incluye un recibo de auditoría (`primorial_gguf_optimization_receipt.json`) que permite verificar las métricas de optimización antes de integrar el modelo en un experimento.
- Evaluación de técnicas de cuantización de KV-cache: el modelo sirve como banco de pruebas para medir el impacto de `Q4_0` y `Q8_0` en KV-cache sobre un modelo híbrido SSM/atención con contexto de 1M.
- Reproducción del pipeline de optimización: el comando `primorial-llm optimize-gguf` documentado permite aplicar la misma cirugía a otros modelos GGUF v3, útil para equipos que quieran replicar el método en sus propios checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único conjunto de métricas aportado corresponde a la comparación del proceso de optimización, no a la calidad del modelo:

| Metrica | Baseline `UD-Q4_K_M` | `Primorial-Gauge-Q4_K` | Direccion |
|---|---|---|---|
| Tamano total del bundle (shards + `mmproj`) | 36,09 GB | 35,27 GB (-821,3 MB) | Menor es mejor |
| Tamano del shard 1 (911 tensores) | 23,66 GB | 22,84 GB (352 `Q8_0` a `Q4_K`) | Menor es mejor |
| Asimetria maxima de canales en `attn_k_norm` (`blk.35`) | 538,0x | 229,5x (11 capas con gauge) | Menor es mejor |
| Deriva maxima de `Q^T K` en FP32 antes de cuantizar KV | 0,0 | 4,77e-7 (epsilon de maquina FP32) | Menor es mejor |
| Sobrecoste en runtime (FLOPs / parametros extra) | 0 | 0 FLOPs / 0 parametros extra | Menor es mejor |

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle completo ocupa 35,27 GB en disco (22,84 GB del shard principal + 11,52 GB del shard PLE + 861 MB del proyector de visión). Con cuantización `Q4_K`/`IQ4_NL`, se necesita al menos ~36 GB de memoria para cargar los pesos, más el espacio del KV-cache, que crece con la longitud de contexto y se reduce si se activa KV-cache `Q4_0` u `Q8_0`.
- GPUs recomendadas: el autor menciona explícitamente sistemas de memoria unificada de 36, 48, 64 y 128 GB (Apple Silicon con Metal). Para CUDA no se especifican modelos concretos; por el tamaño del bundle, encajan GPUs de 48 GB o más (A6000, L40S, A100 80GB, H100) para cargar el modelo completo en VRAM.
- Cabe en GPU de consumo: no en tarjetas de 24 GB con todos los pesos en VRAM; sería necesario offload parcial a RAM o CPU, con la penalización de latencia correspondiente. No se aportan datos de rendimiento para ese escenario.
- Opciones de despliegue: LM Studio, `llama.cpp` (Metal, CUDA, Vulkan, CPU), y el pipeline `image-text-to-text` con `mmproj-BF16.gguf`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible. El autor solo indica que el reempaquetado a `Q4_K` mejora el ancho de banda de memoria y el margen de memoria unificada, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `Qwen4-35B-A3B-Primorial-Gauge-Q4K-GGUF` (este repo) | 56.376.690.560 totales, 35B activos | 1.048.576 | Apache-2.0 | GGUF v3 (`Q4_K`, `IQ4_NL`, `BF16`) | Bundle de 35,27 GB con gauge QK-Norm y reempaquetado selectivo |
| `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` | Mismo modelo base | 1.048.576 | Apache-2.0 | GGUF (UD-Q4_K_M) | Checkpoint de origen, bundle de 36,09 GB, sin cirugía de gauge |
| Otros modelos MoE de ~35B activos | no disponible | no disponible | no disponible | no disponible | No se aportan alternativas concretas en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. El checkpoint deriva de una variante "abliterated", lo que en la práctica implica que se han atenuado mecanismos de rechazo del modelo original; conviene auditar el comportamiento en dominios sensibles antes de usarlo en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni benchmarks que permitan cuantificarlo.
- Limitaciones de contexto o idioma: el campo de idiomas del Hub está vacío, por lo que no hay confirmación oficial de cobertura multilingüe. La ventana de 1M tokens depende de activar KV-cache cuantizada para no agotar la memoria.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo deriva de un checkpoint "abliterated" de terceros; conviene revisar la cadena de licencias del modelo base `Qwen4-35B-A3B` antes de redistribuir.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, con fecha de creación en 2026-12-18, por lo que no hay evidencia comunitaria de estabilidad. La optimización se aplica únicamente al formato GGUF; no se ha validado el impacto de la cirugía de gauge en calidad de salida más allá de la deriva de `4,77e-7` en el producto escalar antes de cuantizar el KV-cache. El reempaquetado de 352 matrices a `Q4_K` puede introducir pérdida de calidad no medida en las proyecciones internas. No se documenta el soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados sin validación previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lonestar108/Qwen4-35B-A3B-Primorial-Gauge-Q4K-GGUF
- Toolkit SurfaceOS (`primorial-llm`): https://github.com/primorial-systems/surfaceos
- Preprint técnico citado en la model card: https://github.com/primorial-systems/surfaceos/blob/main/docs/papers/Capacity_Matched_MX_W4A4_and_RoPE_Gauge_LLM_Optimization.pdf
- Checkpoint de origen: `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` (no se proporciona URL directa en la información disponible)
