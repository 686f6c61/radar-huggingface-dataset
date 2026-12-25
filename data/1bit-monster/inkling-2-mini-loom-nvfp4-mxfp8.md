# 1bit-MONSTER/Inkling-2-Mini-loom-NVFP4-MXFP8

## Resumen

Inkling-2-Mini-loom-NVFP4-MXFP8 es una re-cuanticación y reempaquetado del modelo Inkling-2-Mini de Thinking Machines, publicada por el usuario 1bit-MONSTER para el runtime AMD Loom (entorno `loom-serve` orientado a GPUs AMD Strix Halo, arquitectura gfx1151). No es un modelo nuevo: es una variante de despliegue que reorganiza los pesos en un layout "mainline" y sustituye la recuantización Q8_0 de Unsloth por los expertos enrutados originales en MXFP8 (capas 20-23) y NVFP4 (capas 0-19), tal como los publicó Thinking Machines.

La relevancia de esta ficha es acotada: se trata de un artefacto de infraestructura para ejecutar Inkling-2-Mini con kernels nativos NVFP4/MXFP8 sobre hardware AMD, con decodificación especulativa mediante un drafter DSpark de profundidad 3. El repositorio de la ficha no contiene los pesos (tamaño 0.0 GB); el `model.json.lock` fija por revisión, tamaño y sha256 los ficheros externos necesarios (`unsloth/Inkling-2-Mini-GGUF` y el subconjunto MXFP8). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la referencia a "routed experts" y "MoE gate/up/down" en la model card; detalles completos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion usa chunks de 512 tokens y prefill de 16k, pero no se declara la ventana maxima) |
| Tipos de cuantizacion | NVFP4 (capas 0-19, expertos enrutados), MXFP8 (capas 20-23, expertos enrutados), Q4_K_XL (GGUF de Unsloth), Q8_0 (drafter DSpark) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta ademas a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (UD-Q4_K_XL y drafter Q8_0) mas subconjunto MXFP8; el repositorio de esta ficha no incluye pesos |
| Modelo base | unsloth/Inkling-2-Mini-GGUF (a su vez derivado de thinkingmachines/Inkling-2-Mini) |
| Runtime objetivo | AMD Loom / loom-serve sobre Strix Halo (gfx1151) |
| Decodificacion especulativa | Si, drafter DSpark `dspark-Inkling-2-Mini-Q8_0_Old.gguf`, profundidad de borrador 3 |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base; solo indica que Inkling-2-Mini es obra de Thinking Machines y que esta variante es una re-cuanticacion del layout principal. Lo que si documenta es la arquitectura de despliegue: un transformer con capas de mezcla de expertos (MoE) donde las capas 0-19 conservan los expertos enrutados en NVFP4 tal como los publico el autor original, y las capas 20-23 usan los expertos enrutados en MXFP8 byte a byte identicos a `thinkingmachines/Inkling-2-Mini`, evitando la recuantizacion Q8_0 de Unsloth. La decodificacion, el prefill y las operaciones gate/up/down del MoE se ejecutan sobre kernels nativos NVFP4/MXFP8 de Loom.

Como innovacion tecnica destacable, la card cita la decodificacion especulativa con un drafter DSpark de profundidad 3 y un mecanismo de arbitraje frente a CPU ("CPU arbiter") sobre un GGUF de pesos equivalentes. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en modo solo texto (la propia card indica "This card is text-only").
- Razonamiento y generacion autoregresiva con decodificacion especulativa (drafter DSpark, profundidad 3).
- Ejecucion de capas MoE con kernels nativos NVFP4 y MXFP8 sobre AMD Loom.
- Prefill de hasta 16k tokens verificado en las pruebas de rendimiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del repositorio esta vacio).
- Capacidades de vision o audio: no disponibles; la card declara explicitamente que es solo texto.

## Casos de uso

- Despliegue local en AMD Strix Halo (gfx1151): el modelo esta empaquetado especificamente para `loom-serve` con kernels NVFP4/MXFP8, por lo que su caso principal es ejecutar Inkling-2-Mini en equipos con esa APU y obtener unos 90 tok/s de decodificacion y unos 2.085 tok/s de prefill a 16k, segun las cifras de la card.
- Evaluacion de cuantizacion en pipelines de investigacion: permite comparar el efecto de sustituir Q8_0 por MXFP8 en las capas 20-23 midiendo KLD frente a la referencia HF (0,004583 ± 0,000189) y coincidencia top-1 (97,99 ± 0,22 %), con un script reproducible via `llama-perplexity --kl-divergence`.
- Servicio de inferencia con decodificacion especulativa: el drafter DSpark de profundidad 3 permite reducir la latencia de decodificacion en cargas interactivas, util en asistentes de chat o generacion en tiempo real sobre hardware AMD.
- Inferencia de contexto medio (hasta 16k tokens): el prefill medido a 16k lo hace apto para resumen de documentos, analisis de conversaciones largas o extraccion de informacion de ficheros de tamano medio en entornos locales.
- Reproducibilidad y auditoria de artefactos: el `model.json.lock` que fija revision, tamano y sha256 de los tres ficheros externos, junto con `PROVENANCE.json`, permite verificar integridad en despliegues regulados o en cadenas de suministro de modelos.
- Integracion en pipelines de CI para validacion de cuantizaciones: las pruebas de "near-tie rule 8/8" y "known answers 6/6" descritas en la card sirven como suite de regresion al actualizar el runtime Loom o los pesos base.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento y fidelidad de cuantizacion, no de benchmarks academicos (MMLU, HumanEval, GSM8K no aparecen).

| Metrica | Valor |
|---|---|
| Decodificacion (Strix Halo, gfx1151, hrx-loom 0.3.0) | 90,7-91,1 tok/s |
| Prefill a 16k | 2.085-2.094 tok/s |
| KLD medio vs referencia HF | 0,004583 ± 0,000189 |
| Coincidencia top-1 vs referencia HF | 97,99 ± 0,22 % |
| Near-tie rule | 8/8 |
| Known answers | 6/6 |
| Referencia de comparacion (re-card mainline) | KLD 0,004571 / top-1 98,02 % |

La medicion de KLD se hizo con `llama-perplexity --kl-divergence-base ref-mini-f32factors-512x16.kld --kl-divergence -c 512 -b 2048 -t 12` sobre CPU x86-64, con 16 chunks de 512 tokens (4.080 posiciones puntuadas) y el vocabulario completo de 200.058 tokens.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; depende del GGUF UD-Q4_K_XL y del drafter Q8_0, cuyos tamanos no se detallan.
- GPU recomendadas: AMD Strix Halo (gfx1151) es el objetivo declarado y el unico hardware con cifras verificadas; no hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU consumer: no confirmada fuera de Strix Halo; el runtime Loom y los kernels NVFP4/MXFP8 son especificos de AMD.
- Opciones de despliegue: `loom-serve` (runtime Loom, version hrx-loom 0.3.0 en las pruebas); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante, aunque la evaluacion de KLD usa `llama-perplexity` sobre GGUF equivalentes.
- Latencia y throughput: decodificacion 90,7-91,1 tok/s y prefill 2.085-2.094 tok/s a 16k en Strix Halo con hrx-loom 0.3.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-loom-NVFP4-MXFP8 (esta ficha) | no disponible | no disponible | KLD 0,004583; 90,7-91,1 tok/s dec. en Strix Halo | Apache-2.0 | Solo metadatos; pesos externos via lock |
| Inkling-2-Mini-loom (re-card mainline, `afcb64b0`) | no disponible | no disponible | KLD 0,004571; top-1 98,02 % | Apache-2.0 | Hugging Face (1bit-MONSTER) |
| unsloth/Inkling-2-Mini-GGUF (`8078d149`) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (Unsloth); usa Q8_0 en expertos |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | referencia HF para KLD | Apache-2.0 | Hugging Face (Thinking Machines) |

## Limitaciones y advertencias

- El repositorio de esta ficha no contiene pesos (tamano 0.0 GB); es un artefacto de configuracion y kernels que depende de ficheros externos fijados por `model.json.lock`.
- La evaluacion de calidad se hizo sobre GGUF de pesos equivalentes (capas 20-23 en BF16), no directamente sobre el runtime NVFP4/MXFP8 completo; la propia card lo explicita.
- Modelo solo texto: no hay soporte de vision ni audio.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la card; aplican los del modelo base de Thinking Machines.
- Restricciones de uso: ademas de Apache-2.0, el uso esta sujeto a la Model Acceptable Use Policy de Thinking Machines.
- Dependencia fuerte de hardware y runtime: los kernels NVFP4/MXFP8 y `loom-serve` estan orientados a AMD Strix Halo (gfx1151); en otras plataformas no hay garantia de funcionamiento.
- El nombre del drafter incluye "Old" (`dspark-Inkling-2-Mini-Q8_0_Old.gguf`), lo que sugiere que puede existir una version mas reciente no referenciada.
- Cero descargas y cero likes en el momento de la consulta: artefacto muy reciente y sin validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom-NVFP4-MXFP8
- Re-card mainline: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- Expertos MXFP8: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-MXFP8-experts
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Modelo original (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Issue de gate (engine#3158): https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7216723223
- Tabla completa de brazos (engine#3333): https://github.com/1bit-MONSTER/engine/issues/3333#issuecomment-7094765005 y https://github.com/1bit-MONSTER/engine/issues/3333#issuecomment-7097237085
