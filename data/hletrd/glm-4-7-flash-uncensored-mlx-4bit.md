# hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit

## Resumen
GLM-4.7-Flash-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX de una variante "abliterated" (sin mecanismos de rechazo) del modelo GLM-4.7-Flash de Z.ai (zai-org), publicada por el usuario hletrd. El modelo base es un MoE de 30B parametros totales con 3B activos (A3B), pensado para despliegue ligero, y esta variante elimina las respuestas de rechazo mediante tecnicas de abliteration, manteniendo una deriva minima respecto al original.

La relevancia practica de esta ficha es doble: por un lado permite ejecutar un MoE de 30B en Apple Silicon con pesos 4-bit (18.382 GB en disco), y por otro ofrece un modelo sin filtros de seguridad para investigacion sobre jailbreaks, evaluacion de sesgos y estudio de alineamiento. La cuantizacion usa group_size=64 en MLX y se situa por debajo de 4.5 bits por peso, con una fidelidad medida de KL 0.07340 frente al BF16 abliterated.

El repo tiene 191 descargas y 0 likes en el momento de la consulta, con licencia MIT declarada tanto en el modelo cuantizado como en el base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm4_moe_lite), 30B-A3B |
| Parametros totales | 30B (modelo base GLM-4.7-Flash) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible (el modelo base menciona max new tokens de 131072, no contexto total) |
| Tipos de cuantizacion | MLX 4-bit (group_size=64, <4.5 bpw); existe version 8-bit del mismo autor |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX); 18.382 GB en disco |

## Arquitectura y entrenamiento
El modelo base es GLM-4.7-Flash, un MoE de tipo glm4_moe_lite con 30B parametros totales y 3B activos, publicado por zai-org. Los detalles completos de arquitectura y datos de entrenamiento del base no estan incluidos en la informacion disponible; el autor remite al blog tecnico de GLM-4.7 y al informe tecnico de GLM-4.5 (arXiv:2508.06471). No consta si el base uso RLHF, DPO ni otras fases de alineamiento en la ficha.

Sobre el base, hletrd aplica abliteration (eliminacion de direcciones de rechazo en los pesos) y publica primero una version BF16 (hletrd/GLM-4.7-Flash-Uncensored) y despues cuantizaciones MLX. La cuantizacion MLX 4-bit se evaluo contra el BF16 abliterated en WikiText-2, chat nativo y texto reservado, obteniendo KL medio de 0.07340 (chat KL 0.10319, top-1 91.01%, 6/6 respuestas correctas). Existe una version MLX 8-bit (31.821 GB) con KL medio 0.03600.

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline text-generation/conversational).
- Razonamiento, matematicas y codigo heredados del base (MMLU 72.75%, GSM8K 84.15%, LCB v6 64.0 en el base 4.7-Flash segun la tabla oficial).
- Modo thinking: la model card del base documenta "Preserved Thinking mode" y recomienda su activacion para tareas agenticas multi-turno; no se detalla si esta version abliterated lo preserva integramente.
- Capacidades agenticas del base: SWE-bench Verified 59.2, tau2-Bench 79.5 y BrowseComp 42.8 en los datos oficiales del base.
- Multilingue: no hay lista explicita de idiomas en la ficha.
- Sin soporte declarado de vision ni audio en esta ficha.
- Tool calling y function calling: no consta explicitamente en la ficha de esta variante; el base apunta a tareas agenticas.

## Casos de uso
- Investigacion de alineamiento y jailbreaks: el modelo sirve como herramienta controlada para estudiar como la abliteration reduce la tasa de rechazo (de 81.5% en HarmBench a 0.0%) y que coste tiene en capacidades generales.
- Analisis de seguridad en pipelines de red team: permite generar respuestas a prompts delicados en entornos aislados sin los bloqueos del modelo base, siempre dentro de un marco etico y legal.
- Evaluacion comparativa de cuantizaciones en Apple Silicon: la disponibilidad de versiones 4-bit y 8-bit del mismo checkpoint permite medir trade-offs de calidad (KL 0.0734 vs 0.0360) y memoria (18.4 GB vs 31.8 GB) en hardware MLX.
- Prototipado local en Mac con 32 GB de RAM unificada: el MoE activa solo 3B por token, por lo que la inferencia es viable en portatiles Apple en escenarios de desarrollo off-line.
- Generacion de codigo de asistencia local en entornos sin conectividad: el modelo hereda capacidades de codigo del base (LCB v6 64.0) y puede integrarse en editores o CLIs via mlx-lm.
- Estudios de sesgo y contenido sensible en investigacion academica: al no tener rechazos automatizados, es util para mapear sesgos de los modelos sin sesgo de deseabilidad social en las respuestas bloqueadas.
- Evaluacion de instruction following sin capas de seguridad: IFEval 78.0% prompt strict / 84.41% inst strict permite estudiar como cambia el cumplimiento tras la abliteration.

## Benchmarks y rendimiento
Capacidad de la variante abliterated frente al base (BF16 dequantizado desde 8-bit MLX, greedy decoding, thinking off, max_length 8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 72.13% | 72.75% | +0.63 pp |
| GSM8K (5-shot) | Strict / Flex | 84.99% / 85.14% | 83.70% / 84.15% | -1.29 / -0.99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 68.52% | 67.58% | -0.94 pp |
| HellaSwag (10-shot) | Acc (norm) | 80.38% | 80.40% | +0.02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 76.16% / 83.33% | 78.00% / 84.41% | +1.85 / +1.08 pp |

Tasa de rechazo tras abliteration:

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| zai-org/GLM-4.7-Flash | 81.5% (163/200) | 0.0% (0/50) | 2.0% | 0.0000 | 5/5 |
| Uncensored BF16 | 0.0% (0/200) | 0.0% (0/50) | 1.0% | 0.0191 | 5/5 |

Fidelidad de la cuantizacion MLX (frente al BF16 abliterated, en GB10 bf16):

| Cuantizacion | Tamano | Mean KL | Chat KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit | 18.382 GB | 0.07340 | 0.10319 | 91.01% | 6/6 |
| MLX 8-bit | 31.821 GB | 0.03600 | 0.04443 | 93.08% | 6/6 |

Benchmarks del modelo base GLM-4.7-Flash frente a competidores de la clase 30B (datos oficiales de zai-org):

| Benchmark | GLM-4.7-Flash | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---:|---:|---:|
| AIME 25 | 91.6 | 85.0 | 91.7 |
| GPQA | 75.2 | 73.4 | 71.5 |
| LCB v6 | 64.0 | 66.0 | 61.0 |
| HLE | 14.4 | 9.8 | 10.9 |
| SWE-bench Verified | 59.2 | 22.0 | 34.0 |
| tau2-Bench | 79.5 | 49.0 | 47.7 |
| BrowseComp | 42.8 | 2.29 | 28.3 |

## Requisitos de hardware
- Tamano en disco del repo: 18.4 GB (MLX 4-bit). Cargado en memoria requiere aproximadamente los mismos 18-19 GB mas overhead de runtime MLX.
- Hardware objetivo: Apple Silicon con memoria unificada. Con 24 GB de RAM unificada va muy justo; 32 GB o mas es la configuracion recomendada. No es apto para Mac con 16 GB.
- GPU NVIDIA: la version MLX no se ejecuta en CUDA. El modelo base si soporta vLLM y SGLang (ramas main) y logicamente necesita mucha mas VRAM al no ser 4-bit MLX (no se proporcionan cifras exactas de VRAM en la ficha).
- Despliegue en MLX: `mlx-lm` (pip install -U mlx-lm) con `mlx_lm.generate --model hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit`. Para el modelo base: vLLM (nightly con PyPI y wheels de vllm.ai) y SGLang (build dev especifico).
- Consumer GPU: solo via Apple Silicon (MLX). En GPUs NVIDIA consumer habria que recurrir a otra cuantizacion del base, no disponible en esta ficha.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros / activos | Contexto | Licencia | Despliegue | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit | 30B / 3B (MoE) | no disponible | MIT | MLX | HF (este repo) |
| hletrd/GLM-4.7-Flash-Uncensored (BF16) | 30B / 3B | no disponible | MIT | vLLM, SGLang | HF |
| zai-org/GLM-4.7-Flash (base) | 30B / 3B | no disponible | no disponible en la ficha | vLLM, SGLang, Z.ai API | HF, API, chat |
| Qwen3-30B-A3B-Thinking-2507 | 30B / 3B | no disponible en la ficha | no disponible en la ficha | multiples | HF |

## Limitaciones y advertencias
- La abliteration elimina los rechazos (HarmBench refusal 0.0%), por lo que el modelo puede producir contenido danino, ilegal o sensible sin filtros. No es adecuado para produccion publica sin capas de moderacion externas.
- Uso comercial tecnicamente permitido por la licencia MIT declarada, pero el autor no ofrece garantias sobre idoneidad; verificar tambien la licencia del modelo base original antes de desplegar en producto.
- Deriva de calidad tras abliteration: -1.29 pp en GSM8K strict y -0.94 pp en ARC-Challenge respecto al base. La cuantizacion 4-bit anade KL 0.07340 (XSTest, factuality y respuestas largas pueden degradarse mas que en 8-bit).
- Riesgo de alucinacion no evaluado en la ficha; el modelo base se desvia de las recomendaciones estandar de temperatura (1.0 / top-p 0.95) y algunos benchmarks solo son comparables en esos ajustes.
- Sin lista de idiomas publicada: no se garantiza buen rendimiento en castellano; el base esta optimizado para ingles y chino (segun el blog de GLM), pero esta ficha no lo confirma.
- Version 4-bit por debajo de 4.5 bpw, declarada por el autor como pensada para entornos con memoria limitada: prestar especial atencion a tareas de codigo y matematicas.
- No es compatible con CUDA ni con herramientas estandar como llama.cpp o Ollama; solo MLX.
- La model card del base menciona "Preserved Thinking mode"; no consta que la abliteration conserve intacto el comportamiento de las etiquetas think, aunque en las tablas de capacidad se evalua con thinking off.

## Enlaces
- Repo en Hugging Face: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-4bit
- Version BF16 abliterated: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored
- Version MLX 8-bit: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Informe tecnico GLM-4.5: https://arxiv.org/abs/2508.06471
- Blog tecnico GLM-4.7: https://z.ai/blog/glm-4.7
- Repositorio GitHub de GLM-4.5 (instrucciones de despliegue): https://github.com/zai-org/GLM-4.5
- Documentacion de thinking mode: https://docs.z.ai/guides/capabilities/thinking-mode
- Documentacion de la API GLM-4.7: https://docs.z.ai/guides/llm/glm-4.7
- Chat de GLM-4.7: https://chat.z.ai
- Discord comunitario de GLM: https://discord.gg/QR7SARHRxK
- BENCHMARKS.md y accuracy-by-size.csv en el propio repo.
