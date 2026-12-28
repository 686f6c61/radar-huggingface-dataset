# Nanthasit/sakthai-context-7b-merged

## Resumen
SakThai Context 7B Merged es un checkpoint fusionado (merged) derivado de Qwen/Qwen2.5-7B-Instruct, publicado por el usuario Nanthasit bajo el paraguas del proyecto SakThai. Combina el comportamiento de tool calling de Nanthasit/sakthai-context-7b-tools con la capacidad de contexto largo de Nanthasit/sakthai-context-7b-128k, transportando los pesos ya fusionados publicados en este repositorio. Con 7.615.616.512 parámetros en safetensors, una ventana de contexto grande presente en el modelo base Qwen 2.5 (128K tokens, aunque no especificado directamente en la ficha). El checkpooint está pensado para ejecución local, agentes y tool calling en inglés.

A fecha de diciembre de 2026 el propio autor marca este modelo como DEPRECATED y superado por la generación "leak-checked", tras obtener en benchmarks en BF16 únicamente un 5,7 % en sakthai-bench-v2 strict y un 0,6 % en BFCL v3 AST. Es relevante ahora como caso de estudio de merge de adaptadores y como advertencia práctica sobre la degradación que puede sufrir un merge mal calibrado, no como opción recomendada para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (Qwen2.5), decoder-only causal LM |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 128K tokens segun el autor, segun la denominacion "128k" del checkpoint hermano) |
| Tipos de cuantizacion | no disponible (pero incluye tags de ollama, cpu-inference y llama.cpp; safetensors en precision completa residente en un repo de 23.3 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); compatible con llama.cpp / Ollama segun tags |

## Arquitectura y entrenamiento
Arquitectura decoder-only Transformer de la familia Qwen2 (Qwen2.5) con 7,6B parámetros densos. El modelo es el resultado de fusionar (merge) los pesos de dos derivados de Qwen/Qwen2.5-7B-Instruct: Nanthasit/sakthai-context-7b-tools (comportamiento de tool calling y formato XML de herramientas) y Nanthasit/sakthai-context-7b-128k (capacidad de contexto largo).

El entrenamiento original de los adaptadores se realizó sobre datasets propios publicados por el autor: Nanthasit/sakthai-combined-v6, Nanthasit/sakthai-combined-v7 y Nanthasit/sakthai-irrelevance-supplement. No se han documentado en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El autor advierte que este checkpoint ha sido superado por la generación "leak-checked" entrenada sobre Nanthasit/sakthai-cycle-suite-v1, lo que sugiere problemas de contaminación (data leakage) en los datos de entrenamiento antiguos.

## Capacidades
- Generación de texto en inglés y conversación multi-turno.
- Tool calling / function calling con formato XML mediante etiquetas `<tools>` en el prompt.
- Flujos de agente con contexto largo orientados a tareas de múltiples pasos con salidas estructuradas.
- Detección de irrelevancia: el modelo puede abstenerse de invocar herramientas cuando no procede (en el benchmark interno obtiene 100 % en irrelevance_no_tools).
- Generación de código y razonamiento básico heredados del base Qwen2.5-7B-Instruct.
- Ejecución local offline, incluida inferencia en CPU mediante llama.cpp / Ollama.
- Capacidades multilingües más allá del inglés: no disponibles o no verificadas (solo se declara inglés).

## Casos de uso
- Agentes locales de automatización: integrar el modelo en un runtime tipo Ollama para orquestar llamadas a herramientas internas (calendario, correo, ficheros) en entornos sin salida a Internet. Aunque sus métricas de tool calling son bajas, la ejecución offline y la licencia Apache 2.0 lo permiten como base de pruebas.
- Investigación sobre merges de adaptadores: utilizar este checkpoint como referencia reproducible de cómo un merge mal calibrado puede degradar las capacidades de un adaptador PEFT frente a sus pesos fusionados.
- Evaluación de contaminación de datos: comparar este modelo (aparentemente con leakage) frente a la generación "leak-checked" del mismo autor para reproducir el experimento de mejora documentado.
- Generación de texto y chat en inglés en entornos con recursos limitados: con su tamaño de 7,6B y cuantización adecuada corre en GPU consumer, y su licencia permite redistribución.
- Tareas de detección de irrelevancia en pipelines de agentes: su 100 % en irrelevance_no_tools lo hace apto como filtro previo para no invocar herramientas en consultas que no las requieren.
- Prototipado didáctico de function calling con prompts XML: el formato `<tools>` y la documentación de uso con transformers sirven como ejemplo reproducible en clases y talleres.
- Línea base (baseline) de comparación: al ser un modelo deprecated con métricas publicadas, puede usarse como referencia inferior frente a nuevos modelos dentro del propio benchmark sakthai-bench-v2.

## Benchmarks y rendimiento

Resultados publicados del propio autor sobre sakthai-bench-v2 (500 muestras, ejecución 2026-08-01), sobre los pesos fusionados de este repositorio en BF16:

| Categoría | Muestras | Selection | Arguments | Strict |
|---|---|---|---|---|
| irrelevance_no_tools | 50 | 100,00 | 100,00 | 100,00 |
| irrelevance_tools | 150 | 79,33 | 100,00 | 79,33 |
| parallel | 137 | 0,00 | 0,00 | 0,00 |
| simple | 122 | 7,38 | 7,38 | 7,38 |
| held_out | — | 10,71 | 10,71 | 10,71 |
| Global (strict) | 500 | 38,78 | 45,53 | 38,78 |

Advertencia del propio autor: en la verificación de diciembre de 2026 este release obtuvo un 5,7 % en sakthai-bench-v2 strict y un 0,6 % en BFCL v3 AST, lo que motivó marcarlo como deprecated. El model-index de la model card refleja una ejecución distinta (la del adaptador base Nanthasit/sakthai-context-7b-tools sin fusionar, con Selection 56,4 / Arguments 12,3 / Strict 12,3 / Held-out 53,7), que no corresponde a este checkpoint.

## Requisitos de hardware
- VRAM para inferencia en BF16: aproximadamente 15-16 GB para pesos más overhead de activaciones, lo que requiere GPU de 24 GB o superior (A10G 24 GB, L4 24 GB, RTX 3090/4090 24 GB) para contexto largo.
- VRAM con cuantización 4 bits (por ejemplo Q4_K_M vía llama.cpp): en torno a 4-5 GB, cabe en GPU consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 8-12 GB.
- Inferencia en CPU: viable vía llama.cpp / Ollama a velocidades bajas (no se publican cifras); el autor incluye los tags cpu-inference y local-ai.
- Despliegues recomendados: transformers (documentado en la model card), llama.cpp, Ollama y text-generation-inference (tag tgi). vLLM no aparece referenciado.
- Latencia y throughput: no disponibles.
- Consideración de producción: el propio autor recomienda usar los modelos más pequeños "leak-checked" (3B v8.1 y 0.5B v8) en lugar de este, que además requieren menos VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL v3 AST | Licencia | Estado |
|---|---|---|---|---|---|
| sakthai-context-7b-merged (este modelo) | 7,6B densos | no disponible (hasta 128K según base) | 0,6 % (dic. 2026, autor) | Apache 2.0 | Deprecated |
| sakthai-context-3b-merged-v8.1 | 3B densos | no disponible | 86,5 % (autor) | no disponible en la ficha | Recomendado (flagship) |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B (LoRA) | no disponible | 65,6 % (autor) | no disponible en la ficha | Recomendado (balanced) |
| sakthai-context-0.5b-merged-v8 | 0,5B densos | no disponible | 47,6 % (autor) | no disponible en la ficha | Recomendado (edge) |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B densos | 128K | no disponible en la información proporcionada | Apache 2.0 | Activo |

El dato relevante de la comparativa es que los modelos más pequeños y nuevos de la misma familia sacan métricas muy superiores a este 7B en BFCL v3 AST, a pesar del mayor tamaño del segundo.

## Limitaciones y advertencias
- Estado deprecated declarado por el autor en la model card: superado por la generación "leak-checked" de diciembre de 2026.
- Rendimiento muy bajo en tool calling en su verificación final: 0,6 % en BFCL v3 AST y 5,7 % en sakthai-bench-v2 strict, con 0 % en llamadas en paralelo (137 muestras) y 7,38 % en consultas simples en la ejecución de 2026-08-01.
- Los resultados del model-index de la card corresponden a un adaptador distinto (sakthai-context-7b-tools sin fusionar), no a este checkpoint; tomar las métricas con cuidado.
- Evidencia de posible contaminación de datos en generaciones anteriores de la familia, según el propio autor.
- Solo idiomas declarados: inglés (en). No se garantiza comportamiento multilingüe.
- Riesgo de alucinación y de invocar herramientas cuando no procede fuera de los casos evaluados; el autor advierte que el formato XML de herramientas debe seguirse estrictamente.
- Licencia Apache 2.0: permite uso comercial y redistribución con atribución, sin restricciones adicionales conocidas; no obstante, no se recomienda su uso en producción por su bajo rendimiento verificado.
- Repositorio grande (23,3 GB) en safetensors; descargar este formato es innecesario si solo se busca cuantificación ligera, y conviene usar los modelos recomendados en su lugar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-7b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo recomendado flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo recomendado 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo recomendado 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Benchmark sakthai-bench-v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Dataset cycle-suite-v1 (generación leak-checked): https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset combined-v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset combined-v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset irrelevance-supplement: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Resultados de la ejecución en sakthai-bench-v2 (en el repo del dataset): https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2/blob/main/results/sakthai-context-7b-merged.cross-model.yaml
- Resultados incluidos en este repositorio: https://huggingface.co/Nanthasit/sakthai-context-7b-merged/blob/main/.eval_results/sakthai-bench-v2.yaml
