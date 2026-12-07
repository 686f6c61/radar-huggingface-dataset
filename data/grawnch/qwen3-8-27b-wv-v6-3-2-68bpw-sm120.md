# Grawnch/Qwen3.8-27B-WV-v6.3-2.68bpw-SM120

## Resumen

Qwen3.8-27B-WV-v6.3-2.68bpw-SM120 es un checkpoint cuantizado a 2,68 bits por peso (2,6789 bpw efectivos, 8,63 GiB en disco) del modelo base Qwen/Qwen3.8-27B, publicado por el usuario Grawnch bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un empaquetado optimizado para GPUs NVIDIA Blackwell (sm_120) mediante la técnica propietaria "wave-quant", que incluye decodificación especulativa con Multi-Token Prediction (MTP) calibrada en la capa 64 y un runtime SASS precompilado.

El modelo base Qwen3.8-27B es un transformer híbrido de 64 capas con 27.000 millones de parámetros, orientado a generación de texto, razonamiento, código y conversación. Esta versión cuantizada reduce el peso en disco a menos de 9 GiB, lo que permite ejecutarlo en GPUs de consumo Blackwell con 12 GB o más, manteniendo modos de razonamiento (etiquetas think) y soporte de tool calling.

Su relevancia actual radica en que demuestra que un modelo de 27B puede servirse con latencias competitivas (97 tok/s en decodificación simple, hasta 182 tok/s con decodificación especulativa) en hardware de gama alta para consumidores, gracias a la combinación de cuantización agresiva, MTP y un runtime especializado. La contrapartida es una dependencia fuerte del ecosistema del autor (runtime propio, GPU Blackwell, Linux x86_64).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 64 capas (modelo base Qwen3.8-27B), cuantizado con wave-quant; incluye cabeza MTP para decodificación especulativa |
| Parametros totales | 27.000 millones (modelo base); checkpoint cuantizado a 2,68 bpw |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens en la configuración de servicio documentada (--max-seq 8192); el máximo del modelo base no se especifica |
| Tipos de cuantizacion | 2,68 bpw (2,6789 bpw efectivos) mediante wave-quant; formato propietario empaquetado para sm_120 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards: globals.safetensors, layers_00_03.safetensors a layers_60_63.safetensors, mtp.safetensors) + sm120_manifest.json; incluye wheel SASS sm_120 precompilado |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base Qwen/Qwen3.8-27B, un transformer de 64 capas. La modificación principal introducida por Grawnch es la cuantización wave-quant a 2,68 bpw, que comprime los pesos a 8,63 GiB en disco manteniendo (según el autor) un presupuesto de pesos calibrado. Además, se añade una cabeza de Multi-Token Prediction (MTP) calibrada en la capa 64, que actúa como decodificador especulativo: predice varios tokens por paso y el modelo principal los verifica, acelerando la generación.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo fases de RLHF o DPO. Tampoco se detalla la composición de los datos de calibración usados para la cuantización. La innovación técnica destacable es el empaquetado "native Blackwell": los shards están aplanados en la raíz del repositorio y se acompañan de un runtime SASS-only precompilado (qfn_sm120_unified v22.4.0) que soporta sm_80–sm_120a en Linux y Windows, con endpoints compatibles con OpenAI, Anthropic Messages API y OpenAI Responses API.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat incluida (chat_template.jinja).
- Razonamiento con modo "thinking": emite etiquetas think que el runtime puede separar en `delta.reasoning_content` o mantener inline en `content`.
- Generación de código, matemáticas y JSON: el autor reporta velocidades de decodificación especulativa específicas para estos dominios (code 150,08 tok/s; math 182,69 tok/s; json 181,04 tok/s).
- Tool calling / function calling: soporte completo de `tools`, respuestas multi-turno con `role: "tool"` y streaming de `tool_calls` tipados con `finish_reason: "tool_calls"`.
- Razonamiento agéntico multi-paso: endpoints nativos para Claude Code (Anthropic Messages API) y Codex CLI (OpenAI Responses API).
- Decodificación especulativa con MTP, con streaming incremental de tokens especulativos.
- Formato FIM (fill-in-the-middle) mediante el token `<|fim_prefix|>` en el endpoint `/v1/completions`.
- Control de presupuesto de razonamiento (`thinking_token_budget`), guardas anti-repetición y `response_format` con `json_object` / `json_schema`.
- Batching continuo para peticiones concurrentes.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Asistente de código en local: con 27B de parámetros y soporte FIM y tool calling, puede integrarse en editores o CLIs (Codex CLI, Claude Code) mediante los endpoints compatibles, ejecutándose en una RTX 5090 de 32 GB con el perfil `--force-32gb`.
- Generación de código en pipelines de CI/CD: el endpoint `/v1/completions` con FIM permite autocompletar parches y tests; la decodificación especulativa (150 tok/s en código) reduce el tiempo de generación en tareas repetitivas.
- Atención al cliente automatizada: el batching continuo (hasta 536,6 tok/s con B=16) y la ventana de 8K tokens permiten gestionar varias conversaciones concurrentes en una sola GPU RTX PRO 6000.
- Agentes autónomos con herramientas: el soporte de `tool_calls` con streaming incremental de argumentos y los endpoints para Claude Code y Codex CLI lo hacen adecuado para orquestar agentes que llaman APIs externas.
- Extracción de datos estructurados: `response_format` con `json_schema` y el modo de decodificación especulativa para JSON (181 tok/s) permiten generar salidas JSON validadas en pipelines de ingestión.
- Razonamiento matemático asistido: el modo thinking con presupuesto de tokens configurable y la velocidad en matemáticas (182,69 tok/s) sirven para resolución de problemas paso a paso en entornos educativos o de análisis.
- Despliegue en hardware de consumo: el perfil `--force-12gb` mantiene menos de 11 GiB residentes con MTP y KV de 8K, lo que permite servir el modelo en GPUs Blackwell de 12 GB para prototipos y demos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de throughput verificadas en una RTX PRO 6000 (sm_120a) con el runtime v1.5.1:

| Metrica | Contexto / lote | Resultado medido |
|---|---|---|
| Decodificación simple M=1 | B=1 | 97,34 tok/s |
| Decodificación especulativa (código) | B=1 | 150,08 tok/s |
| Decodificación especulativa (matemáticas) | B=1 | 182,69 tok/s |
| Decodificación especulativa (JSON) | B=1 | 181,04 tok/s |
| Decodificación especulativa (prosa) | B=1 | 138,69 tok/s |
| Decodificación por lotes | B=4 / B=8 / B=16 (ctx 2K) | 176,3 / 365,2 / 536,6 tok/s |
| Prefill | S=512 | 4.383,4 tok/s (116,81 ms) |
| Prefill | S=2.048 | 4.943,0 tok/s (414,32 ms) |
| Prefill | S=8.192 | 4.584,3 tok/s (1.786,98 ms) |
| Prefill | S=32.768 | 3.521,9 tok/s (9.304,14 ms) |

## Requisitos de hardware

- VRAM estimada: menos de 11 GiB residentes con MTP y KV de 8K en el perfil de 12 GB; el checkpoint ocupa 8,63 GiB en disco.
- GPU soportadas: NVIDIA Blackwell sm_120, concretamente RTX PRO 6000 (96 GB), RTX 5090 (32 GB) y GPUs de consumo Blackwell con 12 GB o más. El runtime universal cubre sm_80–sm_120a, pero el checkpoint está empaquetado específicamente para sm_120.
- Cabe en GPU de consumo: sí, en RTX 5090 (perfil `--force-32gb`) y en Blackwell de 12 GB (perfil `--force-12gb`).
- Sistemas operativos: Linux x86_64 (requisito del quick start); el runtime universal indica soporte también para Windows.
- Software: Python 3.13, torch 2.14.1+cu130 (CUDA 13.0), transformers >= 5.22.1, safetensors; runtime wv_universal_runtime v1.5.2 y wheel qfn_sm120_unified.
- Opciones de despliegue: servidor propio del runtime (`python -m qfn_sm120_unified.serve`) con endpoints OpenAI SSE, Anthropic Messages API, OpenAI Responses API y `/v1/completions`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 116,81 ms para 512 tokens y 9.304,14 ms para 32.768 tokens; decodificación de 97,34 tok/s en modo simple y hasta 536,6 tok/s en lote de 16 (cifras del autor en RTX PRO 6000).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-WV-v6.3-2.68bpw-SM120 | 27B | 8.192 (config. de servicio) | 2,68 bpw wave-quant | Apache 2.0 | Requiere GPU Blackwell sm_120 y runtime propietario |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | pesos completos (bf16/fp16 presumiblemente) | Apache 2.0 | Sin cuantizar; mayor VRAM, ecosistema estándar (transformers) |
| Alternativas de 27B cuantizadas a ~3 bpw en GGUF/AWQ | ~27B | variable | 3–4 bpw | según modelo base | Compatibles con llama.cpp/vLLM; no requieren Blackwell |

No se dispone de datos de benchmarks de calidad para establecer una comparación de rendimiento frente a alternativas. La comparativa se limita a parámetros, contexto, licencia y requisitos de despliegue.

## Limitaciones y advertencias

- Dependencia de hardware: el checkpoint está empaquetado para sm_120 (Blackwell); no funcionará en GPUs Ampere, Ada u Hopper sin reempaquetado.
- Dependencia de software propietario: requiere el runtime wv_universal_runtime y la wheel qfn_sm120_unified del autor; no es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- La cuantización a 2,68 bpw es muy agresiva; es probable una degradación de calidad respecto al modelo base, aunque no se publican evaluaciones que la cuantifiquen.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Contexto de servicio limitado a 8.192 tokens en la configuración documentada, aunque el modelo base podría soportar más.
- La model card menciona etiquetas think; el runtime las gestiona, pero su manejo incorrecto puede filtrar razonamiento interno en la salida visible.
- Licencia Apache 2.0 permite uso comercial, pero las dependencias del runtime del autor pueden tener condiciones propias no detalladas.
- El repositorio tiene muy poca tracción (1 like, ~2.035 descargas) y un único mantenedor; no hay garantías de soporte a largo plazo.
- Los benchmarks publicados son solo de throughput en un hardware concreto (RTX PRO 6000); no hay datos de calidad ni de latencia en otras GPUs.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Grawnch/Qwen3.8-27B-WV-v6.3-2.68bpw-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de binarios del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
- Wheel del instalador del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/wheels/wv_runtime_installer-1.5.2-py3-none-any.whl
