# Hooshaai/qwen-2.5-0.5b-fusion-attn-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-fusion-attn-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se ha realizado una "cirugía de atención": 18 de las 24 capas del decoder han sido sustituidas por el operador `fusion_attn` (`FUSIONATTN`) de la librería NeuralOps, un mecanismo de atención híbrida con *block gating* que alterna atención densa (secuencias cortas o cross-attention) y atención dispersa por bloques (secuencias largas). Las 6 capas restantes (índices 3, 7, 11, 15, 19 y 23) conservan la atención GQA original de Qwen2 como anclas de recuperación global, configurando una topología híbrida 3:1.

Tras el transplante, el modelo fue sometido a una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), alineando representaciones ocultas capa a capa con el profesor original. El resultado es un artefacto de investigación sobre eficiencia subcuadrática en modelos causales compactos, no un modelo listo para producción: la perplejidad final (6.215,12) sigue siendo dos órdenes de magnitud superior a la del profesor (15,38).

El interés actual reside en su valor como banco de pruebas reproducible de técnicas de sustitución de operadores de atención y destilación de representaciones en GPUs de consumo (RTX 3090 de 24 GB), con pesos en FP16 y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con atencion hibrida: 18/24 capas `fusion_attn` + 6/24 capas GQA nativas (ratio 3:1) |
| Parametros totales | 535.963.552 (metadatos del Hub); 494M segun la model card para el base |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible explicitamente; evaluado a longitud de secuencia 512. El base Qwen2.5-0.5B soporta hasta 32.768 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP16 completo, 1022,33 MB) + adapter |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión 896, 14 cabezas de query, 2 cabezas KV, dimensión de cabeza 64, RoPE con theta = 1.000.000). La cirugía sustituye 18 bloques de atención por `FUSIONATTN`, un operador híbrido con dos rutas de ejecución: atención densa cuando la secuencia es corta (N <= 128) o en cross-attention, y atención dispersa con *block gating* para secuencias largas. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única `o_proj` sin duplicar. El operador incluye despacho de kernels en tres niveles (CUDA / Triton / PyTorch) y manejo de GQA y RoPE mediante adapter.

La destilación se realizó con la arquitectura de caché offline de representaciones de NeuralOps sobre una RTX 3090 de 24 GB, sin VRAM ocupada por el profesor. La etapa 1 (30% del presupuesto, 136 pasos) congela embeddings, MLPs y `lm_head` y entrena solo módulos de atención y layer norms con AdamW (lr = 2,0e-4, weight decay 0,01, clipping 1,0), minimizando MSE por capa más 0,25 veces (1 - coseno). La etapa 2 (70% del presupuesto, 323 pasos) aplica destilación extremo a extremo con el término coseno elevado a 0,50 y lr = 6,0e-5. La perplejidad pasó de 176.122,80 tras el transplante a 6.215,12 tras la destilación (reducción relativa del 96,47%), partiendo de una línea base del profesor de 15,38.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Razonamiento y generación de código heredados del checkpoint base Qwen2.5-0.5B, aunque degradados por la destilación sobre WikiText-2.
- Atención híbrida con ruta densa para secuencias cortas y ruta dispersa por bloques para secuencias largas.
- Soporte de GQA y RoPE mediante adapter.
- Despacho de kernels CUDA / Triton / PyTorch.
- Tool calling, function calling, modo thinking, visión, audio y capacidades de agente: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como referencia reproducible para medir el coste de sustituir atención softmax por operadores dispersos en modelos pequeños, comparando la perplejidad pre y post destilación (176.122,80 frente a 6.215,12).
- Validación de pipelines de destilación de representaciones: la configuración de dos etapas con caché offline de representaciones permite reproducir el protocolo en una única RTX 3090 sin cargar el profesor en GPU.
- Benchmarking de operadores en la librería NeuralOps: permite verificar el despacho CUDA/Triton/PyTorch de `fusion_attn` y el comportamiento del adapter de GQA y RoPE.
- Estudio de topologías híbridas: la ratio 3:1 con anclas GQA en los índices 3, 7, 11, 15, 19 y 23 permite analizar el impacto de la posición de las capas nativas en la recuperación de contexto.
- Prototipado de modelos compactos en inglés: útil para experimentos de generación de texto en entornos con recursos limitados donde se prioriza el estudio de la arquitectura sobre la calidad final.
- Docencia y divulgación: ejemplo práctico de cirugía de atención y destilación con métricas verificables y artefactos de pesos abiertos.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | GQA softmax causal de referencia |
| Perplejidad del estudiante zero-shot tras el transplante | 176.122,80 | Inmediatamente después de sustituir 18/24 capas |
| Perplejidad del estudiante tras destilación | 6.215,12 | Tras destilación de representaciones en dos etapas |
| Delta absoluto de perplejidad | -169.907,68 | Cambio logrado por la destilación |
| Reducción relativa de perplejidad | 96,47% | Recuperación desde el pico post-cirugía |

Evaluación sobre WikiText-2 (`wikitext-2-raw-v1`, split de validación) a longitud de secuencia 512, batch_size 8, grad_accum 4, en NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB de pesos más overhead de activaciones y KV cache; el repo ocupa 1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3090 (24 GB) fue la hardware usada para la destilación.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: la librería `neuralops` es la referenciada en la model card; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-fusion-attn-wikitext2` | 535,96M | No disponible (evaluado a 512) | 6.215,12 | MIT | Hugging Face |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 | 15,38 | Apache 2.0 | Hugging Face |
| Alternativas de 0,5B (p. ej. SmolLM2-360M, Llama-3.2-1B) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el profesor es la única con datos medidos en la información disponible; el resto de alternativas no cuentan con métricas proporcionadas.

## Limitaciones y advertencias

- Calidad degradada: la perplejidad final (6.215,12) es unas 400 veces superior a la del profesor (15,38), por lo que la generación de texto no es fiable para uso real.
- Entrenamiento restringido a WikiText-2: la destilación sobre un único dataset de validación limita la generalización a otros dominios.
- Solo inglés: la model card declara únicamente `en`.
- Riesgo elevado de alucinación y salidas incoherentes por la brecha de perplejidad frente al base.
- Longitud de contexto efectiva no documentada; la evaluación se realizó a 512 tokens.
- Dependencia de la librería `neuralops` y del operador `fusion_attn`: no se documenta compatibilidad con ecosistemas estándar (transformers, vLLM, llama.cpp).
- Licencia MIT permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene licencia Apache 2.0; conviene revisar la compatibilidad de ambas.
- Artefacto de investigación: no apto para producción sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-fusion-attn-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `fusion_attn`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/fusion_attn.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
