# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-SNAP-GGUF

## Resumen

NemoChonk Nano 95B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Mistral, con 95.200 millones de parámetros totales de los que aproximadamente 6.700 millones se activan por token. La arquitectura combina bloques híbridos Mamba-2 y DSA con una capa MoE latente de 512 expertos enrutados (10 seleccionados por token más 1 experto compartido), y admite texto e imagen como entrada con una ventana de contexto de 1.048.576 tokens. Esta ficha trata sobre una reexportación cuantizada a GGUF realizada por abliter8-ai a partir del checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview`.

La particularidad de esta publicación es la cuantización FITQ 2.0 (Fewest-Instruction Trellis Quantisation) a 1,8907 bits por peso (bpw), con una asignación mixta sub-2-bit, orientada a ejecutar el modelo en equipos con Qualcomm Snapdragon X (núcleos Oryon ARMv8.6 con instrucciones I8MM). El archivo principal pesa 24,83 GiB (26.657.021.964 bytes) y está pre-organizado en bloques `[N/16, K/16, W]` para acceso directo con `O_DIRECT`, omitiendo la torre de visión y la cabeza MTP del checkpoints original para que el MoE quepa en 32 GB de RAM.

Es relevante ahora porque demuestra que un MoE de 95B puede caber y ejecutarse en un portátil ARM con 32 GB de memoria sin GPU dedicada, a costa de una tasa de bits extrema y de sacrificar modalidad visual. El autor reporta una perplejidad de 1,7674 frente a 1,8399 de un control EXL3 a 1,94 bpw, y una reducción del 31,9% en KLD mediana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de 40 bloques Mamba-2 + DSA + Latent MoE (512 expertos enrutados, 10 activos por token + 1 compartido) |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | ~6,7B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FITQ 2.0 trellis de tasa mixta a 1,8907 bpw (archivo GGUF empaquetado a 1,9 bpw) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | GGUF (pre-swizzled ARMv8.6 I8MM, acceso directo `O_DIRECT`) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 40 bloques que intercala capas Mamba-2 con atención DSA y capas de Latent MoE con 512 expertos enrutados, seleccionando 10 expertos por token más 1 experto compartido; activa unos 6,7B de parámetros por token sobre un total de 95,2B. Mistral acompaña el checkpoint con una cabeza de predicción multi-token (MTP) propia que redacta 3 tokens por adelantado, de modo que un motor compatible puede decodificar de forma especulativa sin cargar un borrador separado. abliter8-ai entrenó además una cabeza MTP propia denominada `s125` capaz de redactar hasta 5 tokens.

La cuantización se realizó con FITQ 2.0 (Fewest-Instruction Trellis Quantisation), una técnica de cuantización trellis con asignación de tasa de bits mixta por debajo de 2 bits por peso. Según la model card, el checkpoint cuantizado reduce la KLD mediana un 31,9% y la KLD media un 19,6% frente a un control EXL3 emparejado a 1,94 bpw (PPL 1,76736 frente a 1,83986; KLD media 0,13307 frente a 0,16549). El export omite la torre de visión y la cabeza MTP `s125`, de forma que el archivo resultante (26,66 GB) queda residente en memoria bajo 31 GiB. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto en modo conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y resolución de problemas: la card reporta 9/10 en MATH y 10/10 en MMLU dentro de su batería STRATA-HIP 4×10.
- Generación de código: 6/10 en LiveCodeBench y 8/10 en una batería de 94 prompts de código.
- Tool calling y function calling: 16/16 en la batería de herramientas de 94 prompts.
- Instrucciones y seguimiento: 5/10 en IFEval, con 0,0% de rechazos en la evaluación STRATA-HIP.
- Decodificación especulativa mediante cabezas MTP: la cabeza `s125` del autor redacta hasta 5 tokens (MTP-2 reportado al 54,40%, 2,09 tok/round), y la cabeza MTP de Mistral redacta 3 tokens.
- Ejecución en ARMv8.6 con instrucciones I8MM, con paridad verificada en QEMU (`cos = 1.0000000`, `rel_l2 = 8.96e-8`).
- Capacidad de visión: el modelo base acepta texto e imagen, pero esta exportación GGUF es solo de texto y omite la torre de visión.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en portátiles Snapdragon X con 32 GB de RAM: el archivo de 24,83 GiB se carga mediante snapFIT con acceso directo `O_DIRECT`, permitiendo ejecutar un MoE de 95B sin GPU dedicada; el diseño pre-swizzled en bloques `[N/16, K/16, W]` está pensado para el reparto de núcleos Oryon.
- Asistentes conversacionales de contexto largo: con 1.048.576 tokens de ventana, el modelo puede mantener conversaciones sobre documentos o repositorios completos sin segmentación agresiva, aunque el coste en memoria de KV debe validarse en el motor.
- Agentes con tool calling: la card reporta 16/16 en una batería de herramientas, lo que respalda su uso como planificador en bucles de agentes con llamadas a funciones y razonamiento multi-paso.
- Generación de código asistida en entornos offline: 6/10 en LiveCodeBench y 8/10 en la batería de código permiten usarlo como asistente de programación en máquinas sin conexión, donde no se puede invocar un modelo en la nube.
- Razonamiento matemático y resolución de problemas: 9/10 en MATH lo hace adecuado para tutoría o verificación de ejercicios en aplicaciones educativas locales.
- Decodificación especulativa en producción: al soportar cabezas MTP propias (hasta 5 tokens) y de Mistral (3 tokens), un motor compatible puede reducir la latencia de generación sin cargar un modelo borrador adicional.
- Evaluación e investigación sobre cuantización sub-2-bit: el checkpoint sirve como referencia reproducible para comparar FITQ 2.0 frente a EXL3 a tasas de bits equivalentes.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad (PPL) | 1,7674 (control EXL3 1,94 bpw: 1,8399) |
| KLD mediana | 0,02572 (-31,9% frente al control) |
| KLD media | 0,13307 (control: 0,16549, -19,6%) |
| MTP-2 | 54,40% (2,09 tok/round) |
| STRATA-HIP 4×10 (global) | 75,0% (30/40), 0,0% de rechazos |
| LiveCodeBench | 6/10 |
| MATH | 9/10 |
| MMLU | 10/10 |
| IFEval | 5/10 |
| Batería de 94 prompts | 8/10 código, 16/16 herramientas, 0/94 bucles |
| Paridad ARMv8.6 en QEMU | `cos = 1.0000000`, `rel_l2 = 8.96e-8` (16 muestras) |

Estos números provienen de una única ejecución registrada por el autor sobre un Snapdragon X X1-26-100 Oryon con Ubuntu 26.04.1 LTS; no son comparables directamente con evaluaciones estándar de terceros.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo GGUF pesa 24,83 GiB (26,66 GB con el archivo complementario), diseñado para caber en 32 GB de RAM en un Snapdragon X.
- GPU/SoC recomendados: Qualcomm Snapdragon X X1-26-100 Oryon (ARMv8.6-A con I8MM, dotprod, nosve y nosme); el autor lo probó con el remoteproc del NPU CDSP activo.
- Cabe en GPU de consumo: no hay datos de ejecución en RTX 4090 u otras GPU de consumo en la información disponible; el export está pre-swizzled específicamente para ARMv8.6 con kernels FITQ2.
- Motor y despliegue: snapFIT (`snapfit-build12-vk`, basado en llama.cpp 1.2.0-dev, con repack de CPU filtrado por prioridad y Vulkan KV gate); también es compatible con `llama.cpp` por formato, aunque los kernels específicos son de snapFIT.
- Latencia y throughput: no disponibles; solo se reporta el acierto de la cabeza MTP (54,40%, 2,09 tok/round) y una única ejecución registrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-SNAP-GGUF | 95,2B totales / ~6,7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | GGUF FITQ 2.0 a 1,8907 bpw, solo texto, ARMv8.6 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / ~6,7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Checkpoint base en BF16/FP8, incluye visión y MTP de 3 tokens |
| abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw | 95,2B totales / ~6,7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Variante EXL3 a 8 bpw del drafter DFlash2 |
| TensorFold/NemoChonk-Nano-95B-A7B-DFlash2 | borrador especulativo | no disponible | no disponible | Drafter opcional para decodificación especulativa |

## Limitaciones y advertencias

- La cuantización a 1,8907 bpw está por debajo de 2 bits por peso; la card reconoce una degradación respecto al modelo original (PPL y KLD aumentan frente al control y frente al checkpoint de Mistral), por lo que conviene validar tareas sensibles antes de producción.
- Esta exportación es solo de texto: omite la torre de visión y la cabeza MTP `s125`, así que no puede procesar imágenes ni usar el drafter propio sin cargarlo aparte.
- Solo hay una ejecución registrada en un único dispositivo: Snapdragon X X1-26-100 Oryon con Ubuntu 26.04.1 LTS. No hay evidencia de rendimiento en otras plataformas.
- La paridad numérica reportada es frente a la emulación QEMU, no frente a una evaluación independiente del modelo original.
- El modelo base incluye una respectiva cabeza MTP de Mistral; los motores sin soporte MTP pierden la ventaja de decodificación especulativa.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: la card reporta 0% de rechazos en IFEval y 0/94 bucles, pero no mide tasas de alucinación.
- La licencia `mistral-5-ecosystem-open-weight-license` es una licencia de pesos abiertos de Mistral con condiciones que deben revisarse antes de uso comercial; no es Apache 2.0 ni MIT.
- El contexto de 1.048.576 tokens no se ha verificado en ejecución en este export; el consumo de KV en 32 GB de RAM puede limitar la ventana efectiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-SNAP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Motor snapFIT: https://github.com/abliter8-ai/snapFIT
- Script de entrenamiento MTP `s125`: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
- Drafter opcional DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Variante EXL3 8 bpw del drafter: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Colección FITQ2 Mistral 5 Nano: https://huggingface.co/collections/abliter8-ai/fitq2-mistral-5-nano-6b2e6160fcb7fc2add767397
