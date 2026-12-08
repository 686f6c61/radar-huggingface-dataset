# AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit

## Resumen

Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit es una cuantizacion en 3 bits del modelo Qwen4-35B-A3B afinado por AnyuLabs, empaquetada especificamente para el stack MLX de Apple (Metal) y pensada para ejecutarse en Macs con GPU de la familia 9 o 10 y al menos 36 GB de memoria unificada. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35 mil millones de parametros totales y 3 mil millones activos, derivado del modelo base Qwen/Qwen4-35B-A3B, con licencia Apache 2.0.

La relevancia de esta variante radica en que comprime un MoE de 35B en 25,85 GiB en disco (3,99 bits por peso efectivos) manteniendo en 8 bits las capas criticas —control, atencion, enrutamiento y frontera— mientras degrada a 3 bits los expertos enrutados y las capas PLE. El resultado es un modelo bilingue ingles-chino que cabe en un Mac de gama alta y ofrece 58,99 tok/s de decodificacion y 461,92 tok/s de prefill segun las mediciones del autor.

Es una publicacion reciente (diciembre de 2026) y de nicho: no tiene descargas ni likes, y su utilidad practica esta ligada al ecosistema Apple Silicon. Para usuarios fuera de ese ecosistema, la familia de releases del mismo autor incluye variantes GGUF, NVFP4, MLX-4bit y MLX-2bit-24GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con capas PLE |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | No disponible (se menciona evaluacion a 18K tokens) |
| Tipos de cuantizacion | MLX-KLC 3 bits (3,99 bpw); capas criticas en 8 bits, expertos y PLE en 3 bits |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (mlx-lm) |
| Tamano en disco | 25,85 GiB |
| Memoria unificada pico | 28,19 GiB a 18,3K de contexto; 27,99 GiB a 256 tokens |
| Hardware objetivo | Apple GPU Family 9/10 (Metal/MLX), 36 GB+ de memoria unificada recomendada |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts con 35B de parametros totales y 3B activos por token, lo que reduce el coste computacional por inferencia frente a un denso equivalente. Incluye capas PLE (probablemente "Per-Layer Embeddings" o similar, no detallado en la informacion disponible) que el autor cuantiza a 3 bits junto con los expertos enrutados. La cuantizacion emplea una estrategia denominada MLX-KLC con preservacion por niveles de sensibilidad: las capas de control, atencion, enrutamiento y frontera se mantienen en 8 bits, mientras que el resto se comprime a 3 bits, alcanzando 3,99 bits por peso efectivos.

El modelo base fue post-entrenado por AnyuLabs para uso bilingue ingles-chino. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona un modo "thinking" (con etiquetas think) y un modo no-thinking, lo que sugiere un post-entrenamiento orientado a razonamiento, pero sin detalles adicionales. La arquitectura requiere una version de mlx-lm con soporte para qwen4_moe.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento en modo "thinking" (etiquetas think) y modo no-thinking, con parametros de muestreo recomendados distintos para cada uno.
- Generacion de codigo: la suite de evaluacion del autor incluye 10 tareas de codigo, con 5 superadas.
- Matematicas: 8 tareas en la suite, con 6 superadas.
- Recuperacion en contexto largo: 6/6 en pruebas de retrieval a 18K tokens.
- Generacion de JSON estructurado: 5/6 en la suite de evaluacion.
- Servidor compatible con la API de OpenAI mediante `mlx_lm.server`.
- No incluye vision en esta variante: el autor indica explicitamente que para entrada multimodal hay que usar el BF16 Master o el GGUF con mmproj.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el modelo supera 5 de 10 tareas de codigo en la suite del autor y puede ejecutarse con `mlx_lm.generate` o como servidor OpenAI-compatible, integrable en editores o scripts sin salir del equipo.
- Razonamiento matematico asistido: con 6 de 8 tareas matematicas superadas y modo thinking, es adecuado para resolver problemas paso a paso en cuadernos o herramientas de analisis.
- Procesamiento de documentos largos en chino e ingles: la ventana de contexto permite retrieval a 18K tokens (6/6 en la prueba del autor), util para resumir o consultar informes bilingues.
- Generacion de JSON para pipelines: con 5 de 6 en la prueba de JSON, sirve para extraccion estructurada de datos en flujos automatizados en local.
- Despliegue de un servidor LLM privado en una Mac: `mlx_lm.server` expone una API compatible con OpenAI en el puerto 8080, util para prototipos y entornos de desarrollo sin GPU dedicada.
- Traduccion y redaccion bilingue ingles-chino: el post-entrenamiento bilingue del autor lo orienta a tareas de traduccion y generacion en ambos idiomas.
- Experimentacion con cuantizacion agresiva: util para investigadores que quieran estudiar el impacto de 3 bits en un MoE con capas criticas preservadas en 8 bits.

## Benchmarks y rendimiento

Suite determinista de 30 items publicada por el autor:

| Prueba | Resultado |
|---|---|
| Total | 22/30 (73,3%) |
| Codigo | 5/10 |
| Matematicas | 6/8 |
| Retrieval a 18K | 6/6 |
| JSON | 5/6 |
| Decodificacion | 58,99 tok/s |
| Prefill | 461,92 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada pico: 28,19 GiB a 18,3K de contexto; 27,99 GiB a 256 tokens.
- Tamano en disco: 25,85 GiB.
- Hardware recomendado: Apple GPU Family 9/10 (Metal/MLX) con 36 GB o mas de memoria unificada.
- No cabe en GPUs consumer NVIDIA de 24 GB ni en Macs de 16/24 GB; el autor ofrece una variante MLX-2bit-24GB para equipos mas ajustados.
- Despliegue: `mlx-lm` (CLI `mlx_lm.generate` y servidor `mlx_lm.server`). Requiere una version de mlx-lm con soporte de la arquitectura `qwen4_moe`.
- Throughput medido por el autor: 58,99 tok/s de decodificacion y 461,92 tok/s de prefill.
- No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato (son pesos MLX).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit | 35B totales / 3B activos | No disponible | 3 bits MLX-KLC | Apache 2.0 | MLX |
| Qwen4-35B-A3B-AnyuLabsEdition1.0 (BF16 Master) | 35B totales / 3B activos | No disponible | BF16 | Apache 2.0 | safetensors |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF | 35B totales / 3B activos | No disponible | GGUF (varias) | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit | 35B totales / 3B activos | No disponible | 4 bits MLX | Apache 2.0 | MLX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se documenta castellano ni otros idiomas.
- La cuantizacion a 3 bits de los expertos y capas PLE puede degradar calidad frente al BF16 Master; el autor no publica comparativa de perplexity entre variantes.
- No incluye vision en esta variante; para multimodal hay que usar BF16 o GGUF con mmproj.
- Requiere hardware Apple Silicon especifico (GPU Family 9/10, 36 GB+); no es desplegable en NVIDIA, AMD ni CPU convencional en este formato.
- Depende de una version de mlx-lm con soporte de `qwen4_moe`; versiones anteriores fallaran al cargar.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados.
- La licencia Apache 2.0 no impone restricciones comerciales adicionales, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- El modelo tiene 0 descargas y 0 likes; no hay validacion independiente de la comunidad.
- Los benchmarks son una suite propia de 30 items, no estandares reconocidos, y no permiten comparacion directa con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- Modelo base BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Variante GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Variante NVFP4: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4
- Variante MLX-4bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit
- Variante MLX-2bit-24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
