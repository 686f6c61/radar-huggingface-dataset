# dkappe/Qwen4-35B-A3B-GSQ-RCO-Q6_K-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Q6_K-GGUF es una cuantizacion GGUF de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, desarrollado por Qwen (Alibaba) y cuantizado por el usuario dkappe. El modelo base emplea una arquitectura hibrida que combina Gated DeltaNet con atencion dispersa (sparse attention), 256 expertos enrutados y una ventana de contexto de 1 millon de tokens, con capacidad de procesamiento de imagen y texto.

La particularidad de esta release es que aplica un manifiesto de asignacion por tensor derivado del trabajo GSQ-RCO de IST-DASLab (arXiv 2604.18556 y 2605.00649), desplazando dos niveles de cuantizacion hacia arriba respecto al `Q4_K_S` original para obtener un build de clase `Q6_K` de aproximadamente 6,5 bits por peso. El resultado ocupa 28 GiB en un unico shard de 911 tensores.

Es relevante ahora porque demuestra una tecnica practica de cuantizacion mixta no uniforme para modelos MoE grandes: en lugar de cuantizar todo el modelo al mismo nivel, asigna tipos de cuantizacion distintos por tensor segun su sensibilidad, lo que permite reducir el espacio en disco y la memoria necesaria manteniendo mayor fidelidad en las capas criticas. La pega principal es que esta release solo incluye el shard 1 (el LLM); falta el shard 2 con la tabla n-gram (Engram), imprescindible para ejecutar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + atencion dispersa (sparse attention), 256 expertos enrutados; arquitectura `qwen4exp` en GGUF |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Mixta no uniforme de clase Q6_K: Q8_0 (361 tensores), F32 (335), Q6_K (127), BF16 (78), Q5_K (8), Q4_K (2); embedding de tokens en BF16; ~6,5 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards; este repo solo incluye el shard 1 de 911 tensores, 28 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados, del que se activan 3B parametros por token. Combina capas de Gated DeltaNet (una variante de atencion lineal con estado recurrente) con atencion dispersa, lo que le permite sostener un contexto de 1M tokens con un coste de computo subcuadratico. La arquitectura GGUF se identifica como `qwen4exp` y requiere una version de llama.cpp con soporte para Qwen4 (PR ggml-org/llama.cpp#33626; verificado con build 12973, commit `59b716523`).

Esta release no es un entrenamiento, sino una cuantizacion. El autor partio del GGUF BF16 de `unsloth/Qwen4-35B-A3B-GGUF`, lo fusiono y re-dividio en dos shards (shard 1 = 911 tensores del LLM, 71,85 GB en BF16; shard 2 = `per_layer_token_embd.weight`, 40,96 GB), y luego cuantizo localmente con `llama-quantize` usando un manifiesto de tipos por tensor derivado del `Q4_K_S` de IST-DASLab, desplazando cada tipo dos niveles hacia arriba (Q2→Q4_K, Q3_K→Q5_K, IQ4_XS/Q4_K→Q6_K, Q6_K→Q8_0, Q8_0 sin cambios). No se uso imatrix ni pesos aprendidos por GSQ; el proceso completo tardo unos 9,7 minutos con 32 GB de RAM y `--max-buffer-size 2048`. La capa MTP draft (`blk.40.*`) se incluye en el shard 1 a Q6_K.

## Capacidades

- Generacion de texto y razonamiento en contexto largo (hasta 1M tokens).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Generacion de codigo y matematicas (capacidades esperadas del modelo base Qwen4-35B-A3B; no se detallan en la informacion disponible).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento tipo thinking: no disponible en la informacion proporcionada.
- Decodificacion especulativa mediante capa MTP draft (`blk.40.*`) incluida en el shard 1.
- Tabla n-gram (Engram) por capa: requerida en tiempo de ejecucion pero no incluida en este repo; debe aportarse como shard 2.

## Casos de uso

- Inferencia local de un MoE de 35B con calidad cercana a BF16: el build de clase Q6_K (6,5 bpw) reduce el peso del LLM a 28 GiB frente a los 71,85 GB en BF16, lo que permite ejecutarlo en estaciones de trabajo con 32-48 GB de RAM o VRAM y GPU de consumo alto, manteniendo mayor fidelidad que un Q4_K_S.
- Procesamiento de documentos largos: la ventana de 1M tokens permite analizar libros completos, expedientes o bases de codigo en una sola pasada sin troceado, algo especialmente util para resumen y extraccion de entidades sobre corpus extensos.
- Analisis de imagenes con contexto textual: al ser un modelo image-text-to-text, puede describir graficos, capturas de pantalla o diagramas tecnicos y responder preguntas sobre ellos combinando vision y texto.
- Despliegue en servidores con llama.cpp: al ser GGUF compatible con llama.cpp (build 12973 o superior), se integra en servidores de inferencia CPU/GPU sin necesidad de stacks CUDA propietarios, usando `--ple` para cargar la tabla n-gram externa.
- Evaluacion de tecnicas de cuantizacion mixta: investigadores que estudien GSQ/RCO pueden usar este build como referencia practica de como un manifiesto por tensor desplazado dos niveles afecta a calidad y tamano, comparandolo con el Q4_K_S original de DASLab.
- Prototipado de agentes con contexto largo: aunque no se documenta tool calling, el contexto de 1M tokens y la capa MTP draft lo hacen candidato para pipelines de razonamiento multi-paso donde el estado se acumula en el prompt; requiere validar el soporte de herramientas en el modelo base.
- Fine-tuning o destilacion sobre el modelo base: los pesos cuantizados no son aptos para entrenamiento, pero el manifiesto y los scripts del autor (`gen_q6k_tensor_types.py`) sirven para reproducir el proceso sobre otras variantes del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ejecuto benchmarks de tarea; las cifras de DASLab se midieron con la tabla n-gram en BF16.

## Requisitos de hardware

- VRAM/RAM para inferencia: el shard 1 del LLM ocupa 28 GiB (30.323.933.536 bytes); sumando la tabla n-gram externa (15,36 GB en `UD-Q5_K_M`, 21,76 GB en `Q8_0` o 40,96 GB en BF16), el total en disco ronda 44-69 GB. La tabla n-gram se mapea en memoria desde SSD, no en VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, encaja en GPUs de 48 GB o superiores (A6000, L40S, A100 80GB, H100) y en configuraciones multi-GPU de 24 GB.
- GPU de consumo: no cabe completo en una RTX 4090 de 24 GB; requeriria offload parcial a RAM o cuantizaciones menores (UD-IQ4_NL de 11,52 GB para la tabla n-gram, aunque el LLM sigue en 28 GiB).
- Opciones de despliegue: llama.cpp (build 12973 o superior con soporte Qwen4, commit `59b716523`), con `--ple` para la tabla n-gram; vLLM, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-Q6_K (este) | 35B totales / 3B activos | 1M | Mixta Q6_K (~6,5 bpw), 28 GiB shard 1 | Apache-2.0 | GGUF, requiere shard 2 externo |
| Qwen4-35B-A3B-GSQ-RCO-Q4_K_S (IST-DASLab) | 35B / 3B | 1M | Mixta Q4_K_S (4,4970 bpw) | Apache-2.0 | GGUF completo con tabla n-gram BF16/Q8_0 |
| Qwen4-35B-A3B BF16 (unsloth) | 35B / 3B | 1M | BF16 | Apache-2.0 | GGUF en 3 splits (112,8 GB) |
| Qwen4-35B-A3B UD-Q5_K_M (unsloth) | 35B / 3B | 1M | Unsloth Dynamic Q5_K_M | Apache-2.0 | GGUF con shard 2 de 15,36 GB |

## Limitaciones y advertencias

- El repositorio solo contiene el shard 1 (911 tensores del LLM). Sin el shard 2 (`per_layer_token_embd.weight`, tabla n-gram) el modelo no arranca; hay que aportarlo manualmente con el nombre `Qwen4-35B-A3B-GSQ-RCO-Q6_K-00002-of-00002.gguf` o via `--ple`.
- La asignacion de tipos por tensor es una heuristica: se tomo el manifiesto `Q4_K_S` de DASLab y se desplazo dos niveles, sin re-optimizar con RCO a 6,5 bpw ni usar pesos aprendidos por GSQ. No es un optimo verificado.
- No se uso imatrix en la cuantizacion, lo que puede penalizar la calidad frente a cuantizaciones calibradas.
- El autor no ejecuto benchmarks de tarea; el rendimiento real frente a BF16 o Q4_K_S no esta medido en esta release.
- Requiere una version concreta de llama.cpp con soporte Qwen4 (build 12973, commit `59b716523`); versiones anteriores no cargaran la arquitectura `qwen4exp`.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplican los habituales de un LLM de 35B en contexto muy largo.
- Idiomas soportados y capacidades de tool calling no documentados; validar antes de usar en produccion.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero la responsabilidad de verificar el cumplimiento con los terminos de Qwen recae en el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/dkappe/Qwen4-35B-A3B-GSQ-RCO-Q6_K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab: https://github.com/IST-DASLab
- Release GSQ-RCO de DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- GGUF BF16 de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
