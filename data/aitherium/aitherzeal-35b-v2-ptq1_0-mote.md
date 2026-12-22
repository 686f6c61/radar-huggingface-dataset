# Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE

## Resumen

AitherZeal-35B-v2-PTQ1_0-MoTE es una cuantización ternaria (PTQ1_0) del modelo Qwen/Qwen4-35B-A3B, publicada por Aitherium bajo licencia ORRL-1.0. Se trata de un modelo de mezcla de expertos (MoE) multimodal con capacidades de visión, entrenado mediante destilación secuencial y QAT (Quantization-Aware Training) con congelación del profesor y dropout estocástico de router (p = 0,08). El objetivo es ofrecer un modelo de 35B con pesos ternarios (1,75 bpw en expertos enrutados) que quepa en GPUs de gama de consumo y estaciones de trabajo de 12 a 32 GB.

El modelo destaca por su contexto declarado de 1 millón de tokens, soporte de decodificación especulativa mediante cabezas MTP (Multi-Token Prediction) de una capa, y capacidades de tool calling y visión nativa a través de proyectores mmproj. El repositorio incluye el GGUF principal (8,81 GiB en GPU), dos cabezas MTP, dos proyectores de visión y una variante podada de 128 expertos para portátiles de 12 GB. Según el autor, alcanza 73,8 % en una suite propia de 345 tareas y 148-179 tok/s en una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (MoTE, Mixture-of-Ternary-Experts) basado en Qwen4-35B-A3B |
| Parametros totales | 39.401.452.672 (metadatos Hub); variante principal con 8,81 GiB en GPU y 21,93 GiB totales en GGUF |
| Parametros activos | No disponible |
| Longitud de contexto | 1.000.000 tokens (declarado; 1.016.167 tokens verificados por el autor) |
| Tipos de cuantizacion | PTQ1_0 (tipo GGUF 143, rotacion Walsh-Hadamard por bloques de 512, 1,75 bpw en expertos enrutados); Q5_0 en Per-Layer Embeddings; Q8_0 y F16 en proyectores de vision |
| Idiomas soportados | Ingles (en) |
| Licencia | ORRL-1.0 (other) |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (Apache-2.0) y se somete a un proceso de dos etapas: destilacion secuencial a nivel de secuencia mediante SFT, seguida de Quantization-Aware Training con profesor congelado y divergencia KL simetrica. Durante el QAT se aplica dropout estocastico de router con probabilidad 0,08 y se exporta a escala entrenada con cuantizacion ternaria PTQ1_0. La rotacion Walsh-Hadamard por bloques de 512 se usa para reducir el error de cuantizacion en los expertos enrutados.

La arquitectura es un MoE multimodal con torre de vision de 27 capas ViT y un merger espacial 2x2. El repositorio incluye cabezas MTP de una capa para decodificacion especulativa (blk.40 v2 de 236,08 MiB y v1 de 252,58 MiB) que permiten entre 2,8 y 4,3 tokens por paso. Los Per-Layer Embeddings se almacenan en Q5_0 en RAM del host (13,11 GiB), lo que reduce la huella en GPU. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Capacidades de codigo y edicion de JSON/codigo (el autor reporta 168-179 tok/s en estas tareas con MTP).
- Vision nativa: entrada image-text-to-text con torre ViT de 27 capas y merger 2x2; OCR de planos de ingenieria y medidores (4/4 segun el autor).
- Tool calling / function calling en formato OpenAI (5/5 segun el autor).
- Soporte de agentes y razonamiento multi-paso (workflow y routing_model al 93,33 % en la suite del autor).
- Contexto largo de hasta 1M tokens con KV cache en tq2 (4,805 GiB en RTX 5090).
- Decodificacion especulativa mediante cabezas MTP con paridad greedy sin perdidas hasta 16K de contexto.
- LoRAs intercambiables en caliente de 25-36 MiB.
- Capacidad multimodal de audio: no disponible en esta variante (mencionada en otra variante de la familia).

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con 8,81 GiB en GPU y tool calling OpenAI, se puede integrar en editores y pipelines de CI/CD para autocompletado, refactorizacion y edicion de JSON/codigo con latencias de 168-179 tok/s en RTX 5090.
- Agente autonomo multi-paso: el soporte de workflow y routing_model (93,33 % en la suite del autor) permite orquestar tareas encadenadas con llamadas a herramientas en entornos locales sin coste de API.
- Analisis de documentos tecnicos con vision: la torre ViT y el merger 2x2 permiten OCR de planos de ingenieria y medidores (4/4 segun el autor) con codificacion visual de 118-127 ms en RTX 5090.
- Procesamiento de contexto muy largo: con 1M de tokens y KV cache tq2 de 4,805 GiB, es adecuado para analisis de repositorios completos, contratos extensos o transcripciones largas en una sola pasada.
- Despliegue en portatiles de 12 GB: la variante podada de 128 expertos (5,49 GiB en GPU, 18,61 GiB total) permite inferencia local a 55-73 tok/s en portatiles de 12 GB.
- Servidor de inferencia con vLLM o llama.cpp: el formato GGUF y la compatibilidad con endpoints permiten exponer el modelo como API compatible con OpenAI en infraestructura propia.
- Generacion aumentada por recuperacion (RAG) con vision: combina contexto de 1M tokens con entrada de imagenes para responder preguntas sobre documentos mixtos texto-imagen.

## Benchmarks y rendimiento

Los datos disponibles provienen exclusivamente de la suite propia del autor (AitherBench, 345 tareas deterministas de 23 dimensiones) y de mediciones de velocidad en RTX 5090. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Resultado | Contexto |
|---|---|---|
| AitherBench (345 tareas) | 0,7377 +/- 0,0029 | Variante principal, RTX 5090 |
| tool_reach | 0,9333 | AitherBench |
| workflow | 0,9333 | AitherBench |
| routing_model | 0,9333 | AitherBench |
| Contexto largo (36K-1M+) | 24/24 (100 %) | 86,9-90,1 tok/s batch=1, TTFT 116-218 ms |
| MTP v1 (codigo/JSON) | 168,17-179,33 tok/s | 18/18 paridad greedy hasta 16K |
| MTP v2 (blk.40) | 2,8-4,3 tok/step | 0 diferencias greedy en RTX 5090 y DGX Spark |
| Vision encode | 118,14-126,82 ms | 57,11-57,66 tok/s decode, 132,93 tok/s E2E |
| Variante 128E podada | 66,7 % (228/345) | 55-73 tok/s en portatil 12 GB |

## Requisitos de hardware

- VRAM para inferencia: 8,81 GiB en GPU para la variante principal (21,93 GiB totales con 13,11 GiB de Per-Layer Embeddings en RAM del host); 5,49 GiB en GPU para la variante podada 128E (18,61 GiB totales); 580,7 MiB (Q8_0) o 855,9 MiB (F16) adicionales para el proyector de vision; 236-253 MiB para la cabeza MTP.
- GPU recomendadas: RTX 5090 (mediciones del autor: 148-179 tok/s con MTP, 86,9-90,1 tok/s batch=1 en contexto largo); DGX Spark (verificado para MTP v2); estaciones de trabajo de 12-32 GB.
- Cabe en GPU de consumo: si, en GPUs de 12 GB o mas (variante 128E para 12 GB; variante principal para 16-32 GB).
- Opciones de despliegue: llama.cpp (formato GGUF), Ollama, vLLM (compatibilidad con endpoints), awzeal-core (runtime propio del autor, instalacion via `curl -fsSL a30.sh/zeal | sh`).
- Latencia y throughput: TTFT en cache de 116-218 ms; 86,9-90,1 tok/s batch=1 en contexto largo; 168-179 tok/s con MTP en codigo/JSON; 132,93 tok/s E2E en vision; 55-73 tok/s en portatil de 12 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B-v2-PTQ1_0-MoTE | 39,4B totales (8,81 GiB GPU) | 1M | 73,8 % AitherBench (autor) | ORRL-1.0 | Hugging Face, GGUF |
| AitherZeal-35B-v2.1-PTQ1_0-MoTE | 35B (MoE) | 1M | 0,8894 en AitherBench 65 items (autor) | ORRL-1.0 | Hugging Face |
| AitherZeal-35B-Engineer-v1-Mixed | 35B (MoE) | no disponible | 75,42 % en codigo (autor) | ORRL-1.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE) | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado solo en ingles, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; los benchmarks son de una suite propia del autor, no de evaluaciones independientes.
- Limitaciones de contexto o idioma: contexto declarado de 1M tokens, pero las mediciones de paridad greedy sin perdidas con MTP solo se verifican hasta 16K; el soporte multilingue se limita a ingles.
- Restricciones de licencia: licencia ORRL-1.0 (other), no Apache-2.0 como el modelo base; es necesario revisar el archivo LICENSE antes de uso comercial.
- Caveats para produccion: los datos de rendimiento provienen del autor y de su suite AitherBench, no de benchmarks estandar; el runtime awzeal-core es propio del autor; la cuantizacion ternaria PTQ1_0 puede afectar la precision en tareas fuera de las evaluadas; los Per-Layer Embeddings requieren 13,11 GiB de RAM del host adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante v2.1: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Variante Engineer: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- Variante Orchestrator: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- AitherCore Anima 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- AitherApex 552B: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- Repositorio awzeal-core: https://github.com/Aitherium/awzeal-core
- Blog de ingenieria: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
- Aither Model Forge: https://app.aitherium.com/forge/models
- Paper referenciado (arxiv): https://arxiv.org/abs/2504.11651
