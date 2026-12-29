# hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP

## Resumen

`hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP` es una cuantizacion empaquetada del modelo `mistralai/Ministral-3-14B-Instruct-2512-BF16` (un decoder de texto de 14.000 millones de parametros de Mistral AI) preparada por el autor hletrd para ejecutarse en NPUs Tenstorrent Tensix (arquitecturas Wormhole y Blackhole) mediante las pilas `tt-metal`, `ttnn` y `tt-forge`. El objetivo es doble: reducir el peso del modelo en disco y en memoria mediante aritmetica de coma flotante por bloques (`bfloat4_b` y `bfloat8_b`) y adaptar el layout de los tensores al formato que esperan los nucleos Tensix.

La variante de este repositorio aplica cuantizacion BFP4 a las capas MLP, mantiene la atencion en `bfloat8_b` y el resto en BF16. El resultado son 10,593 GB de pesos empaquetados frente a los 23,5 GB del repositorio completo, con una divergencia media de 0,01849 en KL frente al modelo base BF16 medida sobre 12.104 posiciones de texto en ingles y coreano. Es relevante porque demuestra un camino de despliegue de un LLM de 14B en aceleradores no-GPU con consumo de 70-200 W y sin dependencia de CUDA.

El modelo hereda del base las capacidades conversacionales y multilingues en once idiomas, con licencia Apache 2.0, pero esta especializado en inferencia en hardware Tenstorrent, no en GPUs convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Ministral-3-14B-Instruct-2512) |
| Parametros totales | 14B (segun denominacion del modelo base; sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP) y `bfloat8_b` (atencion), resto en BF16 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (`text-bfp4-packed/`, `text-bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Mistral AI, destilado/ajustado para instrucciones (etiqueta `Instruct`, version 2512). Sobre el no se ha realizado ningun reentrenamiento en este repositorio: la intervencion del autor es exclusivamente de post-entrenamiento y empaquetado, aplicando cuantizacion GPTQ de coma flotante por bloques (block floating point) a los pesos y reordenandolos al layout que requieren los nucleos Tensix de Tenstorrent.

La variante BFP4-MLP usa `bfloat4_b` en las capas MLP y `bfloat8_b` en la atencion, manteniendo el resto del modelo en BF16. El repo proporciona tambien una variante BFP8 completa (`text-bfp8-packed/`, 15,627 GB) con una fidelidad mucho mayor (KL 0,00046 frente a 0,01849 en BFP4), a cambio de mayor huella de memoria. La fidelidad se midio frente a la referencia FP32 en decodificacion greedy: ambas variantes coinciden con la referencia en 32/32 pasos greedy en Blackhole.

## Capacidades

- Generacion de texto conversacional en once idiomas (en, fr, es, de, it, pt, nl, zh, ja, ko, ar).
- Razonamiento y respuesta a instrucciones en formato chat (template heredado de Ministral-3-Instruct).
- Inferencia sobre hardware Tenstorrent Wormhole y Blackhole mediante `tensix-runner` (v0.4.0 o superior).
- Decodificacion trazada (traced decode) con soporte de tensor-parallel TP4 sobre fabric bidireccional `FABRIC_1D_RING`.
- Compatibilidad con formato safe tensors y desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` (utilidad `tensix-bfp-gptq`).
- Capacidades adicionales del base (tool calling, vision, thinking mode) no estan verificadas en esta ficha.

## Casos de uso

- Inferencia en NPUs Tenstorrent en lugar de GPU: el modelo esta pensado para ejecutarse en Blackhole (TT-QuietBox 2) o Wormhole con `tensix-runner`; un chip p300c mueve 23,32 tok/s en BFP4 con 74,8 W, lo que permite desplegar un LLM de 14B en entornos sin acceso a CUDA.
- Servicio de chat multilingue de bajo consumo: al soportar once idiomas y consumir 70-75 W en un solo chip, es adecuado para endpoints de generacion de texto en laboratorios, prototipos o edge nodes donde el limite termico o electrico es restrictivo.
- Validacion de cuantizacion BFP4 en workloads reales: la variante BFP4-MLP sirve de referencia para medir el impacto de `bfloat4_b` en MLP sobre calidad con KL 0,01849 frente al base, frente al KL 0,00046 de la variante BFP8.
- Despliegue con escalado por chips: TP2 y TP4 mediante `FABRIC_1D_RING` permiten pasar de 23 a 28,9 tok/s en BFP4 a costa de 74,8 -> 200,6 W, util para ajustar el compromiso rendimiento/energia por servidor.
- Investigacion sobre sistemas de LLM en hardware no-GPU: el repositorio expone los pesos empaquetados y las utilidades de unpack, lo que permite estudiar los efectos del BFP en atencion y MLP sin reentrenar.
- Demo de inferencia reproducible: el flujo `hf download ... && tensix-runner run ...` con prompt "What is the capital of France?" sirve como smoke test para validar instalacion de `tt-metal`, `ttnn` y drivers en nuevas maquinas.
- Integracion en pipelines de generacion de texto para analisis de documentos multilingues en regimen batch-1, donde la tasa de 25-29 tok/s de TP4-2 es suficiente para indexing offline.

## Benchmarks y rendimiento

La informacion disponible proporciona datos de velocidad y potencia sobre Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decodificacion trazada simple, MTP desactivado, `ttnn 0.83.0`, `tensix-runner` a fecha 2026-12-19), asi que la tabla siguiente recoge esos valores y los de fidelidad KL:

| Configuracion | Chips | pp512 (tok/s) | tg128 d=0 | tg128 d=4096 | Sostenido | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| text-bfp8-packed | 1 | 3.173,27 | 20,77 | 19,78 | 20,66 | 70,6 | 3,420 |
| text-bfp8-packed | 2 | 3.929,34 | 25,03 | 23,65 | 24,90 | 120,2 | 4,826 |
| text-bfp8-packed | 4 | 4.211,81 | 28,72 | 26,89 | 28,55 | 203,3 | 7,123 |
| text-bfp4-packed | 1 | 3.179,01 | 23,32 | 22,07 | 23,23 | 74,8 | 3,222 |
| text-bfp4-packed | 2 | 3.955,53 | 25,42 | 24,00 | 25,27 | 117,9 | 4,665 |
| text-bfp4-packed | 4 | 4.238,19 | 28,86 | 27,01 | 28,67 | 200,6 | 6,997 |

| Metrica | text-bfp4-packed | text-bfp8-packed |
|---|---:|---:|
| Tamano empaquetado (GB) | 10,593 | 15,627 |
| Mean KL frente a BF16 | 0,01849 | 0,00046 |
| Posiciones evaluadas | 12.104 (WikiText-2 test + Wikipedia KO, chat template) | 12.104 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otras tareas de evaluacion de calidad en la informacion disponible. Todos los numeros de velocidad corresponden a Blackhole, no a GPU convencional.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c con TDP 180 W y Wormhole); no esta enfocado a GPUs convencionales.
- Huella de memoria: los pesos BFP4 ocupan 10,593 GB empaquetados y los BFP8 15,627 GB, mas el overhead de kernels y activaciones de `tensix-runner`.
- Configuracion probada: 1, 2 y 4 chips Blackhole p300c en TT-QuietBox 2 (TP1 a TP4 con `FABRIC_1D_RING`).
- Software: `tensix-runner` >= v0.4.0, `ttnn 0.83.0`, `tt-metal`, `tt-forge`; el primer arranque compila kernels y tarda mas.
- Utilidades: `tensix-bfp-gptq` para desempaquetar a BF16 con `python -m tensix_bfp.packed unpack`.
- Latencia y throughput: ver tabla de benchmarks; en un chip se alcanzan 20-23 tok/s de generacion y 3,2 ktok/s de prefill; escalado a 4 chips pasa a 28,7-28,9 tok/s.
- Encaje en GPU de consumo: no aplicable; el modelo no se distribuye en GGUF ni en formato para llama.cpp, Ollama, vLLM o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato objetivo | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| hletrd BFP4-MLP (este) | 14B | No disponible | Tensix empaquetado + BF16/GGUF tras unpack | Apache 2.0 | Hugging Face (21 descargas) |
| Xylolabs text-BFP8 / BFP4 (referencia upstream) | 14B | No disponible | Tensix empaquetado | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | No disponible | BF16 safetensors | Apache 2.0 | Hugging Face |
| Modelos 14B en GGUF (por ejemplo Mistral 7B/13B o Qwen 14B) | 7-14B | 32k-128k tipicamente | GGUF | Apache 2.0 / otras | llama.cpp, Ollama, vLLM |

La comparativa directa con modelos de la misma familia o de otros fabricantes no esta documentada en la informacion disponible; el repositorio solo se compara contra las dos variantes propias (BFP4 y BFP8) y la referencia FP32.

## Limitaciones y advertencias

- Es un modelo empaquetado para Tenstorrent Tensix; no se puede cargar en vLLM, llama.cpp, Ollama o TGI sin desempaquetar a BF16 (`python -m tensix_bfp.packed unpack`).
- La variante BFP4-MLP degrada notablemente la fidelidad (Mean KL 0,01849 frente a 0,00046 en BFP8); un uso con requisitos estrictos de calidad deberia preferir BFP8 o el base BF16.
- La cuantizacion es de post-entrenamiento: no hay calibracion adicional sobre tareas especificas, por lo que el error se distribuye de forma uniforme y puede impactar mas en razonamiento o codigo.
- La model card hereda del base la restriccion: "You must not use this model in a manner that infringes, misappropriates, or otherwise violates any third party's rights, including intellectual property rights."
- Es un proyecto comunitario independiente no afiliado a Tenstorrent; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar `NOTICE` y avisos de cambios.
- No hay datos publicados de contexto maximo, ni de comportamiento en contextos muy largos, en la informacion disponible.
- Advertencias propias de un LLM: sesgos del dataset de Mistral, riesgo de alucinacion en generacion abierta, y rendimiento desigual en idiomas distintos de en/fr/es.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio upstream de referencia: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
- Guia de Model Zoo: https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): no se ha proporcionado URL directa
