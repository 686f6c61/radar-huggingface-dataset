# Grawnch/Qwen3.8-27B-WV-v6.3-2.68bpw-SM120

## Resumen

Qwen3.8-27B-WV-v6.3-2.68bpw-SM120 es un checkpoint cuantizado a 2,68 bits por peso (2,6789 bpw reales, 8,63 GiB en disco) del modelo Qwen/Qwen3.8-27B, publicado por el usuario Grawnch bajo el formato propietario "Weave" (WV6). El modelo base es un transformer híbrido de 64 capas, y el checkpoint se distribuye con pesos en safetensors aplanados en la raíz del repositorio, junto con una runtime precompilada específica para GPU NVIDIA Blackwell (sm_120).

La relevancia de este checkpoint radica en que comprime un modelo de 27.000 millones de parámetros hasta unos 9,3 GB de repositorio, permitiendo su ejecución en GPU de consumo Blackwell de 12 GB o más, con soporte de decodificación especulativa mediante Multi-Token Prediction (MTP) calibrado en la capa 64. Incluye un servidor compatible con la API de OpenAI (SSE, tool calling, modo thinking) y con la API de Anthropic Messages, lo que facilita su integración en pipelines de agentes y herramientas existentes.

La licencia declarada es Apache 2.0, heredada del modelo base. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 64 capas (modelo base Qwen/Qwen3.8-27B) con MTP especulativo en capa 64 |
| Parametros totales | 27B (modelo base); checkpoint cuantizado a 2,68 bpw |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32.768 tokens en prefill medido; configuración de servidor por defecto con `--max-seq 8192` |
| Tipos de cuantizacion | Weave WV6 a 2,68 bpw (2,6789 bpw efectivos); perfiles de ejecución para 96 GB, 32 GB y 12 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards `layers_00_03` a `layers_60_63`, `globals.safetensors`, `mtp.safetensors`) + wheel binaria `sm_120` en `wheels/` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es un transformer híbrido de 64 capas. El checkpoint de Grawnch aplica una cuantización propietaria denominada Weave (WV6) que reduce el presupuesto de pesos a 2,6789 bits por peso, logrando 8,63 GiB en disco. La cuantización está calibrada específicamente para la arquitectura Blackwell `sm_120` y se acompaña de una runtime SASS-only precompilada (`qfn_sm120_unified`), sin dependencia de Python en el servidor nativo `wv-serve`.

La innovación técnica principal es la inclusión de Multi-Token Prediction (MTP) calibrado en la capa 64 como mecanismo de decodificación especulativa, que acelera la generación entre un 40 % y un 85 % según el dominio (código, matemáticas, JSON, prosa). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; estos datos corresponden al modelo base y no se detallan en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de uso general en modo chat.
- Modo thinking con etiquetas think, con presupuesto de tokens de razonamiento configurable por petición (`thinking_token_budget`) y posibilidad de desactivarlo (`enable_thinking: false`).
- Tool calling / function calling completo: definiciones `tools`, respuestas multi-turno con `role: "tool"` y streaming incremental de argumentos JSON con `finish_reason: "tool_calls"`.
- Razonamiento multi-paso y uso como agente, con endpoints compatibles con OpenAI Responses API (Codex CLI) y Anthropic Messages API (Claude Code).
- Generación de código, incluyendo modo FIM (fill-in-the-middle) mediante el endpoint `/v1/completions` con el token `<|fim_prefix|>`.
- Salida estructurada con `response_format` (`json_object` y `json_schema`).
- Decodificación especulativa con MTP que acelera la generación en código, matemáticas, JSON y prosa.
- Batching continuo con peticiones concurrentes compartiendo GPU dinámicamente.
- Caché de prefijos asíncrona para system prompts y esquemas de herramientas, con aislamiento opcional por inquilino (`cache_salt`).
- Guardas de bucle: detección de repetición, `min_tokens`, `stop_token_ids` y recuperación implícita de etiquetas think.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- **Asistente de código en IDE o CLI**: el modelo soporta tool calling y modo FIM, por lo que puede integrarse en herramientas tipo Claude Code o Codex CLI a través de los endpoints `/v1/messages` y `/v1/responses`, generando parches y llamadas a herramientas con streaming incremental de argumentos.
- **Atención al cliente automatizada**: con 8.192 tokens de contexto por defecto (ampliable a 32.768 en prefill) y batching continuo, puede gestionar conversaciones multi-turno concurrentes con caché de prefijos para reutilizar el system prompt entre peticiones.
- **Generación de código en producción**: la decodificación especulativa alcanza 150 tok/s en código y 181 tok/s en JSON sobre RTX PRO 6000, lo que permite integrarlo en pipelines de CI/CD para generación de tests, documentación o refactorizaciones automáticas.
- **Agentes con razonamiento acotado**: el presupuesto de tokens de thinking por petición permite limitar el coste de razonamiento en agentes autónomos, inyectando el cierre de la etiqueta think sin abortar la respuesta.
- **Servicios de extracción estructurada**: con `response_format` json_schema y modo thinking desactivable, es adecuado para tareas de extracción de datos donde se prioriza latencia sobre razonamiento profundo.
- **Despliegue en estaciones de trabajo con GPU de consumo**: el perfil `--force-12gb` mantiene menos de 11 GiB residentes con MTP y 8K de KV, permitiendo ejecutar un modelo de 27B en GPU Blackwell de 12 GB o más.
- **Backend de aplicaciones multi-tenant**: el aislamiento de caché por `cache_salt`, la API key opcional y las métricas Prometheus (`/metrics`) facilitan el despliegue como servicio compartido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de rendimiento de la runtime sobre RTX PRO 6000 (sm_120a):

| Metrica | Contexto / Batch | Medido (v1.5.1) |
|---|---|---|
| Decode simple M=1 | B=1 | 97,34 tok/s |
| Decode especulativo (codigo) | B=1 | 150,08 tok/s |
| Decode especulativo (matematicas) | B=1 | 182,69 tok/s |
| Decode especulativo (json) | B=1 | 181,04 tok/s |
| Decode especulativo (prosa) | B=1 | 138,69 tok/s |
| Decode por lotes | B=4 / B=8 / B=16 (2K ctx) | 176,3 / 365,2 / 536,6 tok/s |
| Prefill S=512 | 512 tokens | 4.383,4 tok/s (116,81 ms) |
| Prefill S=2048 | 2.048 tokens | 4.943,0 tok/s (414,32 ms) |
| Prefill S=8192 | 8.192 tokens | 4.584,3 tok/s (1.786,98 ms) |
| Prefill S=32768 | 32.768 tokens | 3.521,9 tok/s (9.304,14 ms) |

## Requisitos de hardware

- **VRAM estimada**: menos de 11 GiB residentes en el perfil de 12 GB (con MTP y 8K de KV); el checkpoint en disco ocupa 8,63 GiB.
- **GPU recomendadas**: NVIDIA Blackwell `sm_120` exclusivamente (RTX PRO 6000 96 GB, RTX 5090 32 GB o GPU Blackwell de consumo de 12 GB o más). La runtime incluida es SASS-only para `sm_120`, por lo que no funciona en arquitecturas anteriores sin la wheel universal de `Grawnch/wv-runtime-binaries`.
- **Cabe en GPU de consumo**: sí, en RTX 5090 (32 GB) y en GPU Blackwell de 12 GB mediante `--force-12gb`.
- **Opciones de despliegue**: servidor `qfn_sm120_unified.serve` (compatible con OpenAI y Anthropic), `wv-serve` nativo sin Python, y la runtime universal WV6 (`wv_runtime v1.5.24`, sm_70 + sm_75..sm_120a, Linux y Windows). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Requisitos de software**: Linux x86_64, Python 3.13, `torch==2.14.1+cu130` (CUDA 13.0), `transformers>=5.22.1`, `safetensors`.
- **Latencia y throughput**: ver tabla de benchmarks; prefill de 116,81 ms para 512 tokens y 97,34 tok/s en decode simple sobre RTX PRO 6000.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de información sobre modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-WV-v6.3-2.68bpw-SM120 | 27B (2,68 bpw) | 8K por defecto, 32K en prefill | Apache 2.0 | Solo Blackwell sm_120 |
| Qwen/Qwen3.8-27B | 27B | No disponible | Apache 2.0 | Modelo base sin cuantizar |
| Alternativas de 27B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Exclusividad de hardware**: el checkpoint está calibrado y compilado para NVIDIA Blackwell `sm_120`; en GPU anteriores no funciona sin la runtime universal WV6, y el rendimiento fuera de Blackwell no está verificado.
- **Riesgo de alucinación**: no se han publicado evaluaciones de calidad del checkpoint cuantizado; la cuantización agresiva a 2,68 bpw puede degradar la precisión respecto al modelo base en tareas sensibles.
- **Idiomas**: no se dispone de información sobre los idiomas soportados; conviene verificar el comportamiento en castellano antes de usarlo en producción.
- **Licencia**: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3.8-27B y de la runtime `qfn_sm120_unified`, cuyo código no se detalla en la información proporcionada.
- **Madurez del ecosistema**: el formato Weave WV6 y la runtime `qfn_sm120_unified` son propietarios y no tienen soporte en las herramientas estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad y el soporte de la comunidad.
- **Contexto efectivo**: aunque el prefill se ha medido hasta 32.768 tokens, la configuración por defecto del servidor es de 8.192 tokens; el contexto máximo real del modelo base no se especifica.
- **Reproducibilidad**: no se detallan los datos de entrenamiento ni el proceso de calibración de la cuantización, lo que dificulta auditar el comportamiento del checkpoint.
- **Advertencia de seguridad**: el servidor expone endpoints de agentes y tool calling; conviene habilitar `--api-key` o `QFN_API_KEY` en despliegues expuestos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen3.8-27B-WV-v6.3-2.68bpw-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime universal WV6: https://huggingface.co/Grawnch/wv-runtime-binaries
