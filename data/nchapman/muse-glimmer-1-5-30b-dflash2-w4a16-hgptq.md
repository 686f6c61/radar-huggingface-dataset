# nchapman/Muse-Glimmer-1.5-30B-DFlash2-W4A16-HGPTQ

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-W4A16-HGPTQ es un checkpoint cuantizado en W4A16-HGPTQ del modelo asistente (borrador especulativo) Muse-Glimmer-1.5-30B-assistant, publicado por el usuario nchapman sobre el modelo base de meta-models. No es un modelo de chat autonomo: se trata de un drafter de decodificacion especulativa disenado para emparejarse con el modelo objetivo Muse-Glimmer-1.5-30B-W4A16-HGPTQ (v2) y acelerar la generacion mediante propuestas de tokens que el modelo objetivo verifica de forma codiciosa.

El checkpoint esta cuantizado en formato compressed-tensors con proyecciones W4 (grupos g64 y transformadas de entrada H64 en linea) y una proyeccion de caracteristicas en W8 sin rotacion, manteniendo el selector de candidatos en BF16. El asistente pesa 1,738 GB y, junto al objetivo emparejado, los safetensors suman 17,524 GB. La relevancia actual radica en que permite reducir el coste por token en despliegues de inferencia de modelos de 30B mediante decodificacion especulativa, siempre que el runtime soporte Muse DFlash2 (incluido su selector de candidatos y las transformaciones de cuantizacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 con modulo de decodificacion especulativa DFlash2 (drafter) |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16-HGPTQ (compressed-tensors): 45 proyecciones W4 con grupos g64 y transformadas H64 en linea; proyeccion de caracteristicas W8 g64 sin rotacion; selector de candidatos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un asistente de borrador (speculative drafter) que comparte la tabla de embeddings y la cabeza de salida con el modelo objetivo v2 (Muse-Glimmer-1.5-30B-W4A16-HGPTQ). Su funcion es proponer hasta 15 tokens candidatos por paso, que el modelo objetivo verifica de forma codiciosa: cada paso cuenta un token del objetivo mas el prefijo coincidente de las propuestas del borrador. El mecanismo DFlash2 incluye un selector de candidatos que permanece en BF16 y transformaciones de cuantizacion especificas que el runtime debe soportar.

La cuantizacion se realizo a partir del asistente BF16 de Meta (meta-models/Muse-Glimmer-1.5-30B-assistant) usando estados ocultos del objetivo v2 para la calibracion. Se retuvieron 505 de 512 secuencias (limite de 1.024 tokens), generando 8.080 anclas. En un conjunto de validacion separado de 32 prompts, la recalibracion sola supero a las cuatro recetas adicionales de pulido KL, por lo que este checkpoint no aplica pulido. El SHA-256 del modelo es `e70249dc7a205b22dbed23a649c93dac2e2a0fbefd428c1b5b92ed71eb5c742c`.

## Capacidades

- Decodificacion especulativa: propone hasta 15 tokens por paso para verificacion codiciosa por parte del modelo objetivo emparejado.
- Comparticion de embeddings y cabeza de salida con el objetivo v2, lo que reduce el peso del asistente a 1,738 GB.
- No es un modelo de chat autonomo: no genera respuestas por si mismo ni debe usarse sin el objetivo emparejado.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible (no aplica a un drafter).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Aceleracion de inferencia en produccion: emparejado con Muse-Glimmer-1.5-30B-W4A16-HGPTQ v2 en un runtime compatible con DFlash2, reduce el coste por token al verificar varias propuestas por paso (media de 6,6991 tokens/paso en 410 prompts retenidos).
- Servicio de chat de alto throughput: el drafter ligero (1,738 GB) permite mantener el objetivo cuantizado en memoria y aumentar tokens por paso sin duplicar el coste de pesos.
- Despliegue en GPU de gran memoria (H200 NVL en las mediciones de referencia): el par objetivo+asistente ocupa 17,524 GB en safetensors, adecuado para nodos con VRAM amplia.
- Evaluacion de decodificacion especulativa: util para reproducir las mediciones de referencia con `verification.json` y comparar v1 frente a v2 del asistente.
- Integracion en pipelines de generacion por lotes: al reducir el numero de pasos del objetivo, disminuye la latencia agregada en cargas de trabajo de generacion larga con EOS temprano.
- Investigacion sobre cuantizacion de drafters: sirve como referencia de calibracion W4A16-HGPTQ con estados ocultos del objetivo y sin pulido KL.

## Benchmarks y rendimiento

Mediciones de verificacion especulativa codiciosa del asistente v2 frente a v1, ambos con el mismo objetivo v2 en una H200 NVL (hasta 8 pasos por prompt, parada en EOS, hasta 15 propuestas por paso):

| Prompts retenidos | v1 tokens/paso | v2 tokens/paso |
|---|---:|---:|
| 72 originales | 5,8194 | 5,9670 |
| 338 adicionales | 6,7816 | 6,8554 |
| 410 totales | 6,6125 | 6,6991 |

La ganancia agrupada fue del 1,31% (intervalo bootstrap pareado al 95%: +0,035 a +0,140 tokens/paso). La aceptacion de la primera propuesta paso del 87,18% al 87,02%. Estas son mediciones de decodificacion de referencia, no una medida de velocidad de servicio ni de calidad de respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: el asistente pesa 1,738 GB; el par completo (objetivo + asistente) suma 17,524 GB en safetensors, por lo que se requiere una GPU con VRAM suficiente para ambos mas el overhead del runtime.
- GPU recomendadas: H200 NVL (usada en las mediciones de referencia); no disponible para otras GPU.
- Cabe en GPU de consumo: no disponible; el tamano del par (17,524 GB) excede la VRAM de GPU de consumo habituales.
- Opciones de despliegue: runtime compatible con Muse DFlash2, incluido el selector de candidatos y las transformaciones de cuantizacion; no disponible para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; las mediciones publicadas son tokens/paso, no velocidad de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DFlash2-W4A16-HGPTQ (v2) | no disponible | no disponible | 6,6991 tokens/paso (410 prompts) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-DFlash2-W4A16-HGPTQ (v1) | no disponible | no disponible | 6,6125 tokens/paso (410 prompts) | Apache 2.0 | Hugging Face (rama v1) |
| Muse-Glimmer-1.5-30B-assistant (BF16) | no disponible | no disponible | no disponible | no disponible | Hugging Face (meta-models) |

## Limitaciones y advertencias

- No es un modelo de chat autonomo: requiere el objetivo emparejado v2 y un runtime con soporte de Muse DFlash2.
- Las mediciones de tokens/paso no equivalen a una mejora de velocidad de servicio ni a una puntuacion de calidad de respuesta.
- La ganancia frente a v1 es modesta (1,31% agrupado) y la aceptacion de la primera propuesta empeoro ligeramente (87,18% a 87,02%).
- La cuantizacion W4A16-HGPTQ introduce transformaciones y un selector en BF16 que deben reproducirse exactamente; fijar la version v2 en ambos repositorios para reproducir el emparejamiento.
- Licencia Apache 2.0, pero existe una politica de uso (USAGE_POLICY.md) que debe revisarse antes de uso comercial.
- Idiomas soportados no disponibles; el modelo base es Qwen3, pero no se documenta cobertura linguistica.
- Riesgo de alucinacion y sesgos: no disponible para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/Muse-Glimmer-1.5-30B-DFlash2-W4A16-HGPTQ
- Objetivo emparejado v2: https://huggingface.co/nchapman/Muse-Glimmer-1.5-30B-W4A16-HGPTQ/tree/d1c3648d3f0e8cf9b124f37c1511ed900377bd76
- Asistente v1: https://huggingface.co/nchapman/Muse-Glimmer-1.5-30B-DFlash2-W4A16-HGPTQ/tree/v1
- Asistente BF16 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/tree/f8417c127ef82fd30337acd210ea2a89c9f9f65c
- Resultados de verificacion: verification.json (en el repositorio)
- Recibo de cuantizacion: warp_quant_receipt.json (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Politica de uso: USAGE_POLICY.md (en el repositorio)
