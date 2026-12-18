# MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v3

## Resumen

Inkling-2-Distill-Qwen3.5-2B-v3 es un fine-tune experimental de Qwen/Qwen3.5-2B orientado a tool calling, function calling y busqueda multi-salto, desarrollado por MoAusaf. El modelo parte de la arquitectura Qwen3.5-2B (2.274.069.824 parametros segun los metadatos del Hub) y se entrena en dos fases: LoRA SFT enmascarado por segmentos y GRPO on-policy con verificadores RLVR, fusionando despues los pesos mediante WiSE-FT con alpha 0,5 (0,5 * W_base + 0,5 * W_ft).

La propuesta es un modelo pequeno (aproximadamente 2B parametros, 1,26 GB en GGUF Q4_K_M) pensado para despliegue en el borde y en GPU de consumo, con enfasis en llamadas a herramientas nativas, abstencion ante herramientas irrelevantes y razonamiento multi-paso con busqueda web y calculadora. La model card declara explicitamente que existe un checkpoint posterior (v4) con mejoras sustanciales, por lo que v3 debe considerarse una version intermedia de una linea de trabajo en evolucion.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y una variante GGUF complementaria, y esta etiquetado como compatible con endpoints de Hugging Face. Su relevancia actual radica en mostrar un pipeline completo y reproducible de destilacion y RL para agentes de herramientas en modelos de 2B, con datos de entrenamiento y logs de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (base Qwen/Qwen3.5-2B); detalles internos de capas no disponibles |
| Parametros totales | 2.274.069.824 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M confirmado en la model card); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,6 GB) y GGUF (repo complementario) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-2B, un transformer de aproximadamente 2,27B parametros. La model card no detalla la configuracion interna de capas, atencion o cabezas, por lo que esos datos deben consultarse en la ficha del modelo base. El entrenamiento se realizo con dos etapas de adaptacion de bajo rango: primero un SFT enmascarado por segmentos (segment-delta masked SFT) y despues GRPO on-policy con verificadores deterministas RLVR. Segun la model card, la variante 2B-v4 (posterior a v3) uso r=32 en SFT con 1,5 epocas y lr=6e-5, y r=16 en GRPO con 32 actualizaciones activas de varianza no nula y lr=1e-5; los hiperparametros exactos de v3 no se detallan en la informacion disponible.

La fusion final emplea WiSE-FT con alpha 0,5, interpolando linealmente pesos base y pesos fine-tuneados para conservar la capacidad de seguimiento de instrucciones del modelo original junto con las ganancias en herramientas. El dataset de entrenamiento de la ola v4 (que la model card describe en detalle, no asi el de v3) incluye trayectorias multi-salto de MuSiQue, function calling contrastivo de APIGen y OASST2, replay de formato verificado de Tulu-3, aritmetica de GSM8K y trayectorias de profesor de Inkling-2-Mini. Se declara una verificacion de contaminacion con 0 solapamientos de 13-gramas y 8-gramas sobre 3.774 elementos de evaluacion held-out.

## Capacidades

- Generacion de texto conversacional en ingles con seguimiento de instrucciones (IFEval prompt-level strict accuracy de 39,93% en la evaluacion declarada).
- Tool calling y function calling nativo, con formato de etiquetas tools de estilo OpenAI y soporte para llamadas encadenadas.
- Abstencion ante herramientas irrelevantes: BFCL v3 Irrelevance con 74,17% de accuracy de abstencion.
- Razonamiento multi-paso con busqueda web: Bamboogle con 23,2% de Sub-Span EM y Google FRAMES con 8,0% de accuracy.
- Aritmetica asistida por herramienta calc: GSM8K con 53,5% de exact match en el arnes con calculadora.
- Modo de razonamiento con etiquetas think, segun se desprende de las referencias a variantes con y sin think en la model card.
- Capacidad de vision declarada en los tags del Hub (image-text-to-text), aunque la model card no documenta evaluaciones multimodales.
- Soporte de agentes multi-turno y orquestacion en el borde, con runtime C11 propio del autor.

## Casos de uso

- Agentes de busqueda multi-salto en el borde: el modelo puede encadenar llamadas a una herramienta web_search y sintetizar respuestas a partir de varios documentos, con un rendimiento medido de 23,2% Sub-Span EM en Bamboogle, adecuado para asistentes de consulta con presupuesto de computo reducido.
- Orquestacion de function calling en asistentes de API: con 68,99% de AST accuracy en BFCL v3 Live Simple, puede gestionar la seleccion y generacion de argumentos de funciones en flujos de atencion al cliente o automatizacion de tareas internas.
- Filtrado y abstencion de herramientas: su 74,17% en BFCL v3 Irrelevance lo hace util como capa de control que decide cuando no invocar una herramienta, reduciendo llamadas erroneas en pipelines de agentes.
- Calculo aritmetico asistido: integrado con una herramienta de calculadora racional (como el endpoint /api/calc del runtime del autor), alcanza 53,5% en GSM8K, suficiente para tareas de contabilidad ligera o verificacion de operaciones en formularios.
- Despliegue en dispositivos de borde y GPU de consumo: con 1,26 GB en Q4_K_M, cabe en GPUs integradas, Jetson o portatiles con 4-8 GB de VRAM, habilitando asistentes locales sin conexion.
- Prototipado de investigacion en destilacion y RL: al publicarse trayectorias, logs de evaluacion y codigo del runtime, sirve como banco de pruebas reproducible para experimentos de GRPO con verificadores RLVR en modelos de 2B.
- Evaluacion comparativa de arneses de herramientas: la model card documenta un arnes Python (bench_industry.py) con servidor llama-server, util para medir modelos pequenos en condiciones controladas.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en el model-index de la model card (no verificados). Corresponden a la version v3 en GGUF Q4_K_M con temperatura 0,0, salvo donde se indique.

| Benchmark | Metrica | Valor v3 |
|---|---|---|
| Bamboogle (Multi-Hop Search) | Sub-Span EM | 23,2 |
| Google FRAMES | Accuracy | 8,0 |
| BFCL v3 Irrelevance | Abstention Accuracy | 74,17 |
| BFCL v3 Live Simple | AST Accuracy | 68,99 |
| IFEval | Prompt-Level Strict Accuracy | 39,93 |
| GSM8K | Exact Match | 53,5 |

La model card incluye ademas una tabla comparativa mas amplia (con controles base y la version v4) en la que la media no ponderada de 6 benchmarks para 2B-v3 es 44,63%, frente a 53,12% del base 2B sin modo think. El autor indica que la version v4 eleva esa media a 49,71% con think y 50,49% sin think. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB en Q4_K_M (1,26 GB de pesos mas overhead de contexto y KV cache); en FP16/BF16 serian necesarios unos 4,5-5 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizacion Q4; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes. El modelo esta disenado para edge AI, por lo que tambien es viable en Jetson, Apple Silicon y CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas; en Q4 tambien en equipos con GPU integrada.
- Opciones de despliegue: llama.cpp y llama-server (usados por el autor en la evaluacion), Ollama, vLLM, TGI y transformers con safetensors. La model card referencia un runtime C11 propio en el repositorio exp-edge-gpu-compute.
- Latencia y throughput: no disponibles. La model card omite los tiempos de ejecucion porque los runs de referencia difieren entre si en un factor de 4 a 4,6 veces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-2B-v3 | 2,27B | No disponible | Tool calling y busqueda multi-salto | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-2B (base) | 2,27B | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Inkling-2-Distill-Qwen3.5-2B-v4 | 2,27B | No disponible | Version posterior con mejor media (49,71% con think) | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (profesor) | No disponible | No disponible | Generacion de trayectorias de profesor | Apache 2.0 | Hugging Face |

El base Qwen3.5-2B obtiene una media de 53,12% en los 6 benchmarks del arnes frente al 44,63% de v3, por lo que el fine-tune sacrifica rendimiento general a cambio de especializacion en herramientas y abstencion. La version v4 del mismo autor supera a v3 en la mayoria de metricas y se recomienda como alternativa directa.

## Limitaciones y advertencias

- El autor declara que existe un checkpoint posterior (v4) con mejor rendimiento; v3 debe considerarse una version intermedia.
- Modelo unicamente en ingles; no hay soporte multilingue documentado.
- Longitud de contexto no documentada en la informacion disponible, lo que impide planificar cargas con ventanas largas.
- Riesgo de alucinacion en tareas de busqueda multi-salto: 8,0% de accuracy en Google FRAMES y 23,2% en Bamboogle indican margen amplio de mejora.
- Caida notable en seguimiento de instrucciones frente al base (39,93% en IFEval frente a 64,88% del base 2B sin think), atribuible a la especializacion del fine-tune.
- La capacidad de vision aparece en los tags del Hub pero no esta documentada ni evaluada en la model card.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados.
- Los tiempos de ejecucion publicados por el autor son inconsistentes entre runs (factor de 4 a 4,6), por lo que no deben usarse para estimar latencia en produccion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las licencias de los datasets de entrenamiento citados (CC-BY-4.0, ODC-BY, MIT) y del modelo base.
- El modelo tiene pocas descargas (182) y cero likes en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v3
- Pesos GGUF complementarios: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v3-GGUF
- Checkpoint posterior v4: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de trayectorias y logs de evaluacion: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
