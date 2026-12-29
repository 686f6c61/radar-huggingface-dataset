# Nanthasit/sakthai-context-3b-merged-v4

## Resumen

SakThai Context 3B — Merged v4 es un ajuste fino completo (merge de pesos) de Qwen/Qwen2.5-3B-Instruct, desarrollado por el usuario Nanthasit bajo la etiqueta "House of Sak". El modelo está especializado en tool calling y function calling para agentes conversacionales, y se obtiene fusionando el modelo base con un adaptador QLoRA de rango 16 entrenado sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (v1.6.0, solo inglés).

Se trata de un transformer decoder-only de la familia Qwen2.5 con 3.000 millones de parámetros, pensado para despliegues ligeros donde el modelo deba emitir llamadas a funciones estructuradas de forma fiable. Su relevancia radica en que ofrece un rendimiento declarado alto en selección de herramientas (93,31 % en BFCL v3 Non-Live Selection) con un tamaño que cabe en GPU de consumo.

No obstante, el propio autor marca el modelo como obsoleto ("Deprecated / Superseded") y recomienda la versión v8.1, además de advertir de que en generación estricta de llamadas (AST) queda por debajo de su modelo base con su plantilla de chat nativa (73,8 % frente a 84,1 %).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, familia Qwen2.5) |
| Parámetros totales | 3B (modelo base Qwen2.5-3B-Instruct; tamaño de pesos no verificado en la información disponible) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M y Q8_0 disponibles en el repositorio hermano `sakthai-context-3b-merged-v4-GGUF`; pesos completos en fp16 |
| Idiomas soportados | inglés (en) |
| Licencia | Qwen Research License (uso no comercial únicamente) |
| Formato de pesos | safetensors (pesos completos), GGUF (cuantizado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only con atención estándar de la familia Qwen2. Se aplicó un ajuste fino con QLoRA (rango 16) sobre el dataset `Nanthasit/sakthai-cycle-suite-v1` en su versión 1.6.0, compuesto íntegramente por datos en inglés y sometido a comprobaciones de fuga (leak-checked). El entrenamiento se realizó durante 2 épocas en una GPU Kaggle T4, con refuerzo de las categorías `irrelevance_no_tool` y `irrelevance_near_miss` (cada una multiplicada por 2).

Posteriormente, el adaptador se fusionó con el modelo base en precisión fp16 sobre CPU en Colab, produciendo los pesos completos publicados. No se menciona uso de RLHF ni DPO, ni innovaciones técnicas adicionales (atención lineal, decodificación especulativa, etc.). El foco del ajuste es exclusivamente la emisión correcta de llamadas a herramientas y la gestión de preguntas sin herramienta disponible.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling con salida estructurada.
- Selección de herramientas (tool selection) de alta precisión declarada.
- Manejo de preguntas irrelevantes o sin llamada a herramienta (categorías `irrelevance_no_tool` y `near_miss`).
- Uso en agentes simples con llamadas encadenadas.
- Capacidad multilingüe limitada al inglés.
- No se declaran capacidades de visión, audio, razonamiento matemático avanzado ni modo "thinking" con etiquetas think.

## Casos de uso

- Asistente de agentes en producción: el modelo puede recibir definiciones de herramientas y emitir llamadas JSON estructuradas, integrándose en orquestadores de agentes donde el coste por inferencia es un criterio clave.
- Automatización de consultas a API internas: dada una lista de endpoints descritos como esquemas de función, el modelo selecciona la herramienta correcta con un 93,3 % de acierto en selección (BFCL v3 Non-Live).
- Chatbots de soporte con derivación a acciones: detecta cuándo una consulta requiere ejecutar una función (consulta de pedido, reserva) y cuándo debe responder sin herramienta, gracias al entrenamiento reforzado en irrelevancia.
- Enrutado de solicitudes en pipelines RAG+agente: actúa como router de bajo coste que decide qué herramienta o base de conocimiento invocar antes de pasar la petición a un modelo mayor.
- Prototipado en entornos con recursos limitados: su tamaño de 3B y las cuantizaciones GGUF permiten desplegarlo en GPUs de consumo o en portátiles para pruebas de flujos de function calling.
- Evaluación comparativa de técnicas de ajuste: sirve como referencia reproducible para estudiar el efecto del merge fp16 tras QLoRA frente a adaptadores sin fusionar.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente, `verified: false`):

| Benchmark | Métrica | Valor |
|---|---|---|
| SakThai Bench v2 (n=500) | Overall Selection | 90,6 % |
| SakThai Bench v2 (n=500) | Overall Strict | 34,3 % |
| SakThai Bench v2 (n=500) | Held-Out Tools (n=41) | 92,7 % |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 93,31 % |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 73,81 % |
| BFCL v3 (n=1240) | Overall AST (micro) | 75,40 % |

Notas del autor relevantes para interpretar los resultados:

- La puntuación de irrelevancia en BFCL (73,3 %) se considera probablemente inflada por contaminación del dataset de entrenamiento; debe leerse como cota superior.
- El modelo no supera a su modelo base en generación estricta de llamadas: con su propia plantilla de chat, Qwen2.5-3B-Instruct obtiene 84,1 % AST frente al 73,8 % de este modelo.

## Requisitos de hardware

- VRAM estimada: los pesos completos en fp16 de un modelo de 3B rondan los 6 GB; no se proporciona cifra oficial en la información disponible.
- Cuantizado a Q4_K_M, el tamaño de los pesos sería de aproximadamente 2 GB, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponibles explícitamente; el entrenamiento se realizó en una T4. Por tamaño, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090.
- Despliegue: soportado en transformers, text-generation-inference (TGI) y, vía GGUF, en Ollama y llama.cpp. Se indica `ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v4-GGUF`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño · tipo | BFCL v3 AST | bench-v2 selection | Estado |
|---|---|---|---|---|
| `3b-merged-v4` (este) | 3B · pesos completos | 73,81 % | 90,6 % | OBSOLETO (recomendada v8.1) |
| `sakthai-context-3b-merged-v8.1` | 3B · pesos completos | 86,5 % | 86,0 % | Recomendado |
| `sakthai-context-1.5b-tools-sft-v7` | 1,5B · adaptador LoRA | 65,6 % | 90,6 % | Recomendado como equilibrado |
| `sakthai-context-0.5b-merged-v8` | 0,5B · pesos completos | 47,6 % | 84,4 % | Recomendado como edge |

Además, frente a su modelo base, Qwen2.5-3B-Instruct obtiene 84,1 % AST con su plantilla nativa, por encima de este ajuste.

## Limitaciones y advertencias

- Modelo marcado como obsoleto: el autor recomienda usar `sakthai-context-3b-merged-v8.1`.
- Licencia Qwen Research (no comercial): uso comercial restringido. La model card señala que una mención previa a Apache 2.0 fue un error.
- Rendimiento inferior al modelo base en AST según la corrección del 25 de diciembre de 2026: 73,8 % frente a 84,1 %.
- Posible contaminación del track de irrelevancia en BFCL v3: la puntuación del 73,3 % es una cota superior dudosa.
- Solo idioma inglés.
- Riesgo de alucinación en generación libre: el ajuste se centra en tool calling y el Strict score en bench-v2 es bajo (34,3 %).
- El prompt de SakThai penaliza a otros modelos (~16 puntos), lo que complica comparaciones justas.
- Tamaño de pesos y contexto no verificados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v4
- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Adaptador de origen: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v4
- Versión recomendada: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Resultados BFCL calibración: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- BFCL (Gorilla): https://github.com/ShishirPatil/gorilla
