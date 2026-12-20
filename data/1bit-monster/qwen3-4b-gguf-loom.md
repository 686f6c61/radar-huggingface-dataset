# 1bit-MONSTER/Qwen3-4B-GGUF-loom

## Resumen

Qwen3-4B-GGUF-loom es un paquete de despliegue (una "Loom card") publicado por el usuario 1bit-MONSTER para ejecutar el modelo Qwen3-4B en cuantizacion Q6_K sobre GPUs AMD mediante la ruta HRX/Loom. No contiene pesos propios: los ficheros `.loom` y `model.json` apuntan al repositorio upstream unsloth/Qwen3-4B-GGUF en una revision fijada, y `loom-fetch` descarga y verifica los pesos por sha256. El objetivo es ofrecer una ruta de inferencia optimizada y medida para el APU AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) con el runtime hrx-loom.

El valor diferencial del paquete es su seleccion empirica de cuantizacion: el autor mide la divergencia KL frente a BF16 y el porcentaje de coincidencia de top-1 en 80 fragmentos de wikitext-2, y elige Q6_K (3,31 GB) como el cuantizado mas pequeno que supera el umbral del 95 % de coincidencia con margen estadistico (95,613 % ± 0,143 % naive, error estandar agrupado por fragmento de 0,172 %). Q4_K_M no alcanza el umbral (90,809 % ± 0,452 %) y Q8_0 lo supera con holgura (98,162 % ± 0,210 %) a costa de 4,28 GB.

El paquete incluye ademas soporte de decodificacion especulativa con un drafter DFlash Q8_0 (licencia MIT, repositorio AtomicChat/Qwen3-4B-DFlash-GGUF) y benchmarks de rendimiento medidos en el propio hardware: 80,10 tok/s de decodificacion con drafting frente a 54,37 tok/s sin el, y prefill de 2.737-2.880 tok/s. La licencia del paquete es Apache 2.0 y la del modelo base Qwen3-4B tambien es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B, modelo base); el paquete es una Loom card con programas `.loom` y `model.json` |
| Parametros totales | No disponible en la informacion proporcionada (el nombre indica 4B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (paquete principal, 3,31 GB), Q8_0 (4,28 GB), Q4_K_M (2,50 GB), BF16 de referencia (8,05 GB); drafter DFlash Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (paquete y modelo base); drafter DFlash con licencia MIT |
| Formato de pesos | GGUF (descargados del repo upstream unsloth/Qwen3-4B-GGUF, revision 22c9fc8a); programas Loom propietarios de la ruta HRX |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B en formato GGUF, distribuido por unsloth en el repositorio unsloth/Qwen3-4B-GGUF. El paquete de 1bit-MONSTER no modifica los pesos: reutiliza los programas Loom derivados de loom-fun/ggml-org-Qwen3-4B-loom (commit b0944ed9) con el checkpoint reapuntado al repositorio de unsloth en la revision 22c9fc8a8c7700b76a1789366280a6a5a1ad1120. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no se proporcionan en la informacion disponible.

La innovacion tecnica del paquete es doble. Por un lado, la seleccion de cuantizacion basada en mediciones: se compara cada cuantizado contra los logits de referencia BF16 con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2 en CPU (`-ngl 0 -t 4`), y se elige el cuantizado mas pequeno que supera el 95 % de coincidencia de top-1 con margen de al menos un error estandar. Por otro, la decodificacion especulativa con un drafter DFlash Q8_0 a profundidad 3, que eleva la decodificacion de 54,37 a 80,10 tok/s en el hardware objetivo.

## Capacidades

- Generacion de texto y razonamiento: el paquete se distribuye con el preset `chat` de loom-serve y los benchmarks de precision se ejecutan con modo "thinking" activado, comparando tambien el texto de razonamiento.
- Codigo y matematicas: capacidades heredadas del modelo base Qwen3-4B; no se detallan en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidad especial: decodificacion especulativa con drafter DFlash (profundidad 3) integrada en el paquete; modo thinking del modelo base.

## Casos de uso

- Inferencia local en AMD Strix Halo: el caso principal del paquete. En un Ryzen AI Max+ 395 (gfx1151) con el runtime hrx-loom 0.3.0, `loom-serve --preset=chat` ofrece 31,86 ms de TTFT, 2.272 tok/s de prefill y 98,58 tok/s de generacion, con 56,82 tok/s sostenidos con contexto de 4k. Es adecuado porque el paquete esta medido y ajustado especificamente para esa GPU integrada.
- Asistentes conversacionales locales con presupuesto de memoria ajustado: Q6_K ocupa 3,31 GB, lo que deja margen en la memoria unificada del APU para el sistema operativo y otras cargas; el autor lo elige como punto dulce frente a Q8_0 (4,28 GB) y Q4_K_M (2,50 GB, que no alcanza el umbral de fidelidad del 95 %).
- Despliegue con requisitos de fidelidad verificable: el paquete documenta KLD de 0,010028 frente a BF16 y coincidencia de top-1 del 95,6 %, util en entornos donde se necesita justificar la perdida de precision de la cuantizacion con datos reproducibles (sha256 de pesos y revision fijada).
- Generacion de codigo asistida en estaciones de trabajo AMD: con 80,10 tok/s en modo drafted y prefill superior a 2.700 tok/s, el modelo puede atender autocompletado y generacion de fragmentos de codigo en local sin GPU discreta; la idoneidad para codigo se hereda del modelo base Qwen3-4B.
- Prototipado de pipelines de decodificacion especulativa: el paquete permite comparar directamente con y sin drafter (`draft_depth` 0 frente a 3), lo que sirve para evaluar el compromiso entre velocidad (80,10 frente a 54,37 tok/s) y coste de memoria del drafter DFlash.
- Evaluacion de cuantizaciones para equipos de ML: la metodologia de ladder (16 y 80 fragmentos, error estandar agrupado) y los ficheros de referencia sirven como plantilla para decidir cuantizaciones en otros modelos GGUF sobre la misma plataforma.
- Servicio de chat en appliance 1bit OS: el paquete esta probado sobre el "1bit OS appliance" con `--pool_backing=fixed`, pensado para despliegues dedicados en hardware AMD.

## Benchmarks y rendimiento

Fidelidad de cuantizacion frente a BF16 (16 ventanas de 512 tokens de wikitext-2, CPU `-ngl 0 -t 4`, `llama-perplexity --kl-divergence`):

| Fichero | Tamano | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| Qwen3-4B-BF16.gguf (referencia) | 8,05 GB | 0,0000 | 100,000 % |
| Qwen3-4B-Q6_K.gguf (este paquete) | 3,31 GB | 0,010028 | 95,931 ± 0,309 % (ladder de 16); 95,613 ± 0,143 % naive en 80 fragmentos, SE agrupado 0,172 % |
| Qwen3-4B-Q8_0.gguf | 4,28 GB | 0,001430 | 98,162 ± 0,210 % |
| Qwen3-4B-Q4_K_M.gguf | 2,50 GB | 0,045711 | 90,809 ± 0,452 % |

Rendimiento medido en AMD Ryzen AI Max+ 395 (gfx1151), loom-benchmark `perf.py`, hrx-loom 0.3.0, `--preset=chat`:

| Paquete | Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt de ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|---|
| Q6_K (este paquete) | drafted (DFlash, profundidad 3) | 80,10 | 75,75 | 2.737,3 | 2.766,3 |
| Q6_K (este paquete) | undrafted | 54,37 | 48,45 | 2.780,1 | 2.880,7 |
| Q8_0 | drafted | 74,13 | 72,78 | 2.985,3 | 3.104,0 |
| Q8_0 | undrafted | 47,81 | 42,97 | 3.069,2 | 3.146,7 |
| Q4_K_M | drafted | 98,52 | 87,83 | 2.923,6 | 3.023,7 |
| Q4_K_M | undrafted | 72,27 | 53,79 | 2.074,8 | 2.032,4 |

Comparativa de ruta de ejecucion (gate, hrx-loom 0.3.0):

| Brazo | TTFT ms | pp512 tok/s | tg128 tok/s | tg @4k tok/s |
|---|---|---|---|---|
| Esta card (loom-serve) | 31,86 (29,4-59,6) | 2.272,3 (1.659,2-2.362,3) | 98,58 (87,8-110,0) | 56,82 (56,5-59,8) |
| Ruta llama.cpp-HRX (referencia) | 62,72 (49,8-424,1) | 2.432,03 (916,8-2.901,1) | 72,69 (65,0-73,3) | 56,29 (54,1-57,2) |

Precision del gate (greedy, thinking activado, 512 tokens x 8 prompts, comparado tambien el razonamiento): esta card 0,0 % de divergencia, ruta de referencia 0,0 %. La coincidencia exacta sobre 512 tokens de thinking es del 0 % incluso entre la ruta de referencia y el arbitro CPU; la card no expone logprobs, por lo que la KLD en el brazo Loom no se mide.

## Requisitos de hardware

- GPU: exclusivamente AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El paquete esta bloqueado ("gated") a esa plataforma.
- VRAM/memoria: los pesos Q6_K ocupan 3,31 GB; el paquete usa `--pool_backing=fixed` en memoria unificada del APU. El drafter DFlash Q8_0 anade memoria adicional no cuantificada en la informacion disponible.
- No cabe en GPUs consumer NVIDIA o AMD discretas por la restriccion de plataforma del runtime HRX/Loom; la ruta de respaldo es GGUF en llama.cpp.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch huggingface:1bit-MONSTER/Qwen3-4B-GGUF-loom:chat --output=Qwen3-4B` y `loom-serve --model=Qwen3-4B --preset=chat --device=amdgpu:// --pool_backing=fixed`. El modelo base tambien puede usarse con llama.cpp u otros runtimes GGUF, aunque fuera del alcance medido del paquete.
- Latencia y throughput: TTFT de 31,86 ms, 98,58 tok/s de generacion en tg128, 56,82 tok/s con contexto de 4k y prefill de 2.272 tok/s en pp512 (medidos en el hardware objetivo).

## Comparativa con modelos similares

| Paquete | Cuantizacion | Tamano | Coincidencia top-1 vs BF16 | Decode tok/s (drafted) | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-Q6_K (este paquete) | Q6_K | 3,31 GB | 95,931 ± 0,309 % (16 fragmentos) | 80,10 | Apache 2.0 |
| Qwen3-4B-Q8_0 (card previa) | Q8_0 | 4,28 GB | 98,162 ± 0,210 % | 74,13 | Apache 2.0 |
| Qwen3-4B-Q4_K_M (card previa) | Q4_K_M | 2,50 GB | 90,809 ± 0,452 % | 98,52 | Apache 2.0 |

Frente a la ruta llama.cpp-HRX de referencia con el mismo fichero, la card Loom ofrece menor TTFT (31,86 frente a 62,72 ms) y mayor tg128 (98,58 frente a 72,69 tok/s), con rendimiento equivalente a 4k (56,82 frente a 56,29 tok/s). No se dispone de comparativas con otros modelos de 4B en la informacion proporcionada.

## Limitaciones y advertencias

- Plataforma unica: el paquete solo funciona en AMD Ryzen AI Max+ 395 (gfx1151) con el runtime hrx-loom; no es portable a otras GPUs sin usar la ruta GGUF de respaldo.
- Los pesos no estan en el repositorio: `loom-fetch` o una descarga manual deben obtenerlos de unsloth/Qwen3-4B-GGUF en la revision fijada y verificar el sha256; sin red o con el repo upstream modificado el paquete no arranca.
- El paquete Loom no expone logprobs, por lo que la KLD en esa ruta no se puede medir y la verificacion de precision se limita a la coincidencia textual del gate.
- Q6_K pierde aproximadamente un 4,4 % de coincidencia de top-1 frente a BF16; si se necesita maxima fidelidad, Q8_0 es la opcion medida que la ofrece (98,162 %), a cambio de 4,28 GB.
- Los benchmarks de rendimiento corresponden a una plataforma concreta y a versiones concretas del kit (hrx-loom 0.2.0 y 0.3.0, loom-skills ccb275c0); los resultados pueden variar con otras versiones o configuraciones.
- La coincidencia exacta sobre 512 tokens de thinking es del 0 % incluso entre la ruta de referencia y el arbitro CPU; la reproducibilidad bit a bit no debe asumirse en generaciones largas.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; son los heredados del modelo base Qwen3-4B.
- El drafter DFlash tiene licencia MIT y procede de otro repositorio (AtomicChat/Qwen3-4B-DFlash-GGUF); sus condiciones deben revisarse por separado.
- La licencia Apache 2.0 del paquete no cubre necesariamente los programas `.loom` derivados, que remiten a LICENSE-programs.md.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3-4B-GGUF-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3-4B-GGUF
- Drafter DFlash: https://huggingface.co/AtomicChat/Qwen3-4B-DFlash-GGUF
- Runtime HRX/Loom: https://github.com/ROCm/hrx-system
- Cards y skills de loom-fun: https://huggingface.co/loom-fun
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
