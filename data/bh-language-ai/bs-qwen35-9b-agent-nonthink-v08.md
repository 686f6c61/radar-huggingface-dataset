# BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08

## Resumen

LUMI-9B v08 (GAMA) es un adaptador LoRA sobre Qwen/Qwen3.5-9B, desarrollado por BH-Language-AI, orientado a preservar y reforzar el comportamiento agéntico (tool calling, function calling, razonamiento multi-paso) y a mejorar el rendimiento en bosnio (variante ijekavica), croata y serbio, manteniendo el inglés como idioma de soporte. El adaptador se entrenó el 22 de noviembre de 2026 en LUMI-G (EuroHPC), sobre 8 aceleradores AMD MI250X, con un rango LoRA r64, alpha 128 y aplicación a todas las capas lineales excepto la cabeza del modelo.

El modelo resuelve un problema concreto: los LLM generalistas rinden peor en lenguas eslavas del sur con pocos recursos (bosnio, croata, serbio) y, al mismo tiempo, pierden capacidades de agente cuando se ajustan con SFT masivo. Este adaptador busca un equilibrio entre fidelidad lingüística, seguimiento de instrucciones y fiabilidad en tool calling, con un banco de pruebas propio (BS-Eval v1, 400 tareas) que desglosa ijekavica, instrucciones, tool_call, matemáticas y tablas.

Es relevante porque publica resultados medidos con el mismo harness frente al modelo base y a la versión anterior v06, incluye un conjunto de comportamiento con contexto de herramientas (16 herramientas en el system prompt) y distribuye el adaptador, la versión fusionada y una cuantización GGUF bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B) + adaptador LoRA (PEFT) |
| Parametros totales | 9B en el modelo base; el adaptador LoRA ocupa 0.8 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3.5-9B) |
| Tipos de cuantizacion | GGUF disponible en repo separado (v08-gguf); safetensors del adaptador en bf16 |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 (base y adaptador) |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repo derivado; version merged disponible |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un transformer denso de 9B parámetros. El ajuste es LoRA con r64, alpha 128, target `all-linear` y `no-lm-head`, lo que significa que solo se entrenan las proyecciones lineales de atención y MLP, no la cabeza de lenguaje. El entrenamiento se realizó en dos fases: la fase 1 parte de la versión anterior v06 (Qwen3.5-9B con mezcla SFT/DPO/PDV), y la fase 2 (v08) entrena sobre un mix de 116.377 filas y 34,4 millones de tokens.

La composición del dataset incluye IFEval (30k), GSM8K (5k), tulu (5k), grupos de tareas propias (agentic-terminal, function-calling, bosnian-core, rag-memory) y un conjunto de comportamiento con contexto de herramientas multiplicado por 5 (3.700 muestras de ambigüedad, rechazo, no_tool, confirmación, high_level y safety, con 16 herramientas y reglas en el system prompt), además de replay de v06 ×6. Hiperparámetros: learning rate 5e-6, 1.200 pasos, 4×MI250X. El dialecto de tool calling recomendado es XML: `<tool_call>{"name": "ALAT", "arguments": {...}}</tool_call>`.

## Capacidades

- Generación de texto conversacional en bosnio (ijekavica), croata, serbio e inglés.
- Tool calling y function calling con dialecto XML entrenado explícitamente.
- Selección de herramientas (tool_selection), precisión de argumentos, argumentos anidados y multi-tool.
- Manejo de rechazo (refusal_correctness), seguridad (safety) y decisión de no invocar herramienta (no_tool_correctness).
- Recuperación de errores (error_recovery) y conversaciones multi-turno con herramientas.
- Razonamiento de nivel alto (high_level_preference) y manejo de ambigüedad (75 % en el banco propio).
- Seguimiento de instrucciones (IFEval prompt-strict 0,730) y matemáticas GSM8K (0,845 estricto).
- Capacidades de agente multi-paso con contexto de herramientas en el system prompt.
- Capacidad de visión heredada del base (la carga usa `AutoModelForImageTextToText`), aunque no se documenta entrenamiento específico de visión en el adaptador.

## Casos de uso

- Asistentes de atención al cliente en bosnio, croata y serbio: el adaptador mantiene el comportamiento conversacional y la fidelidad lingüística en ijekavica (98,3 % en BS-Eval), adecuado para triaje y respuestas multi-turno.
- Automatización de back-office con tool calling: con 100 % en tool_selection, argument_accuracy y multi_tool en el banco propio, puede orquestar APIs internas (ERP, CRM) siempre que la aritmética monetaria se delegue a una capa determinista.
- Agentes de terminal y operaciones: el grupo agentic-terminal del dataset lo orienta a tareas de línea de comandos y ejecución de acciones con confirmación.
- RAG con memoria: el grupo rag-memory del entrenamiento lo hace apto para pipelines de recuperación aumentada con herramientas de búsqueda y memoria.
- Asistentes de cumplimiento y seguridad: refusal_correctness y safety al 100 % en el banco permiten usarlo en flujos donde debe rechazar acciones no permitidas o pedir confirmación.
- Soporte multilingüe para la región BH: despliegue único para bs/hr/sr con inglés como fallback, reduciendo la necesidad de adaptadores por idioma.
- Evaluación de agentes y benchmarking interno: al publicar harness y predicciones (cua, ScreenSpot-Pro), sirve como referencia reproducible para comparar adaptadores LoRA en lenguas de bajos recursos.

## Benchmarks y rendimiento

| Metrica | v08 (este adaptador) | v06 (anterior) | Qwen3.5-9B base |
|---|---|---|---|
| BS golden (43) | 79,1 % | 72,1 % | 74,4 % |
| EN golden (30) | 96,7 % | 93,3 % | 96,7 % |
| Tool bench (72) | 98,6 % (71/72) | 100,0 % | 97,2 % |
| GSM8K strict | 0,845 | 0,925 | 0,790 |
| IFEval prompt-strict | 0,730 | 0,795 | 0,830 |
| BS-Eval v1 (400 tareas) | 72,75 % | 72,0 % | 72,5 % |

Desglose de BS-Eval v1 para v08: ijekavica 98,3 · instr 98,8 · tool_call 100 · pdv_math 40,0 · table 41,7.

Desglose del tool bench por categoría (v08): tool_selection 100 · argument_accuracy 100 · high_level_preference 100 · refusal_correctness 100 · safety 100 · no_tool_correctness 100 · multi_tool 100 · nested_arguments 100 · error_recovery 100 · multi_turn 100 · ambiguity_handling 75.

Benchmark externo citado por el autor (línea computer-use, no específico de este adaptador): ScreenSpot-Pro 1.355/1.581 = 85,71 % (DOI 10.5281/zenodo.24732632).

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base 9B: ~18 GB en bf16, ~10 GB en cuantización 8-bit, ~6 GB en 4-bit (estimación estándar para 9B; no publicada por el autor).
- GPU recomendadas: A100 40/80 GB, H100, MI250X/MI300X para bf16; RTX 4090 (24 GB) suficiente para bf16 del base 9B.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con bf16 o en GPUs de 12-16 GB con cuantización GGUF 4/5-bit.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), versión merged para vLLM/TGI, y GGUF para llama.cpp/Ollama (repo v08-gguf).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUMI-9B v08 (este) | 9B + LoRA | no disponible | 98,6 % (72) | Apache-2.0 | HF (adaptador, merged, GGUF) |
| LUMI-9B v06 | 9B + LoRA | no disponible | 100,0 % (72) | Apache-2.0 | HF |
| Qwen3.5-9B base | 9B | no disponible | 97,2 % (72) | Apache-2.0 | HF |
| shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking | 9B | no disponible | no disponible | no disponible | HF (Q8) |

## Limitaciones y advertencias

- GSM8K e IFEval empeoran respecto a v06 y al base (0,845 y 0,730); para matemáticas se recomienda v06 y para instrucciones el base o v06.
- La aritmética monetaria no es fiable (4/14 en BA-ERP sobre v06); requiere una capa determinista externa.
- ambiguity_handling es la categoría más débil del tool bench (75 %, 3/4).
- Los conjuntos de evaluación son pequeños (43/30/72/200), por lo que diferencias de 1-2 casos son ruido estadístico.
- La procedencia de los datos de entrenamiento no está completamente auditada; para uso comercial debe revisarse `DATA_PROVENANCE`.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en el adaptador.
- Los espejos en GitCode/CSDN pueden estar desactualizados (incluida una corrección del tokenizer de 2026-12-05); la versión oficial es la de Hugging Face.
- El adaptador está entrenado en modo non-thinking; no se documenta soporte de modo razonamiento extendido.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Versión anterior v06: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v06
- Versión GGUF: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-gguf
- Versión fusionada: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-merged
- Modelo de partida BOS Q8 NonThinking: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Benchmark cua (ScreenSpot-Pro): https://doi.org/10.5281/zenodo.24732632
- Repositorio cua: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas gama-mandate: https://doi.org/10.5281/zenodo.24732646
