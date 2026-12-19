# asf0/flint-1.1-IQ8R-DFlash2-rad

## Resumen

`asf0/flint-1.1-IQ8R-DFlash2-rad` es un contenedor de inferencia en formato `.rad` que empaqueta el modelo MoE Flint 1.1 (de RecursiveSI) cuantizado a IQ8R junto con el drafter de decodificación especulativa DFlash2 (de incoai), todo en un único archivo de 38,69 GiB. Flint 1.1 es un modelo de mezcla de expertos de 39,8B parámetros totales y aproximadamente 2,5B activos por token, orientado a agentes de programación con razonamiento y llamadas a herramientas.

La conversión es no oficial: no está producida ni respaldada por Recursive ni por incoai, y está pensada exclusivamente para el motor de inferencia radiance sobre GPU AMD RDNA4 con ROCm. Su interés radica en que integra en un solo contenedor el tronco cuantizado a int8 y un especulador de 5 capas con ventana de 2048 tokens y `block_size=8`, lo que permite acelerar la decodificación sin servidores adicionales.

El modelo base mantiene una ventana de contexto de 262.144 tokens y licencia Apache 2.0, lo que lo hace relevante para despliegues de agentes de código de contexto largo en hardware AMD profesional (Radeon AI PRO R9700).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con drafter especulativo DFlash2 de 5 capas |
| Parametros totales | 39,8B (tronco) + drafter DFlash2 (tamaño no disponible) |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ8R en el tronco; int8 rotado (`i8a8h`, grupo 128, escala bf16) en lineales del drafter; int8 (`w8a8`, grupo 128, escala f16) en `dflash.draft_head.weight`; router, normas, attention sinks, embedding y convoluciones/selector del drafter en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor propietario del motor radiance); archivo `flint-1.1-iq8r-df2.rad` de 38,69 GiB |

## Arquitectura y entrenamiento

Flint 1.1 es un modelo de mezcla de expertos con 39,8B parámetros totales y ~2,5B activos, diseñado para agentes de programación con razonamiento y tool calling. La cuantización IQ8R del tronco se aplica mediante las reglas `flint-iq8r.recipe` sin datos de calibración, mientras que el drafter DFlash2 se cuantiza con reglas específicas (`flint-iq8r-df2.recipe`).

El componente DFlash2 es un especulador de difusión por bloques con 5 capas de forma Qwen3 sobre una ventana de 2048 tokens, entrenado con `block_size=8` (profundidad 7). Las predicciones del drafter son verificadas por el tronco. La conversión se realizó con `rad-convert` sobre el checkpoint bf16 de `RecursiveSI/flint-v1.1` más el drafter `incoai/Flint-DFlash2`, añadiendo `data/flint-zero-bias.safetensors` y una plantilla de chat Jinja propia. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el tronco original.

## Capacidades

- Generación de texto conversacional con modo de razonamiento (el autor recomienda conservar `reasoning_content` en el historial).
- Programación y agentes de código, con soporte de tool calling / function calling.
- Razonamiento multi-paso y matemáticas.
- Decodificación especulativa integrada mediante DFlash2 (profundidades válidas de bloque: 0, 1, 3 y 7).
- Contexto largo de hasta 262.144 tokens.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Agentes de programación autónomos: el modelo está entrenado para tool calling y razonamiento multi-paso, por lo que puede integrarse en bucles de edición de código con contexto de hasta 262.144 tokens.
- Asistentes de código en IDE con contexto de repositorio: la ventana larga permite cargar múltiples archivos y el historial de conversación completo.
- Generación de código en pipelines de CI/CD: el soporte de function calling facilita invocar herramientas de compilación, tests o linters desde el propio agente.
- Atención al cliente técnica multi-turno: el modo conversacional y la ventana de 262K permiten mantener sesiones largas con historial de tickets.
- Razonamiento matemático y resolución de problemas complejos: el autor recomienda al menos 32.768 tokens de salida para problemas difíciles, con temperatura 1.0, top-p 0.95 y top-k 20.
- Despliegue en hardware AMD RDNA4: el contenedor `.rad` está optimizado para radiance sobre ROCm, con `tp: 2` en dos Radeon AI PRO R9700 y 21,59 GiB por tarjeta a contexto completo.
- Servicio de alto rendimiento con decodificación especulativa: con `num-speculative-tokens: 3` se obtienen incrementos de hasta +75% en decodificación greedy y +111% en decodificación con prompt de ~9,5K tokens.

## Benchmarks y rendimiento

Mediciones del autor en dos AMD Radeon AI PRO R9700 (`gfx1201`), `tp: 2`, `kv-cache-dtype: i8`, `max-model-len: 262144`, `max-num-seqs: 8`, radiance 2.10.1 (`flint-dflash2`), 512 tokens de salida:

| Carga | Sin DF2 | DF2 depth=0 | DF2 depth=3 | DF2 depth=7 |
|---|---:|---:|---:|---:|
| `c=1` greedy (`t=0`) | 132,7 tok/s | 132,1 tok/s | 231,8 tok/s (47,0% acc, 2,41 tok/step, +75%) | 117,0 tok/s (25,4% acc, 2,78 tok/step) |
| `c=1` sampled (`t=0.6, p=0.95, k=20`) | — | — | 219,8 tok/s (43,2% acc, 2,30 tok/step) | — |
| `c=1` sampled (`t=1.0, p=0.95, k=20`) | 131,1 tok/s | — | 195,6 tok/s (34,5% acc, 2,04 tok/step, +49%) | — |
| `c=2` greedy (agg / por stream) | 238,4 / 121,0 tok/s | — | 363,0 / 193,4 tok/s (50,7% acc, +52%) | — |
| `c=4` greedy (agg / por stream) | 407,2 / 103,5 tok/s | — | 507,3 / 140,1 tok/s (46,3% acc, +25%) | — |
| Prefill/decode con prompt ~9,5K | 10.371 / 110,5 tok/s | — | 10.416 / 233,0 tok/s (+111% decode) | — |

Tiempo de carga de ~21 s para ambos contenedores. No se han publicado en la información disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para Flint 1.1; el autor remite a la model card original de `RecursiveSI/flint-v1.1`.

## Requisitos de hardware

- VRAM estimada: 38,69 GiB para el contenedor completo en disco; en servicio con `tp: 2` ocupa 21,59 GiB por tarjeta a contexto de 262.144 tokens (0,60 GiB/card más que el contenedor sin drafter).
- GPU recomendadas: dos AMD Radeon AI PRO R9700 (`gfx1201`, RDNA4) con ROCm, configuración validada por el autor.
- No cabe en GPU de consumo convencionales por el tamaño del contenedor y la dependencia de ROCm/RDNA4.
- Motor de despliegue: radiance (rama `flint-dflash2` sobre v2.10.1+). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Configuración recomendada: `tp: 2`, `num-speculative-tokens: 3`, `max-model-len: 262144`, `max-num-seqs: 8`, `kv-cache-dtype: i8`.
- Latencia y throughput: ver tabla de benchmarks (hasta 231,8 tok/s greedy con DF2 depth=3, +111% en decode con prompt de ~9,5K tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `asf0/flint-1.1-IQ8R-DFlash2-rad` (este) | 39,8B totales / ~2,5B activos | 262.144 | Apache 2.0 | Contenedor `.rad` para radiance/ROCm | Incluye drafter DFlash2 |
| `asf0/flint-1.1-IQ8R-rad` | 39,8B totales / ~2,5B activos | 262.144 | Apache 2.0 | Contenedor `.rad` sin drafter | 0,76 GiB menor; sin aceleración especulativa |
| `RecursiveSI/flint-v1.1` | 39,8B totales / ~2,5B activos | no disponible | Apache 2.0 | Checkpoint bf16 original | Base sin cuantizar |
| `incoai/Flint-DFlash2` | no disponible | no disponible | Apache 2.0 | Drafter DFlash2 | Solo especulador |

No se dispone de datos de benchmarks de calidad para comparar con otros modelos de la misma categoría (agentes de código MoE de ~40B); no disponible.

## Limitaciones y advertencias

- Conversión no oficial: no está producida ni respaldada por Recursive ni por incoai; el soporte y la validación corren a cargo de `asf0`.
- Dependencia exclusiva del motor radiance sobre ROCm y AMD RDNA4; no es portable a CUDA ni a otros motores de inferencia documentados.
- La profundidad 7 del drafter es más lenta que la decodificación sin especulación en este hardware; solo depth 3 (y 0/1) resultan ventajosas.
- La cuantización IQ8R se aplica sin datos de calibración, lo que puede degradar la precisión frente al checkpoint bf16 original.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Riesgo de alucinación no cuantificado en la información disponible; el modo de razonamiento requiere conservar `reasoning_content` para mantener coherencia.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse `LICENSE` y `NOTICE` del repositorio.
- El repositorio no presenta descargas ni likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asf0/flint-1.1-IQ8R-DFlash2-rad
- Modelo base (tronco): https://huggingface.co/RecursiveSI/flint-v1.1
- Drafter DFlash2: https://huggingface.co/incoai/Flint-DFlash2
- Contenedor sin drafter: https://huggingface.co/asf0/flint-1.1-IQ8R-rad
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
