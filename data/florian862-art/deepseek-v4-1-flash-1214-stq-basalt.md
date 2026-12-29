# florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-STQ-Basalt es una cuantización de terceros del modelo multimodal de arquitectura MoE `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario `florian862-art` bajo el formato propietario `.basalt` (v2) del motor de inferencia Basalt. El pack preserva el backbone nativo MXFP8/BF16 de 1214 miles de millones de parámetros, el proyector de visión en BF16, un drafter especulativo DSpark en Q8_0 y una tabla Engram en Q6_K, cuantizando las 40 capas MoE (15.360 expertos enrutados) mediante la técnica STQ `PAIR1` v8 con asignación de bitrate mixto por experto.

El objetivo es permitir la ejecución de un modelo de este tamaño en estaciones de trabajo con GPU NVIDIA o PC de gama alta: el pack declara un consumo activo de entre 122 y 217 GiB de RAM y VRAM, con la tabla Engram (150 GiB) transmitida directamente desde NVMe sin ocupar RAM. El repositorio ocupa 1704,3 GB y presenta más de 2 millones de descargas.

Por su pipeline `image-text-to-text` y sus etiquetas (moe, multimodal, quantized, stq, trellis), se orienta a despliegues de inferencia de texto e imagen en inglés y chino, con soporte de decodificación especulativa. La relevancia actual reside en que demuestra una vía práctica para servir modelos MoE de escala superior al billón de parámetros con requisitos de memoria reducidos frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (40 capas MoE, 15.360 expertos enrutados) con backbone MXFP8/BF16 y proyector de vision BF16; id `deepseek_v41` |
| Parametros totales | 1214 (indicado en el nombre y en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ `PAIR1` v8 (trellis, bitrate mixto por experto), tiers `1.750bpw` (`v1` y `v2`); backbone MXFP8/BF16; drafter DSpark Q8_0; Engram Q6_K |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (archivo unico autocontenido del motor Basalt) |
| Modelo base | `deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| Tamano del repositorio | 1704,3 GB |
| Libreria | basalt |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-12-16 |
| Ultima actualizacion | 2026-12-26 |

## Arquitectura y entrenamiento

El modelo es una cuantización directa (clean-room) de los pesos oficiales de `deepseek-ai/DeepSeek-V4.1-Flash-1214`. La arquitectura base es MoE con 40 capas y 15.360 expertos enrutados; el pack conserva sin modificar las capas de atención, los expertos compartidos, los embeddings y el `lm_head` en su formato nativo MXFP8/BF16 del backbone, así como el proyector de visión en BF16. La cuantización se aplica exclusivamente a los expertos enrutados mediante STQ `PAIR1`, que emplea codificación trellis estructurada sobre tiles de pesos rotados con Hadamard, asignación de bitrate mixto por experto y compensación de error consciente de la activación.

El pack incluye además un drafter especulativo DSpark en Q8_0 y una tabla Engram convertida a Q6_K (con similitud coseno > 0,9997 frente a MXFP8, según la model card), que se transmite desde NVMe mediante `--ple-io direct`. La cuantización se realizó desde los pesos oficiales sin usar GGUF de terceros ni pesos de expertos republicados. No se dispone de información sobre datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) porque este repositorio es una cuantización, no un entrenamiento desde cero.

## Capacidades

- Generación de texto e imagen (pipeline image-text-to-text), con soporte de entrada de imagen mediante el proyector de visión BF16.
- Razonamiento y generación de código, según las capacidades heredadas del base `DeepSeek-V4.1-Flash-1214`.
- Decodificación especulativa integrada mediante el drafter DSpark en Q8_0.
- Gestión de contexto largo y memoria extendida mediante la tabla Engram transmitida por NVMe.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Ejecución en multi-GPU con modo `peer` y slots compactos (según los PRs del autor en Basalt).
- Soporte de cuantización mixta con tiers de bitrate (`1.750bpw` v1/v2) seleccionables.
- Tool calling, function calling y modo agente: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de gran escala en estaciones de trabajo: ejecutar un modelo MoE de 1214 mil millones de parámetros con 122–217 GiB de RAM+VRAM activos, aprovechando la transmisión de Engram desde NVMe para evitar requerir 300–400 GiB de RAM.
- Servicios multimodal de imagen y texto: el pipeline `image-text-to-text` permite clasificación, descripción y razonamiento sobre imágenes en inglés y chino.
- Despliegue con decodificación especulativa: el drafter DSpark Q8_0 reduce la latencia de decodificación en entornos interactivos donde la generación token a token es crítica.
- Entornos multi-GPU de gama alta: el modo `peer` de Basalt y los slots compactos permiten repartir expertos entre varias GPU NVIDIA para mantenerlos residentes en VRAM y evitar el spill a SSD.
- Investigación sobre cuantización trellis en MoE: el pack sirve para evaluar empíricamente STQ `PAIR1` mediante KLD multi-dominio, Top-1 en WikiText-2 y estabilidad de bucle, comparando tiers `bpw` (v1 frente a v2).
- Evaluación de motores de inferencia alternativos: al ser un archivo `.basalt` autocontenido, sirve para validar la integración de Basalt v0.8.0+ y de kernels AVX2/CUDA wide-decode frente a otras stacks (vLLM, llama.cpp) en hardware de PC.
- Pruebas de memoria ilimitada en disco: entornos con SSD NVMe rápido y RAM moderada pueden experimentar con el streaming de Engram (`--ple-io direct`) para modelos de más de un billón de parámetros.

## Benchmarks y rendimiento

La model card reporta mejoras relativas del tier `1.750bpw-v2` frente a `v1`: −3,9 % de KLD multi-dominio en 6/6 grupos de dominio, +0,68 pp de Top-1 en WikiText-2, mayor aceptación de DSpark y 0 bucles. No se publican valores absolutos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Resultado |
|---|---|
| KLD multi-dominio (v2 vs v1) | −3,9 % (6/6 grupos) |
| WikiText-2 Top-1 (v2 vs v1) | +0,68 pp |
| Aceptación DSpark (v2) | mayor que v1 (sin valor numérico) |
| Estabilidad de bucle | 0 bucles reportados |
| RAM+VRAM activa | 122–217 GiB segun tier |
| Spill SSD (192 GiB RAM) | 0,0 % |
| Engram footprint en RAM | 0 GiB (`--ple-io direct`) |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/RAM activa: 122–217 GiB según el tier seleccionado (`1.750bpw` y superiores en la tabla de la model card).
- Tabla Engram: 150,2 GiB en disco, 0 GiB en RAM con `--ple-io direct` desde NVMe.
- GPU recomendadas: no disponibles de forma explícita; el autor menciona estaciones de trabajo NVIDIA y soporte multi-GPU con `--gpu-mode peer`.
- Consumer GPU: el pack no cabe en GPUs de consumo individuales; requiere múltiples GPU o configuración híbrida GPU/CPU.
- Opciones de despliegue: Basalt v0.8.0+ (nativo), con kernels AVX2 y CUDA wide-decode, control adaptativo de bus y enrutado por tier de VRAM. Otros motores (vLLM, llama.cpp, Ollama, TGI) no están soportados para el formato `.basalt`.
- Latencia y throughput: no disponibles; la decodificación especulativa con DSpark Q8_0 y los kernels optimizados están orientados a reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | MoE multimodal | 1214 | no disponible | MIT (según pack) | safetensors/MXFP8-BF16 |
| DeepSeek-V4.1-Flash-1214-STQ-Basalt | MoE multimodal cuantizado | 1214 | no disponible | MIT | `.basalt` v2 |
| Otros packs del mismo autor (tiers v1/v2) | MoE multimodal cuantizado | 1214 | no disponible | MIT | `.basalt` v2 |

No se dispone de benchmarks homogéneos para comparar rendimiento con otras alternativas (como Llama o modelos MoE de tamaño equivalente) en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario `.basalt` v2: no es compatible con motores estándar como vLLM, llama.cpp u Ollama; requiere Basalt v0.8.0+.
- Tamaño del repositorio de 1704,3 GB: la descarga y el almacenamiento requieren infraestructura de gran capacidad.
- Idiomas limitados a inglés y chino: no hay soporte declarado de español u otros idiomas.
- Capacidades de tool calling, función y modo agente no documentadas en la model card.
- Benchmarking limitado: solo se reportan métricas relativas del tier v2 frente a v1, sin valores absolutos en benchmarks estándar.
- La cuantización STQ puede degradar la calidad frente al modelo base; el autor recomienda comparar KLD, Top-1 y estabilidad de bucle en lugar de solo el `bpw`.
- El CLAUDE/avisos del autor indican que no hace falta redescargar 280 GiB si ya se tiene `v1`; las métricas de v2 son mejoras modestas.
- Al ser una cuantización de terceros, la verificación de integridad de pesos y de la calibración no está respaldada por documentación independiente en la información disponible.
- La licencia MIT se declara en la model card y en el repositorio; conviene verificar el archivo LICENSE del repo para el uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Perfil del autor: https://huggingface.co/florian862-art
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Pull requests del autor en Basalt: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- PR STQ PAIR1 / v8: https://github.com/jesdga95/basalt/pull/1793 y https://github.com/jesdga95/basalt/pull/1887
- PR multi-GPU peer: https://github.com/jesdga95/basalt/pull/2215
- PR kernels AVX2 y enrutado VRAM: https://github.com/jesdga95/basalt/pull/2422
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Licencia en el repositorio: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt/blob/main/LICENSE
- Ko-fi del autor: https://ko-fi.com/florian862art
