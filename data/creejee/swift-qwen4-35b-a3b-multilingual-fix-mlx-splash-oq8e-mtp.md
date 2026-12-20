# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp es un merge cuantizado en 8 bits (oQ8e) de la familia Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token. Lo publica el usuario CreeJee sobre el esqueleto `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp` y combina pesos BF16 del modelo `ukisai/Swift-Qwen4-35B-A3B` con dos LoRA de correccion multilingue: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (r=16, alpha=16) aplicada al tronco y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 (r=37, alpha=37) aplicada a `lm_head`.

El objetivo es doble: por un lado, corregir fugas de idioma (language leak) y mejorar el comportamiento multilingue, con enfasis en coreano; por otro, ofrecer una build lista para el runtime MLX de Apple con cuantizacion 8 bits en todos los expertos MoE, N-gram PLE, hiperconexiones, expert compartido, indexador disperso, embeddings y borrador MTP nativo. Incorpora ademas activos de runtime Splash y oMLX, plantilla de chat y tokenizer compatible.

Es relevante porque demuestra un flujo de merge hibrido reproducible (BF16 quirurgico + LoRA en float32 + cuantizacion 8 bits de una sola pasada) con metricas de fidelidad publicadas, y porque habilita inferencia de un MoE de ~35B en Macs de 64 GB mediante offload de la tabla N-gram a SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con Gated DeltaNet, hiperconexiones, shared expert, sparse indexer y MTP nativo |
| Parametros totales | ~35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | 131.072 tokens (valor recomendado en runtime; `max_context_window`) |
| Tipos de cuantizacion | 8 bits (oQ8e): expertos MoE `group_size=64`, N-gram PLE `group_size=32`, tronco y `lm_head` 8 bits `group_size=64` affine con escalas/sesgos BF16 |
| Idiomas soportados | No disponible en la model card; orientado a multilingue con enfasis en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 13 shards, ~57,8 GiB; 3.260 tensores |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen4 con atencion hibrida: capas de atencion estandar (`self_attn.{q,k,v,o}_proj`) combinadas con capas Gated DeltaNet (`linear_attn.{in_proj_qkv,in_proj_z,out_proj,in_proj_a,in_proj_b}`), un expert compartido, un indexador disperso y un borrador MTP (Multi-Token Prediction) nativo para decodificacion especulativa. Incluye hiperconexiones y una tabla N-gram PLE (Positional Language Embedding) de aproximadamente 21,5 GiB.

El proceso de construccion parte del esqueleto 8 bits `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp` y sustituye 191 tensores (190 proyecciones del tronco mas `lm_head`) por los pesos BF16 sin cuantizar de `ukisai/Swift-Qwen4-35B-A3B`. Sobre esos pesos BF16 se fusionan en float32 dos LoRA: la de `Baguvics` con `trunk_scale=1.0` y la de `LPFchan` v3.2 con `head_scale=0.80`. Tras el merge se aplica una cuantizacion 8 bits de una sola pasada sin doble cuantizacion, con `group_size=64`, `affine` y escalas/sesgos en bfloat16. Los 31 tensores `conv1d.weight` se alinean a `(8192, 4, 1)` en BF16; no quedan tensores float16.

La fidelidad del merge se documento con metricas: para los 190 modulos del tronco, ratio de proyeccion direccional medio 0,993436 (minimo 0,951279), similitud coseno de subespacio de entrada medio 0,982399 (minimo 0,917876) y similitud coseno de peso completo medio 0,999946 (minimo 0,999883). Para `lm_head`, con 223.789 filas de vocabulario activas, la similitud coseno media por fila del delta es 0,998790.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 131.072 tokens.
- Razonamiento con modo thinking (etiquetas think) y modo no-thinking con parametros de muestreo diferenciados.
- Razonamiento matematico y demostraciones (validado con una prueba matematica en coreano de 1.441 tokens).
- Tool calling / function calling multi-herramienta (validado con `search_code` y `read_file` en una misma llamada).
- Flujos de agente con razonamiento multi-paso y uso de herramientas secuenciales.
- Capacidades de imagen-texto a texto, segun el pipeline declarado (`image-text-to-text`).
- Multilingue con correccion especifica de fugas de idioma, enfocada en coreano.
- Decodificacion especulativa nativa mediante borrador MTP.
- Compatibilidad con runtime MLX y con los assets de Splash/oMLX (plantilla de chat y tokenizer incluidos).

## Casos de uso

- Razonamiento matematico en produccion local: el modelo resuelve demostraciones y problemas paso a paso en modo thinking; en la validacion genero una prueba matematica de 1.441 tokens a 251,20 tok/s en un M5 Max, lo que lo hace viable para asistencia matematica interactiva en Mac.
- Agentes de codigo con tool calling: soporta llamadas multi-herramienta (`search_code`, `read_file`) en un solo turno, adecuado para asistentes de repositorio que inspeccionan y editan codigo en pipelines de desarrollo.
- Generacion de contenido largo en coreano y otros idiomas: la correccion multilingue de tronco y `lm_head` reduce fugas de idioma; en la validacion genero un articulo de blog de 3.260 caracteres sin caracteres Han ni de reemplazo.
- Atencion al cliente multilingue: con 131.072 tokens de contexto puede mantener conversaciones largas con historial extenso y documentacion adjunta, usando el modo no-thinking para respuestas rapidas.
- Analisis de imagenes y documentos: al declarar pipeline `image-text-to-text`, puede usarse para extraccion de informacion de capturas o documentos combinada con razonamiento textual.
- Despliegue local en estaciones de trabajo Apple: con offload SSD de la tabla N-gram, el modelo cabe en un Mac de 64 GB con ~36,3 GiB residentes, util para prototipado y evaluacion sin GPU dedicada.
- Investigacion sobre merges de LoRA y cuantizacion: los scripts de reproducibilidad y las metricas de fidelidad permiten estudiar tecnicas de transplantacion BF16 y fusion de adaptadores.

## Benchmarks y rendimiento

Datos medidos en Apple M5 Max 64 GB con oMLX 0.8.6rc1, Splash 1.7.6 + DFlash2, `qwen4_ple_ssd_offload=true` y `max_context_window=131072`:

| Prueba | Finalizacion | Tokens | Throughput | Han / U+FFFD |
|---|---|---|---|---|
| Prueba matematica en coreano (seed=42, max_tokens=4096) | stop | 1.441 (think=1.219 chars) | 251,20 tok/s | 0 / 0 |
| Llamada multi-herramienta (busqueda + lectura) (seed=45) | tool_calls | 112 | 109,25 tok/s | 0 / 0 |
| Blog en coreano con Gated DeltaNet (seed=101, max_tokens=8192) | stop | 2.649 (think=1.908 chars, content=3.260 chars) | 118,03 tok/s | 0 / 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: ~57,8 GiB de almacenamiento total en 13 shards; ~36,3 GiB residentes con offload SSD de la tabla N-gram activado (`qwen4_ple_ssd_offload: true`).
- GPU recomendadas: Apple Silicon de 64 GB (validado en M5 Max 64 GB). No hay datos para GPU NVIDIA.
- Cabe en consumer GPU: si, en Macs con 64 GB de memoria unificada y SSD rapido; no se reportan pruebas en GPUs consumer NVIDIA.
- Opciones de despliegue: runtime MLX con oMLX 0.8.6rc1 y Splash 1.7.6 (requiere `trust_remote_code: true`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 251,20 tok/s en razonamiento matematico, 109,25 tok/s en tool calling y 118,03 tok/s en generacion de texto largo, medidos en M5 Max 64 GB.
- Parametros de muestreo recomendados: thinking/agente con temperature 0,75, top_p 0,90, top_k 20, repetition_penalty 1,05, presence_penalty 0,7; no-thinking con temperature 0,70, top_p 0,80, top_k 20, repetition_penalty 1,05, presence_penalty 1,2-1,5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (oQ8e-mtp) | ~35B totales / ~3B activos | 131.072 | 8 bits | Apache 2.0 | HF, MLX |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp | ~35B / ~3B | no disponible | 6 bits (~45,4 GiB, ~28,7 GiB residentes) | Apache 2.0 | HF, MLX |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit | ~35B / ~3B | no disponible | 4 bits (~33,0 GiB, ~20,9 GiB residentes) | Apache 2.0 | HF, MLX |
| mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp | ~35B / ~3B | no disponible | 8 bits | no disponible | HF, MLX |

Las variantes 4bit y oQ6e del mismo autor reducen el almacenamiento y la memoria residente a costa de menor precision en los expertos MoE, lo que las hace aptas para Macs de 32-48 GB. La build base de `mlx-community` no incluye las correcciones multilingues de tronco y `lm_head`.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; al ser un merge de LoRA de correccion multilingue, el comportamiento en idiomas distintos del coreano no esta validado.
- Riesgo de alucinacion: no se reportan evaluaciones de factualidad; el modo thinking puede alargar las respuestas y aumentar el riesgo de divagacion si no se ajusta el muestreo.
- Limitaciones de contexto e idioma: el contexto maximo recomendado es 131.072 tokens; superarlo o desactivar el offload SSD puede provocar falta de memoria en Macs de 64 GB.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos base y LoRA de origen pueden tener condiciones adicionales no detalladas; conviene revisar cada uno.
- Caveats de produccion: requiere `trust_remote_code: true` y runtime oMLX/Splash especifico; los parametros de muestreo anti-bucle (repetition_penalty 1,05, presence_penalty 0,7) son necesarios para evitar repeticiones.
- El recuento de parametros no esta verificado y el tamano de pesos no debe inferirse de el.
- Solo se ha validado en Apple Silicon; no hay datos de rendimiento ni compatibilidad en GPUs NVIDIA o en otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Variante 4bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante oQ6e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Modelo base MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA de tronco: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de head: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
