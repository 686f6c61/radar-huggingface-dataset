# bradharrison/Qwen3.8-Flash-Next-W4A8-INT4-PLE

## Resumen

Qwen3.8-Flash-Next W4A8 es una cuantización GPTQ de 4 bits del modelo multimodal Qwen3.8-Flash-Next, desarrollado por el equipo Qwen (Alibaba). La cuantización la firma el usuario independiente bradharrison y reduce el checkpoint original a aproximadamente 75 GB de pesos empaquetados en 19 shards safetensors, con el objetivo declarado de hacer viable el despliegue del modelo en hardware con memoria limitada. El modelo base emplea la arquitectura `qwen4_exp` y procesa entradas de imagen y texto (pipeline `image-text-to-text`).

El modelo cuenta con 128.799.735.699 parámetros totales según los safetensors del repositorio. La innovación principal de esta versión es la externalización de la tabla de embeddings n-gram PLE (95,4 GiB en bf16 en el checkpoint original) a un sidecar int4 de grupo 16 de unos 30 GB, junto con la cuantización W4A8 de las 74.028 capas lineales del modelo de lenguaje. Se mantienen en bf16 el módulo drafter MTP, los embeddings de tokens, la cabeza de salida, la torre de visión y las proyecciones PLE.

Es relevante ahora porque permite evaluar el modelo base en entornos con GPUs de menor VRAM, aunque el propio autor advierte explícitamente en la model card que se trata de una cuantización defectuosa para contexto largo ("BAD QUANT", según sus propias palabras), por lo que su uso en producción está desaconsejado más allá de pruebas experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_exp (transformer multimodal, con modulo drafter MTP y embeddings n-gram PLE) |
| Parametros totales | 128.799.735.699 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 GPTQ (pesos 4 bits, activaciones int8, simetrica, group size 128, desc_act=false, true-sequential); sidecar PLE int4 grupo 16 RTN con escalas fp16 y zero-point fijo 8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (heredada del modelo base) |
| Formato de pesos | safetensors (19 shards, ~75 GB de payload) + sidecar PLE en `ple-int4/` (128 shards + META.json, ~30 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea la arquitectura `qwen4_exp`, que combina un modelo de lenguaje con una torre de visión y un merger para entradas image-text-to-text. Incluye un módulo drafter MTP (multi-token prediction) para decodificación especulativa y una tabla de embeddings n-gram PLE de gran tamaño (95,4 GiB en bf16, con dimensiones 248320x2560 para embed_tokens y lm_head). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

Esta versión cuantizada aplica GPTQ W4A8 con `gptqmodel 7.6.0` sobre un corpus de calibración personalizado, cubriendo las 74.028 capas lineales del modelo de lenguaje (83,8% de los bytes de payload en pesos de 4 bits y 2,6% en escalas fp16). Se mantienen en bf16 el drafter MTP (~5,2 GB) para preservar la aceptación de borradores, embed_tokens y lm_head (~2,5 GB), la torre de visión y el merger (~0,9 GB), las normas, sesgos y las 9 proyecciones PLE pequeñas. La tabla PLE externa se sustituye por un sidecar int4 con cuantización RTN de grupo 16, compatible a nivel de bytes con el contrato del worker de offload de CPU para PLE.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen3.8-Flash-Next, aunque no se detallan en la información disponible.
- Procesamiento de imagen y texto: pipeline `image-text-to-text`, con torre de visión y merger mantenidos en bf16.
- Decodificación especulativa: el módulo drafter MTP se conserva en precisión completa para mantener la aceptación de borradores.
- Embeddings n-gram PLE: tabla externalizada en sidecar int4, pensada para offload a CPU.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Evaluación experimental del modelo base en hardware limitado: la cuantización W4A8 reduce el payload a ~75 GB, lo que permite probar Qwen3.8-Flash-Next en configuraciones con menos VRAM que el checkpoint original, útil para investigación comparativa de calidad de cuantización.
- Pruebas de pipelines multimodales imagen-texto: al conservar la torre de visión en bf16, sirve para validar flujos de captioning o VQA en entornos de desarrollo antes de migrar a pesos completos.
- Investigación sobre cuantización PLE: el sidecar int4 de grupo 16 con contrato de offload a CPU es un caso de estudio para quienes trabajan en externalización de tablas de embeddings de gran tamaño.
- Benchmarking de decodificación especulativa: el drafter MTP en bf16 permite medir tasas de aceptación de borradores en un modelo cuantizado.
- Desarrollo de infraestructura de serving: útil para probar integraciones con workers de offload de CPU para PLE en pipelines propios.
- Validación de calidad de cuantización GPTQ: comparar salidas de esta versión frente al modelo base en tareas cortas permite caracterizar el impacto del esquema W4A8 con group size 128 y desc_act=false.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: payload de ~75 GB en safetensors más ~30 GB de sidecar PLE; el sidecar está diseñado para offload a CPU, por lo que la VRAM necesaria para los pesos en GPU ronda los 75 GB, más overhead de activaciones y caché KV.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, se requiere al menos una GPU con 80 GB (A100, H100) o varias GPUs consumer agregadas.
- Cabe en consumer GPU: no de forma individual; sería necesario repartir los shards entre varias GPUs (por ejemplo, varias RTX 4090 de 24 GB) o usar offload a CPU.
- Opciones de despliegue: la model card indica "Serving: Coming Soon", sin instrucciones publicadas; la librería declarada es transformers y los tags incluyen `endpoints_compatible` y `amd`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bradharrison/Qwen3.8-Flash-Next-W4A8-INT4-PLE | 128,8 B | no disponible | W4A8 GPTQ + sidecar PLE int4 | qwen-community-1.0 | Hugging Face, 189 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | 128,8 B | no disponible | bf16 | qwen-community-1.0 | Hugging Face (modelo original) |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El autor marca explícitamente la cuantización como defectuosa para contexto largo ("BAD QUANT" repetido en la model card): no debe usarse en escenarios de ventana de contexto extendida.
- La model card no documenta el motivo técnico del fallo en contexto largo; no hay análisis publicado del error.
- Riesgo de degradación adicional por cuantización: las 74.028 capas lineales en W4A8 con group size 128 y desc_act=false pueden introducir divergencias frente al modelo base, especialmente en tareas de razonamiento y matemáticas.
- El sidecar PLE int4 usa RTN de grupo 16 con zero-point fijo 8; cualquier desviación del contrato de bytes del worker de offload puede producir resultados incorrectos.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe.
- Licencia qwen-community-1.0: es necesario revisar el archivo LICENSE del repositorio para confirmar las restricciones de uso comercial, que no se detallan en la información disponible.
- Sin instrucciones de serving publicadas ("Coming Soon"): no hay guía oficial de despliegue con vLLM, llama.cpp, TGI u Ollama.
- Sesgos conocidos y tasa de alucinación: no disponible en la información proporcionada.
- El repositorio tiene solo 189 descargas y 2 likes, con fecha de actualización posterior a la de creación; se trata de una cuantización de autor independiente sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bradharrison/Qwen3.8-Flash-Next-W4A8-INT4-PLE
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Sidecar PLE int4: https://huggingface.co/bradharrison/Qwen3.8-Flash-Next-W4A8-INT4-PLE/tree/main/ple-int4
- Licencia: https://huggingface.co/bradharrison/Qwen3.8-Flash-Next-W4A8-INT4-PLE/blob/main/LICENSE
