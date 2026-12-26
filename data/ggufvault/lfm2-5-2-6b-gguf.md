# ggufvault/LFM2.5-2.6B-GGUF

## Resumen

LFM2.5-2.6B-GGUF es la version cuantizada en formato GGUF del modelo LFM2.5-2.6B de LiquidAI, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 2,70 mil millones de parametros con arquitectura `Lfm2ForCausalLM`, disenado para despliegue local en entornos de borde (edge) con runtimes como llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Esta version GGUF incluye cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp.

El modelo resuelve el problema de ejecutar un LLM conversacional de calidad razonable en hardware modesto, con una ventana de contexto de 128K tokens (131.072) y soporte para ocho idiomas. Es relevante ahora porque permite inferencia local en portatiles y GPUs de consumo sin depender de APIs externas, manteniendo capacidades de tool calling, razonamiento multi-paso y plantilla de chat ChatML compatible con integraciones de agentes.

La ficha se centra en la distribucion GGUF de ggufvault; las cifras de benchmarks provienen de la model card del modelo base original de LiquidAI y deben considerarse como referencia previa a la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal de LiquidAI) |
| Parametros totales | 2.697.198.592 (2,70B) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (esta edicion); IQ4_NL, IQ4_XS, IQ3_M y otras en el repo i1-GGUF |
| Idiomas soportados | arabe (ar), chino (zh), ingles (en), frances (fr), aleman (de), hindi (hi), indonesio (id), italiano (it) |
| Licencia | other (ver repositorio base para terminos) |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Lfm2ForCausalLM` de LiquidAI, un transformer causal optimizado para entornos de borde. Cuenta con 2.697.198.592 parametros y una ventana de contexto maxima de 131.072 tokens. La plantilla de chat es ChatML "thinking-ready" (compatible con Qwen) con tokens de parada `<|im_start|>` y `<|im_end|>`, y el template Jinja2 embebido en el GGUF incluye macros para formatear argumentos y contenido multiparte.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF o DPO en el modelo base. Sobre la cuantizacion, ggufvault indica que uso como corpus de calibracion el denominado `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), combinando el dataset de calibracion de bartowski (`calibration_datav5.txt`), `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es preservar calidad en conversaciones multi-turno, function calling, matematicas con cadena de pensamiento y fragmentos de codigo. La model card menciona ademas un modo "thinking-ready" mediante etiquetas think, aunque no se detallan los parametros de entrenamiento asociados.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y matematicas: la model card reporta resultados en AIME25 y benchmarks de instrucciones con cadena de pensamiento.
- Generacion y evaluacion de codigo (LiveCodeBench v6 reportado en el modelo base).
- Tool calling y function calling, con formato `<tool_call>` documentado.
- Capacidades de agente y razonamiento multi-paso (benchmarks BFCLv4, ToolSandbox, τ³-Bench Banking, BrowseComp+).
- Seguimiento de instrucciones estructuradas (IFBench, Multi-IF, IFStruct).
- Multilingue limitado a 8 idiomas: arabe, chino, ingles, frances, aleman, hindi, indonesio e italiano.
- Modo de pensamiento basado en etiquetas think (segun la model card, "thinking-ready").
- Compatibilidad con inferencia local via llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente conversacional local en portatiles: con cuantizacion Q4_K_M y la ventana de 128K tokens, el modelo puede mantener conversaciones largas y contextualizadas completamente en cliente, sin enviar los datos a servicios en la nube.
- Agente de tool calling en automatizacion personal o empresarial interna: el formato `<tool_call>` y los buenos resultados reportados en BFCLv4 (56,88) y ToolSandbox (77,83) lo hacen util para encadenar llamadas a APIs en flujos controlados.
- Generacion asistida de codigo en entornos locales: integrable en editores con extension via Ollama; el modelo base obtiene 59,41 en LiveCodeBench v6, adecuado para autocompletado y explicaciones de fragmentos.
- Razonamiento matematico asistido en entornos educativos o de investigacion: el modelo base alcanza 51,87 en AIME25, util para problemas de nivel avanzado con cadena de pensamiento.
- Atencion al cliente multilingue en mercados con los ocho idiomas soportados: se puede desplegar en un servidor modesto usando llama.cpp con Q5_K_M o Q6_K para mejor fidelidad.
- Evaluacion rapida de modelos en pipelines de investigacion: las cuantizaciones Q8_0 y Q6_K permiten comparar el comportamiento del modelo frente a la version float con una perdida de calidad reducida.
- Traduccion y resumen documental en espanol indirectamente: aunque el espanol no figura entre los idiomas listados, el modelo cubre frances, italiano y aleman, y puede servir para tareas multilingues de la familia romanica (verificar calidad en pruebas propias).

## Benchmarks y rendimiento

Las cifras siguientes provienen de la model card del modelo base (`LiquidAI/LFM2.5-2.6B`) y son previas a la cuantizacion GGUF. No se han publicado resultados especificos de las cuantizaciones de esta ficha.

| Benchmark | LFM2.5-2.6B | gemma-4-E2B-it (5.1B) | gemma-4-E4B-it (8B) | Qwen3.5-4B (4.7B) | Qwen3.5-9B (9.7B) |
|---|---:|---:|---:|---:|---:|
| AA-Omni-Public Index | -29,50 | -74,47 | -49,03 | -54,30 | -50,43 |
| AA-Omni-Public Acc | 8,13 | 6,37 | 8,33 | 17,63 | 21,30 |
| AA-Omni-Public Non-hallu | 59,04 | 13,67 | 37,42 | 12,66 | 8,84 |
| AIME25 | 51,87 | 26,33 | 34,27 | 49,33 | 56,07 |
| LiveCodeBenchv6 | 59,41 | 54,92 | 63,77 | 60,85 | 69,86 |
| IFBench | 59,17 | 34,08 | 39,24 | 48,40 | 56,47 |
| Multi-IF | 80,07 | 69,44 | 77,35 | 55,67 | 62,55 |
| IFStruct | 85,49 | 64,85 | 76,65 | 36,25 | 78,50 |
| BFCLv4 | 56,88 | 36,98 | 46,39 | 50,56 | 60,13 |
| ToolSandbox | 77,83 | 52,40 | 65,00 | 75,55 | 76,44 |
| τ³-Bench Banking | 5,67 | 3,35 | 4,12 | 5,45 | 5,15 |
| Claw-Eval average (EN) | 62,85 | 53,14 | 58,02 | 62,28 | 66,53 |
| PinchBench | 68,22 | 44,24 | 55,09 | 71,26 | 71,45 |
| BrowseComp+ (OpenClaw) | 26,89 | 8,31 | 15,90 | 24,46 | 27,23 |

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (2,70B parametros): Q8_0 en torno a 3 GB; Q6_K en torno a 2,5 GB; Q5_K_M en torno a 2,2 GB; Q4_K_M en torno a 1,8 GB, mas el espacio para la KV cache, que crece con la longitud de contexto (hasta 128K tokens).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM ejecuta Q4_K_M; 8 GB permiten Q6_K o Q8_0 con contexto moderado; RTX 4090, A100 o H100 permiten contextos largos y mayor paralelismo.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas (GTX 1650 4GB, RTX 3050, RTX 4060, Apple Silicon M-series con memoria unificada).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (explicitamente listados por el autor). Tambien compatible con transformers por el campo `library_name`.
- Latencia y throughput: no disponible. No se han publicado mediciones concretas de tokens por segundo en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| LFM2.5-2.6B (base) | 2,70B | 128K | other | Hugging Face (LiquidAI) |
| LFM2.5-2.6B-GGUF (esta ficha) | 2,70B | 128K | other | Hugging Face (ggufvault) |
| gemma-4-E2B-it | 5,1B | No disponible | No disponible | Hugging Face |
| gemma-4-E4B-it | 8B | No disponible | No disponible | Hugging Face |
| Qwen3.5-4B | 4,7B | No disponible | No disponible | Hugging Face |
| Qwen3.5-9B | 9,7B | No disponible | No disponible | Hugging Face |

En los benchmarks copiados, LFM2.5-2.6B destaca en Multi-IF (80,07), IFStruct (85,49) y Non-hallu (59,04), mientras que Qwen3.5-9B lo supera en AIME25 y LiveCodeBench v6 con casi el triple de parametros.

## Limitaciones y advertencias

- Licencia `other`: no es una licencia abierta estandar; revisar los terminos exactos del modelo base (`LiquidAI/LFM2.5-2.6B`) antes de uso comercial.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision frente a float; las cifras de benchmarks de la tabla son del modelo base sin cuantizar y no deben tomarse como garantia del rendimiento de esta version GGUF.
- Riesgo de alucinacion inherente a modelos de 2,70B; el indice Non-hallu reportado (59,04) indica margen de mejora en fidelidad factual.
- El espanol no esta listado entre los ocho idiomas soportados; no hay garantia de calidad en tareas en castellano.
- La ventana de 128K tokens puede ser enganosa en la practica: cuantizaciones agresivas y contextos muy largos degradan la calidad y multiplican el consumo de VRAM por la KV cache.
- El modo "thinking" via etiquetas think puede incrementar el numero de tokens generados y la latencia; conviene configurarlo segun el caso de uso.
- No se dispone de datos sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- La `temperature=0.1`, `top_k=50` y `repetition_penalty=1.1` son los valores por defecto de `generation_config.json` del modelo base; conviene ajustarlos segun la tarea.

## Enlaces

- Repositorio esta version: https://huggingface.co/ggufvault/LFM2.5-2.6B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Modelo base original del linaje: https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- Version i1-GGUF con cuantizaciones IQ: https://huggingface.co/ggufvault/LFM2.5-2.6B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
