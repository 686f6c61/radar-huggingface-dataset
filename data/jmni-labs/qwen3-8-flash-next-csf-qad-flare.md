# JMNI-Labs/Qwen3.8-Flash-Next-CSF-QAD-FLARE

## Resumen

Qwen3.8-Flash-Next-CSF-QAD-FLARE es un paquete de despliegue optimizado, publicado por JMNI-Labs, que sirve el modelo multimodal Qwen3.8-Flash-Next en formato NVFP4/MXFP8 sobre hardware NVIDIA DGX Spark y ASUS GX10 (GB10, arquitectura SM121). No se trata de un modelo entrenado desde cero, sino de una distribución de inferencia preparada con Flare (hyperflare-inference de NVIDIA) que incluye grafos CUDA precompilados, kernels autotuneados y decodificación especulativa mediante DFlash2. El modelo base es local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD, un derivado cuantizado del Qwen3.8-Flash-Next.

La relevancia de este repositorio es práctica: empaqueta dos configuraciones listas para producción, `gb10-tp2` (tensor-parallel sobre dos Sparks mediante ConnectX-7 RoCE) y `gb10-tp1` (un solo nodo con PLE en disco vía io_uring), con métricas de throughput y latencia medidas. El paquete completo ocupa 102 GiB y el repo pesa 352,3 GB, lo que refleja que contiene múltiples revisiones y artefactos.

La licencia es lil-license-1.0 (Local Inference Lab License 1.0), no una licencia open source estándar, lo que condiciona el uso comercial. El pipeline declarado es image-text-to-text, por lo que el modelo subyacente es multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con MoE; cuantización NVFP4/MXFP8 y decodificación especulativa DFlash2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base emplea expertos MoE, pero no se publica el recuento) |
| Longitud de contexto | no disponible explícitamente; el presupuesto de KV cache alcanza 5.791.744 tokens en `gb10-tp2` (C=16) y 2,04M tokens en `gb10-tp1` |
| Tipos de cuantizacion | NVFP4 (expertos A16/A4, draft head), MXFP8 (target lm_head), BF16 de referencia para verificación |
| Idiomas soportados | no disponibles |
| Licencia | lil-license-1.0 (Local Inference Lab License 1.0) |
| Formato de pesos | safetensors / paquete Flare con grafos CUDA precompilados (109 archivos, 102 GiB) |

## Arquitectura y entrenamiento

El modelo base es una variante cuantizada de Qwen3.8-Flash-Next con atención y capas MoE. La distribución FLARE no entrena el modelo: aplica cuantización NVFP4 a los expertos (con dos variantes A16 y A4 para decode y prefill respectivamente), MXFP8 al `lm_head` objetivo y NVFP4 al draft head de DFlash2. Incorpora además técnicas como PDL (Programmatic Dependent Launch) en los grafos de decode, scalar-GDN paralelo, y kernels Triton específicos para SM121.

El sistema de decodificación especulativa DFlash2 utiliza el modelo incoai/Qwen3.8-Flash-Next-DFlash2 como drafter, con hasta 7 tokens draft por ronda y verificación top-k dispersa. Según la model card, el draft head cuantizado a NVFP4 alcanza un factor de aceptación AL=4.000 frente a 3.989 en BF16 sobre 176 trayectorias reales, con una ganancia de 3,1× en velocidad del draft head. El paquete incluye 165 grafos CUDA y 7.146 kernels cargados (57.584 autotuneados y 6.381 desde caché).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO para el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text según el pipeline declarado).
- Razonamiento matemático: la model card reporta 97,65% en GSM8K para la revisión `gb10-tp2`.
- Generación de código: los benchmarks A/B incluyen prompts de tipo `json`, `math` y `sql`, con 187,0 tok/s en JSON, 152,8 tok/s en math y 128,3 tok/s en SQL en C1.
- Decodificación especulativa con DFlash2 (hasta 7 tokens draft por ronda) para acelerar la generación.
- Soporte de tensor-parallel en dos nodos (TP2) sobre ConnectX-7 RoCE y despliegue en un solo nodo (TP1).
- Concurrencia configurable hasta C=16 con `speculative_token_capacity=128` y `prefill_chunk=8192`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking / etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia multimodal en clústeres pequeños: el paquete `gb10-tp2` permite servir el modelo en dos DGX Spark con 145,4 tok/s en pico de coding y prefill de 5.667 tok/s a 128K, adecuado para equipos que no disponen de GPUs de centro de datos.
- Despliegue en un único nodo para prototipado: la revisión `gb10-tp1` ofrece 70,77 GiB de pesos en GPU más 26,82 GiB de PLE, con 3.136 tok/s de prefill y 250,7 tok/s de decode en C16, suficiente para entornos de desarrollo y pruebas.
- Procesamiento de documentos largos: el presupuesto de 5,79M tokens de KV cache en TP2 permite manejar conversaciones y documentos de contexto muy extenso sin recompilar grafos.
- Generación de código asistida en pipelines: los prompts SQL y JSON del benchmark muestran latencias y throughput medidos, útiles para integrar el modelo en herramientas de generación de consultas o serialización estructurada.
- Razonamiento matemático en producción: el 97,65% en GSM8K y los 152,8 tok/s en prompts matemáticos lo hacen viable para asistentes de cálculo y verificación.
- Investigación en decodificación especulativa: el paquete incluye DFlash2 con draft head NVFP4 y métricas de aceptación (AL=4.000), sirviendo como referencia reproducible para estudiar speculative decoding en hardware Blackwell.
- Evaluación de cuantización NVFP4/MXFP8: los artefactos permiten comparar calidad y rendimiento entre variantes A16/A4 y cabezales MXFP8 frente a BF16.

## Benchmarks y rendimiento

| Metrica | Revision previa (`202611260500`) | Revision nueva (`202612060228`) | Delta |
|---|---:|---:|---:|
| C1 Mean (8 prompts) | 115,2 tok/s | 119,9 tok/s | +4,1% |
| C4 Aggregate | 167,3 tok/s | 170,6 tok/s | +2,0% |
| C16 Aggregate | 334,3 tok/s | 351,9 tok/s | +5,3% |
| Prefill 8K | 5.072,1 tok/s | 5.437,4 tok/s | +7,2% |
| Prefill 32K | 5.222,3 tok/s | 5.794,4 tok/s | +11,0% |
| GPU round B=1, W=1 | 21,81 ms | 21,65 ms | -0,7% |
| GPU round B=1, W=8 | 36,51 ms | 35,95 ms | -1,5% |
| GPU round B=4, W=8 | 71,46 ms | 67,99 ms | -4,9% |
| GPU round B=16, W=8 | 158,35 ms | 145,84 ms | -7,9% |

Otros datos reportados: pico de coding de 145,4 tok/s (+21,5%), prefill de 5.667 tok/s a 128K (+9,4% a +12,3%), 97,65% en GSM8K, y en `gb10-tp1` prefill de 3.136 tok/s con decode de 250,7 tok/s en C16. No se han publicado resultados comparativos con MMLU, HumanEval u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NVIDIA DGX Spark o ASUS GX10 con GB10 (SM121). No está pensado para GPUs de centro de datos convencionales.
- Configuración TP2: dos nodos DGX Spark interconectados por ConnectX-7 RoCE, con 121 GiB de memoria unificada por nodo y 38,4 GiB de KV cache por rank.
- Configuración TP1: un solo DGX Spark con 121 GiB; requiere 70,77 GiB de pesos en GPU más 26,82 GiB de PLE en disco (io_uring w=4) o en RAM.
- Pesos cargados por rank en TP2: 37,3 GiB (expertos NVFP4 A16/A4, cabeza MXFP8, draft head NVFP4 y shared_expert replicado).
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) por el tamaño del paquete y la dependencia de SM121.
- Despliegue: Flare (hyperflare-inference de NVIDIA) con grafos CUDA y kernels Triton precompilados; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Arranque en caliente: ~19,5 s (7,6 s pesos, 0,6 s kernels, 6,7 s PLE en RAM, 2,3 s asignación de KV, 0,3 s RoCE de dos carriles).
- Throughput medido: hasta 351,9 tok/s agregados en C16 con TP2 y 145,4 tok/s en pico de coding.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-CSF-QAD-FLARE (este) | no disponible | hasta 5,79M tokens KV (TP2) | 145,4 tok/s coding, 97,65% GSM8K | lil-license-1.0 | Hugging Face (JMNI-Labs) |
| Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD (base) | no disponible | no disponible | no disponible | Local Inference Lab License 1.0 | Hugging Face (local-inference-lab) |
| incoai/Qwen3.8-Flash-Next-DFlash2 (drafter) | no disponible | no disponible | AL=4.000 en verificación | no disponible | Hugging Face (incoai) |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia lil-license-1.0 (Local Inference Lab License 1.0): no es una licencia open source estándar; es imprescindible revisar los términos antes de cualquier uso comercial.
- El paquete está atado al hardware GB10/SM121 y a la pila Flare; no es portable a otras GPUs sin recompilación de kernels.
- El repositorio pesa 352,3 GB e incluye varias revisiones; conviene descargar solo la revisión necesaria.
- Los benchmarks publicados son del autor (JMNI-Labs) y se centran en throughput y latencia, no en calidad general; no se reportan MMLU, HumanEval ni evaluaciones independientes.
- El rendimiento en GSM8K (97,65%) corresponde a una revisión concreta y no debe extrapolarse a otras configuraciones.
- No se especifican sesgos conocidos, idiomas soportados ni riesgo de alucinación en la información disponible.
- La decodificación especulativa con DFlash2 introduce dependencia de un modelo drafter adicional; su calidad afecta a la tasa de aceptación.
- El uso de PLE en disco (io_uring) puede degradar el rendimiento si el almacenamiento no es suficientemente rápido; la variante en RAM requiere más memoria.
- El modelo base está cuantizado a NVFP4/MXFP8; puede haber pérdida de precisión frente a BF16, aunque el autor reporta AL=4.000 frente a 3.989 en BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JMNI-Labs/Qwen3.8-Flash-Next-CSF-QAD-FLARE
- Modelo base: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD
- Licencia: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD/blob/main/LICENSE
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Flare (hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
