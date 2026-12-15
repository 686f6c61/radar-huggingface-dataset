# Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX es una cuantización mixta en formato MLX del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario Jakevin. Se trata de una variante vision-language (texto e imagen) que combina los pesos de lenguaje optimizados en ancho de banda de la receta Speed-D3 con el codificador visual completo en BF16 heredado del modelo base. El modelo está pensado para ejecutarse en Apple Silicon mediante la librería MLX.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantización agresiva —4 bits en expertos enrutados, 2 bits en la tabla PLE de 20B parámetros n-gram y precisión mixta en el resto— que reduce el payload a 27,62 GB manteniendo una perplejidad de 7,6974 y un 84,29% de coincidencia en Top-1 frente a la referencia. Además, el repositorio incluye utilidades para un solucionador adaptativo de MMLU de tres marchas y un bloqueo de chino tradicional.

El modelo base es un MoE de 35B parámetros totales con 3B activos, licencia Apache-2.0 y soporte para inglés y chino. Esta variante añade capacidades de imagen-texto a texto y está disponible en Hugging Face con 242 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con Gated DeltaNet, QSA y Hyper-Connections; codificador visual BF16 |
| Parametros totales | 35B (según nombre del modelo base; no verificado en el repo) |
| Parametros activos | 3B (según nombre del modelo base; no verificado en el repo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4-bit (expertos enrutados, Gated DeltaNet, QSA, expertos compartidos), 6-bit (`lm_head`), 8-bit (Hyper-Connections, `in_proj_a/b`, `embed_tokens`), 2-bit (tabla PLE n-gram de 20B), BF16/F32 (routers, norms, conv1d, indexador QSA, codificador visual) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 27,62 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con mecanismos Gated DeltaNet, QSA (atención con indexador) y Hyper-Connections. La variante Speed-D3 mantiene los pesos de lenguaje con cuantización mixta (`group_size=64`, `mode=affine`) y añade el codificador visual BF16 sin cuantizar (`model.vision_tower.*`, 333 tensores, +0,89 GB). No se incluyen pesos MTP (multi-token prediction) en esta variante.

La receta de cuantización asigna precisiones diferenciadas por tipo de tensor: 4 bits a expertos enrutados y compartidos, proyecciones de Gated DeltaNet y QSA; 6 bits a `lm_head`; 8 bits a Hyper-Connections, `in_proj_a/b` y `embed_tokens`; y 2 bits a la tabla PLE n-gram de 20B parámetros (6,40 GB frente a 11,52 GB en 4 bits). Los routers, normas, conv1d e indexador QSA se mantienen en BF16/F32. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

El repositorio incluye además un solucionador adaptativo de MMLU de tres marchas (`tw_filter/smart_mc_mlx_lm.py`) que enruta preguntas A/B/C/D por permutación cíclica de 4 vías, CoT corto y razonamiento profundo con etiquetas think en ítems disputados, y un bloqueo de chino tradicional (`--tw-lock`) que enmascara 27.835 tokens estrictamente simplificados.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Capacidades vision-language: entrada de imagen y texto (`image-text-to-text`), con codificador visual BF16.
- Soporte de conversación multi-turno (pipeline `conversational`).
- Solucionador adaptativo de preguntas de opción múltiple (MMLU) con tres marchas de razonamiento.
- Bloqueo de chino tradicional mediante procesador de logits en GPU.
- Compatibilidad con `mlx-lm` estándar (solo texto) y con `mlx-lm#2141` (imagen y texto).
- No se menciona soporte de tool calling, function calling ni agentes en la información disponible.
- No se menciona modo thinking nativo del modelo base, aunque el script bundled usa etiquetas think para ítems disputados.

## Casos de uso

- **Inferencia multimodal local en Apple Silicon**: el modelo permite procesar imágenes y texto en equipos con chip M4 Pro, con un prefill de 658,69 tok/s y decodificación de 46,90 tok/s medidos en texto. Es adecuado para prototipos de visión por computador sin GPU dedicada.
- **Evaluación de modelos en entornos con memoria limitada**: la cuantización mixta reduce el payload a 27,62 GB y el coste activo por token a 2232,6 MB, lo que facilita ejecutar un MoE de 35B en memoria unificada de Apple Silicon.
- **Investigación en cuantización de MoE**: la receta documentada (2 bits en PLE, 4 bits en expertos, 8 bits en Hyper-Connections) sirve como referencia reproducible para estudiar el impacto de la precisión mixta en perplejidad y KL.
- **Benchmarking de razonamiento con opción múltiple**: el script `smart_mc_mlx_lm.py` permite ejecutar MMLU con permutación cíclica y CoT adaptativo, útil para evaluar robustez de modelos cuantizados.
- **Generación de texto en chino con control de variante**: el bloqueo `--tw-lock` evita fuga de caracteres simplificados, adecuado para aplicaciones que requieren chino tradicional consistente.
- **Pipelines de visión-lenguaje en local**: la compatibilidad con `mlx-lm#2141` permite integrar el modelo en flujos de descripción de imágenes y respuesta a preguntas visuales sin `trust_remote_code`.

## Benchmarks y rendimiento

Resultados medidos en Apple M4 Pro (pesos de lenguaje idénticos, WikiText-2 test chunks 0–19, `c=512`, 5.100 tokens puntuados frente a `orig-logits.bin` con `ppl_ref=7.2608`, en `mlx-lm` estándar):

| Metrica | Valor |
|---|---|
| Payload safetensors | 27,620 GB (27.619.679.254 bytes, 7 shards) |
| Bytes activos por token (decodificación de texto) | 2232,6 MB |
| Perplejidad (PPL) | 7,6974 |
| KL medio frente a referencia | 0,176089 |
| Coincidencia Top-1 | 84,29% |
| Prefill (512 tokens de texto) | 658,69 tok/s |
| Decodificación (128 tokens de texto) | 46,90 tok/s |
| Carga VL (`mlx-lm#2141`) | 7,98 s, `has_vision_tower=True` |

Resultados de MMLU-570 reportados en la model card para variantes GGUF emparentadas (no de este repo MLX): 81,23% con permutación cíclica de 4 vías y 88,95% con `--auto-gear` en la variante `<16 GB` v2. Para la variante MLX v2 se reporta 78,60% → 87,02%. No se han publicado resultados de benchmarks específicos de esta variante VL-MLX en la información disponible.

## Requisitos de hardware

- **VRAM/memoria**: payload de 27,62 GB en safetensors; requiere memoria unificada de al menos ~28 GB para cargar los pesos, más overhead de contexto y activaciones. Medido en Apple M4 Pro.
- **GPU recomendadas**: Apple Silicon (M4 Pro medido); no se reportan pruebas en GPU NVIDIA.
- **Consumer GPU**: no cabe en GPUs consumer de 16 GB o 24 GB en esta configuración; las variantes GGUF `<16 GB` del mismo autor están pensadas para ese rango.
- **Opciones de despliegue**: `mlx-lm` (texto) y `mlx-lm#2141` (imagen y texto); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- **Latencia y throughput**: prefill 658,69 tok/s y decodificación 46,90 tok/s en M4 Pro (texto, 512/128 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Rendimiento reportado |
|---|---|---|---|---|---|---|
| Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX | 35B (3B activos, no verificado) | no disponible | Si (BF16) | Apache-2.0 | MLX safetensors, 27,62 GB | PPL 7,6974; 46,90 tok/s decode (M4 Pro) |
| Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-MLX | 35B (3B activos, no verificado) | no disponible | No | Apache-2.0 | MLX safetensors | Pesos de lenguaje idénticos; sin codificador visual |
| Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF | 35B (3B activos, no verificado) | no disponible | Si (+0,90 GB `mmproj`) | Apache-2.0 | GGUF, 19,52 GB | 55,8 tok/s, PPL 7,81 |
| Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF | 35B (3B activos, no verificado) | no disponible | Si (+0,90 GB `mmproj`) | Apache-2.0 | GGUF, 15,74 GB | 62,0 tok/s, PPL 8,45, MMLU-570 88,95% con `--auto-gear` |

## Limitaciones y advertencias

- **Idiomas**: solo inglés y chino; no se reporta soporte de castellano ni otros idiomas.
- **Contexto**: la longitud de contexto no está disponible en la información proporcionada.
- **Cuantización agresiva**: la tabla PLE a 2 bits y los expertos a 4 bits introducen degradación medible (PPL 7,6974 frente a referencia 7,2608; KL medio 0,176; Top-1 84,29%).
- **Hardware**: optimizado para Apple Silicon con MLX; no hay soporte documentado para CUDA, vLLM o llama.cpp en esta variante.
- **Dependencia de PR**: el uso con imagen requiere `mlx-lm#2141`, una pull request no fusionada en el momento de la consulta.
- **Sin pesos MTP**: esta variante no incluye pesos de multi-token prediction.
- **Riesgo de alucinación**: no se reportan evaluaciones de alucinación ni de sesgos en la información disponible.
- **Licencia**: Apache-2.0 permite uso comercial, pero el modelo base y los pesos derivados deben cumplir las condiciones de Qwen/Qwen4-35B-A3B.
- **Scripts bundled**: el solucionador MMLU y el bloqueo de chino tradicional son utilidades externas al modelo; su comportamiento en producción no está validado más allá de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano solo texto: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-MLX
- PR de `mlx-lm` para visión: https://github.com/ml-explore/mlx-lm/pull/2141
- Colección de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- GGUF sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- GGUF v2 `<16 GB` sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- GGUF v2 `<16 GB` original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- GGUF 12 GB IQ2XXS 192E: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
