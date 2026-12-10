# Grawnch/Qwen3.8-27B-WV-v6.3-2.68bpw-SM120

## Resumen

Qwen3.8-27B-WV-v6.3-2.68bpw-SM120 es un checkpoint cuantizado del modelo Qwen/Qwen3.8-27B, publicado por el usuario Grawnch bajo licencia Apache 2.0. No se trata de un modelo nuevo entrenado desde cero, sino de un empaquetado optimizado para inferencia en GPUs NVIDIA Blackwell (arquitectura `sm_120`), con un presupuesto de pesos de 2,68 bits por peso (2,6789 bpw efectivos) y un tamano total en disco de 8,63 GiB (9,3 GB en el repositorio). El modelo base consta de 64 capas hibridas y el checkpoint incorpora decodificacion especulativa mediante Multi-Token Prediction (MTP) calibrado en la capa 64.

La relevancia de esta publicacion reside en el formato de despliegue: incluye un runtime propietario (`wv_runtime` / `qfn_sm120_unified`) con binarios SASS precompilados solo para `sm_120`, un servidor compatible con la API de OpenAI (SSE, tool calling, modo thinking) y perfiles de memoria para GPUs de 96 GB, 32 GB y hasta 12 GB. Esto permite ejecutar un modelo de 27.000 millones de parametros en hardware de consumo Blackwell con un throughput medido de 97,34 tok/s en decodificacion simple y hasta 536,6 tok/s en decodificacion por lotes (B=16).

Es importante senalar que la informacion disponible es escasa en cuanto a arquitectura interna, datos de entrenamiento y benchmarks de calidad: la model card se centra casi exclusivamente en el rendimiento del runtime y en las instrucciones de despliegue, no en las capacidades cognitivas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de 64 capas (modelo base Qwen3.8-27B); checkpoint con MTP especulativo en capa 64 |
| Parametros totales | 27.000 millones (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens verificados en el runtime (`--max-seq 8192`); prefill medido hasta 32.768 tokens |
| Tipos de cuantizacion | 2,68 bpw (2,6789 bpw efectivos), formato propietario Weave/Wave-Quant |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fragmentados: `globals.safetensors`, `layers_00_03.safetensors` a `layers_60_63.safetensors`, `mtp.safetensors`) + `sm120_manifest.json` |
| Tamano en disco | 8,63 GiB (9,3 GB en repositorio) |
| Hardware objetivo | NVIDIA Blackwell `sm_120` (`RTX PRO 6000 96GB`, `RTX 5090 32GB`, consumer >=12 GB) |
| Runtime | `wv_runtime v1.5.11+` / `qfn_sm120_unified v22.4.0` |
| Requisitos software | Linux x86_64, Python 3.13, `torch==2.14.1+cu130`, CUDA 13.0, `transformers>=5.22.1` |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base Qwen/Qwen3.8-27B, descrito en la model card como un transformer hibrido de 64 capas. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se detalla la naturaleza exacta de la hibridacion (atencion lineal, SSM u otra), por lo que este dato debe considerarse no disponible.

La innovacion tecnica destacable de esta publicacion es el pipeline de cuantizacion Wave-Quant/Weave, que comprime los pesos a 2,68 bpw manteniendo el checkpoint en safetensors y anadiendo un modulo de Multi-Token Prediction (MTP) calibrado en la capa 64 para decodificacion especulativa. El runtime incluido (`qfn_sm120_unified`) esta compilado exclusivamente en SASS para `sm_120`, lo que elimina la compilacion JIT en el arranque pero ata el despliegue a GPUs Blackwell. El servidor implementa decodificacion especulativa con aceptacion de tokens por paso, cache de prefijo asincrona fijada en memoria y batching continuo.

## Capacidades

- Generacion de texto conversacional y de prosa, con modo thinking opcional (etiquetas think) que puede transmitirse en `delta.reasoning_content` o en linea dentro de `content`.
- Generacion de codigo, con soporte de FIM (`<|fim_prefix|>`) para tareas de relleno en medio de codigo.
- Razonamiento matematico y estructurado (la model card reporta los mayores incrementos de throughput especulativo en math y json).
- Tool calling / function calling completo: definiciones en `tools`, respuestas multi-turno con `role: "tool"`, conversion automatica de XML a JSON tipado y streaming incremental de argumentos.
- Soporte de agentes multi-paso mediante endpoints compatibles con OpenAI Chat Completions, Anthropic Messages API (Claude Code) y OpenAI Responses API (Codex CLI).
- Salida estructurada con `response_format` (`json_object` / `json_schema`).
- Control de presupuesto de razonamiento (`thinking_token_budget`, `thinking.budget_tokens`) y guardas anti-repeticion.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Vision y audio: no disponible (no se mencionan).

## Casos de uso

- **Servidor de codigo asistido en local**: el modelo puede desplegarse con `qfn_sm120_unified.serve` en una RTX 5090 y exponer un endpoint compatible con OpenAI para integrarse en IDEs o asistentes de programacion, aprovechando el throughput especulativo de 150,08 tok/s en codigo y el soporte de FIM para autocompletado en mitad de linea.
- **Agentes autonomos con tool calling**: gracias al soporte nativo de `tools`/`tool_calls`, streaming incremental de argumentos y endpoints tipo Anthropic Messages API, el modelo puede actuar como backend de agentes que invocan funciones externas (APIs, bases de datos, shell) en flujos multi-paso.
- **Atencion al cliente automatizada**: el servidor soporta conversaciones multi-turno con cache de prefijo asincrona que comparte prefijos de sistema y esquemas de herramientas entre peticiones, reduciendo el coste de prefill en dialogos con contexto comun; el contexto verificado de 8.192 tokens es suficiente para historiales de soporte tipicos.
- **Generacion de JSON estructurado en pipelines de datos**: con `response_format` (`json_schema`) y el perfil de rendimiento medido en json (181,04 tok/s especulativo), el modelo es adecuado para extraccion de entidades, clasificacion y enriquecimiento de registros en lotes.
- **Despliegue en hardware de consumo**: el perfil `--force-12gb` permite ejecutar el modelo con menos de 11,0 GiB residentes (incluyendo MTP y KV de 8K) en GPUs Blackwell consumer de 12 GB o mas, habilitando prototipado e inferencia local en estaciones de trabajo modestas.
- **Servicio multi-tenant con batching continuo**: el batching dinamico medido (176,3 / 365,2 / 536,6 tok/s con B=4/8/16) y el aislamiento por `cache_salt` permiten servir varias conversaciones concurrentes en una sola RTX PRO 6000 de 96 GB.
- **Evaluacion de razonamiento con presupuesto controlado**: el parametro `thinking_token_budget` permite acotar el coste de razonamiento por peticion, util para comparar calidad frente a latencia en tareas de matematicas o logica.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Los unicos datos disponibles son mediciones de throughput del runtime en una RTX PRO 6000 (`sm_120a`, `v1.5.1`):

| Metrica | Contexto / lote | Medido |
|---|---|---|
| Decodificacion simple (M=1) | B=1 | 97,34 tok/s |
| Decodificacion especulativa (codigo) | B=1 | 150,08 tok/s |
| Decodificacion especulativa (matematicas) | B=1 | 182,69 tok/s |
| Decodificacion especulativa (json) | B=1 | 181,04 tok/s |
| Decodificacion especulativa (prosa) | B=1 | 138,69 tok/s |
| Decodificacion por lotes | B=4 (2K ctx) | 176,3 tok/s |
| Decodificacion por lotes | B=8 (2K ctx) | 365,2 tok/s |
| Decodificacion por lotes | B=16 (2K ctx) | 536,6 tok/s |
| Prefill | S=512 | 4.383,4 tok/s (116,81 ms) |
| Prefill | S=2.048 | 4.943,0 tok/s (414,32 ms) |
| Prefill | S=8.192 | 4.584,3 tok/s (1.786,98 ms) |
| Prefill | S=32.768 | 3.521,9 tok/s (9.304,14 ms) |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: 8,63 GiB de pesos en disco; el perfil de 12 GB mantiene menos de 11,0 GiB residentes incluyendo MTP y KV cache de 8K.
- **GPU recomendadas**: RTX PRO 6000 (96 GB) para maxima concurrencia; RTX 5090 (32 GB) para uso individual con `--force-32gb`; cualquier GPU Blackwell consumer con 12 GB o mas mediante `--force-12gb`.
- **Compatibilidad**: exclusivamente NVIDIA Blackwell `sm_120`/`sm_120a`. No funciona en Ampere, Ada Lovelace ni GPUs no NVIDIA, ya que el runtime es SASS-only para esa arquitectura.
- **Cabe en GPU de consumo**: si, en RTX 5090 y en Blackwell consumer de 12 GB o mas.
- **Opciones de despliegue**: runtime propietario `qfn_sm120_unified.serve` (servidor OpenAI-compatible con SSE, tool calling y batching continuo). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: prefill de 116,81 ms para 512 tokens y 1.786,98 ms para 8.192 tokens; decodificacion de 97,34 tok/s simple y hasta 536,6 tok/s con B=16 en RTX PRO 6000.
- **Software**: Linux x86_64, Python 3.13, `torch==2.14.1+cu130`, CUDA 13.0, `transformers>=5.22.1`, `safetensors`.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card unicamente menciona otro checkpoint del mismo autor (180B a 2,45 bpw) que comparte el mismo runtime universal. No hay datos de benchmarks de calidad que permitan una comparacion rigurosa con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-WV-v6.3-2.68bpw-SM120 | 27B | 8.192 verificado | Apache 2.0 | safetensors + runtime SASS | Solo Blackwell `sm_120` |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Apache 2.0 | safetensors | Pesos sin cuantizar; requiere runtime estandar |
| Alternativas de 27B-30B | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- **Dependencia de hardware propietario**: el checkpoint y el runtime estan atados a GPUs NVIDIA Blackwell `sm_120`. No es portable a otras arquitecturas sin recompilar el runtime, y el codigo del runtime no parece ser abierto (solo se distribuyen binarios SASS).
- **Formato de cuantizacion no estandar**: 2,68 bpw en formato Weave/Wave-Quant, no compatible con llama.cpp, vLLM ni transformers estandar. Requiere el runtime `qfn_sm120_unified`.
- **Riesgo de alucinacion**: no se documenta ninguna evaluacion de fidelidad o tasas de alucinacion; a 2,68 bpw es esperable una degradacion de calidad frente al modelo base sin cuantizar, aunque no se cuantifica en la model card.
- **Sesgos**: no se proporciona informacion sobre sesgos conocidos ni sobre el proceso de alineacion del modelo base.
- **Idiomas**: no se especifican los idiomas soportados; el rendimiento multilingue es desconocido.
- **Contexto**: el contexto verificado en el runtime es de 8.192 tokens, aunque el prefill se midio hasta 32.768. No se confirma la ventana nativa del modelo base.
- **Licencia**: Apache 2.0 permite uso comercial, pero las condiciones del runtime propietario y de los binarios SASS no se detallan en la model card; conviene verificar los terminos del paquete `wv-runtime-binaries` antes de un despliegue en produccion.
- **Madurez**: el repositorio tiene 2.125 descargas y 1 like, con actualizacion en diciembre de 2026; es un artefacto de nicho con soporte comunitario limitado.
- **Reproducibilidad**: no se publican semillas, scripts de cuantizacion ni curvas de calibracion del MTP, lo que dificulta auditar la perdida de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen3.8-27B-WV-v6.3-2.68bpw-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Binarios del runtime universal: https://huggingface.co/Grawnch/wv-runtime-binaries
- Requisitos del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt
