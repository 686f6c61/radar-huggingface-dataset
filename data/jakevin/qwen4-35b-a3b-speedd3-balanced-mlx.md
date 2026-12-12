# Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-Balanced-MLX es una cuantización mixta en formato MLX del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión, publicada por el usuario Jakevin, no es un fine-tuning ni un modelo distinto en cuanto a pesos funcionales: es una receta de cuantización optimizada para ancho de banda de memoria en hardware Apple Silicon, construida directamente a partir de los pesos oficiales en BF16. El objetivo es reducir el peso en disco y la memoria activa por token manteniendo una perplejidad cercana a la del modelo original.

La receta Speed-D3 aplica precisión mixta: 4 bits para los expertos enrutados y compartidos, 6 bits para las proyecciones de atención y el `lm_head`, 8 bits para las conexiones hiperbólicas y los embeddings, y 3 bits para la tabla PLE de n-gramas de 20B. El resultado es un repo de 29,6 GB que cabe en un Mac con 32 GB de memoria unificada o superior, con una memoria pico medida de 30,61 GB. El modelo conserva la licencia Apache-2.0 del original.

Es relevante porque demuestra una vía práctica de desplegar un MoE de más de 55.000 millones de parámetros totales en hardware de consumo Apple, con velocidades de decodificación de 43,67 tok/s en un M4 Pro. La información disponible no detalla el número de parámetros activos ni la longitud de contexto del modelo base, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con Gated DeltaNet, QSA y Hyper-Connections |
| Parametros totales | 55.518.002.048 (55,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (smoke test verificado con presupuesto QSA >2048 tokens) |
| Tipos de cuantizacion | Mixta: 3, 4, 6 y 8 bits (group_size=64, mode=affine); routers, norms, conv1d e indexer QSA en BF16/F32 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts que incorpora componentes arquitectónicos específicos: capas Gated DeltaNet (con proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj`, `in_proj_a/b`), atención QSA con proyecciones `q/k/v/o_proj` e indexer propio, y conexiones hiperbólicas (`hc_*`). Incluye además una tabla PLE (probablemente Positional Language Embedding o componente similar de n-gramas) de 20B de parámetros. Esta versión MLX es text-only: elimina el tower de visión y el MTP (multi-token prediction) presentes en otras variantes de la familia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La receta de cuantización Speed-D3 es la innovación técnica destacable de esta ficha: asigna precisión diferenciada por tipo de tensor para minimizar el ancho de banda activo por token (2555,7 MB medidos), manteniendo una perplejidad de 7,4288 frente a la referencia Q8_0 de 7,2608, con un KL medio de 0,0978 y un 87,71% de coincidencia en top-1. La carga inicial medida es de 8,51 s y el smoke test de contexto largo (decodificación con presupuesto QSA >2048) se superó.

## Capacidades

- Generación de texto conversacional y completado de texto en inglés y chino.
- Razonamiento multi-paso y matemáticas (capacidades heredadas del modelo base, no verificadas con benchmarks en esta ficha).
- Generación de código (heredada del base, sin datos de HumanEval disponibles).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a en y zh según los tags del repo.
- Sin capacidades de visión en esta variante (existe una variante VL separada en la familia).
- Sin modo thinking explícito documentado; la model card no menciona etiquetas think.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo cabe en un equipo con 32 GB de RAM unificada (pico medido 30,61 GB) y ofrece 43,67 tok/s de decodificación en un M4 Pro, lo que permite asistentes conversacionales locales sin conexión.
- Prototipado de aplicaciones MoE en Apple Silicon: sirve para evaluar el comportamiento de un MoE de 55,5B en `mlx-lm` estándar antes de invertir en hardware de servidor, gracias a su compatibilidad con la librería oficial.
- Generación de texto en inglés y chino: útil para pipelines de traducción, resumen o redacción bilingüe donde el contexto no exija ventanas extremas.
- Experimentación con cuantización mixta: la receta Speed-D3 y las métricas publicadas (PPL, KL, top-1) permiten reproducir y comparar estrategias de cuantización por tipo de tensor en otros modelos MoE.
- Despliegue en estaciones de trabajo Apple para desarrollo de software asistido: la velocidad de prefill (656,37 tok/s) facilita iterar sobre prompts largos en tareas de generación de código, aunque no hay benchmarks de código publicados.
- Evaluación comparativa de variantes de la familia: al existir versiones GGUF, uncensored, VL y de 16 GB en la misma colección, este repo sirve como referencia "balanced" de calidad frente a las variantes "fast" y de menor huella.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M4 Pro con `mlx-lm` estándar, sobre chunks 0-19 de WikiText-2 test (c=512, 5100 tokens puntuados), frente a la referencia Q8_0 GGUF (`ppl_ref=7.2608`):

| Metrica | Valor |
|---|---|
| Tamano en disco | 29,610 GB |
| Bytes activos por token | 2555,7 MB |
| Memoria pico MLX | 30,61 GB |
| Tiempo de primera carga | 8,51 s |
| Perplejidad (PPL) | 7,4288 |
| KL medio vs referencia | 0,097781 |
| Coincidencia top-1 | 87,71% |
| Prefill (512 tokens) | 656,37 tok/s |
| Decodificacion (128 tokens) | 43,67 tok/s |
| Smoke test contexto largo | Superado (QSA >2048) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 30,61 GB de memoria pico medida en MLX; se recomienda un Mac con 32 GB de memoria unificada como mínimo.
- GPU recomendadas: Apple Silicon (M4 Pro medido; se espera funcionamiento en M-series con 32 GB o más). No está pensado para GPU NVIDIA/AMD por el formato MLX.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta con 32 GB unificados; no en GPUs de consumo con 24 GB o menos en este formato.
- Opciones de despliegue: `mlx-lm` estándar; existe una variante GGUF de la misma receta para `llama.cpp` si se necesita otro runtime.
- Latencia y throughput: 656,37 tok/s de prefill y 43,67 tok/s de decodificación medidos en M4 Pro; primera carga en 8,51 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-MLX (este) | 55,5B totales | no disponible | MLX safetensors | Apache-2.0 | PPL 7,4288; 43,67 tok/s en M4 Pro; 29,61 GB |
| Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX | 55,5B + vision | no disponible | MLX safetensors | Apache-2.0 | PPL 7,43; 43,7 tok/s; 30,53 GB; añade encoder visual BF16 |
| Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX | 55,5B + vision | no disponible | MLX safetensors | Apache-2.0 | PPL 7,70; 46,9 tok/s; 27,64 GB; prioriza velocidad |
| Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF | 55,5B totales | no disponible | GGUF | Apache-2.0 | PPL 7,81; 55,8 tok/s con MTP; 19,52 GB; para `llama.cpp` |

No se dispone de datos de benchmarks estándar para comparar con modelos de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay soporte documentado de castellano.
- Es una cuantización de 3-4 bits en la mayoría de tensores: la perplejidad sube de 7,2608 a 7,4288 y solo el 87,71% de los tokens coinciden en top-1 con la referencia, lo que puede degradar tareas sensibles a la precisión.
- No incluye torre de visión ni MTP en esta variante; para esas capacidades hay que usar las variantes VL o GGUF de la familia.
- No hay información publicada sobre sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del repositorio original Qwen/Qwen4-35B-A3B.
- El formato MLX limita el despliegue a hardware Apple; para servidores con GPU NVIDIA se necesita la variante GGUF.
- El autor es un particular (Jakevin), no el equipo oficial de Qwen: la receta de cuantización no está validada por el desarrollador original.
- La longitud de contexto real del modelo base no está documentada en la información disponible; el smoke test solo verifica >2048 tokens con presupuesto QSA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante VL (con visión): https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Variante VL rápida: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF <16 GB v2: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante GGUF 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX <16 GB v2: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX
- Referencia GGUF Q8_0: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Colección de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
