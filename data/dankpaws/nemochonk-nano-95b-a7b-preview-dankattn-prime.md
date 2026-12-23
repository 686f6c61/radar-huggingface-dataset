# Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn-Prime

## Resumen

NemoChonk-Nano-95B-A7B-Preview DankAttn Prime es un empaquetado cuantizado del modelo multimodal Mistral x NVIDIA NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario Dankpaws. Se trata de una arquitectura Mixture of Experts (MoE) de 95.000 millones de parametros totales con unos 7.000 millones activos por token, orientada a tareas de image-text-to-text y disenada para ejecutarse en Apple Silicon con el motor DankAttn sobre Metal 4.

El pack Prime v2 ocupa 68,32 GB repartidos en 17 shards (5,75 bits por peso nominales) y combina cuantizacion nativa MXFP4 para los expertos enrutados, MXFP8 para proyecciones densas y W8A16 simetrico con grupo 64 para las proyecciones Gated DeltaProduct, el LM head de 262.144 tokens y las proyecciones latentes del trunk MoE. Incluye ademas un drafter MTP de profundidad 3 para decodificacion especulativa y un encoder de vision Pixtral.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 95B en un Mac de 96 GB de memoria unificada con velocidades de decodificacion superiores a 120 tok/s en modo autoregresivo y mas de 210 tok/s con decodificacion especulativa, manteniendo una perplejidad WikiText-2 muy proxima a la referencia FP32 (+0,0012).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bloques Gated DeltaProduct (GDP), atencion DSA y drafter MTP; encoder de vision Pixtral |
| Parametros totales | 95B (segun nomenclatura del modelo base) |
| Parametros activos | 7B (segun nomenclatura A7B del modelo base) |
| Longitud de contexto | no disponible (los benchmarks usan CAP=8192 y shortlist de 32k/64k para especulacion) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (densas, DSA, shared-expert, MTP), W8A16 simetrico grupo 64 (GDP, LM head, latentes MoE) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Shards binarios propietarios del motor DankAttn (pack-00 a pack-14, pack-mtp-00, pack-vision-00) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 bloques de decoder, 512 expertos enrutados con top-10 por token, y proyecciones Gated DeltaProduct (96 en total repartidas en 32 bloques) que sustituyen parte del mecanismo de atencion. Incorpora atencion DSA, expertos compartidos y un drafter MTP (Multi-Token Prediction) de profundidad 3 para decodificacion especulativa. El encoder de vision es Pixtral con su patch merger correspondiente.

El pack Prime v2 aplica cuantizacion mixta: MXFP4 nativo con grupo 32 y escalas UE8M0 para los expertos enrutados; MXFP8 nativo con grupo 32 para proyecciones densas, DSA, shared-expert y MTP; y W8A16 simetrico con grupo 64 y escalas FP16 para las 96 proyecciones GDP, el LM head de 262.144 tokens y las 56 proyecciones latentes del trunk MoE (28 pares down_proj/up_proj). La decodificacion autoregresiva, la verificacion especulativa, el drafting MTP compartido y el prefill Metal 4 `128x64` matmul2d leen los mismos tensores W8A16 sin copias FP16 duplicadas. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) mediante el encoder Pixtral.
- Procesamiento de imagenes junto con texto en la misma conversacion.
- Decodificacion especulativa con drafter MTP de profundidad 3, con shortlist indexado de 32k o 64k tokens.
- Ejecucion en Apple Silicon con Metal 4 mediante el motor DankAttn.
- Capacidades de codigo, matematicas y razonamiento evaluadas en los benchmarks del autor (workloads `raw_code`, `chat_primes`, coding/math/reasoning).
- Soporte multilingue: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el modelo base es de tipo instructivo.

## Casos de uso

- Inferencia local multimodal en Mac de 96 GB o mas: el pack permite ejecutar un MoE de 95B con vision en un unico equipo Apple Silicon, con 123,87 tok/s en decodificacion autoregresiva y 212,15 tok/s con especulacion, adecuado para prototipado y demos sin GPU dedicada.
- Analisis de documentos con imagenes: al combinar el encoder Pixtral con el decoder MoE, el modelo puede procesar capturas, diagramas o paginas escaneadas junto a texto en una misma conversacion.
- Generacion de codigo asistida con baja latencia: los workloads `raw_code` y `coding` alcanzan 123,87 y 147,87 tok/s respectivamente, lo que lo hace viable para asistentes de programacion interactivos en local.
- Razonamiento matematico en entornos aislados: el workload `math` rinde 156,44 tok/s con especulacion activada, util para entornos sin conexion donde no se pueden usar APIs externas.
- Servicio multi-stream en estacion de trabajo: el benchmark de dos streams agregados reporta 142,20 tok/s, lo que permite atender dos conversaciones concurrentes en un mismo Mac.
- Evaluacion de tecnicas de cuantizacion: el pack incluye datos de perplejidad WikiText-2 frente a FP32 (7,8882 vs 7,8871) y verificaciones bit-exact de paridad especulativa (440/440), lo que lo convierte en una referencia para estudiar el impacto de MXFP4/MXFP8/W8A16 en modelos MoE.
- Despliegue de bajo consumo energetico: al ejecutarse sobre memoria unificada de Apple Silicon sin GPU dedicada, es adecuado para entornos con restricciones de espacio o consumo.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento (throughput) y calidad de cuantizacion, no de benchmarks academicos tipo MMLU o HumanEval.

Rendimiento en Apple M5 Ultra (96 GB, OVERLAP=1, mediana de 3 ejecuciones de 128 tokens, CAP=8192):

| Workload | Prime v1 | Prime v2 | Ganancia |
|---|---:|---:|---:|
| Decodificacion AR (`raw_code`) | 112,16 tok/s | 123,87 tok/s | +10,4% |
| Decodificacion especulativa (`chat_primes`, d4, shortlist 32k) | 193,77 tok/s | 212,15 tok/s | +9,5% |
| Decodificacion especulativa (`chat_primes`, d4, shortlist 64k) | 193,77 tok/s | 208,51 tok/s | +7,6% |
| Memoria wired estimada (CAP=8192) | 68,61 GiB | 67,51 GiB | -1,10 GiB |

Baseline NC1 overnight (2.305 peticiones, 0 errores, 440/440 comprobaciones de paridad especulativa bit-exact):

| Workload | Prime v1 | Day-0 | Ganancia |
|---|---:|---:|---:|
| Decodificacion mediana con especulacion | 147,58 tok/s | 121,39 tok/s | +21,6% |
| Decodificacion mediana sin especulacion (AR) | 106,39 tok/s | 92,87 tok/s | +14,6% |
| Coding / Math / Reasoning (spec on) | 147,87 / 156,44 / 154,24 tok/s | no disponible | +23,1% a +24,1% |
| Tokens por ronda de verificacion | 2,02 | 1,98 | no disponible |
| Agregado de dos streams | 142,20 tok/s | 115,57 tok/s | +23,0% |

Calidad WikiText-2 (12.288 tokens, 24 secuencias de 512 con Tekken v15, referencia FP32 PPL 7,8871):

| Slice | Pack | FP32 PPL | Pack PPL | Top-1 | Mean KL | EAR |
|---|---|---:|---:|---:|---:|---:|
| all | Prime v2 | 7,8871 | 7,8882 | 95,56% | 0,00936 | 96,25% |
| all | Prime v1 | 7,8871 | 7,8892 | 95,51% | 0,00911 | 96,31% |
| all | Day-0 BF16 | 7,8871 | 7,8977 | 95,48% | 0,00895 | no disponible |
| pf256 | Prime v2 | 6,2258 | 6,2302 | 95,85% | 0,00886 | 96,48% |
| pf256 | Prime v1 | 6,2258 | 6,2130 | 96,09% | 0,00830 | 96,55% |
| pf256 | Day-0 BF16 | 6,2258 | 6,2151 | no disponible | 0,00848 | 96,54% |

## Requisitos de hardware

- Memoria unificada: 96 GB o mas en Apple Silicon (requisito indicado en la model card). El pack ocupa 68,32 GB en disco y aproximadamente 67,51 GiB de memoria wired con CAP=8192.
- GPU recomendadas: Apple M5 Ultra con soporte Metal 4. No hay datos de ejecucion en GPUs NVIDIA o AMD.
- GPU consumer: no aplica; el motor DankAttn esta disenado para Apple Silicon con Metal 4, no para GPUs consumer convencionales.
- Opciones de despliegue: exclusivamente el motor DankAttn (libreria `dankattn`), que requiere compilacion con los PRs #95-#97 para Prime v2. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 123,87 tok/s en decodificacion autoregresiva, 212,15 tok/s con especulacion (shortlist 32k) y 208,51 tok/s (shortlist 64k) en M5 Ultra de 96 GB.
- La actualizacion de Prime v1 a Prime v2 se puede hacer localmente en unos 90 segundos con `server/nemochonk_pack.py`, sin redescargar el pack completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview DankAttn Prime v2 | 95B totales / 7B activos | no disponible | 123,87 tok/s AR, 212,15 tok/s spec (M5 Ultra) | mistral-5-ecosystem-open-weight-license | Hugging Face (Dankpaws) |
| NemoChonk-Nano-95B-A7B-Preview DankAttn Prime v1 | 95B / 7B activos | no disponible | 112,16 tok/s AR, 193,77 tok/s spec | mistral-5-ecosystem-open-weight-license | Hugging Face (Dankpaws) |
| NemoChonk-Nano-95B-A7B-Preview DankAttn Day-0 | 95B / 7B activos | no disponible | 121,39 tok/s mediana spec, 92,87 tok/s AR | mistral-5-ecosystem-open-weight-license | Hugging Face (Dankpaws) |
| NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95B / 7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |

No se dispone de datos de benchmarks academicos ni de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva del motor DankAttn y de Metal 4: no es ejecutable en GPUs NVIDIA, AMD ni en CPU convencional.
- Requiere 96 GB o mas de memoria unificada en Apple Silicon; no cabe en equipos con menos memoria.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones que deben revisarse antes de cualquier uso comercial; la model card no detalla los terminos.
- El pack es una cuantizacion: la perplejidad WikiText-2 aumenta ligeramente respecto a FP32 (7,8882 vs 7,8871) y el Top-1 baja al 95,56%, por lo que puede haber degradacion en tareas sensibles a la precision.
- Los benchmarks publicados son de rendimiento y calidad de cuantizacion, no de capacidades academicas; no hay datos de MMLU, HumanEval, GSM8K ni similares.
- No se dispone de informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni comportamiento en produccion.
- El modelo base esta etiquetado como "Preview", lo que sugiere que puede cambiar o ser reemplazado.
- La cuantizacion MXFP4 de los expertos enrutados puede afectar a tareas que requieran alta precision numerica.
- El uso de decodificacion especulativa con shortlist de 32k/64k implica un compromiso entre velocidad y verificacion completa del vocabulario.

## Enlaces

- Hugging Face: https://huggingface.co/Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn-Prime
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio DankAttn: https://github.com/Dankpaws/DankAttn
- PRs del motor DankAttn: https://github.com/Dankpaws/DankAttn/pull/95 , https://github.com/Dankpaws/DankAttn/pull/96 , https://github.com/Dankpaws/DankAttn/pull/97
- Benchmark Prime v1: https://bench.dankpaws.com/run/2026-12-18-nemochonk-nano-95b-a7b-prime-m5-ultra.html
- Pack Day-0 (deprecado): https://huggingface.co/Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn
