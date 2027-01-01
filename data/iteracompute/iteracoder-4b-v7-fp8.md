# IteraCompute/IteraCoder-4B-v7-FP8

## Resumen

IteraCoder-4B-v7-FP8 es la version cuantizada en FP8 con bloques de 128x128 del checkpoint IteraCoder-4B-v7, un modelo de 4.659.865.088 parametros derivado de Qwen/Qwen3.5-4B y ajustado por IteraCompute para tareas de generacion de codigo y uso de herramientas (tool calling). El pipeline declarado es image-text-to-text, de modo que el modelo conserva capacidades de vision heredadas de la base, ademas de la metapila de trabajo con etiquetas think y decodificacion especulativa (MTP) en precision BF16.

El objetivo del modelo es conseguir buen rendimiento en HumanEval+ y BFCL dentro de un presupuesto de tokens ajustado, reduciendo de forma sustancial la longitud del razonamiento interno. Segun la model card, la version BF16 pasa de 53,66% a 85,40% en EvalPlus HumanEval+ respecto a Qwen3.5-4B, con un 98,2% de cierre de la etiqueta de fin de razonamiento. Esta variante FP8 ocupa 5,36 GiB (un 38,2% menos que BF16) con un SQNR medio de pesos de 31,55 dB, lo que facilita su despliegue en GPU de gama media.

La relevancia practica es que permite servir un modelo de codigo y agentes con pesos en formato abierto y licencia Apache 2.0, exportado para vLLM y SGLang, y compatible con el formato de transformers. Es un modelo muy reciente (publicado el 31 de diciembre de 2026) y sin descargas ni "likes" todavia, por lo que debe tratarse con cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (family tag qwen3_5), con modulo de vision y cabeza MTP en BF16 |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 blockwise 128x128 (pesos); activaciones y capas de vision/MTP en BF16; el repo ocupa 5,8 GB (5,36 GiB de pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers, vLLM y SGLang) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla del etiquetado como qwen3_5 (hereda la de Qwen/Qwen3.5-4B) y la presencia de un modulo de vision y una cabeza MTP (multi-token prediction) que se mantienen en BF16 durante la cuantizacion. El parent checkpoint IteraCompute/IteraCoder-4B-v7 se entreno con un pipeline en tres etapas que la documentacion del ecosistema describe como SFT + ORPO + KL-RLVR, orientado a reducir el coste del razonamiento (etiquetas think) y a mejorar el uso de herramientas bajo restricciones de presupuesto.

La cuantizacion FP8 utiliza esquema blockwise de 128x128 con un SQNR medio de pesos de 31,55 dB, lo que se traduce en una reduccion del 38,2% del tamano frente a BF16. El checkpoint FP8 no incluye benchmarks propios: las cifras publicadas corresponden al modelo base en BF16, evaluado en NVIDIA A100-SXM4-80GB con decodificacion greedy (do_sample=False, max_new_tokens=4096) y enable_thinking activado por defecto. No se detallan volumen de tokens de entrenamiento, composicion del dataset ni datos de RLHF/DPO distintos del pipeline mencionado.

## Capacidades

- Generacion de codigo y resolucion de problemas de programacion, con resultados concretos en EvalPlus HumanEval+ (85,40% en el checkpoint BF16).
- Uso de herramientas y function calling, con 86,69% de acierto global en BFCL v3 (AST) en el modelo base BF16.
- Razonamiento multi-paso mediante etiquetas think, con un 98,2% de cierre correcto de la etiqueta de fin de razonamiento en el modelo ajustado.
- Capacidades de vision (pipeline image-text-to-text, capas de vision preservadas en BF16).
- Decodificacion especulativa mediante cabeza MTP, mantenida en BF16.
- Capacidades conversacionales declaradas en los tags del repositorio.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion integrado en el editor: el modelo puede completar funciones y corregir errores en tareas de tipo HumanEval con un razonamiento interno corto (535,9 tokens medios por tarea en el modelo BF16 frente a 2185,8 tokens de la base), lo que reduce latencia y coste por consulta.
- Agentes con llamadas a herramientas en produccion: integrandolo mediante vLLM o SGLang, el modelo puede encadenar tool calls (BFCL v3 ~86,7%) en flujos de automatizacion como consultas a APIs o ejecucion controlada de acciones.
- Generacion de codigo en pipelines de CI/CD: generar parches y pruebas unitarias que se validan de forma automatica, aprovechando el bajo consumo de tokens de razonamiento para acortar el tiempo de fase.
- Analisis de capturas de pantalla o diagramas de arquitectura: al conservar vision en BF16, puede extraer texto o estructuras de una imagen y proponer codigo o comandos asociados.
- Automatizacion de atencion al cliente con soporte tecnico: con etiquetas think y funcionamiento conversacional, el modelo puede resolver consultas tecnicas y delegar a herramientas solo cuando sea necesario.
- Evaluacion comparativa interna de modelos de codigo: el repositorio incluye scripts y JSONs de resultados oficiales, lo que permite reproducir EvalPlus y BFCL y usar el modelo como referencia de calidad por token en un presupuesto de 4096 tokens.
- Despliegue en hardware de gama media: al ocupar 5,36 GiB en FP8, cabe en una RTX 4090 o en una GPU de 8-12 GB si se acompaña de memoria para el contexto, sirviendo a desarrolladores individuales con el endpoint compatible de vLLM.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint parent IteraCompute/IteraCoder-4B-v7 en BF16, con presupuesto de 4096 tokens y decodificacion greedy sobre NVIDIA A100-SXM4-80GB. No se han publicado resultados del checkpoint FP8 en la informacion disponible.

| Benchmark | Tareas | Qwen/Qwen3.5-4B (base) | IteraCoder-4B-v7 (BF16) | Delta | Tokens de razonamiento (base -> ajustado) | Cierre de etiqueta think |
|---|---:|---:|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 53,66% | 85,40% | +31,74 pp | 2185,8 -> 535,9 (-75,5%) | 62,8% -> 98,2% |
| BFCL v3 (AST) | 1240 | 86,45% | 86,69% | +0,24 pp | 160,0 -> 124,1 (-22,4%) | 99,8% -> 99,8% |

Desglose de BFCL v3 por subconjunto: simple 89,0% (frente a 90,2% de la base), multiple 91,0% (frente a 92,0%), parallel 82,5% (frente a 84,0%), parallel_multiple 83,5% (frente a 82,5%) e irrelevance 85,4% (frente a 80,8%).

## Requisitos de hardware

- VRAM estimada para los pesos: 5,36 GiB en FP8 (5,8 GB de repositorio); en BF16, el parent de 4,66 B parametros requeriria del orden de 9,3 GB solo para pesos, cifra no confirmada en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con contexto corto y margen para la cache KV; con contexto largo o batch alto se recomienda 16-24 GB (RTX 4090/5090, A5000).
- GPU recomendadas: A100-SXM4-80GB para evaluacion reproducida por el autor; H100, A100 40GB o RTX 4090 para produccion; gama media con 8-12 GB para uso individual.
- Opciones de despliegue: vLLM (comando publicado: `vllm serve IteraCompute/IteraCoder-4B-v7-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90`), SGLang (etiqueta declarada), y transformers. No se indica compatibilidad con llama.cpp, GGUF u Ollama.
- Latencia y throughput estimados: no disponibles. El unico dato relacionado es la reduccion del 75,5% en tokens de razonamiento del modelo BF16 en HumanEval+, lo que sugiere una mejora proporcional en tiempo de generacion, pero no se publican cifras de tokens/segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | BFCL v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IteraCoder-4B-v7 (FP8) | 4,66 B | no disponible | 85,40% (BF16) | 86,69% (BF16) | Apache 2.0 | Hugging Face, vLLM, SGLang |
| Qwen/Qwen3.5-4B | ~4 B | no disponible | 53,66% | 86,45% | Apache 2.0 (base) | Hugging Face |
| IteraCoder-4B-v4 | ~4 B (familia) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, GGUF de 2,62 GiB |
| IteraCoder-9B-v3 | ~9 B (familia) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, GGUF de 5,43 GiB |

Los datos de los modelos de la misma familia (v4 y 9B-v3) no incluyen cifras oficiales de benchmarks en la informacion proporcionada; la comparativa solo confirma una ganancia de 31,74 pp en HumanEval+ respecto a la base Qwen3.5-4B y un avance minimo en BFCL v3. Para contextos no disponibles no se han encontrado cifras comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; deben asumirse los derivados de los datos del modelo base y del ajuste del autor.
- Riesgo de alucinacion: el modelo muestra un 85,4% de precision en BFCL irrelevance (frente a 80,8% base) en BF16, lo que indica que alrededor de un 14,6% de las peticiones irrelevantes pueden gestionarse mal; ademas, en BF16 la base solo cerraba correctamente la etiqueta think en un 62,8% de los casos, lo que sugiere riesgo de razonamiento incompleto en modelos base.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada; no se recomienda desplegar en tareas multilingues sin una evaluacion previa.
- Cifras no transferidas al FP8: el SQNR de 31,55 dB y el esquema 128x128 pueden degradar el rendimiento; los benchmarks publicados son del checkpoint BF16, y el FP8 no presenta evaluacion propia.
- Licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; aun asi, al existir terminos de Qwen en el modelo base, conviene revisar el acuerdo de la base antes de un uso comercial.
- Produccion: el repositorio tiene 0 descargas y 0 "likes" a fecha de 1 de enero de 2027, y la version FP8 no incluye scripts de compatibilidad con cuantizaciones alternativas; se recomienda fijar revisiones concretas y validar en un entorno aislado.
- El pipeline image-text-to-text y la cabeza MTP en BF16 pueden pedir memoria adicional no detallada; con contexto largo, la VRAM estimada de 5,36 GiB sobreestima la capacidad practica.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-v7-FP8
- Checkpoint BF16 parent: https://huggingface.co/IteraCompute/IteraCoder-4B-v7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del pipeline y harness: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Kit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Agent skills y MCP: https://github.com/IteraCompute/agent-skills-mcp
- Plataforma y catalogo: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- Ecosistema y lanzamientos relacionados: https://huggingface.co/IteraCompute/IteraCoder-27B-v4, https://huggingface.co/IteraCompute/IteraCoder-9B-v3, https://huggingface.co/IteraCompute/IteraCoder-4B-v4
- Datasets de evaluacion: https://huggingface.co/datasets/evalplus/humanevalplus, https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
