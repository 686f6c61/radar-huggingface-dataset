# IteraCompute/IteraCoder-2B-v7-GGUF

## Resumen

IteraCoder-2B-v7-GGUF es la distribucion cuantizada en formato GGUF de IteraCoder-2B-v7, un modelo de 2B parametros especializado en generacion de codigo y uso de herramientas (tool-use) desarrollado por IteraCompute a partir de Qwen/Qwen3.5-2B. La release incluye tres ficheros de cuantizacion (Q4_K_M, Q6_K y Q8_0) pensados para ejecucion local en portatiles y GPU consumer de 2-4 GB de VRAM, con integracion directa mediante Ollama, llama.cpp y LM Studio.

El modelo resuelve el problema del sobre-razonamiento en tareas de codigo: segun la model card, recorta el numero medio de tokens generados entre etiquetas think un 73,4% en HumanEval+ y un 38,5% en BFCL v3 respecto al modelo base, manteniendo o mejorando la precision. Sobre el checkpoint base completo (1.942.653.248 parametros de peso), el modelo reporta 55,50% de Pass@1 en HumanEval+ y 83,39% de tool-use en BFCL v3, con un objetivo declarado de despliegue en 1 GPU de 2-4 GB o en portatil. La licencia Apache 2.0 y los formatos GGUF estandar lo hacen directamente utilizable en pipelines locales y agentes de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la model card; derivado de Qwen/Qwen3.5-2B) |
| Parametros totales | 1.942.653.248 (~2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (1261.7 MiB / 1.23 GiB), Q6_K (1531.9 MiB / 1.50 GiB), Q8_0 (1980.5 MiB / 1.93 GiB) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del checkpoint. El modelo deriva de Qwen/Qwen3.5-2B (modelo base declarado en los metadatos) y la release es una cuantizacion del checkpoint IteraCompute/IteraCoder-2B-v7, que a su vez se presenta como un "adaptive coding agent" compacto. Se emplea modo conversacional y, segun los datos de benchmark, el modelo utiliza etiquetas think con un modo de razonamiento activado por defecto (`enable_thinking=True`).

El material publico menciona en el ecosistema de IteraCompute un pipeline de tres etapas (SFT + ORPO + KL-RLVR) para la familia IteraCoder, aunque la model card de esta release no documenta cifras de tokens de entrenamiento, composicion del dataset ni detalles del proceso de RLHF/DPO especificos de la version 2B-v7. La innovacion destacada por el autor es la reduccion del coste de razonamiento: en HumanEval+ los tokens medios entre etiquetas think bajan de 2128.5 a 565.9 (-73,4%) y la tasa de cierre de la etiqueta think sube de 57,9% a 95,1%; en BFCL v3 bajan de 167.0 a 102.7 (-38,5%). No se describe en la informacion disponible ninguna innovacion arquitectonica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto orientada a programacion, con mejora de Pass@1 reportada en EvalPlus HumanEval (59,10% frente a 43,90% del base).
- Tool calling / function calling: 83,39% en BFCL v3, con mejoras en los splits `parallel`, `irrelevance` y `parallel_multiple` y ligeros retrocesos en `simple` y `multiple`.
- Razonamiento con etiquetas think: modo `enable_thinking` activado por defecto, con cierre de razonamiento mucho mas fiable (95,1% en HumanEval+, 99,9% en BFCL).
- Conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Soporte multilingue limitado a ingles y chino.
- Compatible con endpoints (`endpoints_compatible`) y con ecosistema Ollama / llama.cpp / LM Studio.
- No se documenta soporte de vision, audio ni agentes multi-paso mas alla del tool-use evaluado en BFCL v3.

## Casos de uso

- Autocompletado y generacion de codigo en local: los ficheros Q4_K_M (1,23 GiB) y Q8_0 (1,93 GiB) permiten ejecutar el modelo en portatiles sin GPU dedicada mediante llama.cpp u Ollama, usando el modelo como asistente de codigo offline con licencia Apache 2.0.
- Agentes de codigo con llamada a herramientas: el 83,39% en BFCL v3 y la reduccion de tokens de razonamiento (-38,5%) lo hacen adecuado para loops de agente con contexto limitado, donde el coste de cada paso es critico.
- Integracion en pipelines de CI/CD: se puede invocar desde Ollama o llama-cli para generar tests, revisar diffs o proponer parches en tareas acotadas, evitando la dependencia de API externas.
- Razonamiento con presupuesto de tokens: la mejora en cierre de la etiqueta think (de 57,9% a 95,1%) reduce fallos por respuestas truncadas, util en entornos donde se fija `max_new_tokens`.
- Herramientas de escritorio y asistentes locales: la release declara compatibilidad con LM Studio y Ollama, encajando en aplicaciones como el entorno de escritorio de IteraCompute (IteraBot) o clientes locales similares.
- Aplicaciones bilingues ingles-chino: soporte declarado para ambos idiomas, util para documentacion tecnica o generacion de codigo con comentarios en esos idiomas.
- Prototipado en portatil sin GPU: con 2-4 GB de VRAM o incluso CPU, permite probar flujos de tool-use antes de emigrar a modelos mayores (26B, 4B, 9B de la misma familia).

## Benchmarks y rendimiento

Datos oficiales reportados por el autor (greedy, `max_new_tokens=4096`, `vllm_bfloat16`, NVIDIA A100-SXM4-80GB, `enable_thinking=True`):

| Benchmark | Tareas | Qwen/Qwen3.5-2B (base) | IteraCoder-2B-v7 | Delta | Avg tokens think (base -> v7) | Cierre think |
|---|---:|---:|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 42,70% | 55,50% | +12,80 pp | 2128,5 -> 565,9 (-73,4%) | 57,9% -> 95,1% |
| BFCL v3 (Tool-Use AST) | 1240 | 83,39% | 83,39% | +0,00 pp | 167,0 -> 102,7 (-38,5%) | 99,7% -> 99,9% |

Subresultados adicionales de la model card:

| EvalPlus HumanEval (base 164) | Base | IteraCoder-2B-v7 | Delta |
|---|---:|---:|---:|
| Pass@1 | 43,90% | 59,10% | +15,20 pp |

| BFCL v3 (split) | Base | IteraCoder-2B-v7 | Delta |
|---|---:|---:|---:|
| simple | 86,8% | 85,2% | -1,5 pp |
| multiple | 90,5% | 88,0% | -2,5 pp |
| parallel | 80,5% | 83,0% | +2,5 pp |
| parallel_multiple | 78,0% | 78,0% | +0,0 pp |
| irrelevance | 78,8% | 81,2% | +2,5 pp |

La model card no publica resultados especificos para los ficheros GGUF frente al checkpoint BF16; los ficheros se presentan como cuantizaciones del mismo modelo.

## Requisitos de hardware

- VRAM estimada (solo pesos): Q4_K_M 1,23 GiB, Q6_K 1,50 GiB, Q8_0 1,93 GiB; con overhead de contexto y KV cache, alrededor de 2-4 GB en Q4_K_M/Q6_K y 3-5 GB en Q8_0 segun longitud de contexto.
- GPU consumer: encaja en cualquier GPU con 4 GB o mas (GTX 1650 4 GB, RTX 3050, RTX 4060, RTX 4090 de forma holgada); ejecucion en CPU y Apple Silicon por la compilacion ARM de llama.cpp es viable si bien el rendimiento no se especifica.
- GPU profesional: no aplica ni es necesaria; la evaluacion oficial del autor se hizo en NVIDIA A100-SXM4-80GB en BF16 para el checkpoint completo, no para los GGUF.
- Opciones de despliegue: Ollama (`ollama run hf.co/IteraCompute/IteraCoder-2B-v7-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf IteraCompute/IteraCoder-2B-v7-GGUF:Q4_K_M -cnv`), LM Studio (tag declarado), y el checkpoint completo con vLLM en BF16 si se dispone de GPU.
- Rendimiento y latencia: no se publica una medicion especifica de throughput (tokens/s) para los GGUF; la model card solo reporta que el objetivo es "1x 2-4 GB GPU / Laptop" y un factor de "16,46x faster" sin detallar la comparacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 HumanEval(+/base) | Tool-use BFCL v3 | Licencia | Contexto/observaciones |
|---|---:|---|---:|---:|---|---|
| Qwen/Qwen3.5-2B | ~2B | no disponible | 43,90% (base) / 42,70% (HumanEval+) | 83,39% | no disponible en la informacion | Modelo base declarado; sin optimizacion de tokens think |
| IteraCompute/IteraCoder-2B-v7-GGUF | 1.942.653.248 | no disponible | 59,10% / 55,50% | 83,39% | Apache-2.0 | Release cuantizada (Q4_K_M, Q6_K, Q8_0) del checkpoint v7 |
| IteraCompute/IteraCoder-9B-v3 (familia del autor) | ~9B | no disponible | no disponible | "100% tight-budget tool-use" (segun el autor) | no disponible en la informacion | ~5,43 GiB GGUF, target 8 GB GPU |
| IteraCompute/IteraCoder-4B-v4 | ~4B | no disponible | no disponible | no disponible | no disponible en la informacion | Variante intermedia de la misma familia |

Los unicos modelos comparables con datos verificables en la informacion son el checkpoint base (Qwen/Qwen3.5-2B) y las demas releases de la misma familia. No hay datos de benchmarks de terceros comparables para modelos de 2B fuera del ecosistema IteraCompute en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados en la model card; al derivar de Qwen3.5-2B y entrenarse en ingles y chino, es probable un sesgo hacia esos idiomas y hacia codigo en Python/JS-like.
- Alucinacion: no hay evaluacion de factibilidad ni de tasas de alucinacion; el autor solo reporta cierre de etiquetas think (95,1% en HumanEval+, 99,9% en BFCL), no fiabilidad factual.
- Cobertura de idiomas: solo ingles y chino; no se declara soporte para castellano ni otros idiomas, por lo que el uso en documentacion en castellano puede degradarse.
- Longitud de contexto no publicada: no hay datos oficiales; se recomienda validar el comportamiento del modelo por encima de contextos cortos.
- Datos de benchmark autoevaluados: la model card indica "zero self-authored prompts" pero la evaluacion la ejecuta el propio autor; los resultados de HumanEval y BFCL v3 no estan verificados por una tercera parte independiente en la informacion.
- Restriccion de reproduccion: la model card incluye un comando de reproduccion que referencia un repositorio del autor (`iteracoder-4b-adaptive`); su disponibilidad y versiones exactas no estan confirmadas.
- Uso comercial: la licencia Apache-2.0 lo permite, pero la model card menciona un modelo base Qwen/Qwen3.5-2B cuya licencia no esta indicada; conviene verificar la licencia efectiva del checkpoint base antes de productivizar.
- Despliegue: los ficheros GGUF no estan evaluados por el autor frente al checkpoint BF16; el rendimiento real con Q4_K_M o Q6_K puede diferir de los numeros publicados.
- Estado del repositorio: el repo tiene 0 descargas y 1 like en el momento de la consulta, por lo que el soporte de la comunidad es todavia escaso.

## Enlaces

- Hugging Face (repo principal): https://huggingface.co/IteraCompute/IteraCoder-2B-v7-GGUF
- Hugging Face (checkpoint base completo): https://huggingface.co/IteraCompute/IteraCoder-2B-v7
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-2B
- Organizacion en Hugging Face: https://huggingface.co/IteraCompute
- Objeto de IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- IteraBot (harness de escritorio): https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Repositorio iteraBot-Releases: https://github.com/IteraCompute/IteraBot-Releases
- Repositorio del pipeline IteraCoder: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio de skills de agente: https://github.com/IteraCompute/agent-skills-mcp
- Repositorio de cuantizacion NVFP4/MXFP4/FP8: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Dataset EvalPlus HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- Dataset BFCL: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Subprocessors (informacion legal/operaativa): https://platform.iteracompute.com/subprocessors/
- Prueba gratuita de API: https://iteracompute.com/free/
