# Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn-Prime

## Resumen

NemoChonk-Nano-95B-A7B-Preview-DankAttn-Prime es un empaquetado cuantizado del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview` (desarrollado conjuntamente por Mistral y NVIDIA), publicado por el usuario Dankpaws para su ejecución en Apple Silicon mediante el motor Metal 4 DankAttn. El modelo base es un Mixture-of-Experts (MoE) de 95.000 millones de parámetros totales con 7.000 millones activos por token, orientado a tareas image-text-to-text (visión y lenguaje).

Prime sustituye al anterior paquete Day-0 y reduce el almacenamiento de 75,32 GB a 69,49 GB (5,85 bits por peso nominal) en 17 shards. La innovación principal es el uso de cuantización MXFP4 nativa para los expertos MoE enrutados, MXFP8 para las proyecciones densas y una única copia simétrica W8A16 para las 96 proyecciones Gated DeltaProduct (GDP), lo que permite compartir pesos entre decodificación, verificación especulativa y prefill.

Es relevante porque demuestra que un modelo MoE multimodal de casi 100.000 millones de parámetros puede ejecutarse en un Mac con 96 GB o más de memoria unificada a velocidades de decodificación superiores a 140 tokens por segundo, con una degradación de calidad mínima frente a la referencia FP32 (perplejidad 7,8892 frente a 7,8871 en WikiText-2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 40 bloques decodificadores, 512 expertos enrutados (top-10), proyecciones Gated DeltaProduct (GDP) y codificador de visión Pixtral |
| Parametros totales | 95B (según el nombre del modelo base) |
| Parametros activos | 7B (según el nombre del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (el benchmark de contexto llega hasta 100K tokens) |
| Tipos de cuantizacion | MXFP4 (expertos MoE, grupo 32, escalas UE8M0), MXFP8 (proyecciones densas, grupo 32, UE8M0), W8A16 simétrico (proyecciones GDP, grupo 64, escalas FP16) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Shards binarios propietarios del motor DankAttn (`pack-00.bin` a `pack-14.bin`, `pack-mtp-00.bin`, `pack-vision-00.bin`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 bloques decodificadores, 512 expertos enrutados con activación top-10, proyecciones densas y expertos compartidos, además de 96 proyecciones Gated DeltaProduct distribuidas en 32 bloques. Incorpora un codificador de visión Pixtral con su patch merger y un drafter MTP (Multi-Token Prediction) de profundidad 3 para decodificación especulativa. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución técnica de este empaquetado es la optimización de la cuantización para Apple Silicon: los expertos MoE enrutados usan MXFP4 nativo con grupo 32, las proyecciones densas usan MXFP8 con grupo 32, y las proyecciones GDP se almacenan en una única copia W8A16 simétrica de 2,02 GB (frente a las dos copias BF16 y FP16 de 7,86 GB combinadas del paquete Day-0). El motor DankAttn selecciona automáticamente W8A16 GDP al cargar y requiere soporte `gdp_w8a16`. El drafter MTP permite decodificación especulativa con una media de 2,02 tokens por ronda de verificación y paridad bit-exacta en las 440 comprobaciones realizadas.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) mediante el codificador de visión Pixtral.
- Razonamiento, matemáticas y generación de código, con velocidades de decodificación destacadas en estas categorías (156,44 tok/s en matemáticas y 147,87 tok/s en código con especulación activada en M5 Ultra).
- Capacidades multilingües (el benchmark reporta hasta 171,86 tok/s en la mejor categoría multilingüe).
- Decodificación especulativa con drafter MTP de profundidad 3 y paridad bit-exacta verificada.
- Prefill acelerado mediante `matmul2d` de Metal 4 con tiles `128x64`.
- No se menciona soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local de un MoE multimodal de 95B en Macs con 96 GB o más de memoria unificada: el paquete ocupa 69,49 GB y cabe en un M5 Ultra con margen para el contexto, permitiendo ejecutar el modelo sin GPU dedicada.
- Asistentes de visión por computador en local: el codificador Pixtral y el patch merger incluidos permiten procesar imágenes junto con texto en un pipeline image-text-to-text sin depender de servicios en la nube.
- Generación de código asistida en estación de trabajo: con 147,87 tok/s en la categoría de código y soporte de contexto hasta 100K tokens, es adecuado para autocompletado y refactorización interactiva en entornos de desarrollo locales.
- Razonamiento matemático y análisis técnico: la categoría de matemáticas alcanza 156,44 tok/s con especulación, lo que hace viable el análisis simbólico y la resolución de problemas paso a paso en local.
- Procesamiento de documentos largos: el benchmark de contexto muestra decodificación de 90,41 tok/s a 100K tokens y prefill de 3.676 tok/s, útil para resumen y extracción de información sobre documentos extensos.
- Servicio multiusuario en un único Mac: el benchmark de dos flujos concurrentes reporta 142,20 tok/s agregados, lo que permite atender a varios usuarios simultáneamente desde una sola máquina.
- Evaluación comparativa de cuantizaciones: el paquete incluye métricas de perplejidad y KL frente a FP32, siendo útil como referencia para estudiar el impacto de MXFP4/MXFP8/W8A16 en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados son métricas de rendimiento del motor y calidad de cuantización:

| Metrica | Prime | Day-0 | Referencia FP32 |
|---|---|---|---|
| Decodificación mediana con especulación (tok/s) | 147,58 | 121,39 | — |
| Decodificación mediana sin especulación (tok/s) | 106,39 | 92,87 | — |
| Código con especulación (tok/s) | 147,87 | — | — |
| Matemáticas con especulación (tok/s) | 156,44 | — | — |
| Razonamiento con especulación (tok/s) | 154,24 | — | — |
| Multilingüe (mejor) con especulación (tok/s) | 171,86 | — | — |
| Roleplay (peor) con especulación (tok/s) | 128,33 | — | — |
| Tokens por ronda de verificación | 2,02 | 1,98 | — |
| Dos flujos agregados (tok/s) | 142,20 | 115,57 | — |
| Perplejidad WikiText-2 (12.288 tokens) | 7,8892 | 7,8977 | 7,8871 |
| Top-1 agreement WikiText-2 | 95,51% | 95,48% | — |
| Mean KL WikiText-2 | 0,00911 | 0,00895 | — |
| EAR WikiText-2 | 96,31% | — | — |

Rendimiento por longitud de contexto (Prime):

| Contexto | Prefill (tok/s) | Decodificación (tok/s) |
|---:|---:|---:|
| 1K | 4.170 | 106,17 |
| 8K | 4.621 | 100,87 |
| 32K | 4.349 | 98,15 |
| 100K | 3.676 | 90,41 |

## Requisitos de hardware

- Memoria unificada: 96 GB o más en Apple Silicon con soporte de Metal 4 (el paquete ocupa 69,49 GB y el servidor se lanza con `NEMOCHONK_CAP=16384`).
- GPU recomendada: Apple M5 Ultra (hardware del benchmark); cualquier chip Apple Silicon con 96 GB o más y Metal 4 debería ser compatible, aunque no se reportan mediciones en otros chips.
- No es compatible con GPUs consumer NVIDIA ni AMD: el motor DankAttn es específico para Metal 4 en Apple Silicon.
- Despliegue: motor DankAttn (repositorio `github.com/Dankpaws/DankAttn`), con el script `server/nemochonk_serve.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 147,58 tok/s medianos con especulación y 106,39 tok/s sin especulación en M5 Ultra; prefill de 4.170 tok/s a 1K y 3.676 tok/s a 100K.
- La opción `DANKATTN_NC_MTP_LMHEAD=64k` limita el drafting MTP a una lista corta de 64K desde la cabeza de salida BF16 existente, usando 1 MiB de buffer de IDs y 0 RAM adicional de pesos.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-DankAttn-Prime | 95B / 7B (MoE) | No disponible (benchmark hasta 100K) | 147,58 tok/s en M5 Ultra (spec on) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Dankpaws) |
| NemoChonk-Nano-95B-A7B-Preview-DankAttn (Day-0) | 95B / 7B (MoE) | No disponible | 121,39 tok/s en M5 Ultra (spec on) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Dankpaws), deprecado |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B (MoE) | No disponible | No disponible en la información proporcionada | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |

## Limitaciones y advertencias

- Restricción de hardware severa: solo funciona en Apple Silicon con Metal 4 y 96 GB o más de memoria unificada; no hay soporte para CUDA, ROCm ni CPU.
- Requiere una versión de DankAttn con soporte `gdp_w8a16`; motores anteriores se detienen en la carga con un mensaje de actualización.
- El formato de pesos es propietario del motor DankAttn (shards `pack-*.bin`), no safetensors ni GGUF estándar, lo que limita la portabilidad a otras herramientas.
- La licencia Mistral 5 Ecosystem Open-Weight License es de tipo "other" y puede imponer restricciones al uso comercial; es necesario revisar `LICENSE.md` antes de desplegar en producción.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- El paquete Day-0 está deprecado; Prime es la versión recomendada.
- La cuantización MXFP4 en los expertos MoE introduce una pequeña degradación de perplejidad frente a FP32 (+0,0021 en WikiText-2), aunque la paridad bit-exacta de la decodificación especulativa está verificada.

## Enlaces

- Hugging Face: https://huggingface.co/Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn-Prime
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paquete Day-0 deprecado: https://huggingface.co/Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn
- Motor DankAttn: https://github.com/Dankpaws/DankAttn
- Benchmark completo: https://bench.dankpaws.com/run/2026-12-18-nemochonk-nano-95b-a7b-prime-m5-ultra.html
- Licencia: LICENSE.md (referenciado en la model card del repositorio)
