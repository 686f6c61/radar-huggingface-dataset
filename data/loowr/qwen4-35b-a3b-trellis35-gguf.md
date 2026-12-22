# loowr/Qwen4-35B-A3B-TRELLIS35-GGUF

## Resumen

`loowr/Qwen4-35B-A3B-TRELLIS35-GGUF` es una cuantización GGUF experimental del modelo `Qwen/Qwen4-35B-A3B` (56,38 B de parámetros totales), publicada por el usuario loowr bajo licencia Apache 2.0. Utiliza un esquema propio de cuantización vectorial denominado Zero-LUT 2D Trellis (`GGML_TYPE_TRELLIS35`, 3,625 bits por peso) que codifica los 123 tensores de expertos MoE y 391 proyecciones densas 2D en formato Trellis, dejando en precisión original el `lm_head`, los embeddings de tokens, los routers en F32 y los indexadores/PLE en BF16.

El objetivo declarado es romper el cuello de botella de ancho de banda de memoria en CPU DDR4 para inferencia local con `batch = 1`, reduciendo los bytes movidos desde RAM a cambio de ciclos de CPU ociosos. Frente a `UD-Q4_K_M` de Unsloth, el autor reporta un 36,8 % más de velocidad de generación, un 15,1 % más de velocidad de procesamiento de prompt, 6,18 GiB menos en el primer shard y una perplejidad ligeramente inferior en WikiText-2, todo ello sin usar imatrix ni Hessians (codificación data-free).

Es relevante ahora porque propone una alternativa a las cuantizaciones K-quants clásicas para modelos MoE grandes en hardware de consumo, aunque exige un parche específico de `llama.cpp` (`llama-trellis`) que el upstream todavía no reconoce.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con proyecciones densas 2D y componentes SSM (según nombres de tensores de la model card); arquitectura base de Qwen4-35B-A3B |
| Parámetros totales | 56.376.690.560 (56,38 B) |
| Parámetros activos | 3 B (indicado en el nombre del modelo base, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | TRELLIS35 (3,625 bpw, `GGML_TYPE_TRELLIS35 = 47`), más Q4_0 para PLE, F32 para routers y BF16 para indexadores/PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards: 15,86 GiB + 10,73 GiB; repo total 28,5 GB) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer MoE con 56,38 B de parámetros totales y aproximadamente 3 B activos por token. La model card de esta cuantización menciona tensores de tipo `attn_qkv_gate`, `ssm_out`, `attn_q/k/v/output`, `ffn_*_shexp` y `hc_*`, lo que sugiere una arquitectura híbrida que combina atención con componentes de espacio de estados (SSM) y proyecciones densas 2D. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de esta publicación es el esquema de cuantización Zero-LUT 2D Trellis, inspirado en QTIP (Tseng et al., NeurIPS 2024). El shard 1 se codificó desde pesos Q8_0 en 16,3 minutos sobre una RTX 2080 SUPER usando un kernel Viterbi en Triton CUDA a 35,6 M parámetros/s. Se codificaron los 123 tensores de expertos MoE (33,02 B) y 391 proyecciones densas 2D (1,78 B), con un RMSE medio del 11,48 % en MoE y 11,53 % en densas. El shard 2 contiene los Per-Layer Embeddings en Q4_0 sin modificar, tomados de `unsloth/Qwen4-35B-A3B-GGUF`. La codificación es completamente data-free: no se emplean imatrix ni Hessians.

## Capacidades

- Generación de texto conversacional (tag `conversational` en el Hub).
- Razonamiento y matemáticas heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades específicas en la model card).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Inferencia en CPU con `batch = 1` optimizada para reducir tráfico de memoria DDR4.

## Casos de uso

- Inferencia local en CPU de escritorio: ejecutar un MoE de 56 B en un equipo con 64 GiB de DDR4 usando `llama-completion` con el parche `llama-trellis`, aprovechando los 26,58 GiB totales del modelo cuantizado frente a los 32,76 GiB de `UD-Q4_K_M`.
- Prototipado de asistentes conversacionales offline: el modelo mantiene el formato conversacional del base y puede servir en entornos sin GPU, siempre que se acepte un throughput de ~12,5 tok/s en un i7-9700KF.
- Evaluación de técnicas de cuantización vectorial: investigadores que quieran reproducir o comparar el esquema Trellis frente a K-quants e imatrix pueden usar este repo como referencia con benchmarks publicados de `pp128`, `tg128` y perplejidad WikiText-2.
- Servicio de un solo usuario en estaciones de trabajo sin GPU dedicada: el diseño `batch = 1` encaja en escenarios de un único operador que consulta el modelo de forma interactiva.
- Investigación sobre cuantización data-free: permite estudiar la degradación de perplejidad sin calibrar con datos, con RMSE medido por tipo de tensor.
- Integración en pipelines de `llama.cpp` personalizados: equipos que ya mantengan un fork de `llama.cpp` pueden añadir el parche `llama-trellis` y desplegar el modelo con `llama-bench`, `llama-completion` o `llama-perplexity`.

## Benchmarks y rendimiento

Resultados publicados por el autor en Intel Core i7-9700KF, 64 GiB DDR4 a 37,53 GB/s, con `-t 8 -fa 1`:

| Modelo (Qwen4-35B-A3B, 56,38 B totales) | Shard 1 | Total (+PLE) | pp128 (tok/s) | tg128 (tok/s) | WikiText-2 PPL (4.096 tok) | Mem Stalls / IPC |
|---|---:|---:|---:|---:|---:|---|
| TRELLIS35 (MoE + densas, data-free) | 15,86 GiB | 26,58 GiB | 74,96 ± 0,65 | 12,56 ± 0,04 | 7,22 ± 0,42 | 38,6 % / 1,08 |
| TRELLIS3 (solo MoE + densas Q8_0, data-free) | 14,95 GiB | 25,67 GiB | 68,56 | 9,41 | 7,67 ± 0,45 | 57,5 % / 0,71 |
| UD-Q3_K_XL (imatrix de Unsloth) | 18,03 GiB | 28,75 GiB | 63,42 | 9,37 | 7,01 ± 0,39 | no disponible |
| UD-Q4_K_M (imatrix de Unsloth) | 22,04 GiB | 32,76 GiB | 65,14 | 9,18 | 7,41 ± 0,44 | 64,0 % / 0,56 |

Frente a `UD-Q4_K_M`: +36,8 % en generación de tokens, +15,1 % en procesamiento de prompt, 6,18 GiB menos en el shard 1 (-28,0 %) y perplejidad inferior (7,22 frente a 7,41). Frente a `UD-Q3_K_XL`, TRELLIS35 es más rápido pero tiene peor perplejidad (7,22 frente a 7,01). No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~26,58 GiB de pesos totales (15,86 GiB shard 1 + 10,73 GiB shard 2) más overhead de contexto y KV cache; el autor probó con 64 GiB de DDR4.
- GPU recomendadas: no hay datos de inferencia en GPU para esta cuantización; la codificación se realizó en una RTX 2080 SUPER con un kernel Triton propio.
- Cabe en GPU de consumo: no disponible (el formato `GGML_TYPE_TRELLIS35` está pensado para CPU y requiere el parche `llama-trellis`).
- Opciones de despliegue: solo `llama.cpp` parcheado (`llama-trellis` sobre el commit `372dc5c` de `ggml-org/llama.cpp`), con los binarios `llama-bench`, `llama-completion` y `llama-perplexity`. vLLM, Ollama y TGI no soportan `GGML_TYPE_TRELLIS35`.
- Latencia y throughput estimados: pp128 a 74,96 tok/s y tg128 a 12,56 tok/s en i7-9700KF con `-t 8 -fa 1` y `batch = 1`.
- Advertencia del autor: el rendimiento puede y de hecho se degrada bajo batching multi-petición, donde la carga pasa a ser compute-bound.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento CPU (tg128) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B TRELLIS35 (este repo) | 56,38 B totales / ~3 B activos | no disponible | 12,56 tok/s (i7-9700KF) | Apache 2.0 | GGUF con parche `llama-trellis` |
| Qwen4-35B-A3B UD-Q4_K_M (Unsloth) | 56,38 B totales / ~3 B activos | no disponible | 9,18 tok/s (mismo equipo) | Apache 2.0 | GGUF estándar en `llama.cpp` |
| Qwen4-35B-A3B UD-Q3_K_XL (Unsloth) | 56,38 B totales / ~3 B activos | no disponible | 9,37 tok/s (mismo equipo) | Apache 2.0 | GGUF estándar en `llama.cpp` |
| Qwen4-35B-A3B TRELLIS3 | 56,38 B totales / ~3 B activos | no disponible | 9,41 tok/s (mismo equipo) | Apache 2.0 | GGUF con parche `llama-trellis` |

## Limitaciones y advertencias

- Requiere un parche no oficial de `llama.cpp` (`llama-trellis`); el upstream no reconoce `GGML_TYPE_TRELLIS35` (ID 47), por lo que no funciona con binarios estándar, Ollama, vLLM ni TGI.
- El autor advierte explícitamente que el rendimiento se degrada bajo batching multi-petición, donde el workload pasa a ser compute-bound; está diseñado para `batch = 1`.
- La cuantización es data-free (sin imatrix ni Hessians), con RMSE medio del 11,48 % en MoE y 11,53 % en densas; la perplejidad en WikiText-2 (7,22) es peor que la de `UD-Q3_K_XL` (7,01).
- `llama-bench` muestra `Q8_0` en la columna de etiqueta del modelo porque se conserva la cabecera `general.file_type` del GGUF original, lo que puede confundir en diagnósticos.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la librería declarada es `trellis`, no `llama.cpp`; el soporte comunitario es mínimo.
- No hay información sobre idiomas soportados, longitud de contexto, sesgos, riesgo de alucinación ni resultados de benchmarks de tareas.
- Riesgo de alucinación: no evaluado en la información disponible; debe asumirse el comportamiento del modelo base Qwen4-35B-A3B.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la dependencia del parche `llama-trellis` y de kernels Triton propios añade riesgo de mantenimiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loowr/Qwen4-35B-A3B-TRELLIS35-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Parche y kernels Trellis: https://github.com/loowr/trellis-llm
- `llama.cpp` upstream: https://github.com/ggml-org/llama.cpp
