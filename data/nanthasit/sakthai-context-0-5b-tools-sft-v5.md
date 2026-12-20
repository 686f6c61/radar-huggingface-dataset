# Nanthasit/sakthai-context-0.5b-tools-sft-v5

## Resumen

SakThai Context 0.5B Tools SFT v5 es un adaptador LoRA (rsLoRA) entrenado sobre Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario Nanthasit dentro del proyecto House of Sak. Su objetivo es especializar un modelo de 0,5B parámetros en tool calling y function calling para agentes, manteniendo una huella de memoria mínima. El adaptador se entrenó con SFT (supervised fine-tuning) usando TRL sobre el dataset propietario Nanthasit/sakthai-cycle-suite-v1 (v1.4.0, solo en inglés, sin fugas entre train/val ni con el benchmark).

La relevancia actual del modelo radica en que demuestra que es posible obtener una tasa de selección de herramienta del 86,0 % en un benchmark interno y un 77,12 % de selección en el BFCL v3 Non-Live con tan solo 0,5B parámetros, lo que lo hace apto para despliegues en el borde (edge) y entornos con VRAM muy limitada. El autor marca esta versión como DEPRECATED, recomendando versiones posteriores de la misma familia (v8) o alternativas de mayor tamaño como 1.5B o 3B.

El modelo se distribuye como adaptador PEFT (no como pesos completos), por lo que requiere cargar la base Qwen2.5-0.5B-Instruct y aplicar el adaptador. El repositorio ocupa 0,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA/rsLoRA sobre la base |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende de la base) |
| Idiomas soportados | en (ingles) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA con configuración rsLoRA (`r=16`, `lora_alpha=32`, `lora_dropout=0.05`) aplicado sobre las 7 proyecciones lineales de atención y MLP de Qwen/Qwen2.5-0.5B-Instruct. El entrenamiento se realizó con TRL usando `completion_only_loss=True`, es decir, la pérdida se calcula únicamente sobre los tokens de la respuesta del asistente, lo que es habitual en SFT de tool calling para no penalizar el prompt. La selección del mejor checkpoint se hizo mediante `eval_mean_token_accuracy` a lo largo de 2 épocas.

El dataset de entrenamiento es Nanthasit/sakthai-cycle-suite-v1 en versión v1.4.0, descrito como English-only y zero-leak (sin solapamiento entre train y validación ni con el benchmark). Incluye una parte de `agentic_tools` y un suplemento `edge_function_calling`. El renderizado de conversaciones usa ChatML canónico mediante `sakthai_render.py` con paridad 500/500, lo que garantiza consistencia entre entrenamiento e inferencia. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation).
- Tool calling y function calling: selección de la herramienta correcta a partir de un conjunto de definiciones, con argumentos parciales o estrictos.
- Soporte para escenarios de selección múltiple (multiset-selection) y de irrelevancia (decidir no llamar a ninguna herramienta).
- Razonamiento multi-paso orientado a agentes, según los tags `agent` y `zero-leak`.
- Capacidad de operar en modo edge por su tamaño reducido (0,5B).
- No se declaran capacidades de visión, audio ni modo thinking.

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el modelo selecciona qué función invocar entre un catálogo dado (86,0 % de selección global en bench-v2), adecuado para clasificadores de intención previos a un LLM mayor.
- Agentes en dispositivos con poca memoria: al ocupar ~1 GB en float16 junto con la base, puede ejecutarse en Raspberry Pi, móviles o GPUs integradas para tareas de function calling simples.
- Filtrado de irrelevancia en pipelines de agentes: con un 100 % de acierto en la categoría "No Tools" del benchmark interno, sirve para descartar llamadas innecesarias antes de invocar herramientas costosas.
- Prototipado rápido de flujos de function calling: útil para validar esquemas de herramientas y prompts antes de migrar a modelos mayores (1.5B o 3B de la misma familia).
- Generación de argumentos parciales en entornos con esquemas incompletos: el 47,0 % de argumentos parciales permite rellenar campos faltantes en llamadas a APIs.
- Evaluación comparativa de técnicas de SFT: al ser un adaptador reproducible con dataset y script de render documentados, sirve como baseline para experimentos de LoRA/rsLoRA en tool calling.
- Despliegue en entornos de bajo presupuesto para clasificación de llamadas en inglés dentro de flujos de automatización.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2, 500 filas, T4 float16) | Overall Selection | 86,0 % |
| SakThai Bench v2 | Overall Strict / Args | 35,7 % |
| SakThai Bench v2 | Partial Arguments | 47,0 % |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 % (35/41) |
| SakThai Bench v2 | Irrel Tools / No Tools | 90,7 % / 100,0 % |
| SakThai Bench v2 | Simple (Sel / Args) | 92,0 % / 31,3 % |
| SakThai Bench v2 | Parallel (Sel / Args) | 70,7 % / 40,0 % |
| SakThai Bench v2 | Outputs degenerados | 0 |
| BFCL v3 Non-Live (AST + Irrelevance, n=1240) | Non-Live Selection | 77,12 % |
| BFCL v3 Non-Live | Non-Live AST | 46,25 % |
| BFCL v3 Non-Live | Overall AST | 49,03 % |

Comparación interna declarada por el autor en bench-v2: v5.3 (este modelo) supera a v5.2 (83,2 % Sel / 26,0 % Strict) y a v5.1 (84,0 % Sel / 24,0 % Strict) en todas las métricas reportadas.

## Requisitos de hardware

- VRAM estimada: ~1 GB en float16 para la base 0.5B más el adaptador (el adaptador en sí ocupa 0,1 GB en disco).
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM; el autor reporta evaluación en Tesla T4 en float16.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en iGPU con suficiente memoria compartida.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con `peft` + `transformers`; puede fusionarse con la base para usar llama.cpp, Ollama o vLLM. No se documentan recetas específicas de cuantización GGUF en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano / tipo | BFCL v3 AST | bench-v2 selection | Licencia | Notas |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v5 (este) | 0.5B · LoRA adapter | 46,25 % | 86,0 % | Apache 2.0 | Deprecado; sustituido por v8 |
| sakthai-context-0.5b-merged-v8 | 0.5B · pesos completos | 47,6 % | 84,4 % | Apache 2.0 | Version recomendada en 0.5B |
| sakthai-context-1.5b-tools-sft-v3 | 1.5B · LoRA adapter | 61,4 % | 90,2 % | Apache 2.0 | Mejor 1.5B de la familia |
| sakthai-context-3b-merged-v3 | 3B · pesos completos | 74,3 % | 88,6 % | Apache 2.0 | Flagship de la familia |
| Qwen/Qwen2.5-0.5B-Instruct | 0.5B · base | no disponible | no disponible | Apache 2.0 | Modelo base sin ajuste específico de tool calling |

Los datos de las filas de la familia SakThai provienen de la tabla comparativa de la propia model card (no verificados externamente).

## Limitaciones y advertencias

- Modelo marcado como DEPRECATED por el autor; se recomienda migrar a sakthai-context-0.5b-tools-sft-v8 o merged-v8.
- Solo soporta inglés según la model card; no hay evidencia de rendimiento multilingüe.
- El rendimiento en argumentos estrictos es bajo (35,7 % Strict / Args), por lo que no es fiable para llamadas que exijan argumentos exactos sin validación posterior.
- El rendimiento en llamadas paralelas también es limitado (70,7 % selección / 40,0 % argumentos).
- Los benchmarks son internos (sakthai-bench-v2) y no verificados externamente; los resultados de BFCL v3 son declarados por el autor.
- Riesgo de alucinación en nombres de herramientas y argumentos no evaluado explícitamente en la información disponible.
- Al ser un adaptador LoRA, requiere cargar la base Qwen2.5-0.5B-Instruct y aplicar el adaptador; no es un modelo autónomo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia de la base Qwen2.5-0.5B-Instruct (también Apache 2.0).
- No se dispone de información sobre sesgos, contexto máximo efectivo ni comportamiento fuera del dominio de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version recomendada 0.5B (adapter): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Version recomendada 0.5B (merged): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Version 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v3
- Version 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3
- Version v4 (contraparte de produccion): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v4 y https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
