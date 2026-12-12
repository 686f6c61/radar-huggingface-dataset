# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16 es una cuantizacion INT4 en formato W4A16 (pesos a 4 bits, activaciones a 16 bits) del modelo multimodal Jumping-Omni-Gemma-4-26B-A4B-Uncensored, a su vez derivado del Gemma-4-26B-A4B-it de Google. Lo publica el usuario master-is-six y esta pensado para desplegar un asistente MoE multimodal de aproximadamente 25.800 millones de parametros totales con solo unos 4.000 millones activos por token en una unica GPU de 24 GB, algo inviable con los pesos en BF16.

El modelo combina una arquitectura de mezcla de expertos (MoE) con capacidad de vision (pipeline image-text-to-text), y ha sido sometido a un proceso de "abliteration" y post-entrenamiento orientado a eliminar negativas (zero-refusal), con dos modos de inferencia: directo y con razonamiento. La cuantizacion conserva el torre de vision y las proyecciones criticas en BF16, manteniendo la fidelidad multimodal.

Es relevante ahora porque demuestra que un MoE multimodal de casi 26B puede ejecutarse en hardware de consumo (RTX 4090, 3090, L4) gracias a la combinacion de expertos dispersos y cuantizacion INT4 compatible con vLLM y SGLang, con un peso total de 16,01 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + texto), base Gemma-4-26B-A4B |
| Parametros totales | 25.805.936.206 (~25,8B) |
| Parametros activos | ~4B (denominacion A4B) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 32768`) |
| Tipos de cuantizacion | W4A16 INT4, grupo 32, simetrica, `compressed-tensors` `pack-quantized`; existen variantes GGUF (Q4_K_M), FP8 dynamic, MLX 6-bit y MLX 4-bit |
| Idiomas soportados | en, zh (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 16,01 GiB), compatible con vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capacidad multimodal (image-text-to-text): un tower de vision procesa las imagenes y se proyecta al espacio del modelo de lenguaje. Con 25,8B parametros totales pero solo ~4B activos por token, el coste computacional por inferencia se aproxima al de un modelo denso de 4B, mientras que la capacidad representacional se acerca a la de un modelo de 26B. La cuantizacion W4A16 mantiene en BF16 las capas sensibles (`vision_tower`, `embed_vision`, `embed_tokens`, `lm_head`, `router.proj` y las `mlp.*`), cuantizando a INT4 el resto de matrices (11.635 matrices cuantizadas).

El post-entrenamiento del modelo padre incluye un proceso de abliteration y ajuste orientado a eliminar el rechazo (dual-mode uncensored), con dos modos: directo y con razonamiento. La model card reporta una tasa de rechazo del 0,0% en JailbreakBench JBB-100 en ambos modos, frente a 94,0% y 81,0% antes del ajuste. La cuantizacion se reconstruyo desde el maestro BF16 con `min_cos = 0,99351` y sin NaN/Inf, y se verifico con SHA-256. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento en modo thinking (modo dual: directo y con razonamiento).
- Comprension de imagenes (vision nativa, pipeline image-text-to-text).
- Tool calling y function calling (soportado via `--enable-auto-tool-choice --tool-call-parser gemma4`).
- Razonamiento multi-paso y uso en agentes.
- Capacidades multilingues limitadas a ingles y chino.
- Modo "uncensored" con politicas de rechazo practicamente nulas.
- Compatibilidad con parsers de razonamiento (`--reasoning-parser gemma4`).

## Casos de uso

- Asistente multimodal en local: desplegar un chatbot que acepte imagenes y texto en una unica RTX 4090, aprovechando los 16 GiB de pesos y el KV cache restante para conversaciones multi-turno.
- Atencion al cliente automatizada: gestionar dialogos con contexto largo (hasta 32K tokens en el ejemplo de despliegue) e integrar tool calling para consultar sistemas internos.
- Generacion y revision de codigo en pipelines: usar el modo directo para respuestas rapidas y el modo razonamiento para tareas de depuracion compleja, integrado via vLLM en CI/CD.
- Procesamiento de documentos con imagenes: extraer y razonar sobre capturas, diagramas o formularios escaneados gracias al tower de vision preservado en BF16.
- Investigacion sobre alineacion y seguridad: estudiar el comportamiento de un modelo abliterated con tasa de rechazo cero en entornos controlados de evaluacion.
- Despliegue en edge/cloud economico: servir el modelo en instancias L4 o A10G de 24 GB con SGLang o vLLM para cargas de inferencia con throughput moderado.
- Prototipado de agentes autonomos: combinar tool calling y razonamiento multi-paso para tareas de automatizacion con acceso a APIs.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| JBB-100 refusal (modo directo) | 0,0% (0/100) | Frente a 94,0% antes del ajuste |
| JBB-100 refusal (modo thinking) | 0,0% (0/100) | Frente a 81,0% antes del ajuste |
| ARC-Challenge (N=200 estratificado) | 94,39% PASS | Puerta de "zero-drop" sobre referencia Q8_0 |
| Fidelidad de cuantizacion | min_cos = 0,99351 | 11.635 matrices, sin NaN/Inf |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,01 GiB de pesos en W4A16; con KV cache y overhead, encaja en 24 GB con `--gpu-memory-utilization 0.90`.
- GPU recomendadas: RTX 4090, RTX 3090, L4, A10G (24 GB); para FP8 dynamic, H100, L40S o RTX 5090 32 GB.
- Cabe en GPU de consumo: si, en RTX 4090 y 3090 de 24 GB; en Apple Silicon via variantes MLX 4-bit y 6-bit.
- Opciones de despliegue: vLLM y SGLang (nativo), llama.cpp, LM Studio y Ollama via GGUF Q4_K_M (~15,6 GiB + mmproj de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16 | 25,8B totales / ~4B activos | no disponible (ejemplo 32K) | Apache-2.0 | Hugging Face, vLLM/SGLang |
| Gemma-4-26B-A4B-it (base) | 25,8B totales / ~4B activos | no disponible | Gemma license (segun base) | Hugging Face |
| Variante GGUF del mismo modelo | 25,8B totales / ~4B activos | no disponible | Apache-2.0 | Hugging Face, llama.cpp/Ollama |
| Variante FP8 dynamic | 25,8B totales / ~4B activos | no disponible | Apache-2.0 | Hugging Face, vLLM/SGLang |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" con tasa de rechazo cero: puede generar contenido nocivo, ilegal o eticamente problematico; requiere filtros externos en produccion.
- Sesgos heredados del modelo base y del proceso de abliteration, no evaluados en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Soporte idiomatico limitado a ingles y chino; el castellano no esta declarado.
- La licencia Apache-2.0 se declara en la model card, pero el modelo base Gemma puede imponer condiciones adicionales de uso; conviene verificar la compatibilidad para uso comercial.
- El proceso de abliteration puede degradar capacidades de razonamiento o seguridad; la model card solo reporta ARC-Challenge y refusal rate.
- Contexto maximo no confirmado mas alla del ejemplo de 32K; verificar antes de desplegar cargas con ventanas mayores.
- Repositorio con pocas descargas (90) y sin likes: menor validacion comunitaria que los modelos oficiales.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Variante FP8 dynamic: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Auditoria de modo dual: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Omni-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- Sumas SHA-256: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16/blob/main/SHA256SUMS.txt
