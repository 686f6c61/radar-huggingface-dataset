# ManniX-ITA/Qwen3.5-4B-MicroCoder-GGUF

## Resumen

Qwen3.5-4B-MicroCoder-GGUF es una fusión de pesos (merge) de tipo task-arithmetic construida sobre Qwen/Qwen3.5-4B, publicada por el usuario ManniX-ITA con cuantizaciones GGUF. El objetivo declarado es obtener un modelo de 4B orientado a código que mejore a cada uno de sus modelos fuente en LiveCodeBench-medium (LCB-55) manteniendo la paridad en GSM8K con el fine-tune de razonamiento más fuerte del conjunto. No es un entrenamiento desde cero, sino una combinación selectiva de deltas de dos "profesores" de código (continuum-code-forged y jackrong-python) injertados sobre Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-v2, usando el Qwen3.5-4B oficial como referencia de delta.

La relevancia de esta ficha es doble: por un lado documenta un modelo pequeño (4.205.751.296 parámetros en los metadatos del Hub) publicable y desplegable en hardware de consumo; por otro, documenta la metodología de merge (OmniMergeKit, DAREx con q=0.85, importancia Fisher, protección de capas críticas y skip de capas mlp.gate_proj 18-25) y su trazabilidad experimental en 19 variantes. El resultado es un modelo con marca Apache-2.0, formato GGUF, pensado para inferencia local vía llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B; no se detalla en la model card) |
| Parámetros totales | 4.205.751.296 (metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GGUF; la evaluación se publica con Q6_K; el repo ocupa 6,9 GB |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf) |
| Modelo base | Qwen/Qwen3.5-4B |
| Merge base | Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-v2 |
| Fuentes (deltas) | coder_eval/continuum-code-forged (peso 0,55), coder_eval/jackrong-python (peso 0,45) |
| Herramienta de merge | OmniMergeKit (omnimerge_v2, features fisher + darex) |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo no se entrena: se fusiona. La receta es una aritmética de tareas explícita: MicroCoder = jackrong-v2 + 0,55·DARE(continuum-code-forged − base) + 0,45·DARE(jackrong-python − base). La base del merge es jackrong-v2, de modo que su estilo de salida y su política de razonamiento se conservan íntegros cuando los deltas son cero; los dos profesores de código aportan únicamente su diferencia respecto al Qwen3.5-4B oficial, aislando "qué añadieron los fine-tunes de código" sobre el modelo público.

Los detalles técnicos del merge son: DAREx con q=0,85, que descarta el 85% inferior de los deltas por magnitud (cuantil por tensor) antes del podado aleatorio y reescala por 1/densidad; densidad global de 0,53; importancia Fisher calculada a partir de mapas de gradiente en forward-pass sobre datos del estilo de entrenamiento de los profesores de código, usada para elegir la dirección dominante por elemento cuando ambos profesores discrepan; y la opción PR682-turbo, que protege capas críticas (normas, embeddings, lm_head, biases) a densidad 1,0 y hace fallback ante desajustes de forma. La ablación de 19 variantes documenta que el skip de capas mlp.gate_proj 18-25 es el mecanismo que recupera señal en AIME (+6,7 pp), mientras que saltar todo el MLP (up/down_proj) destruye la habilidad de código.

## Capacidades

- Generación de código: el eje principal del merge, con mejoras medidas en MBPP (+7,00 pp) y LiveCodeBench-30/55 (+3,34 / +1,82 pp) frente al mejor modelo fuente.
- Razonamiento matemático de nivel escolar: paridad exacta en GSM8K (83,00) con el fine-tune de razonamiento más fuerte del conjunto.
- Razonamiento de competición (AIME): capacidad muy degradada (3,33 frente a 26,67 del merge base); no es un modelo adecuado para matemáticas de alto nivel.
- Conversacional: la etiqueta `conversational` y `endpoints_compatible` aparecen en los metadatos del Hub.
- Multilingüe: no se documenta; los idiomas figuran como no disponibles.
- Tool calling / function calling: no documentado en la información disponible.
- Agentes y razonamiento multi-paso: no documentado explícitamente; la política de razonamiento heredada de jackrong-v2 se conserva, pero no hay evaluación de agentes.
- Modo de pensamiento: la model card menciona la banda de "think-policy" de Qwen3.6 como referencia para el skip de capas; no se detalla el comportamiento de las etiquetas think en este merge.
- Visión y audio: no disponibles.

## Casos de uso

- Autocompletado y generación de funciones en entornos locales: con 4,2B parámetros y cuantización GGUF Q6_K, el modelo cabe en GPU de consumo y puede servir de backend de un asistente de código en IDE sin salida a la nube; su ventaja medida está en MBPP y LiveCodeBench, es decir, problemas de programación de dificultad media.
- Generación de tests unitarios y parches pequeños en pipelines de CI: el modelo puede invocarse vía llama-server con el endpoint `/v1/completions` en modo greedy, tal como se usó en la evaluación, para producir borradores de tests o correcciones acotadas con coste de cómputo bajo.
- Prototipado de agentes de código en estaciones de trabajo: al conservar la política de razonamiento de jackrong-v2 y soportar etiquetas think, es utilizable en bucles de razonamiento multi-paso, aunque sin benchmarks de agentes publicados que lo respalden.
- Enseñanza y experimentación con técnicas de merge: el modelo y su receta reproducible (OmniMergeKit, DAREx, Fisher, skip de capas) sirven como caso de estudio para investigadores que quieran replicar aritmética de tareas en modelos de 4B.
- Evaluación comparativa de cuantizaciones: al publicarse en GGUF con Q6_K como referencia, permite medir la degradación de calidad al bajar a cuantizaciones más agresivas en tareas de código.
- Clasificación y reescritura de fragmentos de código en herramientas internas: tareas de dificultad media donde el modelo muestra su mejor relación calidad/tamaño, evitando el coste de un modelo de 70B.
- Razonamiento aritmético básico en asistentes domésticos: GSM8K a 83,00 lo hace apto para problemas de matemáticas escolares, no para competición.

## Benchmarks y rendimiento

Evaluación con lm-evaluation-harness sobre llama.cpp `llama-server`, cuantización Q6_K, endpoint `/v1/completions`, decodificación greedy (temperature=0.0, top_p=1.0), max_gen_toks=2048 para HE/MBPP y 8192 para LCB, con `--parallel 2 --cache-type-k q8_0 --cache-type-v q8_0`.

| Benchmark | base Qwen3.5-4B | jackrong-v2 (mejor fuente) | MicroCoder | Δ vs fuente |
|---|---:|---:|---:|---:|
| HumanEval (164q) | 60,37 | 60,37 | 57,32 | −3,05 |
| MBPP (500q) | 46,00 | 45,00 | 52,00 | +7,00 |
| LiveCodeBench-30 (medium, post-2024-10-01) | 3,33 | 23,33 | 26,67 | +3,34 |
| LiveCodeBench-55 (pool medium completo) | — | 25,45 | 27,27 | +1,82 |
| HumanEvalPlus (164q) | — | 54,88 | 50,00 | −4,88 |
| GSM8K (100q) | — | 83,00 | 83,00 | 0,00 |
| MMLU-Pro (200q) | — | 56,81 | 52,46 | −4,35 |
| AIME (30q) | — | 26,67 | 3,33 | −23,34 |

Resumen del autor: +7 pp en MBPP, +3,3 pp en LCB-30, +1,8 pp en LCB-55 y paridad en GSM8K, a cambio de −3 pp en HumanEval, −4,4 pp en MMLU-Pro y una caída severa en AIME. La evaluación de LiveCodeBench usa problemas posteriores al corte de entrenamiento de Qwen3.5 (min_date=2024-10-01) para evitar contaminación.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 6,9 GB; una cuantización Q6_K de un modelo de 4,2B se sitúa en torno a 3,5-4 GB de pesos, más caché KV (q8_0 en K y V según la configuración de evaluación) y overhead de contexto.
- GPU recomendadas: no hay recomendaciones del autor; por tamaño, caben en RTX 3060 12 GB, RTX 4070, RTX 4090 y, con cuantizaciones menores, en GPUs de 8 GB. Para servidores, A100/H100 no son necesarias.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4/Q5/Q6 en GPUs de 8-12 GB; Q8_K requeriría más margen.
- Opciones de despliegue: llama.cpp (`llama-server`) es el entorno usado en la evaluación; también es compatible con Ollama y otros runners GGUF. vLLM y TGI no están documentados para este repo.
- Latencia y throughput: no disponibles. La evaluación se ejecutó con `--parallel 2` y caché KV q8_0, pero no se publican cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-4B-MicroCoder (este) | 4,2B | No disponible | Apache-2.0 | Merge de código; MBPP 52,00; LCB-55 27,27; AIME 3,33; GGUF |
| Qwen/Qwen3.5-4B (base) | 4,2B | No disponible | Apache-2.0 | MBPP 46,00; LCB-30 3,33; referencia de delta |
| Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-v2 | 4,2B | No disponible | No disponible en la ficha | Mejor razonamiento del pool: AIME 26,67, GSM8K 83,00, LCB-55 25,45 |
| Variante v2g (3-src DARE-TIES) | 4,2B | No disponible | No disponible | MBPP 54,00, LCB-30 26,7, AIME 0,00; campeón en código sin señal de razonamiento |

No se dispone de datos de otros modelos de 4B de código (por ejemplo, de la familia Qwen-Coder o similares) en la información proporcionada, por lo que la comparativa se limita a las variantes del propio linaje.

## Limitaciones y advertencias

- Degradación en AIME: 3,33 frente a 26,67 del merge base; el modelo no es fiable en matemáticas de competición.
- Caída en HumanEval (−3,05) y HumanEvalPlus (−4,88) respecto al mejor fuente: no es un modelo uniformemente mejor en código, sino especializado en MBPP y LiveCodeBench.
- MMLU-Pro baja 4,35 puntos respecto a jackrong-v2: el conocimiento general se resiente.
- Idiomas no documentados: no se puede asumir soporte multilingüe más allá del inglés sin evaluación.
- Longitud de contexto no disponible: la evaluación usó max_gen_toks de hasta 8192 en LCB, pero no se declara la ventana máxima.
- Riesgo de alucinación: no hay evaluación de fidelidad factual; el modelo hereda los sesgos de sus fuentes.
- Licencia Apache-2.0 en la ficha, pero las licencias de los modelos fuente (continuum-code-forged, jackrong-python y el merge base) no están verificadas en la información disponible; conviene comprobarlas antes de uso comercial.
- Metadatos incompletos: `pipeline` no disponible, sin descripción de arquitectura ni de datos de entrenamiento; el modelo no tiene evaluación de tool calling ni de agentes.
- Reproducibilidad del merge: la receta depende de OmniMergeKit y de mapas Fisher generados sobre datos propios; sin esos artefactos no es trivial replicar exactamente el resultado.
- Advertencia de la model card: el texto cita la "think-policy band" de Qwen3.6 como referencia para el skip de capas; no se detalla el comportamiento de las etiquetas think en este merge.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ManniX-ITA/Qwen3.5-4B-MicroCoder-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Merge base: https://huggingface.co/Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-v2
- OmniMergeKit (repositorio del autor): https://github.com/mann1x/omnimergekit
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
