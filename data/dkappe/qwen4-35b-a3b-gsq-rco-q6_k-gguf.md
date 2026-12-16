# dkappe/Qwen4-35B-A3B-GSQ-RCO-Q6_K.gguf

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Q6_K.gguf es una cuantización GGUF de precisión mixta (clase Q6_K) del modelo Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parámetros totales con 3.000 millones activos, 256 expertos enrutados y arquitectura híbrida Gated DeltaNet más atención dispersa, con 1M de tokens de contexto. La publica el usuario dkappe con licencia Apache-2.0, derivada del modelo base Qwen/Qwen4-35B-A3B.

La particularidad de esta build es que no aplica una cuantización uniforme: reutiliza el manifiesto de asignación por tensor (tabla de tipos por tensor) del release GSQ-RCO Q4_K_S de IST-DASLab, desplaza cada tipo dos niveles de cuantización hacia arriba y cuantiza localmente los pesos BF16 con `llama-quantize` de llama.cpp. El resultado es un shard de 911 tensores (28 GiB) con histograma mixto: 361 tensores Q8_0, 335 F32, 127 Q6_K, 78 BF16, 8 Q5_K y 2 Q4_K, sin uso de imatrix.

Es relevante ahora porque demuestra una técnica práctica de cuantización no uniforme para modelos MoE grandes con tablas de n-gramas (PLE), pero con una advertencia crítica: el release solo incluye el shard 1 (el LLM) y **falta el shard 2 con la tabla n-gram/Engram** (`per_layer_token_embd.weight`), por lo que el modelo no puede ejecutarse tal cual se distribuye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet + atención dispersa; arquitectura GGUF `qwen4exp` |
| Parametros totales | 35B |
| Parametros activos | 3B (256 expertos enrutados) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Q6_K (clase), con asignación mixta por tensor: Q8_0, F32, Q6_K, BF16, Q5_K, Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards; solo se distribuye el shard 1) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parámetros totales con 3B activos y 256 expertos enrutados, combinando capas Gated DeltaNet con atención dispersa y una ventana de contexto de 1M de tokens. Incluye una capa de borrador MTP (`blk.40.*`) para decodificación especulativa y una tabla de embeddings por capa (`per_layer_token_embd.weight`) que actúa como tabla de n-gramas/Engram con lectura por token desde SSD. La model card no proporciona datos sobre el corpus de entrenamiento, número de tokens ni si hubo RLHF o DPO.

Esta cuantización se construyó partiendo del GGUF BF16 de `unsloth/Qwen4-35B-A3B-GGUF` (tres splits), fusionando y re-divisitiendo con `llama-gguf-split` para separar el LLM (911 tensores) de la tabla PLE. Se descargó únicamente el manifiesto de asignación de DASLab (`Q4_K_S.rco-allocation.txt`, 4,4970 bpw medidos) y se mapeó cada tipo dos niveles hacia arriba (Q2→Q4_K, Q3→Q5_K, IQ4_XS/Q4_K→Q6_K, Q6_K→Q8_0, Q8_0 sin cambios, BF16/F32/F16 sin cambios), añadiendo `per_layer_token_embd.weight=BF16`. La cuantización se ejecutó con `llama-quantize` (build 12973, commit `59b716523`) en unos 9,7 minutos con mmap y 32 GB de RAM. No se usó imatrix ni se re-optimizó RCO a 6,5 bpw: la asignación es un desplazamiento heurístico del resultado de búsqueda de DASLab. El shard 1 resultante ocupa 30.323.933.536 bytes (28 GiB) y el conjunto completo de 912 tensores (incluida la copia BF16 de la tabla PLE) suma 67.972,04 MiB / 10,1139 BPW.

## Capacidades

- Generación de texto y razonamiento multi-paso con ventana de contexto de 1M de tokens.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Capacidad de código y matemáticas inherente al modelo base (sin benchmarks publicados en esta ficha).
- Soporte de tool calling / function calling heredado del modelo base (no verificado en esta cuantización).
- Decodificación especulativa mediante la capa MTP (`blk.40.*`) incluida en el shard 1.
- Tabla de n-gramas/Engram por capa (PLE) para recuperación de contexto largo, aunque el shard correspondiente no se distribuye en este release.
- Capacidades multilingües: no disponible (idiomas no declarados en la model card).

## Casos de uso

- **Asistente multimodal de documentos largos**: el modelo acepta imagen y texto con 1M de contexto, lo que permite analizar informes extensos con figuras y tablas en una sola pasada, siempre que se aporte el shard n-gram requerido.
- **Generación de código en pipelines de CI/CD**: los 3B parámetros activos reducen el coste por token frente a un denso de 35B, y la capa MTP acelera la decodificación especulativa en tareas de autocompletado y revisión de código.
- **Agentes con tool calling y razonamiento multi-paso**: la combinación de MoE disperso y contexto de 1M permite mantener el estado de un agente durante sesiones largas con múltiples llamadas a herramientas.
- **Recuperación aumentada sobre corpus masivos**: la tabla PLE de n-gramas actúa como memoria de contexto largo; con una tabla compatible (por ejemplo la BF16 de 40,96 GB o la Q8_0 de 21,76 GB de DASLab) se puede servir QA sobre documentos muy extensos.
- **Despliegue en estaciones de trabajo con 32 GB de RAM**: el shard 1 cabe en memoria del sistema y la tabla n-gram se mapea desde SSD sin ocupar VRAM, lo que habilita inferencia local en hardware de gama alta de consumo.
- **Investigación en cuantización no uniforme**: el histograma mixto (Q8_0/F32/Q6_K/BF16/Q5_K/Q4_K) y el manifiesto de asignación sirven como referencia reproducible para estudiar el impacto de la asignación por tensor en MoE.
- **Prototipado de modelos híbridos DeltaNet + atención dispersa**: útil para evaluar el comportamiento de la arquitectura `qwen4exp` en llama.cpp antes de comprometerse con un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se ejecutaron benchmarks de tarea y que las cifras de DASLab se midieron con la tabla BF16; solo se realizó un smoke test con la tabla `UD-Q5_K_M` de 15,36 GB.

## Requisitos de hardware

- VRAM estimada: el shard 1 (28 GiB) requiere aproximadamente 30 GB de memoria si se carga completo en GPU; con offload parcial puede ejecutarse con menos VRAM dejando capas en RAM.
- La tabla n-gram/Engram se lee mediante mmap desde SSD y no consume VRAM; su tamaño varía según la tabla elegida (40,96 GB BF16, 21,76 GB Q8_0, 15,36 GB UD-Q5_K_M, 11,52 GB UD-IQ4_NL).
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU para carga completa; en consumer, RTX 4090 (24 GB) solo con offload parcial a RAM.
- Cabe en RAM de sistema: la cuantización se generó con 32 GB de RAM y `--max-buffer-size 2048`, por lo que un equipo con 32 GB o más puede servir el modelo con offload.
- Opciones de despliegue: llama.cpp (obligatorio, requiere soporte Qwen4, build 12973 o superior, commit `59b716523`), con `--ple` para pasar la tabla n-gram explícitamente. vLLM, Ollama y TGI no están verificados en la información disponible.
- Latencia y throughput: no disponible; la decodificación especulativa vía capa MTP y la lectura mmap de la tabla PLE condicionan el rendimiento, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-Q6_K (este) | 35B totales / 3B activos | 1M | Apache-2.0 | Solo shard 1; falta tabla n-gram |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B / 3B activos | 1M | Apache-2.0 | Completo en Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B activos | 1M | Apache-2.0 | Completo, incluye tablas n-gram BF16 y Q8_0; 4,50 bpw en Q4_K_S |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B activos | 1M | Apache-2.0 | Completo, builds UD (Q5_K_M, IQ4_NL, etc.) |

## Limitaciones y advertencias

- **Falta el shard 2**: el release no incluye `Qwen4-35B-A3B-GSQ-RCO-Q6_K-00002-of-00002.gguf` con `per_layer_token_embd.weight`; sin él el modelo no arranca. Hay que aportar una tabla compatible (DASLab BF16/Q8_0 o un shard de unsloth) y colocarla junto al shard 1 o pasarla con `--ple`.
- La asignación de tipos es un desplazamiento heurístico de dos niveles sobre el manifiesto Q4_K_S de DASLab, no un óptimo recalculado a 6,5 bpw; el rendimiento real puede diferir del que obtendría una búsqueda RCO específica.
- No se usó imatrix en la cuantización, lo que puede penalizar la calidad en capas sensibles frente a builds con calibración.
- Requiere una versión de llama.cpp con soporte Qwen4 (build 12973, commit `59b716523`); versiones anteriores no cargarán la arquitectura `qwen4exp`.
- Riesgo de alucinación y sesgos: no disponible (la model card no documenta evaluaciones de sesgo ni tasas de alucinación).
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingüe más allá del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y las tablas n-gram de terceros deben cumplir sus propias condiciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una build experimental sin validación comunitaria.
