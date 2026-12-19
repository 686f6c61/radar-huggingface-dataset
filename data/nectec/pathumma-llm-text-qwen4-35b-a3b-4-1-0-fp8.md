# nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0-FP8

## Resumen

Pathumma-llm-text-qwen4-35b-a3b-4.1.0-FP8 es una compilación en FP8 del modelo Pathumma 4.1.0, un modelo de lenguaje tailandés desarrollado por NECTEC (National Electronics and Computer Technology Center, Tailandia) sobre la base de Qwen/Qwen4-35B-A3B. El modelo está pensado para generar texto en tailandés con calidad nativa, reparando la fuga de caracteres de otros alfabetos (especialmente chino) que presentaba el modelo base, y mejorando el soporte de tool calling mediante un ajuste LoRA ligero.

La arquitectura es un transformer MoE (Mixture of Experts) con 35B parámetros totales y A3B indica 3B parámetros activos por token. Esta versión FP8 reduce el tamaño en disco de 114 GB (BF16) a 60 GB, lo que permite desplegarlo en vLLM con dos GPU RTX PRO 6000 Blackwell y alcanzar hasta 1.463 tokens/s con 16 peticiones concurrentes.

Es relevante porque combina un modelo MoE grande con una ventana de contexto amplia y soporte de razonamiento (thinking mode) con una licencia permisiva (Apache-2.0), y porque demuestra que la cuantización FP8 de los expertos puede aplicarse sin re-cuantizar el resto de pesos, manteniendo la precisión del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con MTP (multi-token prediction) y torre de visión |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | 3B (indicado por "A3B" en el nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) para expertos y n-gram embeddings; BF16 para el resto |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |
| Pipeline | image-text-to-text |
| Tamano en disco | 60,2 GB (frente a 114 GB en BF16) |
| Modelo base | nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0 |
| Libreria | transformers, compatible con vLLM |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos. Pathumma 4.1.0 introduce dos cambios fusionados en los pesos (sin adaptadores separados):

1. **Reparación de la cabeza de salida (`lm_head`)**: una edición mediante "weight-space programming" (Wisp) que evita que caracteres de alfabetos extranjeros (chino, etc.) se filtren en las respuestas en tailandés. La cabeza proviene de 9meo/Qwen4-35B-A3B-TH-FP8, manteniendo las filas de letras ASCII simples en sus valores del modelo base.
2. **Ajuste LoRA ligero**: rango 16, alpha 32, tasa de aprendizaje 5e-5, 1 época, 33.054 conversaciones, fusionado con fuerza 0,5. Mejora principalmente el tool calling sin degradar las capacidades del modelo base.

Los pesos de expertos, la torre de visión, los n-gram embeddings y el módulo MTP (multi-token prediction) son los del modelo base Qwen4-35B-A3B. La compilación FP8 combina los expertos y n-gram embeddings cuantizados del release oficial Qwen/Qwen4-35B-A3B-FP8 con el resto de pesos en BF16 de Pathumma 4.1.0. Solo 595 tensores BF16 difieren del release oficial FP8 (entre ellos `lm_head.weight`), y el error relativo máximo tras des-cuantizar los tensores FP8 es del 2,68%, propio del redondeo FP8.

El módulo MTP permite decodificación especulativa (speculative decoding) con una tasa de aceptación del borrador del 60-66%.

## Capacidades

- Generación de texto en tailandés e inglés con alta fidelidad, sin fuga de caracteres de otros alfabetos (0 caracteres extranjeros en 36 respuestas tailandesas con thinking activado).
- Razonamiento con modo "thinking" activado por defecto; se puede desactivar por petición con `"chat_template_kwargs": {"enable_thinking": false}`.
- Tool calling / function calling mejorado mediante LoRA; soporte de `--tool-call-parser qwen4` y `--enable-auto-tool-choice` en vLLM.
- Capacidad de visión (pipeline image-text-to-text; torre de visión del modelo base).
- Razonamiento matemático (MATH-500 en tailandés e inglés).
- Instrucciones complejas (IFEval en tailandés e inglés).
- Evaluación de exámenes nacionales tailandeses (ThaiExam, OpenThaiEval).
- Capacidades multilingües limitadas a tailandés e inglés.

## Casos de uso

- **Atención al cliente en tailandés**: el modelo gestiona conversaciones multi-turno en tailandés con tool calling para consultar sistemas internos (pedidos, reservas), gracias a la mejora específica de tool calling y a la reparación de la cabeza de salida que evita respuestas contaminadas con caracteres chinos.
- **Generación de código y automatización con agentes**: el soporte de function calling (BFCL v3 con 79,9% en thinking off) permite integrarlo en pipelines de agentes que ejecutan herramientas y APIs en entornos bilingües tailandés/inglés.
- **Educación y exámenes**: con un 83,52% de precisión en exámenes nacionales tailandeses (thinking on), es adecuado para tutores automáticos y sistemas de evaluación formativa en tailandés.
- **Análisis de documentos con imágenes**: el pipeline image-text-to-text permite extraer información de capturas, formularios o documentos escaneados y responder preguntas sobre ellos en tailandés.
- **Razonamiento matemático bilingüe**: MATH-500 con 93,0% en inglés y 81,8% en tailandés (thinking off) lo hace útil para asistentes de resolución de problemas matemáticos en contextos educativos tailandeses.
- **Despliegue de alto rendimiento en producción**: con vLLM, decodificación especulativa MTP y caché KV en FP8, alcanza 1.463 tokens/s con 16 peticiones concurrentes en dos RTX PRO 6000 Blackwell, adecuado para servicios de chat con alta concurrencia.
- **Generación de contenido en tailandés**: la métrica de "Thai-ness" (85,4% en thinking off) y la limpieza de salida (98,8%) lo hacen apto para redacción de textos nativos en tailandés sin contaminación de otros alfabetos.

## Benchmarks y rendimiento

Resultados medidos en esta compilación FP8 con vLLM (dos RTX PRO 6000 Blackwell, `--data-parallel-size 2`, MTP y caché KV FP8):

| Metrica | Resultado |
|---|---|
| Petición única | 186 tokens/s |
| 16 peticiones concurrentes | 1.463 tokens/s en total |
| Aceptación del borrador MTP | 60-66% |
| Caracteres extranjeros en 36 respuestas tailandesas (thinking on) | 0 |

Precisión y fuga de caracteres en esta compilación FP8:

| Metrica | Thinking off | Thinking on |
|---|---:|---:|
| OpenThaiEval (1.150 items) | 82,99% | 85,65% |
| OpenThaiEval, exámenes nacionales tailandeses (443 items) | 79,31% | 83,52% |
| Respuestas OpenThaiEval con fuga de alfabeto extranjero | 0 / 3.450 | 0 / 1.150 |
| Respuestas MT-Bench-Thai con caracteres extranjeros | 3 / 546 | 1 / 182 |

Evaluación del modelo BF16 original (medida por los autores de Pathumma con Transformers, no re-ejecutada en esta compilación FP8). Thinking off (greedy):

| Benchmark | Items | Base | Base + head | OpenThai 2.2 | Pathumma 4.1.0 |
|---|---:|---:|---:|---:|---:|
| Thai-ness (held-out) | 635 | 84,7 | 84,6 | **87,9** | 85,4 |
| ThaiExam | 565 | 69,0 | 67,8 | **71,3** | 67,4 |
| OpenThaiEval | 1.150 | 76,6 | 76,6 | 78,2 | **78,5** |
| IFEval, tailandés | 215 | 70,2 | 70,7 | 67,4 | **71,2** |
| IFEval, inglés | 541 | **81,6** | 79,0 | 75,9 | 80,7 |
| MATH-500, tailandés | 500 | 82,0 | 80,6 | **83,0** | 81,8 |
| MATH-500, inglés | 500 | 91,2 | 92,2 | 92,2 | **93,0** |
| Salida tailandesa limpia | 500 | 57,2 | 98,2 | 98,0 | **98,8** |
| BFCL v3 (tool calling) | 3.641 | 75,3 | 75,3 | 76,5 | **79,9** |
| **Media** | | 76,4 | 80,6 | 81,2 | **81,9** |

Los resultados de "thinking on" del modelo BF16 original no están completos en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el repo ocupa 60,2 GB en FP8; se necesita al menos ~64 GB de VRAM para cargar los pesos, más memoria para la caché KV (que puede ser FP8).
- **GPU recomendadas**: dos RTX PRO 6000 Blackwell (configuración validada con `--data-parallel-size 2`). También cabe en H100 80 GB, A100 80 GB o configuraciones multi-GPU con 2x RTX 4090 (48 GB) solo si se usa tensor parallelism o se reduce la cuantización adicional.
- **Consumer GPU**: no cabe en una única GPU consumer de 24 GB (RTX 4090) en FP8; requeriría cuantizaciones adicionales (p. ej., GGUF Q4) no disponibles en esta release.
- **Opciones de despliegue**: vLLM (validado, con `--trust-remote-code`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4`, `--enable-auto-tool-choice` y `--speculative-config '{"method":"mtp","num_speculative_tokens":1}'`). Compatible con transformers. No se mencionan llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 186 tokens/s en petición única; 1.463 tokens/s con 16 peticiones concurrentes en dos RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media BF16 thinking off) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Pathumma 4.1.0 (este, FP8) | 35B totales / 3B activos | no disponible | 81,9% (BF16) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | 76,4% | no disponible en la ficha | Hugging Face |
| OpenThai 2.2 (iapp/OpenThai2.2-Qwen4-35b-a3b) | 35B / 3B activos | no disponible | 81,2% | no disponible en la ficha | Hugging Face |
| Qwen4-35B-A3B-FP8 (oficial) | 35B / 3B activos | no disponible | no disponible | no disponible en la ficha | Hugging Face |

Pathumma 4.1.0 supera a OpenThai 2.2 en OpenThaiEval, IFEval tailandés, MATH-500 inglés, limpieza de salida tailandesa y BFCL v3, mientras que OpenThai 2.2 es mejor en Thai-ness, ThaiExam y MATH-500 tailandés. Frente al base Qwen4, la mejora principal es la limpieza de salida tailandesa (57,2% → 98,8%) y el tool calling (75,3% → 79,9%).

## Limitaciones y advertencias

- Los benchmarks del modelo BF16 original no se re-ejecutaron en esta compilación FP8; los resultados propios de FP8 usan prompts, muestreo y puntuación distintos, por lo que no son directamente comparables.
- El modelo está especializado en tailandés e inglés; no se garantiza calidad en otros idiomas.
- La cuantización FP8 introduce un error relativo máximo del 2,68% en los tensores de expertos, lo que puede afectar ligeramente a tareas sensibles a la precisión numérica.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad factual en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y la cabeza de salida de 9meo/Qwen4-35B-A3B-TH-FP8 pueden tener sus propias condiciones; conviene verificarlas antes de producción.
- El modo thinking está activado por defecto, lo que incrementa el consumo de tokens y la latencia; debe desactivarse explícitamente por petición cuando no se necesite.
- La longitud de contexto no está documentada en la información disponible.
- El despliegue requiere vLLM con `--trust-remote-code` y parsers específicos de qwen4; no se ha validado en otros motores de inferencia.
- El modelo incluye torre de visión y capacidades image-text-to-text, pero solo se ha comprobado manualmente una pregunta de imagen simple; la calidad en visión no está evaluada en profundidad.

## Enlaces

- Hugging Face: https://huggingface.co/nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0-FP8
- Modelo base BF16: https://huggingface.co/nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Cabeza tailandesa de origen: https://huggingface.co/9meo/Qwen4-35B-A3B-TH-FP8
- OpenThai 2.2: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
