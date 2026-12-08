# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw es una cuantizacion GGUF del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen y adaptado al coreano por el autor karwin7664. La cuantizacion emplea el esquema FITQ-128 (FITQ_T3P5 para proyecciones gate/up/down, Q8_0 para proyecciones densas y BF16 para routers), sin necesidad de matriz de calibracion (zero-imatrix), y esta disenada especificamente para el motor de inferencia VoltaXceed sobre GPUs Volta (V100).

El modelo base declara 56.376.690.560 parametros totales en safetensors, con una arquitectura de 40 capas, dimension oculta 2048, 256 expertos enrutados de los cuales 8 estan activos mas 1 experto compartido, y dimension de feed-forward de 512. La variante incorpora un drafter MTP oficial embebido (actualizacion del 7 de diciembre de 2026) y una adaptacion LoRA coreana que reduce la fuga de tokens extranjeros en un factor de 87,7x.

Su relevancia practica reside en que permite ejecutar un MoE de gran tamano en hardware Volta de gama alta (1x V100-32GB o 2-4x V100-16GB) con un nucleo de 18,50 GB en GPU mas 11,52 GB de shard PLE residente en RAM del host, manteniendo una divergencia KL media de 0,12514 frente a la referencia Q8_0 del mismo autor. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, H=2048, 256 expertos enrutados / 8 activos + 1 compartido, d.ff=512) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 8 expertos enrutados + 1 compartido (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible (la model card menciona KV f16 a 128K para el tier 4.5bpw, no para este) |
| Tipos de cuantizacion | FITQ-128: FITQ_T3P5 en gate/up/down, Q8_0 en proyecciones densas, BF16 en routers, IQ4_NL en expertos del drafter MTP |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards: 00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, dimension oculta 2048 y 256 expertos enrutados de los que se activan 8 por token, mas un experto compartido, con dimension de feed-forward de 512 por experto. La cuantizacion FITQ-128 se aplica sin matriz de importancia (zero-imatrix), combinando tipos FITQ_T3P5 para las proyecciones gate, up y down, Q8_0 para las proyecciones densas y BF16 para los routers, que alcanzan un SQNR de 19,19 dB. El resultado ocupa 18,50 GB de nucleo en GPU.

La adaptacion al coreano se implementa mediante una LoRA (KO-LoRA con m=0,15) integrada en las proyecciones densas Q8_0, que reduce la probabilidad de fuga de tokens extranjeros de 1,9206% a 0,0219% (factor 87,7x). Se incluye ademas el drafter MTP oficial de la actualizacion del 7 de diciembre de 2026 (capa blk.40, Q8_0 densa + IQ4_NL en expertos) con un vocabulario de borrador de 64K que preserva Hangul, lo que habilita decodificacion especulativa sin GPUs adicionales. Opcionalmente puede combinarse con el drafter auxiliar DMTP-v3 (770 MiB, taps attn_mix en L20/24/28/32/36) en una V100 auxiliar. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional en coreano, ingles y chino.
- Razonamiento multi-turno y conversacion (pipeline text-generation, tag conversational).
- Decodificacion especulativa nativa mediante drafter MTP embebido y, opcionalmente, drafter auxiliar DMTP-v3.
- Guardia de idioma configurable (--lang-guard auto) que evita fugas de tokens CJK en respuestas coreanas (0/15 en el conjunto komix15) sin bloquear peticiones legitimas en chino o japones.
- Soporte de salidas estructuradas JSON y GBNF.
- Compatibilidad con endpoints estilo OpenAI y Ollama a traves del servidor HTTP de VoltaXceed.
- Capacidad de ejecucion distribuida con paralelismo tensor/expert (tp_ep) en configuraciones de 2 o 4 GPUs.

## Casos de uso

- Atencion al cliente en coreano: el modelo mantiene conversaciones multi-turno con la guardia de idioma activa, lo que evita respuestas contaminadas con caracteres chinos o japoneses en produccion, un fallo frecuente en modelos multilingues.
- Asistentes conversacionales bilingues coreano-ingles: la LoRA coreana y el vocabulario de borrador con Hangul permiten alternar idiomas sin degradar la fluidez ni la coherencia.
- Despliegue en infraestructura Volta heredada: organizaciones con V100 en sus racks pueden servir un MoE de 56B con 18,50 GB de nucleo en GPU mas 11,52 GB en RAM del host, sin necesidad de adquirir Ampere o Hopper.
- Generacion de codigo y salidas estructuradas: el soporte de JSON y GBNF permite integrar el modelo en pipelines que requieren respuestas parseables, con decodificacion especulativa para reducir latencia.
- Servicio de inferencia compatible con OpenAI: el servidor vx serve expone una API HTTP que puede sustituir a endpoints comerciales en aplicaciones existentes sin reescribir el cliente.
- Aceleracion con drafter auxiliar: en entornos con una V100 adicional, el drafter DMTP-v3 acelera la generacion en configuraciones 4+1, util para cargas de trabajo de alto throughput.
- Procesamiento de documentacion tecnica en coreano e ingles: el modelo puede resumir y transformar textos con contexto multi-turno, aprovechando la fidelidad de la cuantizacion 3.7bpw (KL media 0,12514 frente a Q8_0).

## Benchmarks y rendimiento

Los datos publicados por el autor miden la divergencia frente a la referencia VX-Qwen4-35B-A3B-KO-Q8_0, no benchmarks academicos estandar.

| Metrica (vs KO-Q8_0) | Valor |
|---|---|
| KL media (N=27 prompts, n_pos=4.946) | 0,12514 (IC 95%: 0,1105-0,1400) |
| KL mediana | 0,02938 |
| KL p95 | 0,50508 |
| Coincidencia argmax | 88,52% (4.378/4.946) |
| Tamano de nucleo en GPU | 18,50 GB |
| Shard PLE en RAM del host | 11,52 GB |

Comparativa dentro de la escalera FITQ-128 del mismo autor:

| Tier | Nucleo (GB) | KL media | KL mediana | Argmax |
|---|---:|---:|---:|---:|
| 2.2bpw | 12,46 | 0,51530 | 0,20507 | 74,20% |
| 2.8bpw | 15,15 | 0,28141 | 0,08513 | 81,58% |
| 3.4bpw | 17,16 | 0,17944 | 0,04414 | 85,83% |
| 3.7bpw (este) | 18,50 | 0,12514 | 0,02938 | 88,52% |
| 4.2bpw | 20,52 | 0,08303 | 0,01742 | 90,50% |
| 4.5bpw | 21,86 | 0,07574 | 0,01422 | 90,17% |
| 5.1bpw | 24,54 | 0,04593 | 0,00822 | 92,82% |
| Q8_0 (referencia) | 38,13 | 0,00000 | 0,00000 | 100% |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,50 GB de nucleo en GPU mas 11,52 GB de RAM del host para el shard PLE IQ4_NL.
- GPU recomendadas: 1x V100-32GB, 2x V100-16GB o 4x V100-16GB (configuracion verificada con 0 misses).
- Cabe en GPU de consumo: no disponible; el motor VoltaXceed esta orientado a Volta y no se documenta soporte para RTX.
- Opciones de despliegue: VoltaXceed (requiere PR #7 / PR #8+, tipos de tensor GGUF nativos FITQ_T2..FITQ_T5, IDs 58-63). Para una variante compatible con llama.cpp en 8 bits de precision completa, el autor remite a VX-Qwen4-35B-A3B-KO-Q8_0.
- Aceleracion opcional: drafter auxiliar DMTP-v3 (770 MiB) en una V100 adicional con VX_DFLASH2_DEVICE.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw (este) | 56,38B totales (MoE, 8+1 activos) | no disponible | GGUF FITQ-128 3.7bpw | Apache-2.0 | Hugging Face, motor VoltaXceed |
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | 56,38B totales (MoE) | 128K f16 KV (segun model card) | GGUF FITQ-128 4.5bpw | Apache-2.0 | Hugging Face |
| VX-Qwen4-35B-A3B-KO-Q8_0 | 56,38B totales (MoE) | no disponible | GGUF Q8_0 (38,13 GB) | Apache-2.0 | Hugging Face, compatible con llama.cpp |
| Qwen/Qwen4-35B-A3B (base) | 56,38B totales (MoE) | no disponible | safetensors | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks academicos para comparar el rendimiento frente a modelos de otras familias; la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto a Q8_0: KL media de 0,12514 y coincidencia argmax del 88,52%, por lo que aproximadamente 1 de cada 9 tokens no coincide con la referencia de mayor precision.
- El modelo esta optimizado para coreano, ingles y chino; el rendimiento en otros idiomas no esta documentado y la guardia de idioma puede rechazar peticiones legitimas si se configura de forma agresiva.
- Requiere el motor VoltaXceed con soporte de tipos de tensor FITQ propietarios; no es directamente compatible con llama.cpp estandar.
- El shard PLE de 11,52 GB debe residir en RAM del host, lo que anade latencia dependiente del ancho de banda de PCIe.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de factualidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la estabilidad del motor VoltaXceed.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Variante Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Tier 2.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw
- Tier 2.8bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw
- Tier 3.4bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw
- Tier 4.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw
- Tier 4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw
