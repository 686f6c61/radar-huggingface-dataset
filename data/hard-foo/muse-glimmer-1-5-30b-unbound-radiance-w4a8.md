# hard-foo/Muse-Glimmer-1.5-30B-Unbound-radiance-w4a8

## Resumen

Muse-Glimmer-1.5-30B-Unbound radiance W4A8 es una cuantizacion de 4 bits del modelo multimodal nokeepai/Muse-Glimmer-1.5-30B-Unbound, un vision-language model denso de 30.000 millones de parametros derivado a su vez de meta-models/Muse-Glimmer-1.5-30B (Meta Platforms). La build la publica el usuario hard-foo y se distribuye como un unico contenedor `.rad` para el motor de inferencia radiance, con un peso de 20,72 GiB (22.254.985.216 bytes). No es un repositorio de safetensors ni de GGUF: solo se ejecuta en radiance, no en transformers, vLLM ni llama.cpp.

El modelo base tiene 52 capas (13 de atencion completa y 39 de ventana deslizante), un vocabulario de 202.000 tokens y una ventana de contexto de 1 millon de tokens. La cuantizacion aplica int4 con escala f16 por cada 128 columnas a las proyecciones `q`, `k`, `gate`, `output`, `gate_up` y `down`, int8 a la proyeccion `v`, y mantiene en BF16 el embedding, el LM head, las normas, la torre de vision y el proyector. El contenedor cabe en una GPU de 32 GB con espacio para contexto largo.

Su relevancia es practica: permite servir un VLM de 30B con ventana de 1M en una unica GPU de consumo profesional (el autor lo sirvio en una AMD Radeon AI PRO R9700 de 32 GB, gfx1201). El precio es que la calidad de salida no esta medida: no hay perplejidad, divergencia KL frente a BF16 ni puntuaciones de benchmark para este archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language), 52 capas: 13 de atencion completa y 39 de ventana deslizante |
| Parametros totales | 30B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens en el modelo base; 262.144 configurados en el ejemplo de despliegue del autor |
| Tipos de cuantizacion | W4A8: int4 (escala f16 por 128 columnas) en proyecciones de atencion y MLP; int8 en proyeccion `v`; BF16 en embeddings, LM head, normas, torre de vision y proyector |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (radiance); no safetensors ni GGUF |
| Tamano del repositorio | 22,3 GB (20,72 GiB de pesos) |
| Vocabulario | 202.000 tokens |
| Libreria | radiance |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B con atencion hibrida: 13 capas de atencion completa y 39 de ventana deslizante, lo que limita el crecimiento del coste de atencion con el contexto. Solo las 13 capas de atencion completa crecen con el contexto, a unos 13 KiB por token en BF16. Incluye una torre de vision y un proyector para tareas image-text-to-text, con vocabulario de 202.000 tokens y soporte de plantilla de chat con definicion de herramientas.

Esta build es exclusivamente una cuantizacion: no se ha reentrenado ni editado nada. El cuantizador es round-to-nearest simple con busqueda de escala, no GPTQ. El error de Frobenius relativo sobre los pesos es de aproximadamente 0,10-0,12 para las proyecciones int4 y de 0,008 para la proyeccion `v` en int8; la peor matriz individual es `blk.51.attn_k` con 0,17, y las matrices `k` de atencion son las mas debiles. No se usaron datos de calibracion ni drafter, por lo que no hay decodificacion especulativa con este archivo. La conversion se reproduce con `rad-convert` y la receta `data/recipes/museglimmer-30b-w4a8.recipe`, en unos 12 minutos en CPU sin GPU.

La plantilla de chat viene parcheada: tres expresiones `is sameas false` se reescribieron porque el parser de plantilla de radiance las rechaza. Los cambios afectan a la seccion de definicion de herramientas (flag `defer_loading` de los espacios de nombres de herramientas) y no se ejecutan en chat plano. La plantilla fija una linea de sistema ("You are an open source large language model trained by Meta Superintelligence Labs"), un knowledge cutoff de 2026-02-28, un `reasoning_effort` por defecto de `xhigh` (fuerza de razonamiento 512) y reescribe "reasoning effort" por "reasoning strength" dentro del system prompt del usuario.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (`reasoning_effort`: `low`, `medium`, `high` o `xhigh` por defecto, fuerza 512).
- Comprension de imagen y texto (pipeline image-text-to-text) mediante torre de vision y proyector en BF16.
- Soporte de tool calling y function calling: la plantilla incluye definicion de herramientas con espacios de nombres y flag `defer_loading`; el servidor expone `/v1/chat/completions` con tools y reasoning.
- Capacidad de agentes y razonamiento multi-paso, con contexto de hasta 1M tokens en el modelo base.
- Multilingue, con ingles como idioma principal declarado.
- API compatible con OpenAI servida en `/v1` por el motor radiance.
- Sin decodificacion especulativa en esta build (no se incluye drafter).

## Casos de uso

- Analisis de documentos largos con imagenes: el modelo puede procesar hasta 1M tokens de contexto (262.144 configurados en el ejemplo del autor), lo que permite ingerir informes, contratos o expedientes completos junto con capturas, diagramas o escaneos en una sola pasada.
- Atencion al cliente multimodal: conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos de producto; el soporte de tool calling permite consultar sistemas internos (pedidos, stock) desde la misma conversacion.
- Extraccion estructurada de informacion de imagenes: conversion de facturas, albaranes o formularios escaneados a JSON mediante function calling, con la torre de vision en BF16 para preservar precision en la lectura.
- Asistentes de codigo con capturas de errores: el modelo puede interpretar screenshots de trazas o interfaces y generar parches o explicaciones, integrado en un IDE o pipeline mediante la API compatible con OpenAI.
- Agentes automatizados sobre interfaces graficas: razonamiento multi-paso con modo de pensamiento profundo (`xhigh`) para planificar acciones a partir de capturas de pantalla y ejecutar llamadas a herramientas.
- Despliegue en una unica GPU de 32 GB: el contenedor de 20,72 GiB permite servir el modelo con contexto largo en una Radeon AI PRO R9700 o GPU equivalente, util para entornos on-premise con un solo acelerador.
- Procesamiento por lotes de imagenes y texto en investigacion: evaluacion de VLM con ventanas de contexto muy largas sin necesidad de infraestructura multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se han hecho mediciones de calidad de salida para este archivo (ni perplejidad, ni divergencia KL frente a BF16, ni puntuaciones de benchmark) y que tampoco se han medido velocidad de decodificacion, velocidad de prefill ni el contexto maximo que cabe en memoria.

## Requisitos de hardware

- VRAM estimada: 20,72 GiB de pesos; el autor lo sirvio integramente en VRAM en una GPU de 32 GB, sin streaming desde memoria host.
- GPU recomendadas: AMD Radeon AI PRO R9700 de 32 GB (gfx1201), hardware donde el autor lo probo; cualquier GPU con 32 GB o mas de VRAM.
- GPU de consumo: cabe en tarjetas de 32 GB; no cabe en GPUs de 24 GB o menos con contexto apreciable, dado el peso de los pesos y el coste del KV cache.
- Contexto: solo las 13 capas de atencion completa crecen con el contexto, a unos 13 KiB por token en BF16; el ejemplo de configuracion usa `max-model-len: 262144` y `kv-cache-dtype: bf16`.
- Opciones de despliegue: exclusivamente el motor radiance (`radiance --config muse.yaml`), que sirve una API compatible con OpenAI en `/v1`. No es compatible con transformers, vLLM, llama.cpp ni Ollama.
- Configuracion de referencia del autor: `tp: 1`, `max-num-seqs: 2`, `max-num-batched-tokens: 4096`, `vision-tower-placement: vram` (o `ram` para ceder su VRAM al KV cache), `num-speculative-tokens: 0`.
- Latencia y throughput: no medidos; el autor advierte de no citar cifras de otros modelos para este archivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound radiance W4A8 (esta build) | 30B denso, cuantizado W4A8 | 1M (modelo base); 262.144 en config de ejemplo | `.rad` (solo radiance) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | 30B denso | 1M | No disponible en la informacion | Apache 2.0 (segun la build) | Hugging Face (modelo base) |
| meta-models/Muse-Glimmer-1.5-30B | 30B denso | No disponible en la informacion | No disponible en la informacion | Apache 2.0 | Hugging Face (modelo upstream) |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad no medida: no hay perplejidad, KL frente a BF16 ni benchmarks para esta cuantizacion; el autor recomienda tratarla como no verificada.
- Error de cuantizacion: error de Frobenius relativo de 0,10-0,12 en proyecciones int4 y 0,008 en la proyeccion `v`; las matrices `k` de atencion son las mas degradadas (peor caso `blk.51.attn_k` con 0,17).
- Sin calibracion: cuantizador round-to-nearest con busqueda de escala, no GPTQ; no se usaron datos de calibracion.
- Sin decodificacion especulativa: no se incluye drafter, por lo que no hay aceleracion especulativa.
- Compatibilidad restringida: el archivo solo funciona en el motor radiance; no carga en transformers, vLLM, llama.cpp ni Ollama.
- Plantilla parcheada: tres expresiones de la plantilla se reescribieron para el parser de radiance; afectan a la definicion de herramientas, no al chat plano.
- Comportamientos heredados de la plantilla: linea de sistema fija atribuida a Meta Superintelligence Labs, knowledge cutoff 2026-02-28, razonamiento por defecto en `xhigh` (fuerza 512) y sustitucion de "reasoning effort" por "reasoning strength" en el system prompt del usuario.
- Riesgo de alucinacion: no evaluado para esta build; aplican los riesgos habituales del modelo base, cuyo comportamiento no se detalla en la informacion disponible.
- Idiomas: solo ingles y multilingue declarados; no hay evaluacion por idioma.
- Licencia: Apache 2.0, pero los pesos siguen sujetos a los avisos y politica de uso upstream; se incluyen `LICENSE` y `NOTICE` del modelo base.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta; build independiente no avalada por nokeep ni por Meta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hard-foo/Muse-Glimmer-1.5-30B-Unbound-radiance-w4a8
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Modelo upstream: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio del autor del modelo base: https://nokeep.ai
