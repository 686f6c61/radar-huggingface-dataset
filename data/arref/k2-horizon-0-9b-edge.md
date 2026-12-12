# arref/K2-Horizon-0.9B-Edge

## Resumen

K2-Horizon-0.9B-Edge es un ajuste fino (fine-tune) del modelo denso IFM/K2-Horizon-0.9B, desarrollado por el usuario arref y publicado bajo licencia Apache 2.0. Se trata de una derivada orientada a dispositivos de borde (edge), calibrada y con capacidades agénticas, que busca mejorar el rendimiento del modelo base en tareas de razonamiento, abstención (saber cuándo no responder) y uso de herramientas (tool-use) sin aumentar el número de parámetros. El modelo conserva la arquitectura del base: transformer denso de aproximadamente 1.078 millones de parámetros (0.9B nominales), 28 capas, atención GQA con 32 cabezas de consulta y 8 de clave/valor, y un contexto nativo de 131.072 tokens mediante YaRN.

La relevancia de esta versión radica en que, según la model card, logra casi duplicar la proyección de Artificial Analysis v5.0.2 en el rango de 0.9B (de 2,72 a ~5,25) mediante una fusión secuencial de LoRAs en BF16 puro, e incorpora un mecanismo ajustable de esfuerzo de razonamiento (reasoning_effort) con tres modos (high, medium, low) que permiten intercambiar calidad por velocidad. Además, se distribuye con cuantizaciones GGUF verificadas (Q8_0, Q6_K, Q4_K_M) que permiten ejecutarlo en menos de 8 GB de RAM, incluyendo soporte para Ollama y llama-server.

El modelo está pensado para despliegues locales en hardware modesto, con capacidades de generación de texto, razonamiento multi-paso, uso de herramientas y abstención calibrada. Su licencia Apache 2.0 y su tamaño compacto lo hacen adecuado para prototipado rápido y aplicaciones en el borde, aunque su entrenamiento y evaluación se centran exclusivamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención GQA (28 capas, 32 cabezas Q / 8 KV, head_dim=64), contexto nativo con YaRN |
| Parametros totales | 1.078.285.824 (~0.9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens nativo (YaRN, factor 16.0, original_context_length=8192) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q4_K_M; pesos base en BF16/FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de IFM/K2-Horizon-0.9B, un transformer denso con atención de consultas agrupadas (GQA) de 28 capas, 32 cabezas de consulta y 8 de clave/valor, con dimensión de cabeza 64. El contexto nativo es de 131.072 tokens gracias a la extensión YaRN (factor 16.0 sobre una longitud original de 8192, con yarn_attn_factor=1.2773). Sobre esta base, el autor aplica una fusión secuencial de LoRAs en BF16 puro en cuatro etapas: W_Stock → +0.75 S1 → +1.0 REP → +1.0 AB_ep3 → +0.75 PostAB_DPO. Esta receta combina ajuste supervisado, repetición y DPO (Direct Preference Optimization) para calibrar la abstención y el uso de herramientas.

La model card indica que el entrenamiento y la evaluación se realizaron con procedencia 100% Apache 2.0 y que se preservó el LICENSE original. No se especifican el número total de tokens de entrenamiento ni la composición exacta del dataset. La innovación técnica principal es el mecanismo de esfuerzo de razonamiento ajustable mediante etiquetas think internas (think, think_fast, think_faster), que permite al modelo alternar entre modos de razonamiento más o menos verbosos, reduciendo el consumo de tokens hasta 4,5 veces en el modo medium con una pérdida de calidad controlada.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modos de esfuerzo de razonamiento (high, medium, low) que ajustan la verbosidad y la velocidad.
- Uso de herramientas (tool calling / function calling) y razonamiento agéntico multi-paso, con mejora significativa en AutomationBench respecto al modelo base (de 0.0000 a 0.1118 AA).
- Abstención calibrada: el modelo aprende a no responder cuando la pregunta es irrelevante o fuera de su conocimiento, con una precisión I→NA:NA→I de 40.8:1 en las evaluaciones reportadas.
- Generación de código: HumanEval 82.93% pass@1 y MBPP-test 52.6% pass@1 en modo high.
- Capacidades multilingües limitadas al inglés (según la model card y los tags).
- No se mencionan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistente local en dispositivos de borde: el modelo puede ejecutarse en menos de 8 GB de RAM con cuantización Q8_0, lo que permite integrarlo en portátiles, mini-PC o dispositivos Apple Silicon para tareas de conversación y razonamiento sin conexión.
- Automatización de atención al cliente con abstención: gracias a su calibración para no responder cuando no sabe, puede gestionar conversaciones multi-turno y derivar a un humano cuando la consulta queda fuera de su ámbito, reduciendo respuestas inventadas.
- Agentes de uso de herramientas en pipelines: su capacidad de tool calling y razonamiento multi-paso permite integrarlo en flujos de automatización que consultan APIs, bases de datos o servicios externos, con un modo de razonamiento rápido para tareas simples.
- Generación de código en entornos con recursos limitados: con HumanEval de 82.93% y un modo medium que reduce tokens y tiempo, puede usarse como asistente de programación local en IDE o scripts de CI/CD para autocompletado y generación de pruebas.
- Procesamiento de documentos largos: con contexto de hasta 131.072 tokens y recall verificado en Needle-in-a-Haystack hasta 93.0K, puede resumir o extraer información de contratos, informes o artículos extensos en una sola pasada.
- Prototipado rápido de agentes conversacionales: su licencia Apache 2.0 y su tamaño compacto permiten experimentar con fine-tunes adicionales o integrarlo en frameworks de agentes sin costes de licencia.
- Evaluación de calibración y abstención en investigación: el modelo sirve como base para estudiar técnicas de DPO y fusión de LoRAs en modelos pequeños, dado que la model card documenta métricas detalladas de precisión y recall de abstención.

## Benchmarks y rendimiento

Los datos provienen de la model card y comparan el modelo final con el base IFM/K2-Horizon-0.9B en BF16 puro con vLLM.

| Benchmark | Stock IFM/K2-Horizon-0.9B | K2-Horizon-0.9B-Edge | Delta |
|---|---|---|---|
| Omni300 x2 seeds (600q) — AA-equiv | 1.875 | 3.845 | +1.969 (IC 95% [+1.643, +2.286], P=1.0000) |
| Omni300 x2 seeds (600q) — Strict | 1.606 | 3.375 | +1.768 (IC 95% [+1.435, +2.103], P=1.0000) |
| AutomationBench ab_fresh_60 x2 (120 rollouts) | 0.0000 | 0.1118 AA | +0.1118 (IC 95% [+0.0693, +0.1594], P=1.0000) |
| plain200 (QA ordinario) | 42.0% | 42.5% | +0.5 pp |
| Irrelevance20 (seguridad de no activación de herramientas) | 19/20 (95.0%) | 19/20 (95.0%) | Paridad |
| HumanEval (164 tareas, pass@1, high) | 85.37% (1.024 tok med, 142.6 s) | 82.93% (788 tok med, 115.4 s) | −23% tokens, 1.24x más rápido |
| MBPP-test completo (500 tareas, pass@1) | 54.4% (32 lh, 1.417 tok med, 469.2 s) | 52.6% (17 lh, 1.156 tok med, 359.8 s) | −47% length hits, −18.4% tokens, 1.30x más rápido |

Modos de esfuerzo de razonamiento (Omni300 Strict / AA-equiv, HumanEval):

| Modo | Omni300 Strict / AA-equiv | Tokens medios Omni300 | HumanEval (164) | Tiempo HumanEval |
|---|---|---|---|---|
| high (por defecto) | 3.320 / 3.765 | 1.956 (25 lh) | 82.93% (136/164) | 115.4 s (1.0x) |
| medium | 3.632 / 3.703 | 437 (2 lh, 4.5x menos) | 75.61% (124/164) | 70.2 s (1.64x más rápido) |
| low | 3.486 / 3.571 | 309 (5 lh) | 71.34% (117/164) | 34.3 s (3.36x más rápido) |

Rendimiento en Apple Silicon con llama-server (GGUF):

| Cuantización | Tamaño en disco | Contexto / KV | Velocidad de decodificación | RSS pico | NIAH verificado | HumanEval-40 local |
|---|---|---|---|---|---|---|
| Q8_0 (recomendado) | 1.07 GiB | 32K / FP16 | 106.7 tok/s | 3.53 GiB | 9.3K, 32.4K | 75.0% (30/40) |
| Q8_0 (contexto largo) | 1.07 GiB | 64K / FP16 | 105.6 tok/s | 4.76 GiB | 60.4K | — |
| Q8_0 (contexto máximo) | 1.07 GiB | 128K / Q8_0 | 101.3 tok/s | 4.90 GiB | 93.0K | 82.5% (33/40) |
| Q6_K | 0.83 GiB | 32K / FP16 | 126.3 tok/s | 3.29 GiB | 9.3K, 32.4K | 77.5% |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 3.1 y 4.9 GiB de RSS total según cuantización y contexto (Q6_K ~3.29 GiB, Q8_0 ~3.53 GiB a 32K, hasta 4.90 GiB a 128K con KV en Q8_0).
- GPU recomendadas: no se especifican GPU dedicadas en la model card; las pruebas se realizaron en Apple Silicon con llama-server. Por tamaño, cabe en GPUs consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) para despliegues de mayor throughput.
- Cabe en GPU consumer: sí, con cuantizaciones GGUF Q8_0 o Q6_K en tarjetas de 8 GB o más.
- Opciones de despliegue: llama.cpp / llama-server, Ollama, vLLM (para BF16), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: 101–154 tok/s en Apple Silicon según cuantización y contexto; en vLLM BF16 con contexto de 65.536 tokens se reportan tiempos de 115.4 s para HumanEval (164 tareas) en modo high y 70.2 s en medium.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| arref/K2-Horizon-0.9B-Edge | ~1.08B | 131.072 | Apache 2.0 | Inglés | Fine-tune calibrado con DPO, tool-use y modos de razonamiento |
| IFM/K2-Horizon-0.9B (base) | ~0.9B | 131.072 | Apache 2.0 | Inglés | Modelo base sin calibrar; menor rendimiento en abstención y tool-use |
| Qwen2.5-0.5B / 1.5B | 0.5B / 1.5B | 32.768 | Apache 2.0 | Multilingüe | Alternativa compacta con soporte multilingüe, sin datos de tool-use específicos en esta comparación |
| Llama 3.2 1B | 1.2B | 131.072 | Llama 3.2 Community License | Multilingüe | Contexto largo y licencia con restricciones comerciales |

No se dispone de datos de benchmarks comparativos directos con estos modelos alternativos en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a modelos de 0.9B; aunque incorpora abstención calibrada, no elimina por completo las respuestas incorrectas.
- Los benchmarks reportados provienen de la model card del autor y no han sido verificados de forma independiente; las métricas de Omni300 y AutomationBench son específicas del conjunto de evaluación del autor.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la procedencia de los datos de entrenamiento del modelo base (IFM/K2-Horizon-0.9B) para confirmar el cumplimiento.
- El contexto máximo de 131.072 tokens requiere configuraciones específicas de YaRN y KV cache; en cuantizaciones Q4_K_M o contextos muy largos puede degradarse la calidad.
- No se especifican sesgos conocidos ni datos demográficos del entrenamiento; se recomienda auditoría previa en producción.
- El rendimiento en tool-use es modesto en términos absolutos (0.1118 AA en AutomationBench), por lo que no es adecuado para agentes críticos sin supervisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/arref/K2-Horizon-0.9B-Edge
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
- Repositorio de llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- vLLM: https://github.com/vllm-project/vllm
