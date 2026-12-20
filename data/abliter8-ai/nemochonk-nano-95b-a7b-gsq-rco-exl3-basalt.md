# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt es un pack cuantizado en formato Basalt v8 (EXL3 de ancho mixto, con trellis `mul1` y bitwidth por experto) derivado del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Lo publica abliter8-ai como conversión directa desde sus checkpoints EXL3 calibrados por sensibilidad y ponderados por enrutado. El modelo base es un MoE de 95,2B parámetros totales con 6,7B activos y 1M de contexto nativo.

Su relevancia radica en que comprime un modelo de 95B a 28,78 GiB (2,18 bpw) o 37,87 GiB (3,02 bpw), permitiendo ejecutarlo en GPUs Blackwell de consumo de 16-24 GiB con offload a RAM del host. Adicionalmente, el pack soporta abliteración por petición mediante un sidecar de 1,03 MB, sin duplicar los pesos en VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, formato de pesos EXL3 de ancho mixto (trellis `mul1`, bitwidth por experto) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | EXL3 de ancho mixto: 2,18 bpw y 3,02 bpw (packs Basalt v8) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Basalt v8 (`.basalt`), con drafter MTP BF16 `s125` calibrado |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95,2B parámetros totales y 6,7B activos con 1M de contexto nativo. Los packs publicados son conversiones EXL3 de ancho mixto realizadas por abliter8-ai a partir de checkpoints calibrados por sensibilidad y ponderados por enrutado, con bitwidth asignado por experto y sin expertos de 1 bit en la variante de 2,18 bpw.

El formato Basalt v8 utiliza trellis `mul1` y requiere el motor `abliter8-ai/basalt` (commit `f71d20b18` o posterior), que incorpora offload CPU multihilo para EXL3 sin gating y una corrección de L2-prefetch para grupos vacíos. El pack incluye un drafter MTP BF16 `s125` calibrado para decodificación especulativa. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en un modelo MoE de 95,2B con 6,7B activos.
- Contexto nativo de 1M tokens, verificado con pruebas de needle recall a 2,4K tokens (PASS en modo base y abliterado).
- Decodificación especulativa mediante drafter MTP BF16 `s125` incluido en el pack.
- Abliteración por petición mediante sidecar de proyección residual de rango 3 (1,03 MB), con conmutación entre modelo alineado (`cvec=0`) y abliterado (`cvec=1`) sin duplicar pesos.
- Servidor compatible con API `/v1/models` exponiendo tres IDs de modelo sobre una única instancia residente.
- Idiomas soportados: no disponible.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU Blackwell de consumo: con 28,78 GiB (2,18 bpw) y 24,5 GiB de RAM del host, el modelo se ejecuta en una RTX 5070 Ti de 16 GiB con 81,2% de aciertos en la caché de expertos en VRAM y 102-117,5 tok/s de decodificación.
- Atención al cliente con contexto largo: el contexto nativo de 1M tokens permite gestionar conversaciones multi-turno e hilos extensos sin truncar, manteniendo el modelo alineado por defecto.
- Pipelines de agentes con separación de confianza: el servidor expone simultáneamente el ID alineado y el abliterado sobre los mismos pesos, de modo que los agentes que procesan entradas no confiables (correo, scraping web) usan el modelo alineado y los flujos de confianza optan por `-ablit`, preservando fronteras frente a prompt injection.
- Procesamiento de documentos extensos con needle recall: la verificación a 2,4K tokens con PASS en ambos modos avala el uso en tareas de recuperación de información dentro de contextos largos.
- Evaluación de cuantizaciones de ancho mixto: los dos packs (2,18 y 3,02 bpw) permiten comparar fidelidad frente a coste de memoria en el mismo hardware, con 37,87 GiB y 67,3% de aciertos de caché para la variante de mayor precisión.
- Investigación sobre abliteración en producción: el sidecar de 1,03 MB permite alternar comportamiento alineado y abliterado por petición sin recargar pesos, útil para estudiar tasas de rechazo y sesgos.

## Benchmarks y rendimiento

Rendimiento medido en una única RTX 5070 Ti de 16 GiB (15,1 GiB usados), `ctx=8192`, `verify-window=4`, `--ablate-mode request`, sobre Ryzen 7 5800X de 8 núcleos (DDR4, AVX2):

| Pack | Tiempo de carga | RAM tier | Aciertos caché expertos VRAM | Decodificación (tok/s) | Prefill 2,4K (tok/s) | Needle recall 2,4K |
|---|---:|---:|---:|---:|---:|---|
| `2.18bpw.basalt` | 8,6 s | 24,5 GiB | 81,2% (18,8% CPU) | 102,0-117,5 core (84,3-117,5 los 13) | 1.791-2.059 | PASS (base y `-ablit`) |
| `3.02bpw.basalt` | 16,7 s | 33,5 GiB | 67,3% (32,7% CPU) | 73,3-83,0 core (65,6-83,0 los 13) | 1.378-1.548 | PASS (base y `-ablit`) |

Nota del autor: builds anteriores a `f71d20b18` ejecutaban el offload CPU de EXL3 en un solo hilo (3,5-6,4 tok/s) y emitían prefetches L2 incondicionales sobre expertos inactivos (10,8 tok/s). No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU principal obligatoria: NVIDIA Blackwell (`sm_120` / `sm_121`), por ejemplo RTX 5060 Ti, 5070 Ti, 5080, 5090, RTX PRO 6000 o DGX Spark. Las tarjetas Ampere y Ada (`sm_80`/`sm_86`/`sm_89`) no están soportadas como GPU principal.
- VRAM y RAM del host: para el pack de 2,18 bpw, 16-24 GiB de VRAM Blackwell más 32-64 GB de RAM (tier medido de 24,5 GiB); para el de 3,02 bpw, 24-48+ GiB de VRAM más 64 GB de RAM (tier medido de 33,5 GiB).
- Cabe en GPU de consumo Blackwell de 16 GiB: sí, con offload a RAM del host (medido en RTX 5070 Ti con 15,1 GiB usados).
- Motor de despliegue: exclusivamente `abliter8-ai/basalt` (commit `f71d20b18` o posterior), que expone servidor HTTP compatible con `/v1/models`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga de 8,6 s (2,18 bpw) y 16,7 s (3,02 bpw); decodificación de 102-117,5 tok/s y 73,3-83,0 tok/s respectivamente; prefill de 2,4K a 1.791-2.059 tok/s y 1.378-1.548 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt (este) | 95,2B totales / 6,7B activos | 1M | EXL3 ancho mixto 2,18 y 3,02 bpw, 28,78 y 37,87 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face, motor Basalt v8 |
| Packs Basalt MXFP4 de la comunidad | 95,2B totales (base común) | 1M (base) | MXFP4, ~59 GB | no disponible | Hugging Face |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95,2B totales / 6,7B activos | 1M | BF16 (sin cuantizar) | no disponible | Hugging Face |

Frente a los packs MXFP4 de la comunidad (~59 GB), las variantes EXL3 de ancho mixto reducen el tamaño a 28,78 y 37,87 GiB, lo que habilita GPUs Blackwell de 16-24 GiB con offload a RAM. Frente al modelo base en BF16, la comparativa de memoria no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Requisito de hardware estricto: solo GPU principal NVIDIA Blackwell (`sm_120`/`sm_121`); Ampere y Ada no están soportadas.
- Requisito de motor: builds de Basalt anteriores a `f71d20b18` no soportan packs EXL3 de ancho mixto y presentan degradación severa de rendimiento (3,5-10,8 tok/s).
- El pack de 3,02 bpw presenta, según el autor, un "P99 tail cliff" en tokens raros frente a una reconstrucción con suelo de 2,5.
- La abliteración por petición altera el comportamiento de rechazo; el autor recomienda mantener el ID alineado por defecto para agentes que procesan entradas no confiables.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`); no se detallan los términos de uso comercial en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 20 de diciembre de 2026; se trata de un artefacto reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint fuente 2,18 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Checkpoint fuente 3,02 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw
- Sidecar de abliteración: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Showcase euroKitty: https://artifacts.abliter8.ai/reports/nemochonk-nano-exl3-gsq-rco-results.html
