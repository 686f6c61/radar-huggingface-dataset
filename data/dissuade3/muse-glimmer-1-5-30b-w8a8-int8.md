# Dissuade3/Muse-Glimmer-1.5-30B-W8A8-INT8

## Resumen

Muse-Glimmer-1.5-30B-W8A8-INT8 es una cuantizacion comunitaria no oficial del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Dissuade3. Se trata de un checkpoint en formato compressed-tensors con cuantizacion INT8 tanto de pesos como de activaciones (W8A8), disenado especificamente para GPUs de clase Ampere (sm80/sm86), que disponen de tensor cores INT8 pero no de tensor cores FP8. El objetivo es acelerar la fase de prefill, que en checkpoints FP8 sobre Ampere sigue ejecutandose en tensor cores BF16.

El modelo base tiene 29.776.626.688 parametros (aproximadamente 30B) y una pipeline image-text-to-text, lo que indica capacidades multimodales de vision y lenguaje. La cuantizacion reduce el tamano del repositorio a 41.3 GB (39 GB de pesos segun la model card), frente a los 59.6 GB del checkpoint BF16 original.

Es relevante porque demuestra una receta de cuantizacion practica para hardware Ampere con limitaciones de potencia: mantiene `mlp.down_proj` en BF16 para evitar la degradacion por valores atipicos por canal, y consigue un aumento de perplexidad de solo +0.28% respecto a BF16 con una mejora de prefill de entre el 25% y el 35% segun la longitud del prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; decoder de texto con atencion y MLP con SiLU con puerta) |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se evalua con prompts de hasta 128K tokens) |
| Tipos de cuantizacion | INT8 W8A8 (pesos simetricos por canal de salida estaticos; activaciones simetricas por token dinamicas); `mlp.down_proj`, encoder de vision, `embed_tokens`, `lm_head` y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, compressed-tensors (`int-quantized`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento (datos, tokens, RLHF/DPO). Lo que si se documenta es la arquitectura de la cuantizacion: se cuantizan 208 capas lineales del decoder de texto (`self_attn.{q,k,v,gate,o}_proj` y `mlp.{gate,up}_proj`) a INT8 W8A8, mientras que `mlp.down_proj` en las 52 capas, el encoder de vision completo, `embed_tokens`, `lm_head` y las normas permanecen en BF16.

La razon tecnica para dejar `mlp.down_proj` en BF16 es que su entrada (tras la SiLU con puerta) presenta valores atipicos grandes por canal que la cuantizacion de activaciones INT8 por token maneja mal, y no hay una norma previa sobre la que SmoothQuant pueda plegar escalas. La cuantizacion se realizo con LLM Compressor 0.16.0 y compressed-tensors 0.21.0 mediante una receta `QuantizationModifier` con esquema W8A8 y patrones de ignorado. La model card incluye una nota tecnica sobre un error en el plegado de escalas de SmoothQuant para normas que calculan `x_hat * (1 + weight)`, donde el plegado correcto es `(1 + weight) / s - 1`.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento con parser de razonamiento dedicado (`--reasoning-parser muse_glimmer` en vLLM).
- Tool calling y function calling (`--tool-call-parser muse_glimmer --enable-auto-tool-choice`).
- Conversacion multi-turno (tag `conversational`).
- Capacidades multilingues: no disponible.
- Capacidades de codigo, matematicas o agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs Ampere con presupuesto de potencia ajustado: el checkpoint esta optimizado para tarjetas como la CMP 170HX limitada a 175 W, donde los tensor cores INT8 ofrecen mas trabajo por vatio que BF16 en prefill.
- Servicio de inferencia multimodal con vLLM: se integra mediante `vllm serve` con soporte de parser de razonamiento y tool calling, adecuado para aplicaciones de vision-lenguaje en produccion.
- Procesamiento de prompts largos: con prompts de 128K tokens el prefill alcanza 2.402 tok/s frente a 1.923 tok/s en BF16, lo que lo hace util para tareas de analisis de documentos extensos o imagenes de alta resolucion con contexto amplio.
- Escenarios de alta concurrencia: con 32 peticiones concurrentes el decode alcanza 445.8 tok/s, superando al checkpoint FP8 (405.2 tok/s) y al BF16 (341.7 tok/s), apropiado para servicios con muchos usuarios simultaneos.
- Reduccion de huella de memoria: el checkpoint ocupa 39 GB frente a 59.6 GB en BF16, lo que permite desplegarlo en GPUs con menos VRAM o dejar mas espacio para la cache KV.
- Evaluacion y experimentacion con cuantizacion: la receta y las metricas comparativas publicadas sirven como referencia para quienes cuantizan modelos similares con LLM Compressor en hardware Ampere.

## Benchmarks y rendimiento

Calidad de la cuantizacion (WikiText-2, ventanas de 1.024 tokens, log-probabilities de vLLM):

| Variante | WikiText-2 PPL | Delta vs BF16 | Concordancia Top-1 con BF16 |
|---|---|---|---|
| BF16 (referencia) | 6.8683 | - | - |
| FP8 block W8A8 (Firworks, W8A16 en Ampere) | 6.8816 | +0.19% | 97.13% |
| INT8 W8A8, todas las lineales, data-free | 6.9573 | +1.30% | 91.74% |
| INT8 W8A8, todas las lineales, SmoothQuant 0.8 + GPTQ | 6.9789 | +1.61% | 92.48% |
| INT8 W8A8, down_proj BF16, data-free (este repo) | 6.8875 | +0.28% | 93.86% |

Rendimiento en una NVIDIA CMP 170HX (GA100, 124 SMs, HBM2e, limitada a 175 W), vLLM 0.35 dev, cache KV BF16, chunked prefill de 8.192 tokens, `vllm bench serve`:

Prefill (una peticion a la vez):

| Prompt | BF16 | FP8 (W8A16) | Este repo |
|---|---|---|---|
| 8K | 2.525 tok/s | 2.343 tok/s | 3.404 tok/s |
| 32K | 2.369 tok/s | 2.219 tok/s | 3.159 tok/s |
| 128K | 1.923 tok/s | 1.840 tok/s | 2.402 tok/s |

Decode (1.024 tokens de entrada, 512 de salida):

| Peticiones concurrentes | BF16 | FP8 (W8A16) | Este repo |
|---|---|---|---|
| 1 | 20.9 tok/s | 36.5 tok/s | 31.3 tok/s |
| 4 | 77.3 tok/s | 127.0 tok/s | 113.6 tok/s |
| 16 | 228.1 tok/s | 317.4 tok/s | 319.5 tok/s |
| 32 | 341.7 tok/s | 405.2 tok/s | 445.8 tok/s |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 39 GB solo para pesos en INT8 W8A8 (mas cache KV en BF16 y overhead de vLLM); el checkpoint BF16 requiere 59.6 GB.
- GPU recomendadas: GPUs Ampere (sm80/sm86) como A100, A10G o la CMP 170HX del benchmark; en Hopper o posteriores la model card recomienda usar un checkpoint FP8.
- Cabe en GPU de consumo: no disponible (los ~39 GB de pesos exceden la VRAM de GPUs de consumo habituales; no se proporcionan datos para configuraciones multi-GPU).
- Opciones de despliegue: vLLM (unica libreria documentada), con soporte de Glimmer 1.5 mediante el PR vllm-project/vllm#75696 y `--trust-remote-code`. No se documentan opciones para llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill de 3.404 tok/s (8K), 3.159 tok/s (32K) y 2.402 tok/s (128K); decode de 31.3 tok/s con 1 peticion y 445.8 tok/s con 32 peticiones concurrentes en CMP 170HX limitada a 175 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas de rendimiento |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16) | ~30B | no disponible | safetensors | Apache 2.0 | PPL 6.8683 en WikiText-2; prefill 2.525 tok/s (8K) |
| Muse-Glimmer-1.5-30B FP8 block W8A8 (Firworks) | ~30B | no disponible | compressed-tensors | Apache 2.0 | PPL 6.8816; en Ampere corre W8A16; decode 36.5 tok/s (1 peticion) |
| Muse-Glimmer-1.5-30B-W8A8-INT8 (este repo) | ~30B | no disponible | compressed-tensors | Apache 2.0 | PPL 6.8875; prefill 3.404 tok/s (8K); decode 445.8 tok/s (32 concurrentes) |

Las tres variantes comparten arquitectura y licencia; difieren en el esquema de cuantizacion y en el hardware objetivo. No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion comunitaria no oficial: no esta afiliada ni respaldada por Meta; para produccion conviene validar la calidad frente al checkpoint BF16 en las tareas propias.
- Degradacion de calidad: +0.28% de perplexidad y 93.86% de concordancia Top-1 con BF16 en WikiText-2, lo que implica diferencias en aproximadamente 6 de cada 100 predicciones.
- Rendimiento dependiente del hardware: las mejoras de prefill se observan en Ampere; en Hopper o posteriores la model card recomienda checkpoints FP8.
- En decode con baja concurrencia (1 y 4 peticiones) el checkpoint FP8 es mas rapido (36.5 frente a 31.3 tok/s), por lo que este checkpoint no es optimo para cargas de baja concurrencia.
- Requiere una version de vLLM con soporte de Glimmer 1.5 (PR #75696) y `--trust-remote-code`; no se documenta compatibilidad con otros motores de inferencia.
- Idiomas soportados y sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; aplican las limitaciones del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base incluye un `USAGE_POLICY.md` que debe revisarse.

## Enlaces

- Hugging Face: https://huggingface.co/Dissuade3/Muse-Glimmer-1.5-30B-W8A8-INT8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- PR de vLLM con soporte de Glimmer 1.5: https://github.com/vllm-project/vllm/pull/75696
