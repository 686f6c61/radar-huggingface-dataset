# keptn/nemochonk-nano-95B-a7b-preview-ktq

## Resumen

Esta ficha describe `keptn/nemochonk-nano-95B-a7b-preview-ktq`, una cuantización de tipo KTQ-v1 (Knapsack Trellis Quant) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Se trata de un modelo multimodal image-text-to-text con arquitectura MoE híbrida (95.000 millones de parámetros totales, 7.000 millones activos según el sufijo A7B) desarrollado por Mistral AI y reempaquetado por el usuario keptn para su uso en el runtime Radiance sobre GPUs AMD RDNA 4 (`gfx1201`).

El problema que resuelve es el despliegue de un modelo MoE de gran tamaño con capacidad de visión en hardware de consumo profesional: los dos builds publicados (h406 y h382) caben íntegramente en VRAM en dos tarjetas Radeon AI PRO R9700 de 32 GiB con TP=2, permitiendo contextos de hasta 1.048.576 tokens con caché KV en FP8. La cuantización preserva 24 de las 29 capas MoE en MXFP4 nativo y comprime el tronco denso y las lineales MTP a IQ8R de 8 bits, con una pérdida de perplejidad marginal frente al original.

Es relevante en el momento actual porque demuestra que modelos multimodales MoE de casi 100.000 millones de parámetros pueden servirse completamente en VRAM en hardware AMD RDNA 4 doméstico, algo hasta hace poco reservado a GPUs de centro de datos, gracias a técnicas de cuantización específicas y a decodificación especulativa con un draft head MTP de 98.304 tokens.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con torre de visión Pixtral y capas MTP (multi-token prediction) |
| Parametros totales | 95B (según el sufijo del nombre del modelo base) |
| Parametros activos | 7B (según el sufijo A7B del nombre del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (build h382); 512K–860K en el build h406 |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant): IQ8R (g128) en tronco denso, MXFP4 nativo en expertos enrutados, draft head MTP de 2 bits, caché KV en FP8, state-cache F32 |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como "other" en Hugging Face) |
| Formato de pesos | `.rad` (formato propietario de Radiance); modelo base original en BF16 + MXFP4 |

## Arquitectura y entrenamiento

El modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` es una arquitectura MoE de tipo mixto: un tronco denso y expertos enrutados, con aproximadamente 29 capas MoE según los datos de la ficha del cuantizador. Incluye una torre de visión Pixtral en BF16 que gestiona la entrada image-text-to-text, y un draft head MTP de 98.304 tokens en 2 bits que actúa como modelo especulativo para decodificación acelerada con rerank `int8` exacto. La model card del cuantizador indica que el modelo de referencia ocupa 58,80 GiB (tronco BF16 + expertos MXFP4 nativos), y que el proceso de cuantización KTQ-v1 comprime el tronco denso y las lineales MTP a IQ8R de 8 bits mientras preserva intactos los expertos MXFP4 enrutados.

Sobre el entrenamiento del modelo base no se proporciona información detallada en los datos disponibles (número de tokens, composición del dataset, uso de RLHF o DPO, innovaciones durante el preentrenamiento). La información del cuantizador sí describe una innovación técnica relevante: un esquema de cuantización con trellis guiado por knapsack (KTQ) que asigna presupuesto de bits de forma adaptativa por capa, junto con una variante experimental KTQ-V1-Next que mejora la fidelidad y la velocidad (KL de 0,0032 frente a 0,0044 del h406) y que requiere el plugin `ktq-2.13.0-r0.0.1-next`. También se documenta la decodificación especulativa con `draft-depth` adaptativo, rerank `int8` exacto y sufijo predictivo.

## Capacidades

- Generación de texto conversacional multi-turno con contextos muy largos (hasta 1M de tokens).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), con torre Pixtral en BF16.
- Razonamiento de alto esfuerzo configurable mediante `reasoning-effort` (por ejemplo, `high` en la configuración de ejemplo).
- Decodificación especulativa acelerada mediante draft head MTP de 2 bits con verificación exacta en int8.
- Servicio en modo servidor HTTP compatible con configuración tipo YAML, múltiples secuencias simultáneas (`max-num-seqs: 8` en el ejemplo) y batching limitado a 4.096 tokens (`max-num-batched-tokens: 4096`).
- Compatibilidad con kernels específicos: `libr4d_nemochonk`, `libr4d`, `libgeneric`, `libavx`, `ktqi` y `spechub`.
- Tensor paralelismo (TP=2) con opción de desactivar P2P PCIe y recurrir a host-mailbox all-reduce.
- Soporte experimental de KTQ-V1-Next (variante v1-next con mejor fidelidad y velocidad).
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Atención al cliente multimodal con contexto largo: el modelo procesa conversaciones multi-turno que incluyen imágenes del usuario (capturas de pantalla, fotos de productos) junto a texto, con ventanas de hasta 1M de tokens en el build h382, lo que permite mantener historiales extensos sin truncamiento.
- Análisis documental con imágenes: clasificación y resumen de documentos escaneados combinando OCR implícito por visión y razonamiento textual, aprovechando la torre Pixtral y el contexto de 512K–1M.
- Servicio de inferencia local en estaciones de desarrollo con GPUs AMD: despliegue 100% en VRAM en dos Radeon AI PRO R9700 de 32 GiB mediante Radiance, manteniendo latencias predecibles gracias a la decodificación especulativa con draft MTP.
- Evaluación de cuantizaciones en investigación: comparación de fidelidad (Delta KLD, Top-1, PPL en wikitext-2) entre builds h406 y h382 frente al original MXFP4, útil para estudiar metodologías de compresión selectiva en MoE.
- Asistentes para tareas de razonamiento con imágenes técnicas: diagramas, gráficas o capturas acompañadas de consultas complejas, con modo de razonamiento alto configurable.
- Procesamiento por lotes con múltiples secuencias: hasta 8 secuencias simultáneas por configuración, adecuado para preprocesamiento de conjuntos pequeños de documentos multimodales donde prima la calidad sobre la latencia.
- I+D en cuantización y decodificación especulativa: explotar el draft head MTP de 2 bits y los parámetros de `draft-coupling`, `draft-depth` adaptativo y `draft-suffix` para experimentar con aceleraciones de inferencia en hardware ROCm/RDNA4.

## Benchmarks y rendimiento

Los datos de la model card comparan los builds cuantizados con el modelo base (`mistralai/NemoChonk-Nano-95B-A7B-Preview`, wiki-2 PPL 7,7158) en `wikitext-2`. La tabla siguiente reproduce esos datos:

| Build | Tamaño | Capacidad KV FP8 | Top-1 wikitext-2 | Delta KLD vs MXFP4 | Delta Top-1 vs MXFP4 | Perplejidad wikitext-2 |
|---|---|---|---|---|---|---|
| h406 | 53,07 GiB | 860.224 tok (1,6x 512K) | 96,20% | +0,00714 | -3,80 pp | 7,7353 |
| h382 | 50,70 GiB | 1.056.544 tok (1,01x 1M) | 95,60% | +0,01008 | -4,40 pp | 7,7515 |
| Referencia original | 58,80 GiB | no disponible | no disponible | 0 | 0 | 7,7158 |

La model card señala que el tronco denso cuantizado solo a IQ8R (sin tocar los expertos MXFP4) explica +0,00504 del delta; la compresión KTQ-v1 del MoE añade solo +0,00211 en h406 y +0,00505 en h382.

Variante experimental KTQ-V1-Next (los datos usan otro corpus, 618 documentos propios, y no son comparables directamente con la tabla anterior; velocidades con BetterBench `--quick` en 2x R9700 a 210 W):

| Archivo | GB | KL | KL 99% | Top-1 | Prefill (tokens/s) | 1 usuario | 8 usuarios | Contexto FP8 |
|---|---|---|---|---|---|---|---|---|
| m382 | 54,3 | 0,0032 | 0,034 | 97,8% | 13,3k | 288 | 766 | 1,10M |
| m357 | 51,5 | 0,0042 | 0,046 | 97,5% | 13,3k | 287 | 793 | 1,32M |
| m332 | 48,7 | 0,0060 | 0,067 | 97,0% | 13,3k | 289 | 826 | 1,54M |
| m313 | 46,5 | 0,0079 | 0,089 | 96,7% | 13,2k | 292 | 834 | 1,70M |
| KTQ-V1 h406 | 57,0 | 0,0044 | 0,045 | 97,4% | 12,1k | 274 | 690 | 0,87M |
| KTQ-V1 h382 | 54,4 | 0,0062 | 0,067 | 97,0% | 11,8k | 267 | 724 | 1,07M |
| Noise floor | — | 0,0027 | 0,029 | 98,0% | — | — | — | — |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: 53,07 GiB (h406) y 50,70 GiB (h382) de pesos, más caché KV FP8 (capacidades de 860.224 y 1.056.544 tokens respectivamente).
- GPU objetivo declarada: 2x AMD Radeon AI PRO R9700 de 32 GiB (RDNA 4, `gfx1201`, TP=2) para 100% All-VRAM.
- No cabe en una sola GPU de consumo estándar: la configuración mínima es de 64 GiB agregados en dos tarjetas de 32 GiB.
- Opciones de despliegue: runtime Radiance `v2.12.0+` (oficial `stilldeadcode/radiance:2.12.0`), plugin `keptn42/radiance-ktq` (mínimo `ktq-2.12.0-r0.7.5`, recomendado el último) y plugin `ktq-2.13.0-r0.0.1-next` para la variante experimental v1-next.
- Throughput estimado (según tabla KTQ-V1-Next, 2x R9700 a 210 W): prefill en torno a 12.000–13.300 tokens/s; generación de 267–292 tokens/s para 1 usuario y 690–834 tokens/s para 8 usuarios.
- Si el sistema no tiene P2P PCIe, la configuración permite `p2p: off` con host-mailbox all-reduce automático.
- El draft head MTP puede residir en VRAM o en RAM (`draft-expert-placement: auto`); la torre de visión Pixtral (BF16) reside en RAM del host (`vision-tower-placement: ram`).
- Contexto efectivo de servicio: 512K con h406 en el ejemplo (con capacidad KV para 860K), 1M con h382 (con capacidad KV para ~1,06M).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `keptn/nemochonk-nano-95B-a7b-preview-ktq` (h406/h382) | 95B totales / 7B activos | Hasta 1M (h382) | mistral-5-ecosystem-open-weight-license | Hugging Face + Radiance/ktq |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (original) | 95B totales / 7B activos | Hasta 1M (según referencia) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Variante KTQ-V1-Next del mismo modelo | 95B totales / 7B activos | Hasta ~1,7M con FP8 KV | mistral-5-ecosystem-open-weight-license | Requiere plugin experimental `ktq-2.13.0-r0.0.1-next` |

No se dispone en la información proporcionada de datos sobre otros modelos de la misma categoría (mismo tamaño o tarea) para comparar, salvo las variantes del propio modelo base y del propio cuantizador.

## Limitaciones y advertencias

- El runtime necesario (Radiance) y su plugin KTQ son específicos del proyecto `keptn42/radiance-ktq`; no funciona con formatos estándar como GGUF, llama.cpp, vLLM, Ollama o TGI.
- Los archivos `.rad` son propietarios y dependen de kernels específicos para AMD RDNA 4 (`gfx1201`); el despliegue en NVIDIA u otras arquitecturas no está soportado según la información disponible.
- Existe una salvaguarda conocida en Radiance `v2.12.0` (upstream `#1596`): hay que mantener `draft-coupling: off` en la configuración hasta que la corrección llegue en `v2.12.1+`.
- La variante experimental KTQ-V1-Next requiere un plugin distinto (`ktq-2.13.0-r0.0.1-next`) y el formato "puede cambiar aún", por lo que solo es recomendable para pruebas.
- La licencia `mistral-5-ecosystem-open-weight-license` restringe el uso comercial y de despliegue: hay que consultar los términos del original antes de producción.
- La cuantización introduce una pérdida medible de fidelidad frente al original (Delta Top-1 de -3,80 a -4,40 puntos porcentuales en wikitext-2; KL de 0,0032 a 0,0079 según build), lo que puede afectar a tareas de razonamiento o generación larga sensibles a errores.
- No se ha publicado información sobre idiomas soportados ni sesgos conocidos; la documentación no cubre evaluación multilingüe.
- El cuantizador solo filtra la información disponible de la model card; no hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar, lo que limita la evaluación de calidad en tareas fuera de wikitext-2.
- Requiere dos tarjetas de 32 GiB (mínimo 64 GiB de VRAM agregados) además de RAM del host para la torre de visión; no es desplegable en un único PC de consumo.
- La torre de visión Pixtral se mantiene en RAM (no en VRAM), lo que puede añadir latencia en entradas de imagen; su impacto real no se cuantifica en la documentación.

## Enlaces

- [Hugging Face: keptn/nemochonk-nano-95B-a7b-preview-ktq](https://huggingface.co/keptn/nemochonk-nano-95B-a7b-preview-ktq)
- [Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Radiance (repositorio)](https://codeberg.org/StillDeadcode/radiance)
- [Plugin ktq-2.13.0-r0.0.1-next](https://git.radiance.stilldeadco.de/ktquant/radiance-ktq/releases/tag/ktq-2.13.0-r0.0.1-next)
- [Releases del plugin keptn42/radiance-ktq](https://codeberg.org/keptn42/radiance-ktq/releases)
- [Ejemplos de despliegue keptn42/radiance-ktq](https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples)
- [Hilo de Reddit sobre Mistral 5 Nano (95B-A7B IQ8R) en 2x Radeon AI PRO R9700](https://www.reddit.com/r/LocalLLaMA/comments/1yop27m/mistral_5_nano_95ba7b_iq8r_on_2x_radeon_ai_pro/?tl=de)
