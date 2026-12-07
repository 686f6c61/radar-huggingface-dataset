# kusuriya-labs/Qwen3.6-35B-A3B-DFlash2-EXL3-INT8-4bpw

## Resumen

Qwen3.6-35B-A3B-DFlash2-EXL3-INT8-4bpw es una cuantización a 4 bits del modelo borrador (draft model) DFlash 2 de incoai, publicada por kusuriya-labs. No se trata de un modelo de lenguaje autónomo: es un componente de decodificación especulativa que genera bloques candidatos de tokens para el modelo objetivo Qwen/Qwen3.6-35B-A3B, acelerando la inferencia dentro del runtime `shelf` desarrollado por el mismo autor. El modelo base DFlash 2 se asocia a la familia Qwen3.6, con arquitectura MoE de 35B parámetros totales y 3B activos según la nomenclatura del identificador.

La relevancia de esta publicación es doble. Por un lado, demuestra un flujo completo de cuantización EXL3-INT8 a 4.0 bits por peso sobre hardware AMD ROCm (Radeon AI PRO R9700, gfx1201), incluyendo la cuantización de los codebooks del selector de candidatos a Int8W32. Por otro, ofrece métricas de aceleración medidas: 170,13 tok/s frente a 145,49 tok/s en modo autorregresivo, un factor de 1,169×, con coincidencia exacta del 100% en decodificación greedy sobre 12 prompts de evaluación. El repositorio ocupa 0,8 GB y los pesos no son cargables por Transformers, vLLM, SGLang ni ExLlamaV3 estándar.

El modelo está pensado para desarrolladores que ya operan el runtime `shelf` con el modelo objetivo cuantizado kusuriya-labs/Qwen3.6-35B-A3B-EXL3-INT8-4bpw y buscan reducir la latencia de generación sin sacrificar la fidelidad de la salida. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa DFlash 2 (43 capas lineales cuantizadas, convoluciones dinámicas, selector de candidatos con codebooks) sobre base Qwen3.6 |
| Parametros totales | 241.094.144 (según safetensors); 385,9M en las 43 lineales cuantizadas + 127,1M en codebooks + 13,2M en BF16 |
| Parametros activos | no disponible (el identificador del modelo base indica 35B-A3B, pero esta ficha es un draft model, no el MoE completo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 4.0 bpw (`.trellis`, `.suh`, `.svh`, `.mul1` 0x00DCD12D, efectivo 4,01 bpw); Int8W32 (`int8_w32_fp16_g32`, group size 32) para codebooks; BF16 para normas, convoluciones dinámicas y proyección oculta |
| Idiomas soportados | no disponible (la evaluación incluye inglés, japonés y especificaciones de código) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (no compatible con Transformers, vLLM, SGLang ni ExLlamaV3 upstream; requiere runtime `shelf`) |

## Arquitectura y entrenamiento

DFlash 2 es un modelo borrador para decodificación especulativa. Su estructura interna combina 43 capas lineales (Q/K/V/O y gate/up/down de 6 capas más una capa `fc`) cuantizadas a EXL3-INT8 4.0 bpw, un selector de candidatos con codebooks de predecesor y sucesor cuantizados a Int8W32 con tamaño de grupo 32, y un conjunto de 51 tensores en BF16 que incluyen normas, convoluciones dinámicas y la proyección oculta del selector. Los embeddings y la cabeza LM se toman prestados del modelo objetivo en tiempo de ejecución, lo que explica que el repositorio pese solo 0,8 GB.

La cuantización se realizó con las herramientas de `shelf` (`tools/quantize/dflash2_quantize.py` con K=4, out_scales=always, mul1=0x00DCD12D, fallback data-free H=I y semilla 0) y `tools/quantize/shelf_quantize.py quantize-dflash2-codebooks` (int8_w32_fp16_g32), reduciendo los codebooks de 242,5 MiB a 128,8 MiB. El error de reconstrucción medio relativo L2 en las 43 lineales cuantizadas es de 0,0671, con un máximo de 0,0688 en `layers.0.self_attn.q_proj.weight`. El fichero `model.safetensors` final ocupa 338,6 MiB (355.070.924 bytes), frente a los 474.264.588 bytes previos y los 1.004 MiB del original en BF16. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de bloques candidatos de tokens para decodificación especulativa sobre Qwen/Qwen3.6-35B-A3B.
- Aceleración de inferencia autorregresiva con verificación exacta: coincidencia greedy del 100% en la evaluación publicada.
- Soporte de decodificación greedy con factor de aceleración variable por dominio (hasta 2,39× en matemáticas y JSON).
- Integración con el runtime `shelf` (requiere versión `main` 5c02bb36 o superior para los codebooks).
- Ejecución en hardware AMD ROCm (probado en Radeon AI PRO R9700, gfx1201).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step de forma nativa: no es un modelo de chat ni de instrucciones.
- Capacidades multilingües: no disponible como dato declarado; la evaluación cubre inglés, japonés y código.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Aceleración de servidores de inferencia con Qwen3.6-35B-A3B: desplegar este draft model junto al objetivo cuantizado en `shelf` para reducir la latencia de generación en producción, con una ganancia medida de 1,169× en tok/s agregado.
- Generación de JSON estructurado de baja latencia: el dominio JSON alcanza 342 tok/s (2,39×), adecuado para APIs que devuelven respuestas estructuradas en flujos de alta concurrencia.
- Razonamiento matemático interactivo: el dominio Math también logra 342 tok/s (2,39×), útil en asistentes de resolución de problemas donde la latencia percibida importa.
- Copiloto de código en inglés: 204 tok/s (1,39×) en código en inglés, apropiado para autocompletado en IDE o pipelines de CI/CD que generan parches y tests.
- Evaluación de hardware AMD ROCm: sirve como caso de referencia para medir el rendimiento de decodificación especulativa en GPUs Radeon AI PRO R9700 con cuantización EXL3-INT8.
- Investigación en decodificación especulativa: permite reproducir los experimentos de aceptación por dominio (τ medio 2,58) y comparar estrategias de cuantización de codebooks.
- Despliegue en entornos con memoria limitada: al ocupar 0,8 GB y reutilizar embeddings y LM head del objetivo, encaja en configuraciones donde no cabe un draft model en BF16 (1.004 MiB).

## Benchmarks y rendimiento

Evaluación con `shelf` (6b07d33d) sobre 1× AMD Radeon AI PRO R9700 (gfx1201), decodificación greedy, 6 dominios × 2 prompts, 256 tokens, frente a kusuriya-labs/Qwen3.6-35B-A3B-EXL3-INT8-4bpw:

| Modo | Coincidencia exacta greedy | τ medio | tok/s medio | vs AR |
|---|---:|---:|---:|---:|
| Autorregresivo (AR) | — | — | 145,49 | 1,000× |
| DFlash2 EXL3-INT8 4.0 bpw | 12/12 (100%) | 2,58 | 170,13 | 1,169× |

Desglose por dominio:

| Dominio | tok/s | Aceleración vs AR |
|---|---:|---:|
| Math / JSON | 342 | 2,39× |
| Código en inglés | 204 | 1,39× |
| Código-especificación en japonés | — | 1,00× |
| Prosa en japonés | — | 0,62× |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 338,6 MiB; sumando estados de ejecución y overhead del runtime, el consumo adicional sobre el modelo objetivo es modesto, aunque no se publica una cifra exacta de VRAM total.
- GPU probada: 1× AMD Radeon AI PRO R9700 (gfx1201) con ROCm.
- No se documenta compatibilidad con GPUs NVIDIA (A100, H100, RTX 4090) en la información disponible.
- Al ser un draft model de 0,8 GB, en principio cabría en GPUs de consumo, pero no se confirma soporte en CUDA.
- Opciones de despliegue: exclusivamente el runtime `shelf` (https://github.com/kusuriya-labs/shelf), versión `main` 5c02bb36 o superior. No es cargable por vLLM, llama.cpp, Ollama, TGI, SGLang ni ExLlamaV3 upstream.
- Latencia y throughput medidos: 170,13 tok/s medios con el draft frente a 145,49 tok/s en AR, con picos de 342 tok/s en Math/JSON.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kusuriya-labs/Qwen3.6-35B-A3B-DFlash2-EXL3-INT8-4bpw | 241,1M (draft) | no disponible | 170,13 tok/s, 1,169× vs AR, τ 2,58 | Apache 2.0 | Hugging Face, runtime `shelf` |
| incoai/Qwen3.6-35B-A3B-DFlash2 (original BF16) | no disponible (1.004 MiB en pesos) | no disponible | no disponible | no disponible | Hugging Face |
| kusuriya-labs/Qwen3.6-35B-A3B-EXL3-INT8-4bpw (objetivo) | 35B-A3B (MoE) | no disponible | 145,49 tok/s en AR | no disponible | Hugging Face, runtime `shelf` |
| Qwen/Qwen3.6-35B-A3B (objetivo original) | 35B totales, 3B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros draft models comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: solo genera bloques candidatos y depende del modelo objetivo Qwen/Qwen3.6-35B-A3B y del runtime `shelf`.
- Incompatible con Transformers, vLLM, SGLang, llama.cpp, Ollama, TGI y ExLlamaV3 upstream; requiere `shelf` `main` 5c02bb36 o superior.
- La aceleración es muy dependiente del dominio: en prosa japonesa el rendimiento cae a 0,62× (más lento que AR), por lo que puede degradar la latencia en ese caso.
- El error de reconstrucción de la cuantización (L2 relativo medio 0,0671, máximo 0,0688) puede afectar a la tasa de aceptación en dominios no evaluados.
- No se documentan sesgos conocidos ni tasas de alucinación del draft model; la verificación greedy del 100% en la evaluación reduce el riesgo de divergencia, pero solo se midió sobre 12 prompts.
- Idiomas soportados no declarados oficialmente; la cobertura multilingüe más allá de inglés y japonés no está validada.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el modelo base y el objetivo recae en sus respectivas licencias.
- Solo se ha validado en hardware AMD ROCm (Radeon AI PRO R9700); el soporte en NVIDIA no está confirmado.
- El repositorio tiene 57 descargas y 0 likes, con lo que la validación comunitaria es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.6-35B-A3B-DFlash2-EXL3-INT8-4bpw
- Modelo base (draft original): https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- Modelo objetivo cuantizado: https://huggingface.co/kusuriya-labs/Qwen3.6-35B-A3B-EXL3-INT8-4bpw
- Modelo objetivo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime `shelf`: https://github.com/kusuriya-labs/shelf
