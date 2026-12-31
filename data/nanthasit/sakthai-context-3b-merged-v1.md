# Nanthasit/sakthai-context-3b-merged-v1

## Resumen

SakThai-Context-3B-Merged-v1 es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario Nanthasit dentro de la familia "SakThai" (House of Sak). Está especializado en tool calling, selección de funciones y uso agéntico, con soporte bilingüe inglés-tailandés y formato de chat ChatML. El modelo tiene 3.085.938.688 parámetros (aproximadamente 3B) y se distribuye en formato safetensors en BF16.

El modelo resuelve el problema de la selección y llamada de herramientas en entornos agénticos, un caso de uso crítico para asistentes que deben elegir entre múltiples funciones disponibles, generar argumentos correctos y gestionar conversaciones multi-turno. Su relevancia radica en que ofrece capacidades de function calling en un tamaño de 3B parámetros, lo que permite despliegue en hardware modesto.

Es importante señalar que el propio autor ha publicado una corrección (25 de diciembre de 2026) indicando que este modelo **no supera a su modelo base** en BFCL v3 cuando se compara con la plantilla de chat nativa de Qwen2.5-3B-Instruct (84.1% AST frente a 68.8% de este modelo). El autor recomienda versiones posteriores de la familia (v8.1, v7, v8) como alternativas superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, decoder-only) |
| Parametros totales | 3.085.938.688 (~3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); no se declaran otras cuantizaciones |
| Idiomas soportados | Inglés (en), tailandés (th) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-3B-Instruct, un transformer decoder-only denso de aproximadamente 3B parámetros. Sobre esta base se realizó un ajuste fino con el dataset `Nanthasit/sakthai-cycle-suite-v1`, orientado a tareas de selección de herramientas, generación de argumentos y conversaciones multi-turno con formato ChatML. El modelo resultante es un "merged" (pesos completos fusionados), no un adaptador LoRA.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El autor no documenta innovaciones técnicas específicas como decodificación especulativa o atención lineal. La principal característica diferencial es el entrenamiento específico en selección de funciones y argumentos, evaluado mediante benchmarks propios (`sakthai-bench-v2`) y el Berkeley Function Calling Leaderboard v3.

## Capacidades

- Generación de texto conversacional en inglés y tailandés.
- Tool calling y function calling: selección de herramientas entre múltiples opciones, incluyendo llamadas simples, múltiples y paralelas.
- Generación de argumentos para funciones, con métricas de coincidencia estricta y parcial.
- Razonamiento multi-turno para selección de herramientas.
- Manejo de irrelevancia: detección de cuándo no se debe llamar a ninguna herramienta (100% en el conjunto "Irrelevance (No Tools)" de bench-v2).
- Soporte de agentes y razonamiento multi-paso orientado a selección de funciones.
- Capacidades multilingües limitadas a inglés y tailandés.
- Formato de chat ChatML.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistentes de atención al cliente con integración de herramientas: el modelo puede seleccionar la función adecuada (consulta de pedidos, gestión de devoluciones, etc.) en conversaciones multi-turno, con un 92,7% de acierto en selección multi-turno según bench-v2.
- Agentes de automatización de tareas: integración en pipelines donde el modelo decide qué API invocar y con qué argumentos, aprovechando su 89% de precisión global en selección de herramientas.
- Chatbots bilingües inglés-tailandés: útil para mercados del sudeste asiático donde se requiere soporte en ambos idiomas con capacidad de llamada a funciones.
- Sistemas de consulta a bases de datos mediante function calling: el modelo traduce consultas en lenguaje natural a llamadas estructuradas a funciones de acceso a datos.
- Orquestación de herramientas en entornos de desarrollo: selección de funciones en asistentes de código o automatización de CI/CD, aunque con limitaciones en la precisión estricta de argumentos (36,7%).
- Prototipado rápido de agentes en hardware modesto: al ser un modelo de 3B, permite experimentar con flujos agénticos en GPUs de consumo antes de escalar a modelos mayores.
- Evaluación de pipelines de function calling: útil como modelo de referencia en pruebas de selección de herramientas con conjuntos como BFCL v3.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en `sakthai-bench-v2` (500 filas, multiset-selection-v2, BF16):

| Metrica | Valor |
|---|---|
| Overall Tool Selection | 89,0% |
| Overall Strict Argument Match | 36,7% |
| Partial Argument Match | 52,3% |
| Held-Out Tools Selection | 85,4% |
| Multi-Turn Selection | 92,7% |
| Simple Selection | 96,7% |
| Simple Strict Arguments | 36,0% |
| Parallel Selection | 78,0% |
| Parallel Strict Arguments | 37,3% |
| Irrelevance (Tools Provided) | 88,7% |
| Irrelevance (No Tools) | 100,0% |

Resultados declarados en BFCL v3 Non-Live AST + Irrelevance (1.240 filas, BF16):

| Metrica | Valor |
|---|---|
| Non-Live AST Macro-4 Selection | 89,8% |
| Non-Live AST Macro-4 AST | 68,8% |
| BFCL v3 Overall Micro-5 Selection | 85,4% |
| BFCL v3 Overall Micro-5 AST | 69,5% |
| BFCL v3 Simple Selection | 99,0% |
| BFCL v3 Simple AST | 84,5% |
| BFCL v3 Multiple Selection | 98,0% |
| BFCL v3 Multiple AST | 84,5% |
| BFCL v3 Parallel Selection | 84,0% |
| BFCL v3 Parallel AST | 56,0% |
| BFCL v3 Parallel Multiple Selection | 78,0% |
| BFCL v3 Parallel Multiple AST | 50,0% |
| BFCL v3 Irrelevance | 59,6% |

Advertencia del autor: el modelo base Qwen2.5-3B-Instruct, con su propia plantilla de chat, obtiene 84,1% AST en BFCL v3 frente al 68,8% de este modelo. Los resultados de la familia SakThai indican que versiones posteriores superan a esta: `3b-merged-v8.1` (86,5% AST, 86,0% bench-v2 selection) y `3b-merged-v6` (77,3% AST, 89,4% bench-v2 selection).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,2 GB (tamaño del repo) más overhead de contexto; en torno a 7-8 GB en la práctica.
- VRAM estimada con cuantización a 8 bits: no declarada por el autor; estimación aproximada de 3,5-4 GB.
- VRAM estimada con cuantización a 4 bits: no declarada; estimación aproximada de 2-2,5 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB) para BF16 con contexto amplio; A100/H100 para despliegue en producción con mayor concurrencia.
- Cabe en GPUs de consumo: sí, en tarjetas con 8 GB o más en BF16 (RTX 3060 12 GB, RTX 4070, etc.), y en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference (endpoints compatibles), vLLM, llama.cpp/Ollama (si se generan cuantizaciones GGUF, no publicadas en esta versión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v1 (este) | 3B | No disponible | 68,8% | Qwen Research (no comercial) | Hugging Face, safetensors BF16 |
| sakthai-context-3b-merged-v8.1 | 3B | No disponible | 86,5% | Qwen Research | Hugging Face, pesos completos + GGUF |
| sakthai-context-3b-merged-v6 | 3B | No disponible | 77,3% | Qwen Research | Hugging Face, pesos completos + GGUF |
| Qwen2.5-3B-Instruct (modelo base) | 3B | 32.768 tokens (según documentación de Qwen2.5) | 84,1% (con plantilla propia) | Qwen Research | Hugging Face, safetensors |

La comparativa muestra que este modelo queda por debajo tanto de su modelo base (con plantilla nativa) como de las versiones posteriores de la propia familia SakThai. Para nuevos despliegues, el autor recomienda `3b-merged-v8.1`.

## Limitaciones y advertencias

- Licencia Qwen Research: **uso exclusivamente no comercial**. El autor corrigió una versión anterior de la model card que indicaba Apache 2.0 por error; la licencia real es Qwen Research License.
- El modelo no supera a su base en BFCL v3 cuando se compara con la plantilla de chat nativa de Qwen2.5-3B-Instruct (68,8% frente a 84,1% AST), según la corrección publicada por el autor.
- Precisión estricta de argumentos baja: 36,7% en bench-v2 y 69,5% AST en BFCL v3; los argumentos generados pueden ser incorrectos o incompletos con frecuencia.
- Rendimiento débil en llamadas paralelas: 50,0% AST en BFCL v3 Parallel Multiple y 56,0% en Parallel.
- Detección de irrelevancia limitada en BFCL v3: 59,6%, lo que implica riesgo de llamadas a herramientas innecesarias cuando se proporcionan herramientas irrelevantes.
- Riesgo de alucinación en argumentos y selección de funciones no evaluadas; los benchmarks son propios y no verificados externamente.
- Soporte lingüístico limitado a inglés y tailandés; no se declaran otros idiomas.
- Longitud de contexto no documentada en la información disponible; no se debe asumir la ventana del modelo base sin verificación.
- Sesgos conocidos: no documentados por el autor.
- El modelo es una versión antigua dentro de la familia SakThai; el autor recomienda versiones posteriores para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Resultados de calibración BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Versión recomendada (flagship): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Versión balanceada 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Versión edge 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Berkeley Function Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
