# IteraCompute/IteraCoder-2B-v5

## Resumen

IteraCoder-2B-v5 es un ajuste fino de Qwen/Qwen3.5-2B, desarrollado por IteraCompute, orientado a generacion de codigo, razonamiento y uso de herramientas (tool-use). Se construye sobre la version previa IteraCompute/IteraCoder-2B-v4 mediante un pipeline de tres etapas: supervised fine-tuning (SFT), ORPO y KL-GRPO-RLVR con el dataset `hard_swe_distill_rlvr`, lo que refuerza el cumplimiento de tareas verificables.

El modelo conserva intactos, bit a bit, los tensores del codificador de vision (`model.visual.*`) y de la cabeza MTP para decodificacion especulativa (`mtp.*`), por lo que mantiene capacidades multimodales de imagen y texto heredadas de su base. Los pesos completos suman 2.274.069.824 parametros y el repositorio ocupa 4,6 GB.

Su relevancia practica es doble: por un lado, mejora de forma medible sobre la base en benchmarks publicos de terceros (HumanEval+ y BFCL v3) con un presupuesto de 4096 tokens; por otro, reduce drasticamente la longitud media del bloque de razonamiento (etiquetas think), lo que se traduce en menor latencia y menor coste de inferencia en entornos de produccion. La licencia Apache-2.0 facilita el despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con codificador de vision y cabeza MTP (decodificacion especulativa); familia Qwen3.5 |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no especificados en la ficha; pesos en safetensors (vllm_half en evaluacion) |
| Idiomas soportados | ingles y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen/Qwen3.5-2B y hereda la organizacion multimodal de su base: un transformer de 2,27 mil millones de parametros con codificador de vision (`model.visual.*`) y una cabeza MTP (`mtp.*`) destinada a decodificacion especulativa. En la v5 estos tensores se copian sin modificar desde IteraCoder-2B-v4, de modo que el ajuste afecta exclusivamente a las capas de lenguaje.

El entrenamiento sigue la receta `hard_swe_distill_rlvr` (ronda 6, dataset `ds_v5_compact_balanced`), con una etapa de SFT, otra de ORPO y una fase final de aprendizaje por refuerzo KL-GRPO-RLVR con verificacion ejecutable y conjuntos de evaluacion disjuntos. El objetivo declarado es mejorar la resolucion de tareas de programacion verificables y el seguimiento de instrucciones de tool-use reduciendo el gasto de tokens en razonamiento.

## Capacidades

- Generacion de codigo en tareas verificables, evaluada sobre HumanEval y HumanEval+.
- Razonamiento con modo de pensamiento activable por defecto (`enable_thinking=True`) mediante etiquetas think.
- Uso de herramientas y function calling, evaluado en BFCL v3 (splits simple, multiple, parallel, parallel_multiple, irrelevance).
- Capacidad multimodal imagen-texto heredada de la base, con codificador de vision preservado bit a bit.
- Razonamiento en varios pasos orientado a agentes.
- Decodificacion especulativa mediante la cabeza MTP.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con servidores endpoints y despliegue en vLLM.

## Casos de uso

- Asistente de programacion integrado en el IDE: el modelo genera y completa funciones con un presupuesto de 4096 tokens de salida, y su menor longitud media de razonamiento (753,9 tokens frente a 2128,5 de la base) reduce la latencia percibida en autocompletado y correccion.
- Agentes de ejecucion de tareas con herramientas: su puntuacion de 83,87 % en BFCL v3 lo hace adecuado para decidir llamadas a funciones, incluidas llamadas paralelas y casos de irrelevancia (78,8 %).
- Automatizacion de pipelines de CI: puede generar parches y pruebas unitarias en tareas verificables, aprovechando el entrenamiento RLVR sobre evaluaciones ejecutables.
- Revision y explicacion de codigo con capturas de pantalla: el codificador de vision conservado permite recibir imagenes (diagramas, errores de consola) junto al texto.
- Despliegue en hardware modesto: con 2,27 mil millones de parametros cabe en GPU de consumo y en instancias como Tesla T4 en precision media (`vllm_half`), lo que permite servir el modelo en entornos con presupuesto reducido.
- Generacion de documentacion tecnica bilingue ingles-chino para equipos mixtos.
- Prototipado de agentes multi-paso en local dentro de un espacio de trabajo de escritorio, dado el bajo coste de inferencia y la disponibilidad de pesos abiertos.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy, `max_new_tokens=4096`, `vllm_half` sobre Tesla T4 y `enable_thinking=True` por defecto:

| Benchmark (dataset de terceros) | Tareas | Qwen/Qwen3.5-2B (base) | IteraCoder-2B-v5 | Delta | Media de tokens think (base -> v5) | Cierre de etiqueta think |
|---|---|---|---|---|---|---|
| EvalPlus HumanEval+ | 164 | 42,70 % | 50,60 % | +7,90 pp | 2128,5 -> 753,9 (-64,6 %) | 57,9 % -> 90,8 % |
| EvalPlus HumanEval | 164 | 43,90 % | 53,70 % | +9,80 pp | no disponible | no disponible |
| BFCL v3 (AST) | 1240 | 83,39 % | 83,87 % | +0,48 pp | 167,0 -> 90,0 (-46,1 %) | 99,7 % -> 100,0 % |

Desglose de BFCL v3 (base -> v5): `simple` 86,8 % -> 87,0 %; `multiple` 90,5 % -> 89,5 %; `parallel` 80,5 % -> 82,5 %; `parallel_multiple` 78,0 % -> 79,5 %; `irrelevance` 78,8 % -> 78,8 %.

No se han publicado resultados de benchmark para MMLU, GSM8K, LiveCodeBench ni los splits multi-turno de BFCL v3; estos ultimos figuran como pendientes segun la ficha del autor.

## Requisitos de hardware

- VRAM estimada: en precision completa (fp16/bf16) alrededor de 4,5-5 GB solo para pesos, mas cache KV; en cuantizacion de 8 bits aproximadamente 2,5-3 GB; en 4 bits aproximadamente 1,5-2 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: Tesla T4 (configuracion usada en la evaluacion oficial con `vllm_half`), RTX 3090/4090, A10, L4, A100 y H100 para mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas en fp16 y en tarjetas de 4-6 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM (soporte explicito en la ficha), transformers, y en general el ecosistema de servidores compatibles con pesos safetensors; llama.cpp/Ollama no figuran en la documentacion disponible.
- Latencia y throughput: no se publican cifras de throughput; la reduccion de tokens de razonamiento (hasta -64,6 % en HumanEval+) implica una aceleracion proporcional en escenarios con modo de pensamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-2B-v5 | 2,27 B | no disponible | HumanEval+ 50,60 %; HumanEval 53,70 %; BFCL v3 83,87 % | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Qwen/Qwen3.5-2B (base) | 2 B (aprox.) | no disponible | HumanEval+ 42,70 %; HumanEval 43,90 %; BFCL v3 83,39 % | Apache-2.0 | Hugging Face |
| IteraCoder-2B-v4 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| IteraCoder-27B-v4 (misma familia, mayor tamano) | 27 B | no disponible | la ficha del autor cita -61,4 % de tokens think y 1,95x de velocidad | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan evaluaciones de sesgo ni de seguridad; al estar entrenado solo en ingles y chino, el rendimiento en castellano y otros idiomas no esta garantizado.
- Riesgo de alulcinacion: como todo modelo de lenguaje de 2 B, puede generar codigo o llamadas a funciones plausibles pero incorrectas; la verificacion ejecutable sigue siendo necesaria.
- Cumplimiento de etiquetas think: incluso tras la mejora, el cierre de la etiqueta en HumanEval+ es del 90,8 %, de modo que cerca del 10 % de las respuestas pueden quedar sin cierre correcto en ese escenario.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que impide planificar tareas de ventana amplia sin medirla.
- Benchmarks incompletos: faltan LiveCodeBench y los splits multi-turno de BFCL v3, por lo que no debe asumirse un rendimiento agentico completo a partir de las cifras de turno unico.
- Licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion, pero no se documenta ninguna clausula adicional del autor; conviene conservar los avisos de atribucion a Qwen y a IteraCompute.
- Adopcion: el modelo registra 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en produccion por terceros.
- Aviso del propio autor: la model card se describe como liberacion oficial con acceso restringido (gated), lo que puede afectar a la descarga sin autenticacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v4 (version previa citada) y https://huggingface.co/IteraCompute/IteraCoder-2B-v5 (ficha)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma y catalogo del autor: https://iteracompute.com/ y https://iteracompute.com/models/
- Documentacion de la API: https://iteracompute.com/docs.html
- Repositorio de evaluacion y pipeline: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio de skills de agentes: https://github.com/IteraCompute/agent-skills-mcp
- IteraBot (releases): https://github.com/IteraCompute/IteraBot-Releases
- Datasets de evaluacion: `evalplus/humanevalplus` y `gorilla-llm/Berkeley-Function-Calling-Leaderboard` (BFCL v3)
