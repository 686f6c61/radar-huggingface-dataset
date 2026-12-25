# Nanthasit/sakthai-context-3b-merged-v3

## Resumen

SakThai Context 3B — Merged v3 es un modelo de generación de texto especializado en *tool calling* y *function calling*, desarrollado por Nanthasit (House of Sak). Se obtiene mediante la fusión de pesos completos de Qwen/Qwen2.5-3B-Instruct con el adaptador QLoRA `sakthai-context-3b-tools-sft-v3` (rango 16, 3 épocas), lo que da lugar a un modelo de aproximadamente 3.000 millones de parámetros orientado a agentes y llamadas a funciones en inglés.

El modelo se entrenó sobre el dataset `Nanthasit/sakthai-cycle-suite-v1` v1.4.0, exclusivamente en inglés y con un diseño *zero-leak* para evitar contaminación entre particiones. Su relevancia radica en que ofrece pesos completos y cuantizaciones GGUF listas para usar en Ollama y llama.cpp, lo que facilita su despliegue en entornos con recursos limitados.

No obstante, la propia model card advierte de que esta versión está **obsoleta**: ha sido sustituida por `sakthai-context-3b-merged-v8.1`, y una corrección del 25 de diciembre de 2026 señala que este modelo **no supera a su modelo base** en BFCL v3 cuando el base se evalúa con su propia plantilla de chat (84,1 % AST frente a 74,3 %). Además, la licencia Qwen Research es solo para uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, decodificador autoregresivo) |
| Parametros totales | no disponible (el autor declara tamaño 3B; el recuento de parámetros no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M: `sakthai-3b-v3-Q4_K_M.gguf`); pesos fp16 en safetensors |
| Idiomas soportados | en |
| Licencia | Qwen Research License (solo uso no comercial) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer de tipo decodificador con arquitectura Qwen2. Sobre él se entrenó un adaptador QLoRA de rango 16 durante 3 épocas (en una GPU Kaggle T4), que posteriormente se fusionó con los pesos base en fp16 en CPU de Colab, generando pesos completos. El conjunto de datos de entrenamiento es `Nanthasit/sakthai-cycle-suite-v1` v1.4.0, exclusivamente en inglés y con diseño *zero-leak*.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni la existencia de fases de RLHF o DPO. La innovación principal del proyecto es el enfoque en *tool calling* con aislamiento de datos y la publicación simultánea de pesos completos y cuantizaciones GGUF para despliegue local.

## Capacidades

- Generación de texto conversacional en inglés.
- *Tool calling* y *function calling* con selección de herramientas y generación de argumentos.
- Soporte para flujos de agente y razonamiento en varios pasos (según las etiquetas del autor: `agent`, `multi-step`).
- Evaluado específicamente en BFCL v3 (Berkeley Function Calling Leaderboard) y en el benchmark propio SakThai Bench v2.
- Capacidades multilingües: no disponibles; solo inglés según la model card.
- Modo de razonamiento extendido, visión o audio: no disponibles.

## Casos de uso

- **Agentes de automatización de tareas**: el modelo puede recibir un esquema de herramientas en JSON y emitir llamadas con argumentos estructurados, integrándose en orquestadores tipo LangChain o LlamaIndex para ejecutar acciones sobre APIs.
- **Asistentes de atención al cliente con acciones**: gestiona conversaciones en inglés y decide cuándo invocar herramientas (consultar pedidos, tickets, bases de datos) mediante *function calling*.
- **Despliegue local en edge con Ollama**: gracias a la cuantización Q4_K_M incluida en el repositorio, puede ejecutarse con `ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v3` en equipos de consumo sin GPU dedicada.
- **Prototipado de pipelines de herramientas en investigación**: permite evaluar estrategias de selección de herramientas (los resultados de selección en BFCL, 94,44 %, son altos) antes de migrar a modelos mayores.
- **Generación de llamadas a API en scripts internos**: integrable en pipelines que traduzcan lenguaje natural a invocaciones REST con parámetros validados.
- **Evaluación comparativa de modelos pequeños**: sirve como referencia de línea base en estudios sobre *tool calling* con modelos de 3B parámetros, dado que publica métricas detalladas y reproducibles en Kaggle T4.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 88,6 |
| SakThai Bench v2 | Overall Strict | 34,7 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 78,0 |
| BFCL v3 Non-Live (n=1240) | Non-Live Selection | 94,44 |
| BFCL v3 Non-Live (n=1240) | Non-Live AST | 74,31 |
| BFCL v3 (n=1240) | Overall AST | 73,39 |

Advertencia del autor (25 de diciembre de 2026): el modelo base Qwen2.5-3B-Instruct, evaluado con su propia plantilla de chat, obtiene 84,1 % AST en BFCL v3, frente al 74,3 % de este modelo. Es decir, este modelo **no supera a su base** en la métrica principal de *tool calling*.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma verificada; el recuento de parámetros no está confirmado y el tamaño del repositorio (11,4 GB) corresponde a pesos fp16 más cuantizaciones GGUF. Para un modelo de 3B en fp16 se situaría típicamente en torno a 6-8 GB, pero el autor no publica cifras.
- **GPU recomendadas**: el autor entrenó y evaluó en Kaggle T4; no publica recomendaciones de inferencia.
- **Consumer GPU**: con la cuantización Q4_K_M incluida (Ollama/llama.cpp) el modelo está pensado para ejecutarse en hardware de consumo, aunque no se publican requisitos exactos.
- **Opciones de despliegue**: transformers (`AutoModelForCausalLM`), llama.cpp, Ollama, text-generation-inference y endpoints compatibles (según las etiquetas del repositorio).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño · tipo | BFCL v3 AST | Bench v2 selection | Estado | Licencia |
|---|---|---|---|---|---|
| `sakthai-context-3b-merged-v3` (este) | 3B · pesos completos | 74,3 % | 88,6 % | Obsoleto (PREV) | Qwen Research (no comercial) |
| `sakthai-context-3b-merged-v8.1` | 3B · pesos completos | 86,5 % | no ejecutado | Flagship recomendado | Qwen Research (no comercial) |
| `sakthai-context-1.5b-tools-sft-v7` | 1,5B · adaptador LoRA | 65,6 % | 90,6 % | Balanced | Qwen Research (no comercial) |
| `sakthai-context-0.5b-merged-v8` | 0,5B · pesos completos | 47,6 % | 84,4 % | Edge | Qwen Research (no comercial) |

La propia model card recomienda migrar a `sakthai-context-3b-merged-v8.1`, con 86,5 % AST frente al 74,3 % de esta versión y 78,8 % en preguntas sin llamada.

## Limitaciones y advertencias

- **Obsoleto y sustituido**: la model card marca explícitamente esta versión como *deprecated / superseded*. No se recomienda su uso en nuevos proyectos.
- **Rendimiento inferior a su base**: con la plantilla de chat propia de Qwen2.5-3B-Instruct, el base obtiene 84,1 % AST frente a 74,3 % de este modelo. La ventaja declarada dependía de un prompt específico que penaliza al base.
- **Métricas no verificadas**: todos los resultados del `model-index` figuran con `verified: false`.
- **Idioma**: solo inglés; no hay capacidades multilingües documentadas.
- **Licencia**: Qwen Research License, restringida a uso no comercial. Una versión anterior de la model card indicaba Apache 2.0 por error; el propio autor lo corrige.
- **Riesgo de alucinación**: como modelo de 3B sin datos de alineación posteriores documentados, es probable la generación de argumentos plausibles pero incorrectos en llamadas a herramientas; el dato de *Overall Strict* (34,7 %) en SakThai Bench v2 es notablemente bajo.
- **Sin datos verificados de contexto**: la longitud de contexto no está publicada, por lo que no debe asumirse el contexto nativo de Qwen2.5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Adaptador de origen: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v3
- Versión recomendada (v8.1): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo hermano 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo hermano 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset de entrenamiento: Nanthasit/sakthai-cycle-suite-v1 (referenciado en la model card; sin URL directa)
- Resultados de calibración BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Perfil del autor: https://huggingface.co/Nanthasit
