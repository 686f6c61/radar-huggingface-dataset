# doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.33bpw

## Resumen

`doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.33bpw` es una cuantización asimétrica de precisión mixta del modelo multimodal `Qwen/Qwen4-35B-A3B`, publicada por el usuario doth4580. El modelo base es un MoE híbrido de Qwen con arquitectura GDN + QSA, hiper-conexiones de 4 flujos, embeddings por capa (PLE) de 128 dimensiones, torre de visión ViT de 27 capas y multi-token prediction (MTP) nativo. El checkpoint original en BF16 ocupa 113,68 GB y esta versión lo comprime a 28,17 GB (factor 4,04×), lo que la hace viable en hardware de gama alta con memoria unificada.

La innovación principal es el esquema de cuantización denominado TFQ5 (trellis quantization de ventana de 16 estados, calibrada con Hessian), que asigna bits de forma asimétrica según la sensibilidad de cada matriz SwiGLU: `gate_proj` y `up_proj` a 2,00 bpw y `down_proj` a 3,00 bpw, con protección extra de las capas de frontera y del borrador MTP. Las matrices críticas no enrutadas (embeddings, atención, routers, expertos compartidos, visión) se mantienen en BF16 íntegro.

El resultado es un modelo de 28,2 GB con una perplejidad en held-out de 6,1805 y una concordancia top-1 del 87,80 % frente al BF16 de referencia, orientado a despliegue en una única GB10 de 128 GiB o en GPUs consumer de gran VRAM mediante el contenedor TFP5/PWV5 v5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida GDN + QSA + hiper-conexión de 4 flujos + PLE 128-dim + ViT 27L + MTP nativo (base Qwen4-35B-A3B) |
| Parametros totales | 3.325.242.003 (según safetensors del repo cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | 1M tokens (QSA full-attention con 1M de contexto, según model card) |
| Tipos de cuantizacion | TFQ5 asimétrico: gate/up 2,00 bpw, down 3,00 bpw, frontera 2,0/2,5/3,5 bpw, MTP 2,5/2,5/3,0 bpw, PLE NVFP4 4,50 bpw, resto BF16 |
| Idiomas soportados | en, zh, code |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, contenedor TFP5 v5 / PWV5 v5 (Tensor Core); PLE en `ple_ngram_nvfp4.bin` |

## Arquitectura y entrenamiento

El modelo base combina capas de atención híbrida: 30 subcapas Gated DeltaNet (GDN) y 10 subcapas de atención completa dispersa (QSA) con ventana de 1M tokens, conectadas mediante mezcladores de hiper-conexión de 4 flujos. La parte MoE consta de 40 capas con top-8 routers y expertos SwiGLU compartidos con compuerta. Se añade una tabla de embeddings por capa (PLE) de 128 dimensiones con 160.003.584 filas, una torre de visión ViT de 27 capas en BF16 y un módulo MTP para decodificación especulativa.

Esta ficha no entrena el modelo: cuantiza el checkpoint BF16 de 113,68 GB. La calibración usa un corpus de 384 × 1.024 = 393.216 tokens y una etapa de calibración Hessiana post-cuantización (`H_down`) para `down_proj`, con H_SNR entre 18,7 y 26,0 dB (media 19,81 dB). El esquema extiende los principios de SealKV (arxiv:2612.02036) de MoEs de 2 matrices ReLU² a MoEs SwiGLU de 3 matrices. Las 31.488 matrices de expertos cuantizadas están verificadas con XXH64. No se dispone de detalles sobre el dataset de preentrenamiento ni sobre el proceso de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text (pipeline declarado).
- Procesamiento de imágenes mediante torre ViT de 27 capas en BF16.
- Generación de código (etiqueta `code` en idiomas soportados).
- Contexto largo de hasta 1M tokens gracias a las subcapas QSA de atención completa dispersa.
- Decodificación especulativa nativa mediante MTP, con protección específica del borrador para no degradar la aceptación.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en una única GB10 de 128 GiB: el checkpoint de 28,17 GB más la tabla PLE de 11,52 GB caben en memoria de dispositivo, permitiendo servir el modelo sin paralelismo de tensor.
- Procesamiento de documentos largos con imágenes: la ventana de 1M tokens y la torre ViT permiten resumir informes extensos con figuras en una sola pasada.
- Generación de código en pipelines locales: el soporte de etiqueta `code` y el tamaño reducido permiten integraciones en entornos con VRAM limitada frente al BF16 original.
- Evaluación de fidelidad de cuantizaciones: la model card publica PPL, KL y top-1 frente a BF16, útil como referencia para comparar esquemas de compresión en MoEs SwiGLU.
- Investigación en decodificación especulativa: la protección del módulo MTP permite estudiar la aceptación del borrador bajo cuantización agresiva.
- Escenarios bilingües inglés-chino: atención al cliente o análisis de contenido en esos dos idiomas, los únicos declarados.
- Streaming de la tabla PLE desde SSD: con `--ple-offload ssd` se puede reducir la huella en memoria de dispositivo para entornos con menos de 128 GiB.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad held-out (FP64, 248.320 vocab) | 6,1805 (ΔPPL −0,0806 vs. BF16) |
| KL(T=1.0) | 0,17015 nats |
| KL(T=0.7) | 0,23856 nats |
| Concordancia top-1 | 87,80 % |
| H_SNR de `down_proj` (etapa 2) | 18,7–26,0 dB (media 19,81 dB) |
| SNR medio de la tabla PLE | 21,21 dB |
| Compresión vs. BF16 | 4,04× (113,68 GB → 28,17 GB) |

Evaluación sobre 64 × 1.024 secuencias (65.472 predicciones), con 0 solapamiento de 32-gramas con el corpus de calibración. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 28,17 GB de pesos más 11,52 GB de tabla PLE si se mantiene en dispositivo; aproximadamente 40 GB en total, más overhead de activaciones y KV cache.
- GPU recomendadas: NVIDIA GB10 (128 GiB) para el despliegue completo en un solo dispositivo; A100/H100 de 80 GB como alternativa.
- GPU consumer: no cabe en RTX 4090 (24 GB) con la PLE en dispositivo; posible con `--ple-offload ssd` y cuantización adicional de la PLE, aunque no confirmado.
- Opciones de despliegue: librería `custom` con contenedor TFP5/PWV5 v5; soporte de vLLM, llama.cpp, Ollama o TGI no disponible en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Bits (gate/up/down) | Tamano | PPL | KL(T=1.0) | Top-1 |
|---|---|---|---|---|---|
| Asym-TFQ5 4.00bpw | 4,0/4,0/4,0 | 34,88 GB | 6,2198 | 0,07273 | 92,51 % |
| Asym-TFQ5 3.33bpw | 3,0/3,5/3,5 | 32,13 GB | 6,2206 | 0,09584 | 91,15 % |
| Asym-TFQ5 3.00bpw | 2,5/3,0/3,5 | 30,75 GB | 6,1763 | 0,11060 | 90,28 % |
| Asym-TFQ5 2.67bpw | 2,0/2,5/3,5 | 29,48 GB | 6,1134 | 0,14763 | 88,74 % |
| Asym-TFQ5 2.33bpw (esta ficha) | 2,0/2,0/3,0 | 28,17 GB | 6,1805 | 0,17015 | 87,80 % |
| RadixArk NVFP4 | no disponible | 46,92 GB | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a inglés, chino y código; el rendimiento en castellano no está evaluado.
- La concordancia top-1 del 87,80 % implica que aproximadamente 1 de cada 8 tokens difiere del BF16, con impacto potencial en tareas de razonamiento sensible.
- El KL de 0,17015 nats a T=1.0 es el más alto de la escalera Asym-TFQ5, señal de mayor divergencia distribucional.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El formato de pesos es propietario (TFP5/PWV5 v5) y depende de una librería `custom`; la portabilidad a otros runtimes no está garantizada.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información.
- El despliegue completo requiere hardware con memoria unificada de 128 GiB o GPUs de 80 GB; el offload a SSD de la PLE puede degradar la latencia.
- No se han publicado benchmarks de tareas (MMLU, HumanEval) que permitan validar el impacto de la cuantización más allá de métricas de fidelidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.33bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4.00bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw
- Variante 3.33bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.33bpw
- Variante 3.00bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.00bpw
- Variante 2.67bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.67bpw
- Referencia NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Paper SealKV: https://arxiv.org/abs/2612.02036
- Paper adicional citado: https://arxiv.org/abs/2611.22019
