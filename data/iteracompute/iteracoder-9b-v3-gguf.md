# IteraCompute/IteraCoder-9B-v3-GGUF

## Resumen

IteraCoder-9B-v3-GGUF es la publicación en formato GGUF del modelo IteraCoder-9B-v3 de IteraCompute, un modelo de lenguaje orientado a generación de código y uso de herramientas (tool calling). Está construido sobre el modelo base Qwen/Qwen3.5-9B mediante un proceso de destilación de profesor y un pipeline de tres etapas (SFT, ORPO ligero y KL-RLVR sobre 96 tareas de agente de código). El repositorio GGUF ofrece tres cuantizaciones —Q4_K_M, Q6_K y Q8_0— pensadas para ejecutarse en hardware de consumo, con un objetivo declarado de 8 GB de VRAM (RTX 4060) o 16 GB en Mac.

La relevancia del modelo radica en su enfoque en agentes de código con presupuesto de razonamiento reducido: el autor reporta una velocidad 1,26x mayor que el modelo base (72,22% Pass@1 y 100,00% en uso de herramientas según sus métricas propias). Sin embargo, los benchmarks oficiales de terceros incluidos en la model card muestran caídas moderadas frente al Qwen3.5-9B original en HumanEval+ y BFCL v3, por lo que conviene evaluar con cuidado el equilibrio entre velocidad y precisión.

El modelo tiene 9.197.093.888 parámetros totales, licencia Apache 2.0 y soporte declarado para inglés y chino. Su formato GGUF lo hace directamente compatible con llama.cpp, Ollama y LM Studio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Qwen/Qwen3.5-9B; arquitectura del base no especificada en la información) |
| Parámetros totales | 9.197.093.888 (~9,2B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la información disponible, más allá de derivar de Qwen/Qwen3.5-9B y ser un modelo de generación de texto. El proceso de entrenamiento descrito por el autor consta de tres etapas: destilación de un modelo profesor, seguimiento supervisado (SFT), un ajuste ORPO ligero (preferencias directas combinando odds ratio, sin modelo de recompensa) y una etapa de reforzamiento con verificación de recompensa tipo KL-RLVR sobre 96 tareas de agente de código. Además, la model card menciona que el modelo genera etiquetas think para el razonamiento interno, con una longitud media de tokens reducida frente al base (por ejemplo, 486,9 frente a 690,5 tokens en HumanEval+, una reducción del 29,5%).

El tamaño del repositorio es de 23,2 GB, coherente con la publicación de tres cuantizaciones: Q4_K_M (5.561,8 MiB / 5,43 GiB), Q6_K (7.208,7 MiB / 7,04 GiB) y Q8_0 (9.332,7 MiB / 9,11 GiB). No se indican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni detalles sobre el método de destilación.

## Capacidades

- Generación de texto y código en inglés y chino.
- Uso de herramientas y function calling (el repositorio declara 100,00% de Tool-Use en su métrica propia; BFCL v3 AST 82,42% en benchmarks oficiales).
- Razonamiento en múltiples pasos mediante etiquetas think, con control de verbosidad (reducción de tokens de razonamiento reportada).
- Flujo conversacional multi-turno (tag "conversational").
- Orientado a agentes de código (96 tareas de agente en el pipeline de entrenamiento).
- Compatibilidad con Ollama, LM Studio y llama.cpp.
- No se mencionan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente de programación local: ejecución en una GPU de 8 GB (RTX 4060) mediante la cuantización Q4_K_M para autocompletado y sugerencias de código en el equipo del desarrollador, con soporte conversacional.
- Agente de código con tool calling en pipelines de desarrollo: el modelo puede invocar funciones y herramientas en un bucle agentico, adecuado para tareas de automatización con presupuesto de razonamiento reducido.
- Autocompletado y generación en entornos con recursos limitados: la cuantización Q4_K_M (5,43 GiB) cabe en Mac de 16 GB y GPUs de consumo, permitiendo inferencia local sin servicios en la nube.
- Integración con Ollama o LM Studio para prototipado rápido de agentes: la distribución GGUF con comandos listos para `ollama run` y `llama-cli` simplifica la puesta en marcha.
- Generación de código en servidores sin GPU dedicada: la compatibilidad con llama.cpp y las cuantizaciones de bajo peso (Q4_K_M) permiten ejecutar el modelo en CPU con buenos márgenes de rendimiento.
- Evaluación comparativa para desarrolladores e investigadores: como release cuantizado de un modelo afinado sobre Qwen3.5-9B, es útil para reproducir benchmarks de código y tool-use en hardware asequible.

## Benchmarks y rendimiento

Los datos siguientes provienen de los benchmarks oficiales de terceros incluidos en la model card, evaluados con decodificación greedy determinista, `max_new_tokens=4096`, `vllm_bfloat16` en NVIDIA A100-SXM4-80GB y `enable_thinking=True`.

| Benchmark | Tareas | Qwen/Qwen3.5-9B (base) | IteraCoder-9B-v3 | Delta |
|---|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 87,80% | 81,70% | -6,10 pp |
| BFCL v3 (Tool-Use AST) | 1240 | 87,34% | 82,42% | -4,92 pp |
| EvalPlus HumanEval (base 164) | 164 | 93,30% | 84,10% | -9,20 pp |

Desglose de BFCL v3 por división (base -> candidato): simple 89,8% -> 89,0%; multiple 91,0% -> 93,5%; parallel 86,0% -> 84,5%; parallel_multiple 83,5% -> 79,0%; irrelevance 84,6% -> 63,3% (-21,2 pp).

Longitud media de razonamiento (etiquetas think): 690,5 -> 486,9 tokens en HumanEval+ (-29,5%) y 163,0 -> 126,1 tokens en BFCL (-22,6%). Cierre de etiqueta think: 97,6% -> 96,3% y 99,8% -> 99,7%.

Nota: el autor reporta también métricas propias (72,22% Pass@1, 100,00% Tool-Use, 1,26x más rápido), pero no hay datos adicionales de MMLU, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~5,43 GiB (mínimo ~6-8 GB con overhead), Q6_K ~7,04 GiB (~8-10 GB), Q8_0 ~9,11 GiB (~10-12 GB).
- GPU recomendadas: el autor apunta a 1x 8 GB de VRAM (RTX 4060) para Q4_K_M y a Mac de 16 GB; GPUs de 24 GB (RTX 4090, A10, prosumer) pueden ejecutar Q8_0 con margen.
- Cabe en GPU de consumo: sí, en RTX 4060/3060 8 GB con Q4_K_M y en GPUs de 12-16 GB con Q6_K/Q8_0.
- Opciones de despliegue: Ollama (`ollama run hf.co/IteraCompute/IteraCoder-9B-v3-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio; los benchmarks se reprodujeron con vLLM en BF16 sobre el modelo original.
- Latencia y throughput: no disponible (no se publican cifras concretas de latencia/throughput en la model card, solo la afirmación de 1,26x más rápido en generación de tokens de razonamiento frente al base).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks destacados | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| IteraCoder-9B-v3 (GGUF) | ~9,2B | no disponible | HumanEval+ 81,70%; BFCL v3 82,42% | Apache 2.0 | Hugging Face (GGUF, Ollama, LM Studio) |
| Qwen/Qwen3.5-9B (base) | ~9,2B | no disponible | HumanEval+ 87,80%; BFCL v3 87,34% | no disponible en la información | Hugging Face (modelo base) |
| IteraCoder-4B-v4 | 4B | no disponible | 100% tool-use con presupuesto ajustado (según autor) | no disponible | Hugging Face |
| IteraCoder-27B-v4 | 27B | no disponible | -61,4% think (1,95x más rápido), BF16/FP8/GGUF 15,84 GiB | no disponible | Hugging Face |

La comparativa se limita a la familia IteraCoder y al modelo base, únicos datos disponibles en la información proporcionada; no se dispone de datos de benchmarks de modelos comparables externos.

## Limitaciones y advertencias

- Los benchmarks oficiales de terceros muestran un rendimiento inferior al modelo base Qwen3.5-9B en HumanEval+ (-6,10 pp) y BFCL v3 (-4,92 pp), especialmente en la categoría de irrelevancia de BFCL (-21,2 pp); conviene validar antes de usarlo en producción sobre tareas de tool-use con entradas irrelevantes.
- El modelo está entrenado principalemente para código y tool-use; el rendimiento en idiomas distintos de inglés y chino no está garantizado (no se declara soporte).
- La longitud de contexto no se especifica en la información disponible; no asumir ventanas largas sin verificarlo.
- El autor reporta métricas propias (72,22% Pass@1, 100,00% Tool-Use, 1,26x más rápido) sin la misma trazabilidad que los benchmarks de terceros; tratarlas con cautela.
- La arquitectura y el proceso de entrenamiento no están documentados en detalle (solo el pipeline de destilación + SFT + ORPO + KL-RLVR); los datos de entrenamiento y el posible sesgo derivado no son auditables.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), la model card no detalla condiciones adicionales; conviene revisar los términos del modelo base Qwen3.5-9B, cuya licencia no se indica en la información disponible.
- La cuantización Q4_K_M puede introducir degradación adicional en precisión frente a BF16, no cuantificada en los benchmarks publicados (evaluados en bfloat16).
- No se ha publicado información sobre sesgos, toxicidad o alucinación del modelo.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-9B-v3-GGUF
- Modelo base (no cuantizado): https://huggingface.co/IteraCompute/IteraCoder-9B-v3
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.5-9B
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- Plataforma API de IteraCompute: https://iteracompute.com/
- Documentación de la API: https://iteracompute.com/docs.html
- Precios: https://iteracompute.com/pricing/
- Enrutamiento automático: https://iteracompute.com/auto/
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Releases de IteraBot en GitHub: https://github.com/IteraCompute/IteraBot-Releases
- Toolkit de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Pipeline de entrenamiento IteraCoder: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Skills de agentes MCP: https://github.com/IteraCompute/agent-skills-mcp
- IteraCoder-27B-v4: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- IteraCoder-4B-v4: https://huggingface.co/IteraCompute/IteraCoder-4B-v4
