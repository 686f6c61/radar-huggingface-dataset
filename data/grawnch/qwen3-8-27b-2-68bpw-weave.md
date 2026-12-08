# Grawnch/Qwen3.8-27B-2.68bpw-Weave

## Resumen

Qwen3.8-27B-2.68bpw-Weave es un checkpoint cuantizado a 2,68 bits por peso (2,6789 bpw efectivos, 8,63 GiB en disco) del modelo base Qwen/Qwen3.8-27B, publicado por el usuario Grawnch bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una compresión agresiva del modelo Qwen de 27B y 64 capas híbridas, empaquetada junto con un runtime propietario (Weave Universal Runtime, `wv_runtime`) que incluye kernels SASS precompilados exclusivamente para arquitectura NVIDIA Blackwell (`sm_120`).

La relevancia del artefacto reside en su perfil de despliegue: permite ejecutar un modelo de 27B en GPUs Blackwell de consumo con tan solo 12 GB de VRAM (perfil `--force-12gb`, menos de 11 GiB residentes incluyendo MTP y 8K de KV cache), gracias a la cuantización extrema y a la decodificación especulativa Multi-Token Prediction (MTP) calibrada en la capa 64. El paquete incluye un servidor compatible con la API de OpenAI (SSE, tool calling, modo thinking, batching continuo) y endpoints nativos para las APIs de Anthropic y de Responses de OpenAI.

El modelo no es portable fuera del ecosistema Weave: los pesos están en safetensors fragmentados por capas, pero el runtime necesario es un wheel binario SASS-only para `sm_120`, lo que limita su uso a Linux x86_64 (y Windows según la model card) con GPU Blackwell y CUDA 13.0. No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre sus capacidades lingüísticas más allá de lo que declara la model card del cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 64 capas (modelo base Qwen3.8-27B); detalles internos del base no disponibles |
| Parametros totales | 27B (modelo base); presupuesto de pesos cuantizados 2,6789 bpw |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens en el ejemplo de servicio (`--max-seq 8192`); prefill medido hasta 32.768 tokens; máximo del modelo base no disponible |
| Tipos de cuantizacion | 2,68 bpw (wave-quant / Weave), checkpoint pre-empaquetado; no se documentan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors fragmentados por capas (`layers_00_03` … `layers_60_63`, `globals.safetensors`, `mtp.safetensors`), más `sm120_manifest.json`, tokenizer y `chat_template.jinja` |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo Qwen/Qwen3.8-27B, descrito en la model card como un transformer de 64 capas híbridas. La compresión aplicada es "wave-quant" (etiqueta `wave-quant`), que reduce los pesos a 2,6789 bits por peso efectivos, resultando en 8,63 GiB en disco y un repo de 9,3 GB. El empaquetado incluye un módulo de decodificación especulativa Multi-Token Prediction (MTP) calibrado sobre la capa 64, que acelera la generación aceptando tokens candidatos en cada paso.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, la composición de datos ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones del base más allá de la naturaleza híbrida de sus capas. La innovación del artefacto es de despliegue: kernels SASS precompilados para `sm_120`, runtime universal `wv_runtime v1.5.11+` que cubre `sm_80`–`sm_120a`, caché de prefijos asíncrona fijada en memoria (pinned prefix cache) para compartir system prompts y esquemas de herramientas entre peticiones, y batching continuo.

## Capacidades

- Generación de texto conversacional y de prosa, con modo thinking opcional (etiquetas think) que se puede desactivar por petición (`enable_thinking: false`) o limitar con `thinking_token_budget`.
- Generación de código, incluyendo FIM (`<|fim_prefix|>`) a través del endpoint `/v1/completions`, y matemáticas (la model card reporta velocidades de decodificación especulativa específicas para código, matemáticas, JSON y prosa).
- Tool calling / function calling completo: definiciones `tools`, respuestas multi-turno con `role: "tool"`, streaming incremental de argumentos JSON y `finish_reason: "tool_calls"`.
- Soporte de agentes multi-paso mediante endpoints multi-protocolo: OpenAI Chat Completions, Anthropic Messages API (para Claude Code) y OpenAI Responses API (para Codex CLI).
- Salida estructurada con `response_format` (`json_object` / `json_schema`).
- Batching continuo con peticiones concurrentes que comparten la GPU dinámicamente.
- Guardas de razonamiento: `repetition_detection`, `min_tokens`, `stop_token_ids`, recuperación implícita de cierre de thinking.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión o audio: no disponibles.

## Casos de uso

- Despliegue de un modelo de 27B en GPU Blackwell de consumo: con el perfil `--force-12gb` el checkpoint reside en menos de 11 GiB incluyendo MTP y 8K de KV cache, lo que permite servir un modelo grande en una RTX 5090 de 32 GB o en GPUs Blackwell de 12 GB o más.
- Asistente de código en IDE o CLI: el soporte de FIM, tool calling y el endpoint de Responses API permite integrarlo en flujos tipo Codex CLI o Claude Code, con decodificación especulativa reportada a 150,08 tok/s en código.
- Agentes autónomos multi-paso: la combinación de tool calling con streaming incremental de argumentos y endpoints Anthropic/OpenAI permite construir agentes que encadenan llamadas a herramientas sin esperar la respuesta completa.
- Razonamiento matemático interactivo: el modo thinking con presupuesto de tokens (`thinking_token_budget`) y la velocidad de 182,69 tok/s en decodificación especulativa para matemáticas lo hacen adecuado para tutores o verificadores paso a paso.
- Generación de JSON estructurado en pipelines: `response_format` con `json_schema` y la velocidad de 181,04 tok/s en JSON permiten alimentar sistemas de extracción o validación de datos con salida tipada.
- Servicio multi-tenant con caché de prefijos: la caché de prefijos asíncrona compartida entre peticiones (con `cache_salt` para aislamiento por tenant) reduce el coste de prefill en aplicaciones con system prompts largos y esquemas de herramientas repetidos.
- Atención al cliente automatizada: el batching continuo (536,6 tok/s con B=16 a 2K de contexto) y el prefill de 4.943 tok/s a 2.048 tokens permiten atender muchas conversaciones concurrentes en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de throughput medidas en una RTX PRO 6000 (`sm_120a`) con la versión `v1.5.1`:

| Metrica | Contexto / lote | Medido |
|---|---|---|
| Decodificación simple M=1 | B=1 | 97,34 tok/s |
| Decodificación especulativa | B=1, código | 150,08 tok/s |
| Decodificación especulativa | B=1, matemáticas | 182,69 tok/s |
| Decodificación especulativa | B=1, JSON | 181,04 tok/s |
| Decodificación especulativa | B=1, prosa | 138,69 tok/s |
| Decodificación por lotes | B=4 / B=8 / B=16 (2K ctx) | 176,3 / 365,2 / 536,6 tok/s |
| Prefill S=512 | 512 tokens | 4.383,4 tok/s (116,81 ms) |
| Prefill S=2048 | 2.048 tokens | 4.943,0 tok/s (414,32 ms) |
| Prefill S=8192 | 8.192 tokens | 4.584,3 tok/s (1.786,98 ms) |
| Prefill S=32768 | 32.768 tokens | 3.521,9 tok/s (9.304,14 ms) |

## Requisitos de hardware

- VRAM estimada: menos de 11 GiB residentes con MTP y 8K de KV cache en el perfil de 12 GB; el checkpoint en disco ocupa 8,63 GiB.
- GPU compatibles: exclusivamente NVIDIA Blackwell `sm_120`/`sm_120a` (RTX PRO 6000 96 GB, RTX 5090 32 GB, GPUs Blackwell de consumo de 12 GB o más). El runtime universal cubre `sm_80`–`sm_120a` según la model card, pero el checkpoint está empaquetado para `sm_120`.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con `--force-32gb` y en Blackwell de 12 GB con `--force-12gb`.
- Software: Linux x86_64 (y Windows según la model card), Python 3.13, `torch==2.14.1+cu130` (CUDA 13.0), `transformers>=5.22.1`, `safetensors`, y el wheel `qfn_sm120_unified` incluido en `wheels/`.
- Despliegue: servidor propio `python -m qfn_sm120_unified.serve` con endpoints OpenAI, Anthropic y Responses; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (97,34 tok/s en decodificación simple, hasta 536,6 tok/s en lote de 16, prefill de 4.943 tok/s a 2.048 tokens en RTX PRO 6000).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.8-27B-2.68bpw-Weave | 27B | 8K en servicio (prefill hasta 32K) | 2,68 bpw Weave | Apache 2.0 | Runtime Weave, solo Blackwell sm_120 |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | BF16/FP16 original | Apache 2.0 (según base) | vLLM, TGI, transformers |
| Cuantizaciones GGUF/AWQ de 27B | 27B | según base | 4-8 bits típicos | según base | llama.cpp, vLLM, Ollama |

No se dispone de datos de rendimiento de calidad del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y vías de despliegue.

## Limitaciones y advertencias

- Dependencia total del runtime Weave: los pesos no son cargables con transformers, vLLM ni llama.cpp estándar; requieren el wheel `qfn_sm120_unified` y kernels SASS para `sm_120`.
- Restricción de hardware: solo GPUs NVIDIA Blackwell; no funciona en Ampere, Hopper ni en GPUs de otras marcas.
- La cuantización a 2,68 bpw es extremadamente agresiva y puede degradar la calidad respecto al modelo base; no se publican evaluaciones de calidad que lo cuantifiquen.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas más allá de las guardas de repetición del runtime.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe más allá del que tenga el modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el runtime y los binarios SASS son componentes separados cuyo régimen de licencia no se detalla en la model card.
- El contexto de servicio documentado es de 8K tokens; usar contextos mayores requiere configuración adicional no descrita.
- El modelo base Qwen/Qwen3.8-27B no está documentado en la información disponible (fecha, datos de entrenamiento, evaluación), lo que impide verificar afirmaciones sobre sus capacidades.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Grawnch/Qwen3.8-27B-2.68bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime universal (binarios): https://huggingface.co/Grawnch/wv-runtime-binaries
- Requisitos de instalación: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt
