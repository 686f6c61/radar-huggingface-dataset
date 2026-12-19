# 1bit-MONSTER/lfm3-1.7b-loom

## Resumen

`1bit-MONSTER/lfm3-1.7b-loom` es un paquete de despliegue en formato Loom (`.loom` más un `model.json`) construido sobre el checkpoint GGUF sin modificar `LiquidAI/LFM3-1.7B-GGUF`, en su cuantización Q8_0. No es un modelo nuevo ni un fine-tune: el autor, 1bit-MONSTER, empaqueta el modelo base de LiquidAI para servirlo con `loom-serve` sobre GPU AMD (gfx1151, Ryzen AI Max+ 395 "Strix Halo") a través del runtime `hrx-loom` 0.3.0.

El interés del paquete es la selección de cuantización y las mediciones asociadas. El autor fija un criterio de "same top-1 token" del 95 % frente a la referencia BF16 y concluye que Q8_0 es la cuantización más pequeña que lo supera (97,13 ± 0,26 %), mientras que Q6_K (93,23 %), Q5_K_M (90,10 %) y Q4_K_M (82,62 %) quedan por debajo. El paquete ocupa 1,85 GB frente a los 3,47 GB del BF16 de referencia.

Además, la model card publica comparativas de rendimiento entre Loom y llama.cpp ROCm sobre el mismo GGUF y la misma máquina, con mejoras de entre el 20 % y el 68 % según la métrica. El modelo base es un Liquid Foundation Model de 1,7B parámetros con modo de razonamiento opcional (etiquetas think), licencia LFM 1.0 y uso orientado a inferencia local en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base LiquidAI LFM3-1.7B) |
| Parametros totales | 1,7 mil millones (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card reporta mediciones con prompts de hasta 32k tokens) |
| Tipos de cuantizacion | Q8_0 (paquete principal); en la escalera medida: BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiqueta `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json` para Loom) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura del modelo base más allá de su identificador (`LiquidAI/LFM3-1.7B-GGUF`) y del ejemplo `lfm2moe` citado en la metodología de benchmark, lo que sugiere una familia MoE en versiones previas, pero no se confirma para LFM3-1.7B. Tampoco hay datos sobre tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

Lo que sí documenta la model card es el proceso de cuantización y validación. Se tomó `LFM3-1.7B-BF16.gguf` (sha256 `39158a79…`, PPL 23,9835 ± 1,19802) como referencia de logits y se midió la divergencia KL y el porcentaje de coincidencia top-1 de cada cuantización con `llama-perplexity --kl-divergence` de un fork de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), con 16 ventanas de 512 tokens de wikitext-2-raw. La cuantización Q3_K_M se generó localmente con `llama-quantize` sin imatrix. El paquete Loom se generó en un Ryzen AI Max+ 395 con el flujo `loom-skills`.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional, desactivable con `chat_template_kwargs: {"enable_thinking": false}` (etiquetas think).
- Servido local en GPU AMD mediante `loom-serve` con backend `amdgpu://`.
- Soporte de prompts largos: la model card mide prefill y decode con contextos de hasta 32k tokens.
- Capacidades de codigo, matematicas, tool calling o agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos con GPU AMD Strix Halo: el paquete está pensado para ejecutarse con `loom-serve` sobre gfx1151 (Ryzen AI Max+ 395 / Radeon 8060S), ofreciendo decodificación de ~109 tok/s y prefill de ~7.150 tok/s en Q8_0 sin necesidad de GPU dedicada.
- Asistentes conversacionales de baja latencia en local: con 109 tok/s de decode en prompt corto y 108 tok/s tras un prompt de ~2k tokens, el modelo es adecuado para chat interactivo en tiempo real sin salir del equipo.
- Procesamiento de documentos largos: el prefill medido de ~7.146 tok/s a ~1,1k tokens y ~7.159 tok/s a ~2,2k tokens permite indexar o resumir documentos de varios miles de tokens con latencia de segundos.
- Despliegue con API compatible con OpenAI: el endpoint `/v1/chat/completions` permite sustituir llamadas a servicios en la nube por un servidor local en `127.0.0.1:8080` sin cambiar el código cliente.
- Evaluación de cuantizaciones para producción: la escalera de KLD y same top-1 publicada sirve como referencia para decidir entre Q8_0 (1,85 GB, 97,13 %) y cuantizaciones más agresivas cuando el presupuesto de memoria es limitado.
- Benchmarking de runtimes de inferencia: el paquete incluye mediciones reproducibles (loom-benchmark `perf.py`) que permiten comparar Loom frente a llama.cpp ROCm en la misma máquina y con el mismo GGUF.
- Modo razonamiento controlable: para tareas que no requieren cadena de pensamiento, desactivar `enable_thinking` reduce tokens generados y latencia percibida.

## Benchmarks y rendimiento

Calidad de cuantización frente a BF16 (llama-perplexity `--kl-divergence`, wikitext-2-raw, 16 ventanas × 512 tokens, CPU):

| Fichero | Tamano | KLD medio vs BF16 | Same top-1 |
|---|---|---|---|
| `LFM3-1.7B-BF16.gguf` (referencia) | 3,47 GB | 0,0000 | 100,00 % |
| `LFM3-1.7B-Q8_0.gguf` (este paquete) | 1,85 GB | 0,0028 | 97,13 ± 0,26 % |
| `LFM3-1.7B-Q6_K.gguf` | 1,43 GB | 0,0173 | 93,23 ± 0,39 % |
| `LFM3-1.7B-Q5_K_M.gguf` | 1,26 GB | 0,0369 | 90,10 ± 0,47 % |
| `LFM3-1.7B-Q4_K_M.gguf` | 1,10 GB | 0,1173 | 82,62 ± 0,59 % |
| `LFM3-1.7B-local-Q3_K_M.gguf` | no disponible | 0,3294 | 72,30 ± 0,70 % |

Rendimiento del paquete Q8_0 en Loom (Ryzen AI Max+ 395, gfx1151, 2026-12-18):

| Metrica | Valor |
|---|---|
| Decode tok/s (300 tokens, greedy) | 109,14 |
| Decode tok/s tras prompt de ~2k (256 tokens) | 107,97 |
| Prefill tok/s (~1,1k tokens) | 7.146,4 |
| Prefill tok/s (~2,2k tokens) | 7.159,1 |

Comparativa Loom vs llama.cpp ROCm (medida sobre el paquete Q4_K_M anterior, no re-medida en Q8_0):

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decode tok/s, prompt corto | 130,5 | 163,9 | +26 % |
| Decode tok/s, contexto 2k | 118,3 | 154,4 | +31 % |
| Decode tok/s, contexto 32k | 104,5 | 125,2 | +20 % |
| Prefill tok/s, documento 1k | 4.499,0 | 6.831,1 | +52 % |
| Prefill tok/s, documento 2k | 4.327,9 | 6.997,3 | +62 % |
| Prefill tok/s, documento 8k | 4.155,3 | 6.843,3 | +65 % |
| Prefill tok/s, documento 16k | 3.852,2 | 6.460,8 | +68 % |
| Prefill tok/s, documento 32k | 3.378,8 | 5.464,5 | +62 % |
| 4 streams, decode agregado | no disponible | no disponible | no disponible |
| Decodificacion especulativa | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~1,85 GB para el fichero Q8_0; el BF16 de referencia ocupa 3,47 GB. El paquete está orientado a memoria unificada de APU.
- Hardware objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, "Strix Halo"), con backend `amdgpu://` de `loom-serve`.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el paquete está construido y medido específicamente para AMD Loom.
- Cabe en GPU de consumo: sí en el entorno medido (APU con memoria unificada); no hay datos para GPUs NVIDIA consumer.
- Despliegue: `hrx-loom[hf]==0.3.0` (instalación con `pipx`), `loom-fetch` para descarga y `loom-serve` para servido. Opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este paquete; llama.cpp ROCm se usa solo como referencia de comparación.
- Latencia y throughput: 109,14 tok/s de decode y 7.146 tok/s de prefill en Q8_0 con `completion_spin_ns=4294967295` y `--pool_backing=fixed`. En Q4_K_M, Loom alcanza 163,9 tok/s de decode en prompt corto frente a 130,5 de llama.cpp.
- Ajustes recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/lfm3-1.7b-loom` (Q8_0) | 1,7B | no disponible (medido hasta 32k) | 97,13 % same top-1 vs BF16; 109 tok/s decode en Strix Halo | lfm1.0 | Paquete Loom para AMD |
| `LiquidAI/LFM3-1.7B-GGUF` (BF16) | 1,7B | no disponible | Referencia de logits, PPL 23,9835 | lfm1.0 | GGUF genérico |
| `LFM3-1.7B-Q4_K_M.gguf` (paquete anterior) | 1,7B | no disponible | 82,62 % same top-1; 163,9 tok/s decode en Loom | lfm1.0 | Paquete Loom anterior |
| Modelos de ~1,7B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es interna a la familia LFM3-1.7B: el paquete Q8_0 sacrifica velocidad frente a Q4_K_M (109 vs 163,9 tok/s de decode) a cambio de una fidelidad de logits muy superior (97,13 % vs 82,62 % de same top-1).

## Limitaciones y advertencias

- No es un modelo nuevo: es un empaquetado de despliegue de `LiquidAI/LFM3-1.7B-GGUF`; cualquier limitación del modelo base aplica íntegramente.
- La comparativa de rendimiento Loom vs llama.cpp se midió sobre el paquete Q4_K_M anterior y no se ha re-medido en Q8_0; los valores de Q8_0 solo cubren Loom.
- Las mediciones son de una única sesión (mediana de 1 sesión) y en una máquina concreta (Ryzen AI Max+ 395); no hay datos de reproducibilidad en otros equipos.
- Los argumentos del servidor llama.cpp ROCm no están registrados, lo que limita la reproducibilidad exacta de la comparativa.
- La decodificación especulativa no está disponible: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo.
- La licencia LFM 1.0 puede imponer restricciones al uso comercial; debe revisarse el texto completo antes de desplegar en producción.
- Idiomas soportados, sesgos y riesgo de alucinación no están documentados en la información proporcionada.
- El paquete está orientado a AMD Loom (gfx1151); no hay soporte documentado para CUDA ni para otros runtimes.
- El modo de espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU, lo que puede afectar a despliegues con otros procesos en la misma máquina.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/lfm3-1.7b-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
