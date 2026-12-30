# IteraCompute/IteraCoder-4B-v6-GGUF

## Resumen
IteraCoder-4B-v6-GGUF es la version cuantizada oficial en formato GGUF del modelo IteraCompute/IteraCoder-4B-v6, un modelo de 4B orientado a generacion de codigo y tool calling desarrollado por IteraCompute. Se distribuye en tres cuantizaciones (`Q4_K_M`, `Q6_K` y `Q8_0`) y permite despliegue local en Ollama y llama.cpp sin necesidad de GPU de datacenter.

El modelo parte del checkpoint base Qwen/Qwen3.5-4B y aplica un pipeline de entrenamiento de tres fases (`SFT + ORPO + KL-RLVR`) para reducir los tokens de razonamiento (etiquetas think) y mejorar la precision en generacion de codigo y llamadas a herramientas. Segun la model card, el checkpoint BF16 padre alcanza 87,80% en EvalPlus HumanEval+ y 87,66% en BFCL v3.

Su relevancia actual radica en que consolida, en un peso de alrededor de 4,3B parametros y con licencia Apache-2.0, un rendimiento en benchmarks de codigo y tool-use que, segun los datos declarados por el autor, supera ampliamente a su base Qwen3.5-4B con menor coste de razonamiento y mayor velocidad de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (en evaluacion se usa `max_new_tokens=4096`, no equivale a contexto oficial) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); el checkpoint padre tambien en BF16 y FP8 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La ficha pública corresponde a la version GGUF del checkpoint IteraCompute/IteraCoder-4B-v6, derivado de Qwen/Qwen3.5-4B. La arquitectura es la del modelo base (transformer de 4,3B parametros) con el ajuste propio de IteraCompute, que segun la model card emplea un pipeline de tres fases (`SFT + ORPO + KL-RLVR`) orientado a codigo y tool use. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset.

La innovacion tecnica destacada por el autor es la "adaptive reasoning": el modelo reduce la longitud media de la secuencia think (etiquetas think) en un 71,1% en HumanEval+ y un 20,3% en BFCL v3 respecto al base, manteniendo o mejorando la precision. Los GGUF se convierten directamente desde el checkpoint BF16 optimizado, y existe una variante FP8 (5,36 GiB, 31,55 dB SQNR).

## Capacidades
- Generacion de codigo en lenguajes habituales de programacion, con precision declarada de 87,80% en EvalPlus HumanEval+.
- Razonamiento con modo "think" adaptativo, con reduccion sustancial de tokens de razonamiento.
- Tool calling / function calling, evaluado en BFCL v3 con 87,66% en el split AST, incluyendo rechazo de irrelevancia (85,42%).
- Soporte de agentes y llamadas multi-step (multiplo, paralelo y paralelo-multiple).
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con endpoints OpenAI-style (marcado `endpoints_compatible`) y despliegue local via Ollama, llama.cpp y LM Studio.

## Casos de uso
- Generacion de codigo en pipelines de CI/CD: el modelo puede invocarse localmente en un runner con GPU de 4-8 GB y generar parches o tests, validando el resultado con tool calling contra el propio harness.
- Agentes de automatizacion de desarrollo: su soporte de function calling con BFCL v3 87,66% lo hace apto para encadenar llamadas a herramientas de ficheros, git o ejecucion de codigo en entornos controlados.
- Asistentes de IDE locales: su tamano Q4_K_M (2,62 GiB) permite integrarlo en un portatil de 8 GB RAM y ofrecer autocompletado y explicaciones de codigo sin enviar el codigo a la nube.
- Automatizacion de tareas de refactor: con razonamiento adaptativo (menos tokens de think) es adecuado para tareas repetitivas donde se prima coste y latencia frente a razonamiento largo.
- Tool use en servidores de chat: la evaluacion en BFCL incluye rechazo de irrelevancia, por lo que puede desplegarse en un asistente que deba distinguir cuando llamar a una herramienta y cuando responder sin ella.
- Generacion bilingue en/zh: para equipos con documentacion o usuarios en ingles y chino, con la limitacion de cobertura linguistica del modelo.
- Sustitucion de modelos mas grandes en entornos on-premise: por su cuantizacion Q8_0 (4,29 GiB) puede instalarse en una Mac de 16 GB o GPU consumer de 8 GB.

## Benchmarks y rendimiento

Los datos publicados provienen del checkpoint BF16 padre, evaluado con vLLM (modo `vllm_half`, greedy, `max_new_tokens=4096`, sobre Tesla T4):

| Benchmark | Tareas | Qwen/Qwen3.5-4B Base | IteraCoder-4B-v6 (BF16) | Delta | Reduccion tokens think | Speedup |
|---|---:|---:|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 53,66% | 87,80% | +34,14 pp | -71,1% | 3,56x |
| BFCL v3 (Tool-Use AST) | 1.240 | 86,45% | 87,66% | +1,21 pp | -20,3% | 0,97x |

Desglose BFCL v3 por split: simple 89,75% (-0,50 pp), multiple 92,00% (+0,00 pp), parallel 86,00% (+2,00 pp), parallel_multiple 83,50% (+1,00 pp), irrelevance 85,42% (+4,59 pp). Reduccion media de etiquetas think: 67,6%. Mejora media de velocidad: 2,90x. Gate de no regresion: superado (0 regresiones).

Nota: el autor indica que la calidad de las cuantizaciones GGUF sigue el orden Q8_0 > Q6_K > Q4_K_M, y recomienda validar con datos propios. No hay benchmarks propios publicados para las cuantizaciones.

## Requisitos de hardware
- VRAM estimada (inferencia, segun la model card): Q4_K_M 2,62 GiB; Q6_K 3,32 GiB; Q8_0 4,29 GiB. Sumar overhead de KV cache segun longitud de contexto.
- Hardware recomendado por el autor: Q4_K_M para GPU de 4-6 GB u portatil de 8 GB; Q6_K para GPU de 6-8 GB o portatil de 16 GB; Q8_0 para GPU de 8 GB o Mac de 16 GB.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores (por ejemplo RTX 3060 8GB / RTX 4060 / RTX 4070) en cuantizaciones Q4_K_M, Q6_K o Q8_0.
- Despliegue: Ollama, llama.cpp, LM Studio, y la variante FP8 del padre para vLLM. El checkpointe BF16 original se evalua con vLLM.
- Latencia y throughput: no disponibles de forma aislada para GGUF. La model card reporta sobre BF16 en T4 una mejora de velocidad media de 2,90x frente al base en los benchmarks evaluados.
- Comandos oficiales de despliegue local: `ollama run hf.co/IteraCompute/IteraCoder-4B-v6-GGUF:Q4_K_M` y `llama-cli -hf IteraCompute/IteraCoder-4B-v6-GGUF:Q4_K_M -cnv`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | BFCL v3 | Licencia | Formato |
|---|---:|---|---:|---:|---|---|
| IteraCoder-4B-v6 (BF16 padre) | ~4,3B | no disponible | 87,80% | 87,66% | Apache-2.0 | safetensors / GGUF |
| IteraCoder-4B-v6-GGUF (este repo) | ~4,3B | no disponible | no disponible en GGUF | no disponible en GGUF | Apache-2.0 | GGUF |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | 53,66% | 86,45% | no disponible en esta ficha | safetensors |
| IteraCoder-4B-v6-FP8 | ~4,3B | no disponible | no disponible | no disponible | Apache-2.0 | FP8 (5,36 GiB) |

No se dispone de datos de otros modelos comparables (mismo tamano) en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; los benchmarks solo cubren codigo (EvalPlus HumanEval+) y tool use (BFCL v3).
- Riesgo de alucinacion: inherente a modelos de 4B; las evaluaciones publicadas no miden factualidad general.
- Cobertura linguistica limitada a ingles y chino; no se garantiza rendimiento en castellano.
- Contexto maximo no documentado en la ficha; el uso de `max_new_tokens=4096` en evaluacion no implica un limite de contexto del modelo.
- Las cuantizaciones GGUF no tienen benchmarks oficiales propios: Q4_K_M puede degradar la precision respecto a BF16 en tareas sensibles.
- El modo "think" debe gestionarse con etiquetas think y puede consumir tokens significativos en tareas simples.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar avisos de licencia y verificar los terminos del base Qwen3.5-4B antes de redistribuir.
- Repo recien creado (2026-12-30) con 0 descargas y 0 likes: sin validacion comunitaria independiente.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/IteraCompute/IteraCoder-4B-v6-GGUF
- Checkpoint padre BF16: https://huggingface.co/IteraCompute/IteraCoder-4B-v6
- Variante FP8: https://huggingface.co/IteraCompute/IteraCoder-4B-v6-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Web de IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Repo de pipeline de entrenamiento: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repo de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Toolkit de skills y MCP: https://github.com/IteraCompute/agent-skills-mcp
