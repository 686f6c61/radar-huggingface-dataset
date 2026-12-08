# Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-Fast-MLX es una cuantización mixta optimizada para Apple Silicon del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). El autor de esta variante, Jakevin, parte de los pesos oficiales en BF16 y aplica una receta de precisión mixta bautizada como Speed-D3, con el objetivo de reducir el ancho de banda de memoria (bytes activos por token) sin degradar en exceso la calidad, algo crítico en inferencia sobre hardware Apple con memoria unificada.

El modelo base declara 35B de parámetros nominales, aunque los safetensors del repositorio suman 55.518.002.048 parámetros totales (incluyendo la tabla n-gram PLE de 20B y los expertos enrutados); con 3B de parámetros activos por token, la arquitectura MoE permite un coste de cómputo por token propio de un modelo mucho más pequeño. Esta variante ocupa 26,7 GB en disco y está pensada para ejecutarse con `mlx-lm` en equipos con memoria unificada de 32 GB o más.

La relevancia actual de esta ficha radica en que demuestra un compromiso medido entre tamaño, perplejidad y velocidad: frente a una referencia Q8_0 con PPL 7,2608, esta cuantización obtiene PPL 7,6974 con un 84,29% de coincidencia en top-1, manteniendo 46,90 tok/s de decodificación en un M4 Pro. Es, por tanto, una opción práctica para desplegar un MoE de gran tamaño en estaciones de trabajo Mac sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con Gated DeltaNet, QSA y hyper-connections |
| Parametros totales | 55.518.002.048 (safetensors); nominal 35B |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | No disponible (smoke test verificado con >2048 tokens en decodificación QSA) |
| Tipos de cuantizacion | Mixta: 4-bit (expertos enrutados y compartidos, proyecciones DeltaNet y QSA), 6-bit (lm_head), 8-bit (hyper-connections, in_proj_a/b, embed_tokens), 2-bit (tabla n-gram PLE de 20B), BF16/F32 (routers, norms, conv1d, indexador QSA) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (group_size=64, mode=affine) |
| Tamano en disco | 26,726 GB (26.726.497.768 bytes) |
| Bytes activos por token | 2232,6 MB |
| Memoria pico MLX | 27,73 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 3B de parámetros activos por token. La model card de esta cuantización menciona componentes específicos de la arquitectura: capas Gated DeltaNet (con proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj`, `in_proj_a/b`), mecanismo QSA (con `q/k/v/o_proj` e indexador propio), hyper-connections (`hc_*`), expertos compartidos y una tabla n-gram PLE (probablemente positional/lookup embedding) de 20B de parámetros. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación principal de esta variante no está en el entrenamiento, sino en la receta de cuantización Speed-D3: se asignan precisiones distintas por tipo de tensor según su sensibilidad (4-bit para expertos y proyecciones principales, 8-bit para embeddings y componentes de conexión, 2-bit para la tabla PLE de 20B, que pasa de 11,52 GB a 6,40 GB). Los routers, normas y el indexador QSA se mantienen en BF16/F32 para preservar la estabilidad numérica del enrutamiento. El resultado son 2232,6 MB de bytes activos por token, lo que reduce el ancho de banda frente a una cuantización uniforme de mayor precisión.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta multi-turno (pipeline `text-generation`, tag `conversational`).
- Capacidad de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a en y zh según los tags del repositorio.
- Modo thinking: no disponible.
- Visión: esta variante es solo texto (no incluye torre de visión ni MTP); existe una variante VL separada en la familia.
- Capacidades especiales: ninguna documentada más allá de la arquitectura MoE con DeltaNet y QSA.

## Casos de uso

- Asistente local en Mac: ejecución de un MoE de gran tamaño en un M4 Pro con 32 GB de memoria unificada, logrando 46,90 tok/s de decodificación, adecuado para chat interactivo sin depender de la nube.
- Generación de texto en lote: con 658,69 tok/s de prefill en 512 tokens, es viable procesar prompts largos en pipelines de resumen o extracción de información sobre documentos.
- Prototipado de aplicaciones en chino e inglés: el soporte bilingüe permite construir asistentes para mercados de habla china e inglesa con un único modelo.
- Investigación en cuantización: sirve como referencia reproducible para estudiar el impacto de la precisión mixta (4/6/8/2-bit) en perplejidad (7,6974 frente a 7,2608 de Q8_0) y en la coincidencia top-1 (84,29%).
- Evaluación de arquitecturas MoE con DeltaNet y QSA: útil para experimentar con mecanismos de atención lineal y enrutamiento en hardware Apple.
- Despliegue de bajo ancho de banda: los 2232,6 MB de bytes activos por token lo hacen apto para entornos con memoria unificada limitada donde un modelo denso equivalente no cabría.
- Generación conversacional offline: al no requerir conexión, encaja en escenarios de privacidad donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M4 Pro con `mlx-lm` estándar, sobre WikiText-2 (chunks 0–19, c=512, 5.100 tokens evaluados), frente a la referencia Q8_0 GGUF (`ppl_ref=7,2608`):

| Metrica | Valor |
|---|---|
| Tamano en disco | 26,726 GB |
| Bytes activos por token | 2232,6 MB |
| Memoria pico MLX | 27,73 GB |
| Tiempo de primera carga | 7,74 s |
| Perplejidad (PPL) | 7,6974 |
| KL medio vs referencia | 0,176089 |
| Coincidencia top-1 | 84,29% |
| Prefill (512 tokens) | 658,69 tok/s |
| Decodificacion (128 tokens) | 46,90 tok/s |
| Smoke test de contexto largo | Superado (decodificación QSA verificada con >2048 tokens) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 27,73 GB de pico medido en MLX; se recomienda un equipo con al menos 32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M4 Pro medido por el autor); no aplica a GPU NVIDIA por el formato MLX.
- ¿Cabe en GPU de consumo? No en GPUs NVIDIA de consumo con 24 GB; sí en Mac con 32 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-lm` (librería declarada). Para llama.cpp existe la variante GGUF de la misma familia; vLLM y TGI no son compatibles con pesos MLX.
- Latencia y throughput: prefill 658,69 tok/s (512 tokens) y decodificación 46,90 tok/s (128 tokens) en M4 Pro; tiempo de primera carga 7,74 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (WikiText-2) | Velocidad | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-SpeedD3-Fast-MLX (esta ficha) | 55,5B totales / 3B activos | No disponible | 7,6974 | 46,90 tok/s decode | Apache-2.0 | MLX |
| Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX | 55,5B totales / 3B activos | No disponible | 7,70 | 46,9 tok/s (texto) | Apache-2.0 | MLX (VL) |
| Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX | 55,5B totales / 3B activos | No disponible | 7,43 | 43,7 tok/s (texto) | Apache-2.0 | MLX (VL) |
| Qwen4-35B-A3B-SpeedD3-GGUF | 55,5B totales / 3B activos | No disponible | 7,81 | 55,8 tok/s (con MTP) | Apache-2.0 | GGUF (19,52 GB) |
| Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF | 55,5B totales / 3B activos | No disponible | 9,89 (EN) / 12,76 (ZH) | 53,2 tok/s | Apache-2.0 | GGUF (11,03 GB) |

## Limitaciones y advertencias

- Solo texto: esta variante no incluye torre de visión ni MTP; para capacidades multimodales hay que usar las variantes VL de la familia.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano ni de otros idiomas.
- Pérdida de calidad respecto a la referencia Q8_0: PPL 7,6974 frente a 7,2608 y solo 84,29% de coincidencia top-1, lo que puede afectar a tareas sensibles a la precisión.
- La tabla PLE de 20B se cuantiza a 2-bit, lo que concentra el riesgo de degradación en ese componente.
- Riesgo de alucinación: no evaluado en la información disponible; inherente a los modelos generativos.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Formato MLX: no es portable a ecosistemas CUDA (vLLM, TGI); para NVIDIA hay que recurrir a las variantes GGUF de la familia.
- Repositorio con 517 descargas y 0 likes en el momento de la consulta: ecosistema de validación reducido.
- Longitud de contexto oficial no declarada; el smoke test solo verifica >2048 tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante VL de esta misma receta: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Variante Balanced VL: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Referencia GGUF Q8_0 sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Colección de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
