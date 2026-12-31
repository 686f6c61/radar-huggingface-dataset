# abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-FLARE

## Resumen

Gemma-4-12B-it-FITQ2-2.5bpw-FLARE es un checkpoint cuantizado de Gemma 4 12B-it, el modelo multimodal de Google (entrada de texto, imagen y audio, 11.960 millones de parámetros y 262.144 tokens de contexto), comprimido a 2,5 bits por peso mediante FITQ 2.0 (Fewest-Instruction Trellis Quantisation) y empaquetado con el kit de integración Hyperflare/b12x para GPU NVIDIA Blackwell (SM120/SM121a). Lo publica el usuario abliter8-ai, no Google, y mantiene la variante estándar sin abliterar del checkpoint original.

Se trata de una capa de compresión extrema: con 328 matrices cuantizadas produce un PPL de 25,643 frente a 20,880 del BF16 de referencia y un KLD medio de 0,6411 (mediana 0,3382, p90 1,5514), lo que supone una deriva estadística alta. El valor del repositorio está en el rendimiento: 91,0 tok/s en prosa y 112,1 tok/s en código en una RTX 5070 Ti con 6,82 GiB de descarga.

Es relevante ahora porque demuestra una vía de despliegue de un modelo multimodal de 12 B en tarjetas de 16 GB (RTX 5060 Ti / 5070 Ti) y en plataformas ARM como DGX Spark, a costa de precisión: la propia card recomienda el nivel de 4,5 bpw (KLD 0,0703, ~8,6 GiB) para tareas sensibles a la exactitud.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Gemma 4 (`gemma4_unified`); cuantización Trellis FITQ 2.0 |
| Parámetros totales | 11.960 millones en el modelo base; 2.622.094.384 en los metadatos del Hub para este repo |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | FITQ 2.0 a 2,5 bpw (328 matrices; códigos `fitq_fq2`: 184, `fitq_q2k3p5`: 46, `fitq_fq3`: 44); nivel alternativo del mismo modelo a 4,5 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 en los metadatos del repo; la card enlaza la Gemma 4 License de Google |
| Formato de pesos | Safetensors (FITQ 2.0) más `.so` CUDA compilados y parches de loader; 41 archivos, 7 grandes en Git LFS, 6,82 GiB en total |

## Arquitectura y entrenamiento

El punto de partida es `google/gemma-4-12B-it` (revisión `43c9d014b2`): transformer con entrada de texto, imagen y audio y ventana de contexto de 262.144 tokens. Sobre ese checkpoint se aplica FITQ 2.0, un formato y cuantizador abierto de Morrowmake (especificación de formato CC BY 4.0, cuantizador Apache-2.0) que sustituye el redondeo independiente de cada peso por codificación trellis, es decir, pesos codificados conjuntamente con una asignación adaptativa de bits por matriz. En este repo las 328 matrices se asignan a 2,5 bpw de media.

El paquete es un kit de integración, no un núcleo `.flare` autocontenido: incluye los shards safetensors FITQ 2.0, binarios CUDA `.so` universales y ARM64 (SM120/SM121a) y parches de loader para el runtime Hyperflare/b12x, con tres comprobaciones de paridad de proyección SM120 verificadas. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO en el modelo base; el proceso realizado en este repo es únicamente de cuantización.

## Capacidades

- Generación de texto conversacional en modo instruct (pipeline `image-text-to-text`).
- Entrada multimodal: texto, imagen y audio, heredada de Gemma 4 12B-it.
- Contexto de 262.144 tokens, adecuado para documentos e historiales extensos.
- Razonamiento, código y matemáticas con calidad degradada: en el modelo base sin abliterar, la card reporta 2/10 en LiveCodeBench, 3/10 en MATH, 4/10 en MMLU y 4/10 en IFEval.
- No se documenta soporte explícito de tool calling, function calling ni de agentes en la información disponible.
- No se documenta capacidad multilingüe por idioma.
- El kit Hyperflare/b12x añade kernels CUDA optimizados para NVIDIA Blackwell (opt2: 1.283,0 GB/s en RTX 5070 Ti, 696,9 GB/s en RTX 5060 Ti, 495,9 GB/s en DGX Spark GB10 y 678,1 GB/s en RTX 3090, sin spills).
- Se recomienda leer `AGENTS.md` del repositorio antes de la puesta en marcha.

## Casos de uso

- Despliegue local en tarjetas de 16 GB: una RTX 5060 Ti o RTX 5070 Ti es suficiente para cargar los 6,82 GiB de pesos más la caché de contexto y los buffers del motor, consiguiendo entre 54,9 y 112,1 tok/s según GPU y tipo de texto.
- Generación de código de baja latencia en entornos acotados: 112,1 tok/s en código con una RTX 5070 Ti permite autocompletado y borradores rápidos en editores o pipelines internos, siempre que no se requiera exactitud alta.
- Experimentación con compresión trellis: el repo sirve para investigar el compromiso entre bpw, KLD y velocidad comparando directamente con el nivel de 4,5 bpw.
- Pilotos de multimodalidad sobre hardware de consumo: el modelo acepta imagen y audio, lo que permite prototipar descripción de capturas, transcripción guiada o pregunta-respuesta sobre documentos escaneados sin infraestructura de servidor.
- Evaluación de formatos alternativos a GGUF/exl3: al ser un runtime distinto (Hyperflare/b12x, tags exl3 y cuda), permite medir la viabilidad de FITQ 2.0 frente a la pila habitual en SM120.
- Procesamiento de documentos largos en local: con 262.144 tokens de contexto se pueden resumir o clasificar expedientes extensos en una máquina con una sola GPU, aceptando la pérdida de fidelidad del nivel de 2,5 bpw.
- Despliegue en ARM64 (DGX Spark GB10): el kit incluye `aarch64_sm121a_opt.so` con kernel verificado, útil para pruebas en plataformas embebidas.

## Benchmarks y rendimiento

Los datos disponibles son los del checkpoint padre FITQ 2.0 a 2,5 bpw y la evaluación de 10 ítems sobre el modelo base sin abliterar. No hay resultados publicados en la información disponible comparando con otros modelos en esta card.

| Métrica | Valor |
|---|---|
| PPL (2,5 bpw) | 25,6430 |
| PPL (referencia BF16) | 20,8800 |
| KLD medio | 0,6411 |
| KLD mediano | 0,3382 |
| KLD p90 | 1,5514 |
| KLD medio del nivel 4,5 bpw | 0,0703 |
| LiveCodeBench (base, 10 ítems) | 2/10 |
| MATH (base, 10 ítems) | 3/10 |
| MMLU (base, 10 ítems) | 4/10 |
| IFEval (base, 10 ítems) | 4/10 |
| Precisión uniforme 4K | 32,5 % (13/40) |
| Tok/s RTX 5070 Ti (`s8`) | 91,0 prosa / 112,1 código |
| Tok/s RTX 5060 Ti (`s8`) | 54,9 prosa / 67,7 código |
| Ancho de banda kernel opt2 | 1.283,0 GB/s (5070 Ti) / 696,9 GB/s (5060 Ti) / 495,9 GB/s (GB10) / 678,1 GB/s (RTX 3090) |

## Requisitos de hardware

- Descarga: 6,82 GiB en disco (7 grandes archivos en Git LFS de 41 totales). La memoria en ejecución es mayor: la card advierte que la caché de contexto y los buffers del motor se suman.
- GPU objetivo: NVIDIA Blackwell SM120/SM121a (RTX 5070 Ti, RTX 5060 Ti) con los `.so` opt2; DGX Spark GB10 (`sm_121a`, binario ARM64); RTX 3090 (`sm_86`) con `universal_opt2.so` verificado.
- Cabe en GPU de consumo: sí, en RTX 5070 Ti y RTX 5060 Ti (16 GB) según la matriz de compatibilidad; en RTX 3090 el kernel universal está verificado, aunque no hay cifras de rendimiento para esa tarjeta.
- AMD Strix Halo: no usar esta variante; la card remite a sus hermanos `-STRATA` / `.faf`, porque FLARE distribuye kernels CUDA.
- Opciones de despliegue: runtime Hyperflare/b12x (fitq2) con los binarios incluidos y los parches de loader; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 91,0/112,1 tok/s en RTX 5070 Ti y 54,9/67,7 tok/s en RTX 5060 Ti para prosa/código; no hay datos de latencia por petición ni de rendimiento con contexto largo.
- No hay ninguna ejecución registrada de este repositorio concreto en el registro del autor: las cifras provienen de la revisión anterior de la card y deben tratarse como orientativas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Compresión | KLD medio / precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-2.5bpw-FLARE (este) | 11,96 B | 262.144 | 2,5 bpw, 328 matrices | KLD 0,6411; 32,5 % (13/40) | Apache-2.0 (enlace a Gemma 4 License) | Hugging Face, 181 descargas |
| Gemma-4-12B-it-FITQ2-4.5bpw | 11,96 B | 262.144 | 4,5 bpw, ~8,6 GiB | KLD 0,0703; 80,0 % | Apache-2.0 | Hugging Face, mismo autor |
| Gemma-4-12B-it-Heretic-FITQ2-4.5bpw | 11,96 B | 262.144 | 4,5 bpw (variante abliterada) | 82,5 % | Apache-2.0 | Hugging Face, mismo autor |
| google/gemma-4-12B-it | 11,96 B | 262.144 | BF16 | PPL 20,8800 (referencia) | Gemma 4 License | Hugging Face, Google |

No se dispone en la información proporcionada de comparativas con modelos de otros proveedores ni de cuantizaciones GGUF o exl3 del mismo modelo.

## Limitaciones y advertencias

- Deriva de cuantización alta: KLD medio 0,6411 frente a 0,0703 en el nivel de 4,5 bpw, y PPL que sube de 20,88 a 25,64. La propia card desaconseja este nivel para tareas sensibles a la exactitud.
- Evaluación muy limitada: la precisión de 32,5 % (13/40) y los 10 ítems por benchmark no permiten extrapolar rendimiento en producción; además, las cifras provienen de una revisión anterior sin ejecuciones registradas para este repo.
- Riesgo de alucinación elevado por la combinación de compresión agresiva y razonamiento degradado en código, matemáticas e instrucciones (IFEval 4/10).
- Licencia: los metadatos declaran Apache-2.0 pero la card enlaza la Gemma 4 License de Google; la discrepancia debe resolverse antes de un uso comercial, y las obligaciones de la licencia de Google prevalecen sobre el checkpoint derivado.
- Compatibilidad de hardware restringida: los kernels distribuidos son CUDA para Blackwell y ARM64; en AMD Strix Halo u otros aceleradores esta variante no es utilizable.
- Sin registro de pruebas: la matriz de compatibilidad describe el objetivo de compilación, no resultados de ejecución.
- Idiomas soportados sin documentar; no se pueden asumir capacidades multilingües concretas.
- No se documenta soporte de tool calling ni de flujos agénticos, lo que limita su integración en pipelines automatizados.
- Requiere leer `AGENTS.md` y aplicar parches de loader; no es un checkpoint estándar cargable por librerías convencionales sin el kit.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-FLARE
- Archivos de la revisión `03f0d8f8ac66`: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-FLARE/tree/03f0d8f8ac66be67ca14cbcbb8eadfc2a80294ae
- Modelo base cuantizado (padre): https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw
- Checkpoint original de Google: https://huggingface.co/google/gemma-4-12B-it (revisión `43c9d014b2`)
- Alternativa 4,5 bpw: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw
- Variante Heretic 4,5 bpw: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw
- Colección FITQ2 Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Proyecto FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guía de agentes del repo: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-FLARE/blob/main/AGENTS.md
