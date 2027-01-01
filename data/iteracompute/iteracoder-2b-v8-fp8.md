# IteraCompute/IteraCoder-2B-v8-FP8

## Resumen

IteraCoder-2B-v8-FP8 es la version cuantizada en FP8 con bloques de 128x128 del checkpoint IteraCoder-2B-v8, un modelo de 2,27 mil millones de parametros especializado en generacion de codigo y uso de herramientas (tool use), desarrollado por IteraCompute sobre la base del modelo multimodal Qwen/Qwen3.5-2B. El modelo combina texto e imagen (pipeline image-text-to-text) y esta orientado a tareas de programacion asistida, razonamiento con modo de pensamiento y llamadas a funciones.

La relevancia de esta publicacion es la cuantizacion: el checkpoint original en BF16 ocupa aproximadamente 4,2 GiB y esta version FP8 reduce el peso a 2,96 GiB (-30,1%), con una SQNR media de pesos de 31,55 dB y manteniendo las capas de Vision y MTP en BF16. Esto permite desplegar un modelo de codigo con capacidades de vision y tool calling en GPUs de consumo y en entornos de inferencia como vLLM o SGLang.

El modelo esta publicado con licencia Apache 2.0 y se distribuye en formato safetensors para la libreria transformers. Su publicacion es reciente (enero de 2027) y no cuenta todavia con descargas ni valoraciones en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen) basada en Qwen3.5-2B; etiqueta de arquitectura qwen3_5 en el Hub |
| Parametros totales | 2.274.069.824 (aproximadamente 2,27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 con cuantizacion por bloques 128x128; capas Vision y MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 3,2 GB; 2,96 GiB de pesos) |

## Arquitectura y entrenamiento

El modelo deriva de dos fuentes declaradas: IteraCompute/IteraCoder-2B-v8 y Qwen/Qwen3.5-2B. La arquitectura es de tipo transformer multimodal, con capacidad de entrada de imagen y texto y salida de texto, y con un componente MTP (multi-token prediction) y modulos de vision que en esta version FP8 se mantienen en BF16 para preservar la precision.

Segun la documentacion de la familia, el pipeline de entrenamiento de IteraCoder es de tres etapas: SFT, seguido de ORPO y de KL-RLVR (aprendizaje por refuerzo verificado con una divergencia KL sobre el modelo de referencia). El modelo incluye un modo de pensamiento por defecto (enable_thinking=True) con etiquetas think; la cuantizacion es la unica transformacion descrita en esta model card y se evaluo en el checkpoint padre en BF16, con greedy decoding determinista (do_sample=False, max_new_tokens=4096) sobre Tesla T4 con vllm_half.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion, con mejora medida en HumanEval+ frente al modelo base Qwen/Qwen3.5-2B.
- Uso de herramientas y function calling (tool use), evaluado con BFCL v3, con soporte de llamadas simples, multiples, paralelas y deteccion de irrelevancia.
- Razonamiento con modo de pensamiento (etiquetas think), con cierre de la etiqueta en el 93,3% de las trazas de HumanEval+ tras el ajuste.
- Capacidad multimodal de imagen y texto (entrada de imagen con salida de texto) gracias a sus componentes de vision.
- Multi-turno conversacional, segun la etiqueta conversational de la model card.
- Integracion con motores de inferencia vLLM y SGLang, con compatibilidad declarada con endpoints.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion en IDE: el modelo puede autocompletar y explicar codigo en un flujo local o remoto; su tamano de 2,27B y su cuantizacion FP8 permiten ejecutarlo en una GPU de consumo mientras se integra via vLLM en un servicio de autocompletado.
- Generacion de codigo en produccion con tool calling: puede emitir llamadas a funciones estructuradas en JSON, lo que permite conectarlo a pipelines de CI/CD para generar parches, consultar APIs o ejecutar tareas de validacion encadenadas.
- Agentes multi-paso de corto horizonte: el modo de pensamiento y la reduccion de tokens de razonamiento observada (de 2128,5 a 610,5 tokens en HumanEval+) favorecen ciclos de razonamiento-accon mas rapidos en agentes que coordinan varias herramientas.
- Evaluacion automatizada de codigo en investigacion: al publicarse los resultados oficiales de EvalPlus HumanEval y BFCL v3 con scripts de reproduccion, sirve como baseline reproducible para comparar tecnicas de cuantizacion o ajuste.
- Procesamiento de capturas o diagramas de codigo: su capacidad image-text-to-text permite transcribir diagramas, errores de pantalla o capturas de terminal a texto y codigo, por ejemplo para diagnosticar fallos.
- Despliegue en HPC modesto o estaciones de trabajo con una sola GPU: el peso FP8 de 2,96 GiB cabe en GPUs con 8 GB o mas, lo que lo hace adecuado para prototipado y pruebas de integracion con SGLang o vLLM.
- Clasificacion de irrelevancia en asistentes de function calling: el split irrelevance de BFCL v3 mejora +5,4 pp, lo que es util para que un asistente rechace llamadas a herramientas que no proceden.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint padre en BF16, bajo greedy decoding determinista y presupuesto de 4096 tokens; la cuantizacion FP8 no dispone de elevacion de benchmarks propia en la informacion disponible.

| Benchmark (conjunto oficial) | Tareas | Qwen/Qwen3.5-2B (base) | IteraCoder-2B-v8 | Delta de precision | Tokens think medios (base -> candidato) | Cierre de etiqueta think |
|---|---:|---:|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 42,70% | 56,10% | +13,40 pp | 2128,5 -> 610,5 (-71,3%) | 57,9% -> 93,3% |
| BFCL v3 (AST de tool use) | 1240 | 83,39% | 84,35% | +0,96 pp | 167,0 -> 100,5 (-39,8%) | 99,7% -> 99,9% |

Datos adicionales:

- EvalPlus HumanEval (base 164): Qwen/Qwen3.5-2B 43,90% frente a IteraCoder-2B-v8 58,50% (+14,60 pp).
- Desglose de BFCL v3: simple 86,8% -> 85,2% (-1,5 pp); multiple 90,5% -> 89,0% (-1,5 pp); parallel 80,5% -> 83,0% (+2,5 pp); parallel_multiple 78,0% -> 79,5% (+1,5 pp); irrelevance 78,8% -> 84,2% (+5,4 pp).

## Requisitos de hardware

- VRAM estimada para inferencia: pesos FP8 de 2,96 GiB (frente a aproximadamente 4,2 GiB en BF16 del padre); con cache KV y activaciones, se estima un consumo practico de entre 5 y 8 GB segun longitud de contexto y lote, aunque la model card no detalla cifras de VRAM para esta version.
- GPU recomendadas: el autor documenta evaluacion en Tesla T4; por tamano de pesos, tambien son adecuadas L4, RTX 3090, RTX 4090, A10, A100 y H100. No se proporcionan tablas especificas por modelo de GPU.
- GPU de consumo: cabe en GPUs con 8 GB o mas (RTX 3060 12 GB, RTX 3070, RTX 4060 Ti, RTX 4070, entre otras); con cuantizaciones adicionales no documentadas para esta version, podria bajar de 8 GB, pero no hay datos publicados.
- Opciones de despliegue: vLLM (ejemplo oficial: vllm serve IteraCompute/IteraCoder-2B-v8-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90), SGLang (etiqueta en el Hub) y transformers. No se documentan versiones GGUF, Ollama ni TGI para esta release FP8.
- Latencia y throughput: no disponibles; el autor solo reporta una reduccion de tokens de razonamiento (de 2128,5 a 610,5 en HumanEval+, aproximadamente 3,5 veces menos) como indicador de ganancia en tiempo de generacion respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-2B-v8-FP8 | 2,27B | no disponible | HumanEval+ 56,10% (heredado del padre BF16); BFCL v3 84,35% | Apache 2.0 | Hugging Face, FP8 safetensors, vLLM/SGLang |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | HumanEval+ 42,70%; BFCL v3 83,39% | no disponible en la informacion | Hugging Face |
| IteraCoder-2B-v3 | 2B | no disponible | no disponible en el extracto | no disponible | Hugging Face |
| IteraCoder-4B-v4 | 4B | no disponible | 100% tool use con presupuesto estrecho; GGUF de 2,62 GiB apto para GPU de 4 GB | no disponible | Hugging Face, GGUF |
| IteraCoder-9B-v3 | 9B | no disponible | 100% tool use con presupuesto estrecho; GGUF de 5,43 GiB apto para GPU de 8 GB | no disponible | Hugging Face, GGUF |

## Limitaciones y advertencias

- Los benchmarks publicados se midieron sobre el checkpoint BF16 padre, no sobre esta version FP8; la cuantizacion de bloques introduce una perdida de precision cuantificada en 31,55 dB de SQNR, pero no se han publicado evaluaciones de precision especificas del modelo FP8.
- Riesgo de alucinacion en generacion de codigo: aunque mejora el cierre de la etiqueta think (93,3%), un 6,7% de las trazas de HumanEval+ no la cierran, comportamiento que puede afectar a flujos que dependan de razonamiento completo.
- En BFCL v3, los splits simple y multiple retroceden ligeramente (-1,5 pp cada uno), por lo que en tareas de una sola llamada el modelo no supera al base.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas distintos del ingles.
- Longitud de contexto no especificada, lo que limita el diseno de aplicaciones con documentos o repositorios extensos.
- La licencia Apache 2.0 permite uso comercial, pero debe cumplirse con la atribucion y con las condiciones de las licencias del modelo base Qwen/Qwen3.5-2B, cuyo termino exacto no se detalla en la informacion proporcionada.
- El modelo no incluye versiones GGUF, Ollama o TGI publicadas para esta release; para entornos sin vLLM o SGLang habria que recurrir a transformers con soporte FP8.
- Advertencia operativa: al cuantizarse en FP8 con bloques 128x128, el soporte de kernels depende del hardware y del motor de inferencia; el ejemplo del autor usa --dtype bfloat16 con vLLM, por lo que conviene verificar la compatibilidad en GPUs sin aceleracion FP8 nativa.
- Modelo reciente (enero de 2027) sin descargas ni validacion comunitaria; conviene evaluarlo en el dominio concreto antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v8-FP8
- Modelo padre (BF16): https://huggingface.co/IteraCompute/IteraCoder-2B-v8
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma y catalogo de IteraCompute: https://iteracompute.com/models/
- API de IteraCompute: https://api.iteracompute.com/v1
- Documentacion de la API: https://iteracompute.com/docs.html
- Enrutamiento automatico: https://iteracompute.com/auto/
- Precios: https://iteracompute.com/pricing/
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Releases de IteraBot en GitHub: https://github.com/IteraCompute/IteraBot-Releases
- Toolkit de cuantizacion qwen4-35b-a3b-quant: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio de entrenamiento y evaluacion iteracoder-4b-adaptive: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Agent Skills y MCP: https://github.com/IteraCompute/agent-skills-mcp
- EvalPlus HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Activos de la model card: https://huggingface.co/IteraCompute/IteraCoder-2B-v8-FP8/resolve/main/assets/iteracompute-cover.png
