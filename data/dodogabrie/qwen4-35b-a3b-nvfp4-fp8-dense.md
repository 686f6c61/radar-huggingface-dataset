# Dodogabrie/Qwen4-35B-A3B-NVFP4-FP8-dense

## Resumen

Qwen4-35B-A3B-NVFP4-FP8-dense es una re-cuantizacion de un modelo MoE de la familia Qwen4, publicada por el usuario Dodogabrie en Hugging Face. El modelo base es RadixArk/Qwen4-35B-A3B-NVFP4, un checkpoint que cuantiza en NVFP4 (formato de 4 bits de NVIDIA) los expertos MoE y mantiene alrededor de 6 GB de pesos densos en BF16. Esta derivacion convierte esas capas densas a FP8 e4m3 con escalas por bloques de 128x128, manteniendo los expertos en NVFP4, con el objetivo de reducir el tiempo de decodificacion en hardware limitado por ancho de banda, como el DGX Spark de NVIDIA (GB10, 273 GB/s).

El resultado es un checkpoint de unos 42 GB que mejora el throughput de un solo stream de 50 tok/s a 73-76 tok/s en un DGX Spark con SGLang, sin perdida apreciable de calidad (la perplejidad WikiText-2 pasa de 7.104 a 7.140, un aumento del 0,5 %). Por su arquitectura hibrida (atencion estandar y lineal, expertos MoE y cabeza MTP para decodificacion especulativa), es relevante para despliegues de inferencia local de alto rendimiento en estaciones de trabajo con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido con atencion estandar y lineal (qwen4_moe), con cabeza MTP |
| Parametros totales | 56.823.261.843 (56,8 B, dato real de safetensors) |
| Parametros activos | ~3 B (indicado por la denominacion A3B; no confirmado explicitamente) |
| Longitud de contexto | no disponible (verificado needle-in-a-haystack correcto a 121k tokens) |
| Tipos de cuantizacion | NVFP4 (expertos MoE), FP8 e4m3 con escalas por bloques 128x128 (capas densas), BF16 residual (embeddings, normas, conv1d, indexer, in_proj_ba, cabeza MTP) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (~42 GB; repo de 45 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen4_moe: una mezcla de expertos donde solo los expertos se cuantizan a NVFP4, mientras que las capas densas (proyecciones de atencion `self_attn.{q,k,v,o}_proj`, proyecciones de atencion lineal `linear_attn.{in_proj_qkv,in_proj_z,out_proj}`, el experto compartido `mlp.shared_expert.{gate,up,down}_proj` y `lm_head`) se convierten a FP8 e4m3 con escalas por bloques de 128x128 mediante la funcion `FP8_BLOCK_SCALES` de ModelOpt en modo `MIXED_PRECISION`. La presencia de modulos `linear_attn` y `conv1d` indica una arquitectura hibrida que combina atencion estandar con atencion lineal tipo SSM/convolucional, y la inclusion de un indexer sugiere mecanismos de atencion dispersa o seleccion de expertos optimizada.

El checkpoint incluye una cabeza MTP (Multi-Token Prediction) que se mantiene en BF16 y se emplea para decodificacion especulativa: en las pruebas se uso NEXTN/MTP con 1 paso y 2 tokens borrador, con longitud de aceptacion de ~1,8 tokens. No se trata de un entrenamiento nuevo: es una post-cuantizacion de un checkpoint existente, sin datos de entrenamiento propios. Los benchmarks downstream (MMLU-Pro y otros) figuran como TODO por el autor.

## Capacidades

- Generacion de texto con arquitectura MoE de ~3 B de parametros activos, adecuada para inferencia rapida.
- Tareas de codigo agenticas: el autor verifico 16/16 tareas de codigo agenticas tras la cuantizacion.
- Recuperacion en contextos largos: needle-in-a-haystack correcto a 121k tokens.
- Decodificacion especulativa nativa mediante cabeza MTP (NEXTN), con 2 tokens borrador y aceptacion de ~1,8.
- Herramientas de razonamiento, vision, audio o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en DGX Spark: el checkpoint esta optimizado explicitamente para el GB10 (273 GB/s de ancho de banda), donde la cuantizacion FP8 de las capas densas reduce el tiempo de decode de forma sustancial.
- Servicios de chat multi-usuario en hardware de memoria unificada: con 8 streams concurrentes mantiene ~40 tok/s por stream (317-321 tok/s totales), util para servir a varios usuarios en una sola estacion de trabajo.
- Asistentes de codigo agenticos: la verificacion de 16/16 tareas de codigo agenticas lo hace adecuado para agentes que editan y ejecutan codigo en bucle.
- Procesamiento de documentos extensos: la busqueda de aguja a 121k tokens confirma utilidad para resumir o consultar documentos largos (contratos, informes, logs).
- Pipelines de generacion de alto throughput: la cabeza MTP permite acelerar la decodificacion especulativa en servidores como SGLang.
- Experimentacion con cuantizacion mixta: los scripts de conversion (`fp8denso.py`, `lmhead-fp8.py`) permiten reproducir la cuantizacion con ~16 GB de RAM pico, util como referencia para cuantizar otros modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica mediciones propias de throughput y calidad:

| Metrica | Original NVFP4 | Este checkpoint |
|---|---|---|
| Throughput 1 stream (DGX Spark, SGLang) | 50 tok/s | 73-76 tok/s |
| Throughput 4 streams (cada uno / total) | no disponible | 53 / 213 tok/s |
| Throughput 8 streams (cada uno / total) | ~100 total (test anterior) | 40 / 317-321 tok/s |
| Tareas de codigo agenticas | 16/16 | 16/16 |
| Needle-in-a-haystack 121k | correcto | correcto |
| Perplejidad WikiText-2 (94k tokens, ventanas de 2048) | 7.104 | 7.140 (+0,5 %) |
| Longitud de aceptacion MTP | ~1,8 | ~1,8 |

## Requisitos de hardware

- Memoria: el checkpoint ocupa unos 42 GB; con 56,8 B de parametros totales, se recomienda al menos 48 GB de memoria unificada o VRAM (el DGX Spark con 128 GB de memoria unificada es el objetivo de diseno).
- GPU objetivo: NVIDIA DGX Spark (GB10). En GPUs convencionales, cualquier dispositivo con >= 48 GB (A6000, RTX 6000 Ada, A100 40/80 GB, H100) deberia alojarlo; el rendimiento dependera del ancho de banda de memoria, no de la potencia de computo.
- Consumer GPUs: no cabe en GPUs de consumo tipicas de 8-24 GB; necesitaria al menos dos RTX 3090/4090 en paralelo o una GPU de 48 GB.
- Despliegue: SGLang es el runtime verificado (con un parche de 6 lineas para `lm_head` FP8 con escalas por bloques, incluido en `sglang-lmhead-fp8-block-scales.patch`; alternativa: usar `lm_head` BF16 del checkpoint original, ~60 tok/s). No hay informacion sobre vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 73-76 tok/s por stream en decode en DGX Spark; hasta 317-321 tok/s totales con 8 streams.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Cuantizacion | Contexto | Licencia |
|---|---|---|---|---|---|
| Dodogabrie/Qwen4-35B-A3B-NVFP4-FP8-dense | 56,8 B | ~3 B | NVFP4 + FP8 denso | no disponible (verificado a 121k) | Apache 2.0 |
| RadixArk/Qwen4-35B-A3B-NVFP4 (base) | 56,8 B | ~3 B | NVFP4 + BF16 denso | no disponible | no disponible |
| Qwen3-30B-A3B (referencia de categoria) | 30,5 B | ~3 B | BF16 nativo | 32k/128k | Apache 2.0 |

Nota: los datos de la familia Qwen4 no estan publicados en la informacion proporcionada; la comparativa se limita al checkpoint base y a una referencia de categoria equivalente de la generacion anterior. Rendimiento relativo entre los tres: no disponible.

## Limitaciones y advertencias

- Requiere un parche concreto de SGLang (6 lineas, tp=1) para servir `lm_head` en FP8 con escalas por bloques; sin el parche, hay que usar el `lm_head` BF16 del checkpoint original, con menor throughput (~60 tok/s).
- Los benchmarks downstream (MMLU-Pro y similares) aun no se han publicado; la validacion de calidad se limita a perplejidad WikiText-2, tareas de codigo agenticas y needle-in-a-haystack.
- La cuantizacion NVFP4 de expertos y FP8 de capas densas puede degradar sutilmente tareas sensibles a precision no cubiertas por las verificaciones del autor.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponibles en la informacion proporcionada.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha: es un checkpoint comunitario sin auditoria amplia; conviene validar en produccion antes de confiar en el.
- Licencia Apache 2.0: sin restricciones para uso comercial, aunque el nombre Qwen puede estar sujeto a las condiciones del propietario de la marca.

## Enlaces

- Modelo: https://huggingface.co/Dodogabrie/Qwen4-35B-A3B-NVFP4-FP8-dense
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
