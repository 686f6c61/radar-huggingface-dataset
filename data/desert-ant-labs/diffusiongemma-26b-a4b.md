# desert-ant-labs/diffusiongemma-26b-a4b

## Resumen

DiffusionGemma 26B-A4B es un modelo de lenguaje de 26.000 millones de parametros con arquitectura de mezcla de expertos (MoE) y decodificacion por difusion de bloques, desarrollado originalmente por Google DeepMind como `google/diffusiongemma-26B-A4B-it`. En lugar de generar tokens de forma autorregresiva uno a uno, el modelo desruidiza bloques de tokens en paralelo mediante atencion bidireccional sobre un lienzo (canvas) de 256 tokens, lo que permite un paralelismo nativo en la decodificacion.

La ficha corresponde a la conversion publicada por desert-ant-labs, que redistribuye los pesos en formato `.antk` cuantizados a 4 bits (edicion Standard 4-bit NL4) para ejecutarse mediante el Desert Ant SDK en Apple Silicon, NVIDIA CUDA, Vulkan y CPU. El modelo base es de codigo abierto bajo licencia Apache 2.0 y esta orientado a generacion de codigo, reescrituras estructuradas y respuestas de razonamiento largas en equipos de escritorio y servidores con 24 GB o mas de memoria.

Su relevancia actual radica en que combina un modelo MoE de 26B con solo 4B de parametros activos por pasada y una decodificacion no autorregresiva por difusion, lo que reduce el coste computacional por token y abre la puerta a despliegues locales con requisitos de memoria contenidos (14,23 GB de pesos en 4 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con decodificacion por difusion de bloques (block-diffusion) y atencion bidireccional sobre canvas de 256 tokens |
| Parametros totales | 26B |
| Parametros activos | 4B por pasada (forward pass) |
| Longitud de contexto | No disponible de forma explicita; el canvas de difusion es de 256 tokens |
| Tipos de cuantizacion | Standard 4-bit NL4 (cuantizacion no lineal a 4 bits en expertos MoE, atencion densa, MLP, self-conditioning y embeddings atados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos convertidos); el Desert Ant SDK se distribuye bajo Desert Ant Labs Source-Available License |
| Formato de pesos | `.antk` (formato propietario del Desert Ant SDK); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

DiffusionGemma 26B-A4B es un modelo de mezcla de expertos (MoE) con 26.000 millones de parametros totales y 4.000 millones activos por pasada. Su rasgo distintivo es el paradigma de difusion de bloques: en lugar de predecir el siguiente token de forma autorregresiva, el modelo desruidiza en paralelo bloques de tokens sobre un lienzo de 256 tokens usando atencion bidireccional. Esto se traduce en una decodificacion no autorregresiva con desenmascaramiento nativo de tokens, sin necesidad de un cabezal especulativo de borrador (draft head) como en la decodificacion especulativa clasica.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La informacion disponible indica que el modelo upstream es `google/diffusiongemma-26B-A4B-it`, que la conversion mantiene los pesos en cuantizacion 4-bit NL4 (no lineal) y que se incluye self-conditioning y embeddings atados (tied embeddings). El muestreador oficial es un sampler con cota de entropia (Entropy-Bound) configurado con `canvas_length=256`, `max_denoising_steps=48`, `entropy_bound=0.1` y temperatura entre 0,8 y 0,4.

## Capacidades

- Generacion de texto y respuestas de razonamiento de longitud media y larga.
- Generacion de codigo, con benchmarks propios reportados sobre suites de Math y Code.
- Reescrituras estructuradas de texto.
- Decodificacion paralela de bloques de tokens mediante difusion (no autorregresiva).
- Control del proceso de denoising mediante opciones de canvas (`LLMDiffusionOptions`), con previsualizacion en vivo del denoising.
- Ejecucion nativa en Apple Silicon (Metal), NVIDIA CUDA, Vulkan y CPU.
- Soporte de streaming de tokens en la API Swift del SDK.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en local: el modelo rinde a 847,7 tok/s en Code (B=1) sobre una RTX 5090 con el SDK, lo que permite integrarlo en flujos de autocompletado o generacion de funciones en estaciones de trabajo con 24 GB de VRAM.
- Reescritura estructurada de documentos: la decodificacion por bloques con atencion bidireccional sobre 256 tokens es adecuada para tareas de reescritura y transformacion de texto donde el modelo puede revisar el bloque completo antes de fijarlo.
- Razonamiento matematico asistido: con 1.259,7 tok/s en Math (B=1) en RTX 5090, el modelo puede resolver problemas paso a paso en aplicaciones interactivas de tutoria o analisis.
- Procesamiento por lotes en servidor: con B=8 agregado alcanza 1.976,1 tok/s en Math y 1.431,7 tok/s en Code, lo que lo hace util para pipelines de generacion masiva de codigo o documentacion en servidores con GPU.
- Despliegue en Apple Silicon: en un Apple M6 (Metal) rinde 94,8 tok/s en Math y 61,9 tok/s en Code con 14,71 GB de memoria pico, adecuado para aplicaciones de escritorio en macOS que requieran inferencia local sin GPU dedicada.
- Asistentes de desarrollo integrados en IDE: el SDK ofrece streaming en Swift y CLI (`da run diffusion-gemma-26b`), lo que facilita su integracion en herramientas de desarrollo para macOS/iOS.
- Evaluacion comparativa de runtimes: el CLI incluye `da bench diffusion-gemma-26b --compare --share`, util para medir latencia y throughput frente a vLLM, llama.cpp o mlx-optiq en el mismo hardware.

## Benchmarks y rendimiento

Rendimiento medido con el sampler oficial Entropy-Bound (`canvas_length=256`, `max_denoising_steps=48`, `entropy_bound=0.1`, temperatura 0,8 a 0,4) y medianas de 3 ejecuciones en hardware inactivo:

| Dispositivo (backend) | Runtime / precision | Batch | Math (tok/s) | Code (tok/s) | Prose (tok/s) | Memoria pico |
|---|---|---|---:|---:|---:|---|
| NVIDIA RTX 5090 (CUDA) | Desert Ant SDK 7.0 (Standard 4-bit NL4) | B=1 | 1.259,7 (pico 1.482,8) | 847,7 (pico 1.143,9) | 324,5 (pico 576,5) | 16,94 GB VRAM (carga 3,8 s) |
| NVIDIA RTX 5090 (CUDA) | vLLM 0.35 (NVFP4, 4-bit equivalente) | B=1 | 1.189,7 | 819,1 | 310,3 | 28,09 GB VRAM (carga en caliente 176,6 s) |
| NVIDIA RTX 5090 (CUDA) | Desert Ant SDK 7.0 (Standard 4-bit NL4) | B=4 (agregado, suite 2 prompts) | 1.771,8 | 1.383,4 | - | 16,94 GB VRAM |
| NVIDIA RTX 5090 (CUDA) | vLLM 0.35 (NVFP4, 4-bit equivalente) | B=4 (agregado, suite 2 prompts) | 1.446,9 | 805,8 | - | 28,09 GB VRAM |
| NVIDIA RTX 5090 (CUDA) | Desert Ant SDK 7.0 (Standard 4-bit NL4) | B=8 (agregado, suite 2 prompts) | 1.976,1 | 1.431,7 | - | 16,94 GB VRAM |
| Apple M6 (Metal) | Desert Ant SDK 7.0 (Standard 4-bit NL4) | B=1 | 94,8 (pico 121,6) | 61,9 | 31,2 | 14,71 GB pico (carga en caliente 0,05 s) |
| Apple M6 (Metal) | llama.cpp PR #24423 (Q4_K_M, 4-bit equivalente) | B=1 | 29,6 | 22,1 | 25,8 | 19,69 GB pico |
| Apple M6 (Metal) | mlx-optiq (OptiQ-4bit, 4-bit equivalente) | B=1 | 16,7 | 19,4 | 4,6 | 19,33 GB pico (carga en caliente 23,45 s) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores son mediciones de throughput y memoria del runtime, no de calidad de tarea.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 14,23 GB de pesos en 4 bits NL4; el modelo requiere al menos 24 GB de memoria unificada o VRAM segun la model card. En RTX 5090 el pico medido es de 16,94 GB de VRAM; en Apple M6, 14,71 GB de memoria pico.
- GPU recomendadas: NVIDIA RTX 5090 (CUDA) con 16,94 GB de VRAM pico; Apple M6 (Metal) con 14,71 GB de memoria pico. No se reportan mediciones en A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) y en Apple Silicon con al menos 24 GB de memoria unificada. La model card indica que el objetivo son equipos de escritorio y servidores, no telefonos.
- Opciones de despliegue: Desert Ant SDK 7.0 (Swift, CLI `da run`, `da bench`, C ABI para CUDA); el modelo tambien se ha evaluado frente a vLLM 0.35 (NVFP4), llama.cpp PR #24423 (Q4_K_M) y mlx-optiq (OptiQ-4bit).
- Latencia y throughput: en RTX 5090 con el SDK, 1.259,7 tok/s en Math, 847,7 tok/s en Code y 324,5 tok/s en Prose (B=1); carga de 3,8 s. En Apple M6, 94,8 tok/s en Math, 61,9 tok/s en Code y 31,2 tok/s en Prose (B=1); carga en caliente de 0,05 s.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| DiffusionGemma 26B-A4B (desert-ant-labs, `.antk` 4-bit NL4) | 26B (MoE) | 4B | Canvas de 256 tokens | Apache 2.0 (pesos) | Hugging Face (formato `.antk`) | Conversion para Desert Ant SDK; decodificacion por difusion de bloques |
| google/diffusiongemma-26B-A4B-it (upstream) | 26B (MoE) | 4B | No disponible | Apache 2.0 | Hugging Face | Checkpoint BF16 original de Google DeepMind |
| vLLM 0.35 con NVFP4 (mismo modelo, runtime distinto) | 26B (MoE) | 4B | Canvas de 256 tokens | Apache 2.0 | Servidor | 28,09 GB VRAM pico en RTX 5090; 1.189,7 tok/s Math B=1 |
| llama.cpp PR #24423 con Q4_K_M (mismo modelo, runtime distinto) | 26B (MoE) | 4B | Canvas de 256 tokens | Apache 2.0 | Local | 19,69 GB pico en Apple M6; 29,6 tok/s Math B=1 |
| mlx-optiq con OptiQ-4bit (mismo modelo, runtime distinto) | 26B (MoE) | 4B | Canvas de 256 tokens | Apache 2.0 | Local (Apple) | 19,33 GB pico en Apple M6; 16,7 tok/s Math B=1 |

No se dispone de comparativas con modelos de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos cuantizados a 4 bits (NL4) son con perdida (lossy) respecto al checkpoint BF16 original.
- Los limites de capacidad, la precision factual y el comportamiento de seguridad heredan los del modelo upstream `google/diffusiongemma-26B-A4B-it`.
- Las respuestas cortas de menos de 30 tokens no amortizan un canvas de denoising de 256 tokens; se recomienda reducir `canvasLength` a 64 o 128 para turnos cortos.
- El modelo requiere al menos 24 GB de memoria unificada o VRAM y esta orientado a equipos de escritorio y servidores, no a telefonos.
- Riesgo de alucinacion: no disponible de forma explicita en la informacion proporcionada, aunque se hereda del modelo upstream.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Restricciones de licencia: los pesos convertidos mantienen Apache 2.0, pero el Desert Ant SDK y el runtime se distribuyen bajo Desert Ant Labs Source-Available License, cuyos terminos completos estan en https://license.desertant.com/. El uso comercial del SDK puede estar sujeto a condiciones adicionales.
- Estado del modelo: Beta.
- El formato `.antk` es propietario del Desert Ant SDK; no es directamente compatible con vLLM, llama.cpp u otros runtimes sin conversion.
- La model card indica que los pesos no han sido entrenados por Desert Ant Labs, sino convertidos desde el modelo de Google DeepMind.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/desert-ant-labs/diffusiongemma-26b-a4b
- Modelo upstream: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Pesos v0.1.0: https://huggingface.co/desert-ant-labs/diffusiongemma-26b-a4b/tree/v0.1.0
- Repositorio Desert Ant Core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Guia de DiffusionGemma: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/diffusion.md
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia Desert Ant Labs Source-Available: https://license.desertant.com/
- Contacto de licencias: licensing@desertant.com
