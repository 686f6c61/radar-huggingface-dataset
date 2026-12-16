# FastFlowLM/Gemma4-26B-A4B-IT-NPU2

## Resumen

Gemma4-26B-A4B-IT-NPU2 es una cuantización en formato `q4nx` del modelo `google/gemma-4-26B-A4B-it` de Google DeepMind, preparada por FastFlowLM para ejecutarse sobre la NPU AMD Ryzen AI (XDNA 2) mediante su runtime `flm`. Se trata de un modelo de mezcla de expertos (MoE) de 25,2B parámetros totales con unos 3,8B activos por token, lo que le permite ofrecer la calidad de un modelo grande a la velocidad de un denso de ~4B.

El modelo es multimodal de entrada (texto e imágenes) y de salida textual, con modo de razonamiento opcional (etiquetas think) y soporte de tool calling. Su relevancia radica en que demuestra que un MoE de 25B puede ejecutarse íntegramente en la NPU integrada de un Ryzen AI MAX+ PRO 395 con 128 GB de DRAM, sin GPU dedicada, manteniendo una fidelidad del 96,0% en top-1 respecto al checkpoint BF16.

El contexto por defecto es de 32.768 tokens y la licencia es Apache 2.0, la misma que el modelo base. Los archivos solo son cargables por FastFlowLM (versión >= v1.0.17), no por otros runtimes como llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida: 30 capas (25 de ventana deslizante de 1024 tokens y 5 globales), hidden size 2816, 128 expertos por capa con 8 activos por token más un MLP denso GELU; encoder de visión de ~550M parámetros |
| Parametros totales | 25,2B |
| Parametros activos | ~3,8B |
| Longitud de contexto | 32.768 tokens (por defecto) |
| Tipos de cuantizacion | Q4_K con importance matrix (atención q/k/v/o, MLP denso, gate/up de expertos, down de expertos y down denso); cabeza de salida en Q8_0; embeddings, router, normas y escalas en BF16/F32; encoder de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (Gemma 4 license) |
| Formato de pesos | `q4nx` (formato propio de FastFlowLM; `model.q4nx` 16,9 GB + `vision_weight.q4nx` 1,32 GB + `tokenizer.json` 32,2 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 30 capas con atención híbrida: 25 capas usan ventana deslizante de 1024 tokens y 5 capas son globales. Cada capa contiene 128 expertos de los que se seleccionan 8 por token, además de un MLP denso GELU. El vocabulario es de 262K tokens y el encoder de visión tiene ~550M parámetros. Esta configuración reduce el coste por token a ~3,8B parámetros activos manteniendo la capacidad representacional de un modelo de 25,2B.

La cuantización se realizó desde el checkpoint BF16 con `llama-quantize` de llama.cpp usando la importance matrix publicada por unsloth, y posteriormente se convirtió a `q4nx`. FastFlowLM comparó tres importance matrices (unsloth, bartowski y el QAT Q4_0 de Google): la de unsloth obtuvo la mayor coincidencia top-1 con BF16 (96,7% frente a 96,6% y 95,4%) y la menor divergencia KL en generación libre (0,031 frente a 0,037 y 0,052). En modo teacher-forced, bartowski fue ligeramente mejor (0,031 frente a 0,034; QAT Q4_0 0,053). No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activable o desactivable (etiquetas think).
- Entrada multimodal: texto e imágenes; salida exclusivamente textual.
- Soporte de tool calling / function calling.
- Capacidades de código y matemáticas (evaluadas en las familias `code` y `reason` de la medición de fidelidad).
- Conversación multi-turno con contexto de 32.768 tokens.
- No dispone de entrada de audio, a diferencia de los modelos Gemma 4 E2B, E4B y 12B.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local en portátiles con Ryzen AI: el modelo se ejecuta íntegramente en la NPU XDNA 2 con un pico de RSS de 19,8 GB, lo que permite desplegar un asistente de 25B en equipos sin GPU dedicada y con 128 GB de DRAM unificada.
- Análisis de documentos con imágenes: al aceptar texto e imagen con un encoder de visión de ~550M parámetros, puede extraer información de capturas, diagramas o documentos escaneados; con 280 tokens de imagen el primer token llega en ~1,4 s.
- Generación de código asistida: el soporte de tool calling y el 97,1% de coincidencia top-1 en la familia `code` lo hacen adecuado para autocompletado y revisión de código en entornos de desarrollo locales.
- Razonamiento multi-paso con modo thinking: la familia `reason` muestra un KL de 0,0170 y un 97,4% de coincidencia top-1 frente a BF16, lo que lo hace fiable para tareas de planificación y resolución de problemas con trazas de razonamiento.
- Agentes con llamadas a herramientas: la familia `tools` alcanza un 96,6% de coincidencia top-1, adecuado para flujos de agente que invocan APIs y ejecutan acciones encadenadas.
- Procesamiento de contexto largo: con 32.768 tokens de ventana y un prefill de 1.242 tokens/s a 32K, es viable para resumir o consultar documentos extensos en local.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos, ejecutándose en hardware de escritorio sin coste de API.

## Benchmarks y rendimiento

Fidelidad frente al modelo BF16 en NPU (teacher-forced, top-20 logprobs, 3.591 posiciones en 8 familias de tareas):

| Familia | Posiciones | KL vs BF16 | Coincidencia top-1 |
|---|---:|---:|---:|
| sweep | 467 | 0,1409 | 91,6% |
| chat | 215 | 0,0547 | 95,3% |
| reason | 1.903 | 0,0170 | 97,4% |
| code | 384 | 0,0341 | 97,1% |
| tools | 178 | 0,0589 | 96,6% |
| long | 18 | 0,0496 | 83,3% |
| vision | 244 | 0,0564 | 94,7% |
| multi | 182 | 0,0618 | 94,5% |
| **all** | **3.591** | **0,0444** | **96,0%** |

Rendimiento en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB DRAM), Ubuntu 24.04, FLM v1.0.17, modo Performance, media de 3 ejecuciones, pico de RSS 19,8 GB:

| Contexto | 1k | 2k | 4k | 8k | 16k | 32k |
|---|---:|---:|---:|---:|---:|---:|
| Prefill (tokens/s) | 1.269 | 1.631 | 1.621 | 1.562 | 1.439 | 1.242 |
| Decode (tokens/s) | 17,6 | 17,4 | 17,2 | 16,8 | 15,8 | 14,3 |

El primer prompt tras la carga tarda unos 80 ms más (prefill de 2K: 1,28 s frente a 1,20 s en caliente). Con una imagen de 280 tokens y un prompt corto, el primer token llega en ~1,4 s. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: pico de RSS de 19,8 GB medido en inferencia; los archivos suman ~18,2 GB (`model.q4nx` 16,9 GB + `vision_weight.q4nx` 1,32 GB).
- Hardware objetivo: NPU AMD Ryzen AI (XDNA 2), probado en Ryzen AI MAX+ PRO 395 (Strix Halo) con 128 GB de DRAM.
- No está pensado para GPU dedicada: el formato `q4nx` solo lo carga FastFlowLM, no llama.cpp, vLLM, TGI ni Ollama.
- Despliegue: FastFlowLM >= v1.0.17 con `flm run gemma4-it:26b-a4b` o `flm serve gemma4-it:26b-a4b`.
- Latencia y throughput: prefill de 1.242–1.631 tokens/s y decode de 14,3–17,6 tokens/s según contexto (medidos en el hardware indicado).
- No es ejecutable en GPU consumer convencionales (RTX 4090, etc.) con este formato de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Gemma4-26B-A4B-IT-NPU2 | 25,2B totales / ~3,8B activos | 32.768 | `q4nx` / FastFlowLM (NPU AMD) | Apache 2.0 | 96,0% top-1 vs BF16; decode 14,3–17,6 tok/s en NPU |
| google/gemma-4-26B-A4B-it (BF16) | 25,2B totales / ~3,8B activos | no disponible | safetensors / runtime estándar | Apache 2.0 | Referencia de fidelidad |
| unsloth/gemma-4-26B-A4B-it-GGUF | 25,2B totales / ~3,8B activos | no disponible | GGUF / llama.cpp | Apache 2.0 | Importance matrix usada como base; 96,7% top-1 vs BF16 |
| QAT Q4_0 de Google (GGUF) | 25,2B totales / ~3,8B activos | no disponible | GGUF | Apache 2.0 | 95,4% top-1 vs BF16; KL 0,052 en generación libre |

La diferencia clave de esta ficha frente a las alternativas GGUF es el runtime: `q4nx` está optimizado para la NPU AMD y no es portable a otros motores.

## Limitaciones y advertencias

- El formato `q4nx` es exclusivo de FastFlowLM; no se puede cargar en llama.cpp, Ollama, vLLM ni TGI.
- Requiere FLM >= v1.0.17 y hardware AMD Ryzen AI (XDNA 2); no funciona en GPU NVIDIA ni en CPU convencional con este formato.
- La familia `long` muestra la peor fidelidad frente a BF16 (83,3% top-1, KL 0,0496), por lo que el rendimiento en contextos muy largos es menos fiable.
- La familia `sweep` presenta la mayor divergencia KL (0,1409), indicativa de mayor degradación en ese tipo de tareas.
- No hay entrada de audio, a diferencia de otros modelos Gemma 4.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos en la documentación proporcionada.
- Licencia Apache 2.0 con enlace a la Gemma 4 license de Google; conviene revisar los términos completos antes de uso comercial.
- El modelo es una cuantización Q4_K: la pérdida de fidelidad frente a BF16 es medible (96,0% top-1, KL 0,0444) y puede afectar a tareas sensibles a precisión.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Gemma4-26B-A4B-IT-NPU2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio FastFlowLM: https://github.com/ROCm/FastFlowLM
- Guía de modelos Gemma en FastFlowLM: https://fastflowlm.com/docs/models/gemma/
- Benchmarks: https://fastflowlm.com/docs/benchmarks/gemma4_results/
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Importance matrix (unsloth): https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
