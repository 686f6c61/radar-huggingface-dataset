# IteraCompute/IteraCoder-2B-v7-FP8

## Resumen
IteraCoder-2B-v7-FP8 es la version cuantizada en FP8 por bloques de 128x128 del checkpoint IteraCoder-2B-v7 de IteraCompute, un modelo de 2.274 millones de parametros derivado de Qwen/Qwen3.5-2B. El modelo base esta afinado para generacion de codigo y tool calling con un pipeline declarado de tres etapas (SFT, ORPO y KL-RLVR) y una modalidad activa: por pipeline_tag, image-text-to-text. La cuantizacion reduce el repo a 3,2 GB y el checkpoint a 2,96 GiB, un 30,1% menos que BF16, con una SQNR media de pesos de 31,55 dB. El repositorio se creo el 31 de diciembre de 2026 y tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicacion reciente y sin adopcion verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (familia `qwen3_5`), segun metadatos del Hub; no se detalla si es denso o hibrido |
| Parametros totales | 2.274.069.824 (~2,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 por bloques `[128x128]` para pesos; Vision y MTP se mantienen en BF16; tamano 2,96 GiB (-30,1% frente a BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`), compatible con vLLM y SGLang |

## Arquitectura y entrenamiento
El modelo pertenece a la familia `qwen3_5` y declara dos modelos base: IteraCompute/IteraCoder-2B-v7 y Qwen/Qwen3.5-2B. Los metadatos del Hub indican 2.274.069.824 parametros y un pipeline `image-text-to-text`, lo que implica soporte multimodo (texto e imagen) ademas de generacion de texto. La arquitectura concreta del backbone no se detalla en la model card; solo se menciona que el cuantizado FP8 aplica cuantizacion por bloques 128x128 a los pesos, manteniendo Vision y MTP en BF16.

El entrenamiento del modelo padre se describe como un pipeline de tres etapas: SFT, ORPO y KL-RLVR. Adicionalmente se reporta un modo de "thinking" con etiquetas think, cuyo numero medio de tokens se reduce tras el ajuste. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni el procedimiento de RLHF mas alla de las siglas anteriores. La model card referencia un script de evaluacion (`projects/iteracoder-4b-adaptive/scripts/eval_official_benchmarks.py`) y el arnes de terceros EvalPlus y BFCL, pero esos artefactos no estan verificados aqui.

## Capacidades
- Generacion de codigo en Python y otros lenguajes, con resultados reportados en HumanEval y HumanEval+.
- Tool calling y function calling con evaluacion BFCL v3 (simple, multiple, parallel, parallel_multiple e irrelevance).
- Razonamiento multi-paso y modo de "thinking" configurable (`enable_thinking=True` por defecto en la evaluacion reportada).
- Modalidad image-text-to-text (entrada de imagen y texto) segun el pipeline_tag del Hub.
- Conversacion multi-turno y agentes en el sentido de tags (`coding`, `tool-use`, `conversational`).
- Compatibilidad declarada con endpoints y con vLLM y SGLang (tags).
- Multilingue: no disponible (los idiomas del Hub figuran como no disponibles).

## Casos de uso
- Generacion de codigo asistida en IDE: el modelo puede servir como backend de completado o de generacion a partir de descripciones, con cuantizacion FP8 y 2,96 GiB para despliegue en una sola GPU.
- Automatizacion de tool calling en agentes: el tag `tool-use` y la evaluacion BFCL v3 lo hacen apto para orquestar llamadas a APIs, aunque las cifras de BFCL son las mismas que la base (83,39%).
- Integracion en pipelines de CI/CD: por ejemplo, para generar tests unitarios o parches a partir de descripciones; el coste de inferencia es bajo y compatible con vLLM (`vllm serve`).
- Asistente de codigo en aplicaciones locales: el tamano cuantizado (3,2 GB de repo) permite ejecutarlo en GPUs de consumo para prototipado y desarrollo local.
- Evaluacion de razonamiento con budget fijo de tokens: la model card reporta cierre de etiquetas think del 95,1% en HumanEval+, lo que sugiere utilidad en entornos con limite de tokens de salida.
- Tareas de vision-texto basicas: por el pipeline `image-text-to-text`, puede usarse para preguntas sobre imagenes junto a texto, aunque no se proporcionan benchmarks de vision en la informacion.

## Benchmarks y rendimiento
Resultados reportados por IteraCompute para el modelo BF16 padre (`IteraCompute/IteraCoder-2B-v7`), bajo decodificacion greedy determinista con `max_new_tokens=4096` en A100-SXM4-80GB. Se advierte que no estan verificados de forma independiente y que corresponden al modelo padre, no al FP8.

| Benchmark | Tareas | Qwen/Qwen3.5-2B | IteraCoder-2B-v7 | Delta |
|---|---|---|---|---|
| EvalPlus HumanEval+ | 164 | 42,70% | 55,50% | +12,80 pp |
| EvalPlus HumanEval (Base) | 164 | 43,90% | 59,10% | +15,20 pp |
| BFCL v3 (Tool-Use AST) | 1240 | 83,39% | 83,39% | +0,00 pp |

Desglose BFCL v3 reportado: simple 85,2% (-1,5 pp), multiple 88,0% (-2,5 pp), parallel 83,0% (+2,5 pp), parallel_multiple 78,0% (+0,0 pp), irrelevance 81,2% (+2,5 pp). Tokens medios de think: HumanEval+ 2128,5 a 565,9 (-73,4%); BFCL 167,0 a 102,7 (-38,5%). Tasa de cierre de etiquetas think: 95,1% y 99,9% respectivamente. El FP8 conserva 31,55 dB de SQNR media, aunque no se publican resultados del modelo FP8 en los mismos benchmarks.

## Requisitos de hardware
- VRAM estimada: aproximadamente 3,2 GB de repo y 2,96 GiB de checkpoint cuantizado, lo que sugiere necesidad de al menos 4-6 GB de VRAM para inferencia con overhead de KV cache variable segun contexto.
- GPU recomendadas: NVIDIA A100-SXM4-80GB fue el entorno de evaluacion del padre; para FP8 en produccion se mencionan tags `vllm` y `sglang` y la plataforma de IteraCompute cita inferencia en NVIDIA Blackwell.
- Cabe en GPU de consumo: si, por el tamano del checkpoint cuantizado, aunque no se especifican modelos concretos de GPU ni requisitos de soporte FP8 por generacion.
- Opciones de despliegue: vLLM (`vllm serve IteraCompute/IteraCoder-2B-v7-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90`), SGLang (tag), y teoricamente `transformers` por la libreria. No se lista soporte de llama.cpp, GGUF ni Ollama.
- Latencia y throughput: no disponible (no se reportan mediciones en la informacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-2B-v7-FP8 | 2,27 B | no disponible | No publica benchmarks propios; padre: HumanEval+ 55,5%, BFCL 83,39% | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | HumanEval+ 42,7%, BFCL 83,39% | no disponible aqui | Modelo base upstream |
| IteraCoder-4B-v4 (IteraCompute) | 4 B | no disponible | Tool-use 100% en presupuesto ajustado; GGUF 2,62 GiB | no disponible aqui | Hugging Face, citado en model card |
| IteraCoder-9B-v3 (IteraCompute) | 9 B | no disponible | Tool-use 100% en presupuesto ajustado; GGUF 5,43 GiB | no disponible aqui | Hugging Face, citado en model card |

La comparacion directa con otros coders de 2-3B externos a IteraCompute no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Repositorio con 0 descargas y 0 likes: no hay evidencia publica de uso en produccion ni verificacion comunitaria.
- Los benchmarks reportados corresponden al padre BF16, no al FP8; la cuantizacion puede introducir degradacion adicional no cuantificada.
- La model card procede de IteraCompute y mezcla material promocional con metricas; los datos no estan verificados de forma independiente.
- No se indica longitud de contexto, idiomas soportados ni composicion de datos de entrenamiento.
- Riesgo de alucinacion generico en modelos de este tamano, especialmente en tool calling con argumentos complejos (BFCL no mejora en simple y multiple, baja 1,5 y 2,5 pp).
- Sin datos sobre sesgos conocidos ni filtros de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero los modelos base (Qwen3.5-2B) pueden tener licencias propias que conviene revisar antes de redistribuir.

## Enlaces
- Modelo: https://huggingface.co/IteraCompute/IteraCoder-2B-v7-FP8
- Modelo base BF16: https://huggingface.co/IteraCompute/IteraCoder-2B-v7
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-2B
- Organizacion en Hugging Face: https://huggingface.co/IteraCompute
- Plataforma: https://iteracompute.com/
- API docs: https://iteracompute.com/docs.html
- Catalogo de modelos: https://iteracompute.com/models/
- GitHub: https://github.com/IteraCompute/iteracoder-4b-adaptive
- GitHub quant: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- GitHub skills: https://github.com/IteraCompute/agent-skills-mcp
- IteraBot: https://iteracompute.com/harness/
