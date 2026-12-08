# flintglass/GPT-OSS-20B-PrismCode

## Resumen

GPT-OSS-20B-PrismCode es un ajuste fino del modelo `openai/gpt-oss-20b` desarrollado por el usuario flintglass, orientado especificamente a la generacion de codigo Python con verificacion de ejecucion. El modelo parte de la arquitectura MoE de GPT-OSS-20B (21B parametros totales, 3,6B activos) y aplica un entrenamiento de refuerzo con recompensa verificable (RLVR) mediante GRPO on-policy, usando como senal de recompensa la ejecucion real de tests unitarios en subprocesos aislados. No emplea SFT sintetico ni destilacion de modelos propietarios.

El objetivo declarado es mejorar la correccion funcional del codigo generado frente al modelo base, medido con los conjuntos EvalPlus Strict (HumanEval+ y MBPP+), que amplian los tests originales con casos limite mas exigentes. Segun la model card, el ajuste incrementa la media micro de EvalPlus en +2,03 puntos y resuelve 11 tareas estrictas adicionales, ademas de reducir un 15% los tokens de salida en MBPP+.

Es relevante por su enfoque metodologico: RL puro sobre un modelo Apache-2.0 con verificacion de ejecucion, sin datos sinteticos de SFT, y porque completa una familia de tres variantes (PrismAgent, PrismSQL, PrismCode) del mismo autor. La model card advierte que la evaluacion en `PrismCode-Hard` comparte pipeline de generacion con el split de entrenamiento, por lo que no constituye una evaluacion OOD independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 20.914.757.184 (21B) |
| Parametros activos | 3,6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M (repo separado); pesos nativos BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `openai/gpt-oss-20b`, con 21B parametros totales y 3,6B activos por token. Los pesos se dequantizaron desde MXFP4 a BF16 nativo y se fusionaron los 336 tensores LoRA del modelo base antes del ajuste. El entrenamiento consistio en PPO-Clipped GRPO on-policy con `r=32`, `alpha=32`, 40 pasos y `K=8` rollouts por prompt, usando como recompensa la ejecucion de tests unitarios en subprocesos aislados, sin sesgo de acortamiento de tokens. No se uso SFT sintetico ni destilacion de modelos propietarios. La model card menciona el uso de mezclas de `nvidia/OpenCodeInstruct` (sujetas a atribucion CC BY 4.0).

## Capacidades

- Generacion de codigo Python con enfasis en correccion funcional verificada por tests.
- Razonamiento paso a paso con modo de esfuerzo de razonamiento configurable (`reasoning_effort="low"` en los ejemplos).
- Formato Harmony con token de parada `<|return|>`.
- Reduccion de verbosidad en la salida (hasta -15% de tokens en MBPP+).
- Compatibilidad con `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- Capacidades de tool calling y agentes: no confirmadas en la informacion proporcionada (el modelo base las soporta, pero la model card no las detalla para este ajuste).
- Multilingue: limitado a ingles segun el campo `language`.

## Casos de uso

- Generacion de funciones Python en produccion: el modelo esta optimizado para producir codigo que pasa tests estrictos, adecuado para autocompletado en IDE con validacion posterior.
- Pipelines de CI/CD con verificacion automatica: al priorizar correccion funcional sobre verbosidad, reduce coste de tokens en generacion masiva de tests o parches.
- Asistente de resolucion de problemas algoritmicos: su entrenamiento con recompensa de ejecucion lo hace adecuado para tareas tipo HumanEval/MBPP.
- Generacion de codigo con restricciones de espacio y tiempo: el ejemplo de la model card pide complejidad O(n^2) tiempo y O(1) espacio, lo que sugiere uso en entrevistas tecnicas o ejercicios de optimizacion.
- Fine-tuning posterior: al ser Apache-2.0 y formato safetensors, sirve como base para ajustes especificos de dominio.
- Despliegue en hardware consumer: las cuantizaciones GGUF Q4_K_M y Q5_K_M permiten ejecucion local en GPU de gama alta o CPU.
- Evaluacion comparativa de tecnicas RLVR: util como referencia reproducible de GRPO con recompensa de ejecucion sobre un modelo abierto.

## Benchmarks y rendimiento

Resultados EvalPlus Strict (542 tareas, decodificacion greedy, `temperature=0.0`, `reasoning_effort="low"`):

| Benchmark | Tareas | Base gpt-oss-20b | PrismCode | Delta | Tokens medios (base -> PrismCode) |
|---|---:|---:|---:|---:|---:|
| HumanEval+ (EvalPlus Strict) | 164 | 88,41% (145/164) | 87,80% (144/164) | -0,61 pts | 331,8 -> 318,3 (-4%) |
| MBPP+ (EvalPlus Strict) | 378 | 75,13% (284/378) | 78,31% (296/378) | +3,18 pts | 284,2 -> 242,4 (-15%) |
| Media macro EvalPlus | 542 | 81,77% | 83,06% | +1,29 pts | — |
| Media micro EvalPlus | 542 | 79,15% (429/542) | 81,18% (440/542) | +2,03 pts | — |

Baselines en `PrismCode-Hard` citados en la model card: Gemma-4-31B-IT 90,76%, GPT-OSS-120B 89,95%, DeepSeek-V3.2 83,15%, Qwen3.6-35B-A3B 83,15%, Qwen3.8-27B 81,25%. La propia model card advierte que este conjunto comparte pipeline de generacion con el split de entrenamiento.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 42 GB para los 21B parametros (el repo pesa 41,9 GB), mas overhead de activaciones y KV cache.
- VRAM estimada en GGUF Q4_K_M: en torno a 12-14 GB; Q5_K_M en torno a 15-17 GB (estimacion por tamano de pesos, no confirmada en la informacion).
- GPU recomendadas para BF16: A100 80GB, H100, o multiples GPU consumer con suficiente VRAM agregada.
- GPU consumer: viable con cuantizaciones GGUF en RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; en RTX 3090 (24 GB) tambien cabe Q5_K_M.
- Opciones de despliegue: `transformers` (confirmado en la model card), llama.cpp u Ollama mediante los GGUF del repo `flintglass/GPT-OSS-20B-PrismCode-GGUF`; vLLM y TGI no confirmados en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | EvalPlus (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GPT-OSS-20B-PrismCode | 21B | 3,6B | no disponible | 83,06% macro / 81,18% micro | apache-2.0 | HF, GGUF |
| openai/gpt-oss-20b (base) | 21B | 3,6B | no disponible | 81,77% macro / 79,15% micro | apache-2.0 | HF |
| Gemma-4-31B-IT | 31B | no disponible | no disponible | 90,76% en PrismCode-Hard | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | no disponible | 83,15% en PrismCode-Hard | no disponible | no disponible |

La comparacion con Gemma-4-31B-IT y DeepSeek-V3.2 solo esta disponible en el conjunto `PrismCode-Hard`, no en EvalPlus, por lo que no es directamente equiparable.

## Limitaciones y advertencias

- La evaluacion en `PrismCode-Hard` comparte pipeline de generacion sintetica con el split de entrenamiento; no es una evaluacion OOD independiente y la seleccion de checkpoint uso monitorizacion de benchmarks, lo que puede inflar resultados.
- HumanEval+ empeora ligeramente (-0,61 puntos) respecto al base; la mejora se concentra en MBPP+.
- Solo soporta ingles segun el campo `language`; no hay evidencia de capacidades multilingues.
- Entrenado exclusivamente para Python; el rendimiento en otros lenguajes no esta documentado.
- Riesgo de alucinacion y de codigo plausible pero incorrecto en dominios no cubiertos por los tests de entrenamiento.
- La atribucion CC BY 4.0 de `nvidia/OpenCodeInstruct` debe respetarse en usos derivados.
- No hay informacion sobre sesgos, contexto maximo ni comportamiento en tool calling para este ajuste concreto.
- Popularidad muy baja (244 descargas, 0 likes) y fecha de creacion futura en los metadatos; verificar integridad antes de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismCode
- Cuantizaciones GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismCode-GGUF
- Variante PrismAgent: https://huggingface.co/flintglass/GPT-OSS-20B-PrismAgent
- Variante PrismSQL: https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de referencia: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
