# 1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue denominado "Loom card" para el modelo Qwen2.5-Coder-7B-Instruct de Alibaba Qwen, en su cuantización GGUF Q8_0. Lo publica el usuario 1bit-MONSTER y está pensado para ejecutarse sobre GPUs AMD HRX mediante la ruta Loom (hrx-loom / loom-serve), con foco específico en el SoC AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). Los pesos no se alojan en el repositorio: el paquete incluye programas `.loom` y un `model.json` que apuntan al GGUF original de Qwen en Hugging Face a una revisión fijada, y `loom-fetch` se encarga de descargarlos y verificar su sha256.

El interés de la ficha radica en que documenta una selección de cuantización basada en mediciones: entre Q8_0 y Q4_K_M, el autor elige Q8_0 porque supera su umbral del 95 % de coincidencia en el token top-1 frente a la referencia FP16 (98,85 % frente a 94,53 %), con una divergencia KL media de 0,0004 frente a 0,0133. También publica cifras de rendimiento medidas en Strix Halo: 27,84 tok/s de decodificación en modo greedy y 1813,5 tok/s de prefill para ~1k tokens.

El modelo base, Qwen2.5-Coder-7B-Instruct, es un transformer denso de 7 mil millones de parámetros especializado en código, con licencia Apache 2.0, que resuelve tareas de generación de código, razonamiento y uso de herramientas en un tamaño manejable para hardware de consumo y equipos con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7B (según denominación del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q8_0 (paquete de esta card, 8,10 GB) y Q4_K_M (paquete anterior, 4,68 GB); referencia FP16 (15,24 GB) |
| Idiomas soportados | no disponibles en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos no incluidos en el repo; se descargan del repo upstream de Qwen) |
| Libreria / runtime | hrx-loom (loom-fetch, loom-serve), AMD HRX / Loom |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); la card de la que deriva también lista gfx1201, no re-medido |
| Revision upstream fijada | Qwen/Qwen2.5-Coder-7B-Instruct-GGUF @ 13fb94bfda8c8cf22497dc57b78f391a9acb426a |
| Descargas / likes | 255 descargas, 0 likes |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: envuelve el GGUF `qwen2.5-coder-7b-instruct-q8_0.gguf` sin modificar, procedente de Qwen/Qwen2.5-Coder-7B-Instruct-GGUF en la revisión `13fb94bf`. El modelo base es un transformer denso de 7B parámetros de la familia Qwen2.5-Coder, orientado a generación de código y tareas de programación. Los detalles de datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada; corresponden a la model card de Qwen, no a esta.

La aportación técnica de esta card es la metodología de selección de cuantización y el paquete de ejecución. El autor mide la divergencia KL y la coincidencia top-1 frente a la referencia FP16 con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2-raw, en CPU (`-ngl 0 -t 4`). Q8_0 obtiene KLD media 0,0004 y 98,85 ± 0,17 % de mismo top-1; Q4_K_M obtiene 0,0133 y 94,53 ± 0,36 %, por debajo del umbral del 95 % fijado por el autor, motivo por el que se descarta. Los programas `.loom` derivan de loom-fun/bartowski-Qwen2.5-7B-Instruct-loom@7a755e3f con el checkpoint reapuntado.

## Capacidades

- Generación de texto y código en el modelo base Qwen2.5-Coder-7B-Instruct (capacidades heredadas del modelo upstream; no se detallan en esta card).
- Ejecución mediante el runtime Loom (`loom-serve`) con preset de chat y API compatible con `/v1/chat/completions`.
- Renderizado de prompts verificado: 40/40 en el gate de engine#3158, con etiquetas think desactivadas y activadas.
- Modo greedy sin drafter medido (decodificación especulativa no empleada en las cifras publicadas).
- Tool calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada para esta card (dependen del modelo base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no soportados (modelo de texto/código).

## Casos de uso

- Asistente de código en estación de trabajo local con Strix Halo: el paquete permite servir Qwen2.5-Coder-7B-Instruct en Q8_0 sobre la GPU integrada mediante `loom-serve`, con 27,84 tok/s de decodificación y prefill superior a 1800 tok/s, suficiente para autocompletado y chat interactivo sin GPU dedicada.
- Integración en pipelines de revisión de código: la API compatible con `/v1/chat/completions` permite conectar el servidor a herramientas que ya hablan el protocolo OpenAI, usando el modelo para explicar diffs o sugerir correcciones.
- Evaluación de cuantizaciones en hardware AMD: la card documenta el instrumental (`llama-perplexity --kl-divergence`, `loom-benchmark perf.py`) y sirve como plantilla reproducible para comparar Q8_0 frente a Q4_K_M en otras GPUs HRX.
- Despliegue en equipos con memoria unificada: al no requerir pesos en el repositorio y descargarse con `loom-fetch` verificando sha256, encaja en entornos con cuota de almacenamiento limitada y necesidad de trazabilidad de artefactos.
- Servicio de chat de bajo coste energético: el gate de engine#3158 muestra prefill de 2138,9 tok/s frente a 1857,2 tok/s de la ruta llama.cpp-HRX en prompts de ~2k tokens y decodificación corta de 47,3 frente a 45,7 tok/s, lo que justifica la ruta Loom en cargas conversacionales.
- Benchmarking de latencia en producción: las métricas de TTFT (43,74 ms) y tg @4k (43,34 tok/s) permiten dimensionar acuerdos de nivel de servicio para aplicaciones con prompts largos de hasta 4k tokens.
- Reproducción de resultados de cuantización: investigadores pueden repetir la medición de KLD y coincidencia top-1 con el mismo dataset (wikitext-2-raw, sha256 documentado) y comparar con la referencia FP16.

## Benchmarks y rendimiento

Calidad de cuantización (medido con `llama-perplexity --kl-divergence`, CPU, 16 ventanas × 512 tokens de wikitext-2-raw):

| Fichero | Tamano | KLD media vs FP16 | Mismo top-1 |
|---|---|---|---|
| `qwen2.5-coder-7b-instruct-fp16.gguf` (referencia) | 15,24 GB | 0,0000 | 100,00 % (contra sus propios logits) |
| `qwen2.5-coder-7b-instruct-q8_0.gguf` (este paquete) | 8,10 GB | 0,0004 | 98,85 ± 0,17 % |
| `qwen2.5-coder-7b-instruct-q4_k_m.gguf` (paquete anterior) | 4,68 GB | 0,0133 | 94,53 ± 0,36 % |

Rendimiento en AMD Ryzen AI Max+ 395 (gfx1151), paquete Q8_0, loom-benchmark `perf.py` (2026-12-16):

| Paquete | Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|---|
| `qwen2.5-coder-7b-instruct-q8_0.gguf` | greedy (sin drafter) | 27,84 | 27,00 | 1813,5 | 1935,0 |

Comparativa de rutas (paquete 4-bit anterior, medición con otro instrumento, 4 rondas intercaladas):

| Ruta | TTFT ms | pp512 tok/s | tg128 tok/s | tg @4k tok/s |
|---|---|---|---|---|
| Esta card (loom-serve) | 43,74 (43,2-45,7) | 1515,4 (1502,7-1571,7) | 46,9 (44,2-47,0) | 43,34 (40,9-43,4) |
| Ruta llama.cpp-HRX (referencia) | 64,14 (43,8-85,6) | 1754,26 (1010,2-1949,2) | 46,26 (46,1-46,3) | 34,87 (33,1-35,3) |

Gate de precisión engine#3158: coincidencia con árbitro CPU del 100,0 % en ambas rutas (greedy, thinking off, 64 tokens × 8 prompts). La ruta Loom no devuelve logprobs, por lo que no se mide KLD en esa ruta.

## Requisitos de hardware

- VRAM/memoria estimada: 8,10 GB para Q8_0; 4,68 GB para Q4_K_M; 15,24 GB para la referencia FP16. En Strix Halo se usa memoria unificada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), única plataforma medida; la card original de loom-fun también lista gfx1201, pero no se ha re-medido aquí.
- GPU de consumo: el paquete está restringido a hardware AMD HRX; no se documenta soporte en RTX 4090, A100 ni H100.
- Opciones de despliegue: `hrx-loom[hf]==0.2.0` con `loom-fetch` y `loom-serve` (preset de chat, `--device=amdgpu://`, `--pool_backing=fixed`); ruta alternativa llama.cpp-HRX usada como referencia en las mediciones.
- Latencia y throughput: TTFT de 43,74 ms; prefill de 1515,4 tok/s (pp512) y 1813,5-1935,0 tok/s en el paquete Q8_0; decodificación de 27,84 tok/s (Q8_0, greedy) y 46,9 tok/s (paquete 4-bit en loom-serve); 43,34 tok/s tras prompt de ~4k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct (GGUF upstream) | 7B | no disponible | Apache 2.0 | Hugging Face (Qwen) | Pesos de referencia; esta card los envuelve sin modificar |
| Paquete Q4_K_M de esta familia (card anterior) | 7B | no disponible | Apache 2.0 | Hugging Face (1bit-MONSTER) | 4,68 GB, 94,53 % mismo top-1, descartado por el umbral del 95 % |
| loom-fun/bartowski-Qwen2.5-7B-Instruct-loom | 7B | no disponible | Apache 2.0 (programas) | Hugging Face (loom-fun) | Origen de los programas `.loom`; lista también gfx1201 |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no están en el repositorio: sin conexión al repo upstream de Qwen o sin `loom-fetch`, el paquete no es funcional.
- Compatibilidad restringida a AMD HRX/Loom; el soporte en gfx1201 no está re-medido y otras GPUs (NVIDIA, ROCm genérico) no se documentan.
- La ruta Loom no devuelve logprobs, lo que impide medir KLD directamente en esa ruta; la precisión se valida solo por coincidencia de texto con un árbitro CPU.
- Las cifras de rendimiento de Q8_0 y las de la tabla comparativa de rutas provienen de instrumentos y paquetes distintos (Q8_0 con `perf.py`; 4-bit con el método de 4 rondas intercaladas), por lo que no son directamente comparables entre sí.
- La selección Q8_0 implica un coste de memoria de 8,10 GB frente a 4,68 GB de Q4_K_M; en equipos con poca memoria unificada puede no caber.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas del modelo base no están documentados en esta card; deben consultarse en la model card de Qwen2.5-Coder-7B-Instruct.
- Licencia Apache 2.0 en el paquete; los programas `.loom` tienen su propia licencia (LICENSE-programs.md) que debe revisarse antes de uso comercial.
- El modelo está orientado a código; su uso en dominios generales no está validado en esta información.

## Enlaces

- Repositorio del paquete: https://huggingface.co/1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF
- Card de origen de los programas: https://huggingface.co/loom-fun/bartowski-Qwen2.5-7B-Instruct-loom
- Perfil del autor de las cards de origen: https://huggingface.co/loom-fun
- Repositorio HRX/Loom: https://github.com/ROCm/hrx-system
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de inicio del autor: https://huggingface.co/1bit-MONSTER#start-here
