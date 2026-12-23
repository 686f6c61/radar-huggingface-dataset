# 1bit-MONSTER/lfm3-1.7b-loom

## Resumen

LFM3-1.7B Loom es un paquete de despliegue en formato Loom (`.loom` + `model.json`) generado por el usuario 1bit-MONSTER a partir del checkpoint GGUF oficial `LiquidAI/LFM3-1.7B-Q8_0.gguf` de LiquidAI. No es un modelo nuevo ni un fine-tuning: es una redistribución empaquetada para el runtime `loom-serve`, orientada a ejecución local en hardware AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) mediante ROCm.

Su relevancia es de infraestructura más que de modelado. El autor publica una escalera de cuantizaciones medida con `llama-perplexity --kl-divergence` frente al BF16 de referencia y fija un criterio explícito de selección: la cuantización más pequeña que supera el 95 % de coincidencia en top-1. Con ese criterio, Q8_0 (97,13 ± 0,26 %) es la elegida, mientras que Q6_K (93,23 %), Q5_K_M (90,10 %) y Q4_K_M (82,62 %) quedan por debajo del umbral.

El paquete incluye además mediciones de rendimiento comparando `loom-serve` con llama.cpp ROCm sobre el mismo GGUF y la misma máquina, con márgenes de entre +20 % y +68 % en decodificación y prefill según longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base LiquidAI LFM3-1.7B; el empaquetado no la documenta) |
| Parametros totales | 1,7 B (según nomenclatura del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (se miden escenarios de hasta 32k tokens en los benchmarks de rendimiento) |
| Tipos de cuantizacion | Q8_0 (paquete de esta ficha), Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (medidos en la escalera); BF16 como referencia |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF empaquetado como programa Loom (`.loom`) con `model.json`; checkpoint subyacente `LFM3-1.7B-Q8_0.gguf` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base: el paquete Loom es una capa de despliegue sobre un GGUF sin modificar de LiquidAI, y la model card se centra en la metodología de selección de cuantización y en las mediciones de rendimiento, no en la arquitectura ni en los datos de entrenamiento. No se documentan número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o etapas de post-entrenamiento.

La innovación técnica documentada es de tipo metrológico: el autor define un criterio reproducible de selección de cuantización (barra del 95 % de coincidencia top-1 frente a los logits BF16 de referencia) y lo mide con `llama-perplexity --kl-divergence` de un fork propio de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de `wikitext-2-raw`. El paquete se genera con el flujo `loom-skills` sobre un Ryzen AI Max+ 395. El autor indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que las mediciones de decodificación se hacen sin decodificación especulativa.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional controlable por petición con el parámetro `enable_thinking` en `chat_template_kwargs`; el ejemplo de la model card lo desactiva explícitamente.
- Ejecución local en GPU AMD vía ROCm con `loom-serve`, incluyendo espera activa de finalizaciones de GPU (`completion_spin_ns`) y pool de memoria fijo (`--pool_backing=fixed`).
- Servicio HTTP con múltiples flujos concurrentes: se reportan mediciones con 4 peticiones en paralelo.
- Capacidades de tool calling, agentes, visión, audio o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en equipos con Ryzen AI Max+ 395: el paquete está construido y medido específicamente para gfx1151 con ROCm, de modo que un desarrollador con ese hardware puede servir el modelo sin compilar ni ajustar llama.cpp.
- Asistente conversacional de baja latencia en escritorio: con 109 tok/s de decodificación sostenida y 7,1k tok/s de prefill, es adecuado para chat interactivo con prompts de hasta 2k tokens en una única GPU integrada.
- Procesamiento de documentos largos en local: el prefill medido se mantiene en 5,4k tok/s incluso con prompts de 32k tokens, lo que permite resumir o extraer información de documentos extensos sin salir del equipo.
- Evaluación comparativa de runtimes: el paquete sirve como banco de pruebas reproducible para contrastar `loom-serve` frente a llama.cpp ROCm con el mismo GGUF, la misma máquina y los mismos prompts.
- Servicio multiusuario ligero: las mediciones con 4 flujos concurrentes permiten dimensionar un pequeño servicio interno de generación de texto sobre una sola GPU integrada.
- Prototipado de aplicaciones con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite conectar clientes existentes sin adaptar el código, útil para pruebas de integración antes de migrar a hardware mayor.
- Referencia de cuantización en pipelines de evaluación: la escalera Q3_K_M a Q8_0 con KLD y coincidencia top-1 sirve para calibrar qué nivel de cuantización tolera una tarea concreta antes de desplegar.

## Benchmarks y rendimiento

Escalera de cuantizaciones medida con `llama-perplexity --kl-divergence` frente a `LFM3-1.7B-BF16.gguf` (PPL 23,9835 ± 1,19802; 16 ventanas × 512 tokens de wikitext-2-raw, CPU):

| Fichero | Tamano | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| `LFM3-1.7B-BF16.gguf` (referencia) | 3,47 GB | 0,0000 | 100,00 % |
| `LFM3-1.7B-Q8_0.gguf` (paquete de esta ficha) | 1,85 GB | 0,0028 | 97,13 ± 0,26 % |
| `LFM3-1.7B-Q6_K.gguf` | 1,43 GB | 0,0173 | 93,23 ± 0,39 % |
| `LFM3-1.7B-Q5_K_M.gguf` | 1,26 GB | 0,0369 | 90,10 ± 0,47 % |
| `LFM3-1.7B-Q4_K_M.gguf` | 1,10 GB | 0,1173 | 82,62 ± 0,59 % |
| `LFM3-1.7B-local-Q3_K_M.gguf` | no disponible | 0,3294 | 72,30 ± 0,70 % |

Rendimiento del paquete Q8_0 medido con loom-benchmark `perf.py` en AMD Ryzen AI Max+ 395 (gfx1151), 2026-12-18:

| Metrica | Valor |
|---|---|
| Decodificación greedy, 300 tokens | 109,14 tok/s |
| Decodificación tras prompt de ~2k tokens (256 tokens) | 107,97 tok/s |
| Prefill de ~1,1k tokens | 7146,4 tok/s |
| Prefill de ~2,2k tokens | 7159,1 tok/s |

Comparativa Loom frente a llama.cpp ROCm `llamacpp-rocm/b1409`, medida sobre el paquete anterior `LFM3-1.7B-Q4_K_M.gguf` (no re-medida sobre Q8_0):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp |
|---|---|---|---|
| Decodificación tok/s, prompt corto | 130,5 | 163,9 | +26 % |
| Decodificación tok/s, contexto 2k | 118,3 | 154,4 | +31 % |
| Decodificación tok/s, contexto 32k | 104,5 | 125,2 | +20 % |
| Prefill tok/s, documento 1k | 4499,0 | 6831,1 | +52 % |
| Prefill tok/s, documento 2k | 4327,9 | 6997,3 | +62 % |
| Prefill tok/s, documento 8k | 4155,3 | 6843,3 | +65 % |
| Prefill tok/s, documento 16k | 3852,2 | 6460,8 | +68 % |
| Prefill tok/s, documento 32k | 3378,8 | 5464,5 | +62 % |
| 4 flujos, decodificación agregada | no registrado | no registrado | no disponible |
| Decodificación especulativa | no aplica | no aplica | no disponible |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,85 GB de pesos en Q8_0, más overhead de contexto y pool de memoria; el preset `chat` con `--pool_backing=fixed` reserva el pool por adelantado.
- Hardware de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), memoria unificada, sobre Puppy 26.04.
- GPU recomendadas: el paquete está orientado a ROCm en AMD; no hay datos de ejecución en A100, H100 ni RTX 4090 en la información proporcionada.
- GPU de consumo: el tamaño de 1,85 GB permite en principio ejecución en GPUs de consumo con 4 GB o más de VRAM, pero no se documentan mediciones fuera de Strix Halo.
- Opciones de despliegue: `loom-serve` mediante `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`; el GGUF subyacente puede servirse con llama.cpp ROCm, que es el runtime de comparación usado por el autor.
- Latencia y throughput: 109,14 tok/s de decodificación y ~7,1k tok/s de prefill en Q8_0 sobre Strix Halo; en Q4_K_M, Loom alcanza 163,9 tok/s en prompt corto y 125,2 tok/s con 32k de contexto.
- Nota de configuración: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo); las mediciones del autor usan ese ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B Loom (esta ficha) | 1,7 B | no disponible (medido hasta 32k) | 109,14 tok/s decode, 7146 tok/s prefill (Q8_0, Strix Halo) | lfm1.0 | Paquete Loom en Hugging Face, 146 descargas |
| LiquidAI/LFM3-1.7B-GGUF | 1,7 B | no disponible | Referencia BF16 con PPL 23,9835 en wikitext-2-raw | lfm1.0 | GGUF oficial en Hugging Face |
| LFM3-1.7B-Q4_K_M (paquete anterior del mismo autor) | 1,7 B | no disponible | 163,9 tok/s decode en Loom; 82,62 % de coincidencia top-1 vs BF16 | lfm1.0 | Sustituido por el paquete Q8_0 |

No se dispone de datos de otros modelos comparables de 1,7 B en la información proporcionada.

## Limitaciones y advertencias

- El paquete no introduce mejoras de calidad sobre el modelo base: es un empaquetado de despliegue de un GGUF sin modificar.
- La cuantización Q8_0 ocupa 1,85 GB frente a 1,10 GB de Q4_K_M; el autor la elige por superar su barra del 95 % de coincidencia top-1, no por eficiencia de memoria.
- Las mediciones de rendimiento comparativas Loom vs llama.cpp se hicieron sobre el paquete Q4_K_M anterior y no se han re-medido sobre Q8_0; los valores de la tabla comparativa no son extrapolables directamente.
- Las cifras de rendimiento son medianas de una sola sesión y de una única máquina (Ryzen AI Max+ 395); no hay intervalos de confianza ni repeticiones documentadas para esas filas.
- Los argumentos del servidor llama.cpp ROCm usados en la comparación no están registrados en la model card, lo que limita la reproducibilidad exacta del margen reportado.
- La licencia lfm1.0 (`license: other`) impone condiciones que no se detallan en la información disponible; debe revisarse el texto completo antes de uso comercial.
- No hay datos sobre sesgos, tasas de alucinación, idiomas soportados ni comportamiento fuera de inglés.
- El paquete está optimizado para ROCm y gfx1151; el rendimiento en otras GPU o en CUDA no está documentado.
- El modo de espera activa (`completion_spin_ns=4294967295`) consume CPU de forma sostenida mientras hay trabajo en GPU, lo que puede ser problemático en equipos compartidos.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/lfm3-1.7b-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
