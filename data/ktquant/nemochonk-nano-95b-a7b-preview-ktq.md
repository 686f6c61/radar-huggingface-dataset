# ktquant/nemochonk-nano-95B-a7b-preview-ktq

## Resumen

NemoChonk-Nano-95B-A7B-Preview (KTQ-v1 for Radiance) es una cuantizacion del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario ktquant. Se trata de una arquitectura MoE de tipo híbrido con torre de vision Pixtral y una cabeza de borrador (draft head) MTP de 98.304 tokens incluida, pensada para servir en 100 % VRAM sobre dos GPU AMD RDNA 4 (gfx1201, R9700) con tensor parallel de 2.

La relevancia de esta ficha radica en que demuestra una via de compresion agresiva con prestaciones controladas: la cuantizacion KTQ-v1 (Knapsack Trellis Quant) reduce el trunk denso a 8 bits IQ8R con rotacion (g128) manteniendo los expertos enrutados en MXFP4 nativo de OCP, con un incremento de KLD de apenas +0.00714 frente a la referencia MXFP4 oficial segun wikitext-2.

Se ofrecen dos variantes estables, `h406` (53,07 GiB, hasta 860.224 tokens de KV en FP8) y `h382` (50,70 GiB, 1.056.544 tokens, contexto completo de 1M), ademas de una rama experimental KTQ-V1-Next sujeta a cambios de formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con torre de vision Pixtral y cabeza draft MTP (formato Radiance `.rad`) |
| Parametros totales | 95B (segun nombre del modelo; no se detalla desglose) |
| Parametros activos | 7B (segun nombre del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens en la variante `h382`; hasta 860.224 tokens de KV FP8 en `h406` (max-model-len configurado: 524.288) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant), EXL3, MXFP4 nativo OCP en expertos enrutados, IQ8R (g128) en trunk denso y lineales MTP, KV cache FP8 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | Radiance `.rad` (repo de 587,5 GB con multiples variantes y checksums SHA256) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, una arquitectura MoE de 95B parametros totales y 7B activos. La variante KTQ-v1 conserva 24 de las 29 capas MoE en MXFP4 nativo byte-exacto en la configuracion `h406`, mientras que el trunk denso y los lineales MTP se cuantizan de forma uniforme a 216/216 IQ8R con rotacion (g128). Segun la model card, la cuantizacion del trunk denso a 8 bits, dejando intactos los expertos enrutados, explica +0,00504 de la delta KLD frente al modelo oficial; la compresion MoE propia de KTQ-v1 solo anade +0,00211 en `h406` y +0,00505 en `h382`.

La torre de vision Pixtral se mantiene completa en BF16 en memoria host, y se incluye una cabeza draft MTP de 98.304 tokens en 2 bits con rerank int8 exacto para decodificacion especulativa. El soporte de ejecucion esta orientado a AMD ROCm en RDNA 4 (`gfx1201`) mediante Radiance v2.12.0 y el plugin `keptn42/radiance-ktq` (minimo ktq-2.12.0-r0.7.5). No se publican detalles sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO.

## Capacidades

- Procesamiento de imagen y texto (pipeline `image-text-to-text`) con torre de vision Pixtral en BF16.
- Generacion de texto con modo de razonamiento configurable (`reasoning-effort: high` en los YAML de ejemplo).
- Decodificacion especulativa con cabeza draft MTP integrada de 98.304 tokens, `num-speculative-tokens: 3` y reintento exacto int8.
- Contexto extenso de hasta 1M tokens con KV cache FP8 y `max-num-batched-tokens: 4096`.
- Servicio multi-usuario con `max-num-seqs: 8` y tensor parallel 2 (R9700 TP2).
- Soporte de plugin de inferencia sobre Radiance con kernels especificos (`libr4d_nemochonk`).
- Capacidades de tool calling / function calling y agentes: no disponibles de forma explicita en la informacion proporcionada.
- Idiomas concretos: no disponibles.

## Casos de uso

- Atencion al cliente con conversaciones multi-turno de contexto muy largo: la variante `h382` permite 1.048.576 tokens de contexto en VRAM, lo que evita truncar historiales de soporte extensos.
- Analisis de documentos largos con imagenes: al combinar torre Pixtral y contexto de hasta 1M, se pueden procesar informes escaneados o presentaciones junto con su texto completo en una sola peticion.
- Inferencia especulativa de baja latencia en produccion: la cabeza MTP de 98.304 tokens con rerank int8 reduce la latencia por token, adecuada para asistentes interactivos.
- Despliegue en hardware AMD RDNA 4: el build esta optimizado para R9700 TP2 con ROCm, siendo una opcion concreta para entornos sin NVIDIA.
- Servicio multi-usuario autoalojado: con `max-num-seqs: 8` y KV FP8, se pueden atender varias sesiones concurrentes en 64 GiB de VRAM.
- Evaluacion e investigacion de cuantizacion MoE: la publicacion incluye recetas canonicas en `recipes/`, checksums y comparativas KLD/top-1 frente a MXFP4, lo que facilita replicar o auditar la compresion.
- Pipeline multimodal interno en entornos aislados: el formato `.rad` y los YAML listos para servir permiten levantar un endpoint local (`127.0.0.1:8080`) con `host-pool-mib: 0` en 100 % VRAM.

## Benchmarks y rendimiento

| Variante | Tamaño exacto | Capacidad KV FP8 | wikitext-2 Top-1 | Delta KLD vs MXFP4 | Delta Top-1 vs MXFP4 | wikitext-2 PPL |
|---|---:|---:|---:|---:|---:|---:|
| `h406` | 53,07 GiB | 860.224 tok (1,6x 512K) | 96,20 % | +0,00714 | -3,80 pp | 7,7353 |
| `h382` | 50,70 GiB | 1.056.544 tok (1,01x 1M) | 95,60 % | +0,01008 | -4,40 pp | 7,7515 |
| Referencia oficial MXFP4 | 58,80 GiB | — | — | — | — | 7,7158 |
| Trunk solo 8-bit IQ8R sin tocar expertos | 55,16 GiB | — | — | +0,00504 | -3,27 pp | — |

Comparativa interna de la rama experimental KTQ-V1-Next sobre 618 documentos propios:

| Archivo | GB | KL | KL 99 % | Top-1 | Prefill | 1 usuario | 8 usuarios | Contexto FP8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| m382 | 54,3 | 0,0032 | 0,034 | 97,8 % | 13,3k | 288 | 766 | 1,10M |
| m357 | 51,5 | 0,0042 | 0,046 | 97,5 % | 13,3k | 287 | 793 | 1,32M |
| m332 | 48,7 | 0,0060 | 0,067 | 97,0 % | 13,3k | 289 | 826 | 1,54M |
| m313 | 46,5 | 0,0079 | 0,089 | 96,7 % | 13,2k | 292 | 834 | 1,70M |
| KTQ-V1 h406 | 57,0 | 0,0044 | 0,045 | 97,4 % | 12,1k | 274 | 690 | 0,87M |
| KTQ-V1 h382 | 54,4 | 0,0062 | 0,067 | 97,0 % | 11,8k | 267 | 724 | 1,07M |
| Suelo de ruido | — | 0,0027 | 0,029 | 98,0 % | — | — | — | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de velocidad proceden de BetterBench `--quick` sobre 2x R9700 a 210 W.

## Requisitos de hardware

- VRAM para inferencia: 53,07 GiB (`h406`) y 50,70 GiB (`h382`) de pesos en VRAM; el despliegue de referencia usa 2x 32 GiB (R9700 TP2) en `placement: all_vram` con `host-pool-mib: 0`.
- Torre de vision Pixtral completa en BF16 y embeddings en RAM host (`vision-tower-placement: ram`, `embedding-placement: ram`).
- GPU objetivo: AMD RDNA 4 (`gfx1201`, R9700) con ROCm; no se declara soporte para A100, H100 ni RTX 4090.
- No cabe en GPU de consumo individual: requiere 64 GiB totales en dos tarjetas segun el despliegue documentado.
- Software: Radiance `stilldeadcode/radiance:2.12.0` mas plugin `keptn42/radiance-ktq` (minimo `ktq-2.12.0-r0.7.5`). La rama `v1-next` exige `ktq-2.13.0-r0.0.1-next` sobre Radiance 2.13.0.
- Opciones de despliegue: servidor propio de Radiance por YAML (`127.0.0.1:8080`) con kernels `libr4d_nemochonk,libr4d,libgeneric,libavx,ktqi,spechub`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Configuracion recomendada: `max-num-batched-tokens: 4096`, `max-num-seqs: 8`, KV cache FP8 y `state-cache-dtype: f32`.
- Latencia y throughput: en la rama `v1-next` se reportan cifras de 288-292 tokens/s con 1 usuario y 766-834 tokens/s con 8 usuarios sobre 2x R9700 a 210 W (no aplicables directamente a las variantes estables `h406`/`h382`).
- Red: si el sistema no soporta PCIe peer-to-peer, se recomienda `p2p: off`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KTQ-v1 `h406` | 95B MoE (7B activos) | 860.224 tok KV FP8 | wikitext-2 PPL 7,7353; top-1 96,20 % | mistral-5-ecosystem-open-weight-license | Hugging Face (ktquant) |
| KTQ-v1 `h382` | 95B MoE (7B activos) | 1.056.544 tok KV FP8 | wikitext-2 PPL 7,7515; top-1 95,60 % | mistral-5-ecosystem-open-weight-license | Hugging Face (ktquant) |
| Base oficial MXFP4 | 95B MoE (7B activos) | No disponible | wikitext-2 PPL 7,7158 | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| KTQ-V1-Next (experimental) | 95B MoE (7B activos) | 1,10M-1,70M tok KV FP8 | KL 0,0032-0,0079; top-1 96,7-97,8 % | mistral-5-ecosystem-open-weight-license | Rama `v1-next` |

Otros modelos de la misma categoria (mismo tamaño o misma tarea): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de terceros sobre un modelo base; el autor no es el desarrollador original y los pesos difieren numericamente del modelo oficial (delta KLD documentada).
- Riesgo de alucinacion inherente a un modelo de lenguaje de 95B MoE: no se aportan evaluaciones de fidelidad factual.
- Idiomas soportados no documentados; la model card no detalla cobertura multilingue.
- Licencia `mistral-5-ecosystem-open-weight-license` con etiqueta `other`: es necesario revisar sus terminos antes de uso comercial o redistribucion.
- Dependencia estricta de Radiance y del plugin `keptn42/radiance-ktq`; no hay conversion documentada a GGUF ni soporte declarado de otros motores.
- Dependencia de hardware AMD RDNA 4 (gfx1201); el despliegue de referencia es para 2x 32 GiB, no para GPU individual de consumo.
- Salvaguarda para Radiance v2.12.0: mantener `draft-coupling: off` en el YAML hasta que aterrice la correccion upstream #1596 en v2.12.1+.
- La rama `v1-next` es experimental, requiere un conjunto de plugins propio y su formato puede cambiar.
- `max-model-len` en el YAML de ejemplo de `h406` es 524.288, inferior a la capacidad de KV de 860.224 tokens; hay que ajustarlo si se desea contextos mayores.
- El repositorio ocupa 587,5 GB, lo que exige espacio de almacenamiento considerable aunque se use una sola variante.
- No se aportan datos de sesgos conocidos ni de robustez frente a entradas adversarias.

## Enlaces

- Hugging Face: https://huggingface.co/ktquant/nemochonk-nano-95B-a7b-preview-ktq
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Radiance (proyecto): https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq/releases
- Ejemplos de servicio: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples
- Release experimental KTQ-V1-Next: https://git.radiance.stilldeadco.de/ktquant/radiance-ktq/releases/tag/ktq-2.13.0-r0.0.1-next
- Checksums: `./SHA256SUMS` y recetas en `./recipes/` dentro del repositorio de Hugging Face.
