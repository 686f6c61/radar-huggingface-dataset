# ktquant/muse-glimmer-1.5-30b-ktq

## Resumen

Muse-Glimmer-1.5-30B-ktquant es una cuantización comunitaria mixta de precisión del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, desarrollada por el usuario ktquant y publicada en Hugging Face. El modelo resuelve el problema de desplegar un modelo multimodal de visión y vídeo con unos 30.000 millones de parámetros en entornos con VRAM limitada, segmentando la precisión por capas y ofreciendo múltiples variantes (tiers) que equilibran tamaño en disco y fidelidad respecto al modelo original en BF16. La cuantización emplea el formato KTQ-v1 (Knapsack Trellis Quant, EXL3-V3 `mad`), pensado para hardware AMD RDNA 4 (gfx1201), y se acompaña del borrador especulativo DFlash-2 en 4 bits.

El lanzamiento es relevante porque permite ejecutar el modelo multimodal completo con su torre de visión y vídeo de 50 capas en BF16 en GPUs consumer de 24 a 32 GiB, e incluso en configuraciones de 2x16 GiB, manteniendo el contexto de 1 millón de tokens. La revisión 2.1 introduce aceleraciones sobre las activaciones en int8 y nuevas variantes híbridas que reducen el desplazamiento de la distribución (Delta KLD en wikitext-2) frente a cuantizaciones previas.

El modelo está publicado bajo licencia Apache 2.0, con el repo ocupando 817,4 GB en total (todas las variantes) y con la librería Radiance como runtime oficial, además de traer plantilla de chat compatible embebida y checksums SHA256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en el modelo original Muse-Glimmer-1.5-30B (no se detalla en la model card la arquitectura exacta: transformer multimodal, torre de visión de 50 capas en BF16); cuantización KTQ-v1 (EXL3-V3 `mad`) por capas |
| Parametros totales | ~30B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en la configuración de ejemplo (`max-model-len: 1048576`) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant, EXL3-V3), BF16 para head y torre de visión, int8 (`i8`, `a8g128` con grupo 128) para ciertas proyecciones, TCQ 4-bit para el drafter DFlash-2 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedores `.rad` (Radiance); incluye SHA256SUMS y recetas en `recipes/` |

## Arquitectura y entrenamiento

El modelo base Meta-Models Muse-Glimmer-1.5-30B es multimodal (pipeline `image-text-to-text`) con soporte de vídeo, según indica la model card del autor de la cuantización, que preserva íntegra la torre de visión de 50 capas en BF16 (609 tensores lógicos / 809 tensores fuente). La cuantización reparte la precisión por capas: aplica KTQ-v1 a las proyecciones del tronco, deja las 52 proyecciones `attn_output` y las 11 capas `ffn_down` de mayor curtosis (`L0..7, 23, 32, 43`) en `f16`, y activa activaciones int8 (`a8g128`) en las proyecciones benevolentes del tronco. Los embebidos y el head pueden mantenerse en BF16 o en int8 según el tier.

Sobre el entrenamiento no se dispone de datos específicos (composición del dataset, tokens, RLHF/DPO); solo se conoce el proceso de cuantización y las métricas reportadas por el cuantizador. La innovación destacable de esta cuantización es doble: por un lado, la política selectiva de activaciones int8 que ofrece del `+42%` al `+51%` de mejora en throughput de prefill en TP1 (`+36%` a `+43%` en TP2) para prompts de 2K a 64K con un Delta KLD en wikitext-2 de solo `+0.00010` a `+0.00017`; por otro, la integración del borrador especulativo DFlash-2 en 4 bits TCQ, lo que reduce el tamaño en 1,22 GiB y se ha validado en TP1, TP2 y TP4.

## Capacidades

- Generación de texto e imagen-texto (`image-text-to-text`) y soporte de vídeo (pipeline multimodal).
- Razonamiento multimodal completo gracias al contexto de hasta 1M de tokens (configurable en servidor).
- Decodificación especulativa integrada mediante DFlash-2 en 4-bit TCQ (`num-speculative-tokens: auto`).
- Plantilla de chat compatible con Radiance embebida en cada contenedor `.rad`.
- Ejecución con tensor parallelism en 1, 2 o 4 GPUs (`tp: 1/2/4`), con vLLM-like configuración de Radiance (`max-num-seqs`, `max-num-batched-tokens`, `kv-cache-dtype`).
- Soporte de cuantización de KV cache en `i8` o `bf16`.

## Casos de uso

- Atención al cliente multimodal: chatbot que acepta imágenes del usuario e historiales largos, aprovechando el contexto de 1M de tokens y el modo de visión en BF16 para conservar calidad.
- Análisis de vídeo y capturas: procesado de secuencias de vídeo y diálogo sobre ellas dentro de la torre de visión de 50 capas, ideal para soporte técnico, moderación de contenido o resumen de material audiovisual.
- Asistente de código con razonamiento multi-paso: el contexto de 1M permite incluir repositorios extensos o registros de ejecución; el drafter DFlash-2 acelera la decodificación en flujos de agente.
- Evaluación de documentos técnicos con imágenes embebidas (diagramas, gráficos, tablas): el modelo puede razonar sobre figura y texto en una sola llamada gracias a la pipeline image-text-to-text.
- Despliegue en GPUs consumer AMD: equipos con 1x32 GiB (R9700) o 2x16 GiB pueden servir el modelo completo y mantener un KV grande (`m555`, `m485`), resultando útil para laboratorios sin GPU empresarial.
- Servicio de inferencia con partición de tensor (TP2/TP4) sobre 2 o 4 GPU de 32 GiB para maximizar throughput y contexto (tiers `h750-iq8r`).
- Prototipado de agentes mediante `tool calling` si el runtime Radiance y la plantilla embebida lo habilitan (no se detalla explícitamente en la model card).

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a métricas de fidelidad de la cuantización frente a BF16 en wikitext-2, no a benchmarks estándar tipo MMLU, HumanEval o GSM8K. Se presentan a continuación:

| Tier | Tamano | wikitext-2 Top-1 | Delta KLD vs BF16 | Delta Top-1 vs BF16 | wikitext-2 PPL |
|---|---:|---:|---:|---:|---:|
| h750-iq8r | 32,50 GiB | 98,89% | +0,00080 | -1,11 pp | 7,7893 |
| h750-iq8r-i8head | 31,27 GiB | 98,87% | +0,00081 | -1,13 pp | 7,7898 |
| h665 | 30,03 GiB | 98,76% | +0,00094 | -1,24 pp | 7,7907 |
| h665-i8head | 28,80 GiB | 98,75% | +0,00096 | -1,25 pp | 7,7911 |
| m595 | 26,75 GiB | 98,34% | +0,00170 | -1,66 pp | 7,7976 |
| m555 | 25,58 GiB | 97,96% | +0,00264 | -2,04 pp | 7,8009 |
| m485 | 23,53 GiB | 97,03% | +0,00579 | -2,97 pp | 7,8173 |
| m415 | 21,48 GiB | 95,49% | +0,01370 | -4,51 pp | 7,8556 |
| m385 | 20,60 GiB | 94,53% | +0,02034 | -5,47 pp | 7,8933 |

Además, el autor informa de una mejora de prefill del `+42%` al `+51%` en TP1 (m555 a 230 W) con la política de activaciones int8, y `+3,7%` a `+4,1%` más rápido en TP2 prefill frente al tier `h709` retirado. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 20,60 GiB (`m385`) y 32,50 GiB (`h750-iq8r`) solo para los pesos; el KV cache y la torre de visión suman aparte (la configuración TP2 reporta `16,99 GiB` por tarjeta para `h750-iq8r` con visión en VRAM).
- GPU recomendadas: AMD RDNA 4 (`gfx1201`), en concreto Radeon R9700 de 32 GiB para 1x, 2x o 4x.
- Configuraciones consumer: 1x 24–32 GiB TP1 con KV en i8 y visión/embebidos en RAM (tiers `m485`, `m555`; también `m415` y `m385` en 24–32 GiB); 2x 16 GiB TP2 viable según la tabla del autor.
- Despliegue: runtime Radiance (`stilldeadcode/radiance:2.12.0`), plugin `keptn42/radiance-ktq >= ktq-2.12.0-r0.7.5`, plantillas YAML para TP1 y TP2/TP4; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no hay cifras absolutas publicadas; solo deltas relativos frente a otras configuraciones (+42 %–51 % prefill en TP1).

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-1.5-30B-ktquant (esta ficha) | IQ8R "Stock" (referencia de la model card) | Tier h709 (retirado) | Modelo base BF16 |
|---|---|---|---|---|
| Parametros | ~30B | ~30B | ~30B | ~30B |
| Contexto | 1M en config de ejemplo | no disponible | no disponible | no disponible |
| Tamaño en disco | 20,60–32,50 GiB | 35,29 GiB | no disponible | no disponible |
| Fidelidad wikitext-2 | top-1 94,53–98,89% | no disponible | no disponible | referencia (100%) |
| Licencia | apache-2.0 | no disponible | no disponible | apache-2.0 |
| Hardware | AMD RDNA 4 (R9700) | no disponible | no disponible | GPUs grandes en BF16 |

No se dispone en la información facilitada de benchmarks comparativos con modelos equivalentes de otras familias; por tanto, la comparativa se limita a las variantes del propio cuantizador y al modelo base.

## Limitaciones y advertencias

- Solo se ha validado en AMD RDNA 4 (`gfx1201`) con el runtime Radiance 2.12.0 o superior y el plugin `radiance-ktq`; no se menciona compatibilidad con NVIDIA ni con otros motores de inferencia.
- Los tiers `m415` y `m385` superan el umbral `0.01` de Delta KLD en wikitext-2, con una caída de Top-1 de hasta 5,47 pp; pueden provocar degradación perceptible en tareas sensibles.
- La torre de visión se mantiene en BF16 en todos los tiers, por lo que el ahorro de VRAM recae sobre el tronco del lenguaje; el consumo total no es comparable al de un modelo de texto puro de 30B.
- No se detalla la composición del dataset ni los idiomas soportados: no se puede garantizar un rendimiento multilingüe concreto.
- El uso comercial está permitido por Apache 2.0, pero la responsabilidad sobre sesgos, alucinaciones y contenido generado recae en el usuario; la model card no documenta evaluaciones de seguridad ni sesgos.
- El repo completo ocupa 817,4 GB (todas las variantes); conviene descargar solo el tier necesario mediante SHA256SUMS y recetas.
- Riesgo de incompatibilidad si se actualiza Radiance o el plugin sin revisar las notas de versión mínima (`ktq-2.12.0-r0.7.5`).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ktquant/muse-glimmer-1.5-30b-ktq
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Ejemplo YAML TP1: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp1.yaml
- Ejemplo YAML TP2/TP4: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp2.yaml
- Checksums del repo: SHA256SUMS (en el repositorio de Hugging Face)
- Recetas de cuantización: carpeta `recipes/` (en el repositorio de Hugging Face)
