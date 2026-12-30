# IteraCompute/IteraCoder-2B-v4-FP8

## Resumen

IteraCoder-2B-v4-FP8 es la version cuantizada en FP8 con bloques de 128x128 del modelo IteraCoder-2B-v4 de IteraCompute, un modelo de 2.274.069.824 parametros derivado de Qwen/Qwen3.5-2B y especializado en generacion de codigo y uso de herramientas (tool use). El checkpoint se publica en formato safetensors con la libreria transformers, ocupa 3.2 GB en el repositorio y reduce el peso del modelo un 30,1 % respecto al BF16 (2,96 GiB), con un SQNR medio de pesos de 31,55 dB.

El modelo esta orientado a tareas de programacion conversacional, function calling y flujos con razonamiento interno: la model card documenta un modo de razonamiento activado por defecto (etiquetas think) y un pipeline declarado de image-text-to-text, lo que implica soporte de entrada de imagen ademas de texto. La cuantizacion FP8 mantiene la vision y el modulo MTP en BF16, de modo que las capacidades multimodales no se degradan por la cuantizacion.

Su relevancia practica esta en que ofrece un modelo de 2B con soporte declarado para vLLM y SGLang, cuantizacion ligera y un regimen de decodificacion pensado para reducir el numero de tokens de razonamiento: segun la model card, el modelo base registra una reduccion del 45,3 % en tokens de razonamiento en HumanEval+ respecto a Qwen/Qwen3.5-2B. Esta ficha se centra en el checkpoint FP8; las puntuaciones de referencia publicadas se midieron sobre el modelo padre en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), con modulo MTP y torre de vision en BF16; arquitectura base no detallada en la informacion disponible |
| Parametros totales | 2.274.069.824 (~2,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 blockwise [128x128] en pesos; vision y MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,2 GB; 2,96 GiB segun la model card) |

Datos adicionales: modelo base IteraCompute/IteraCoder-2B-v4 y Qwen/Qwen3.5-2B; libreria transformers; pipeline image-text-to-text; etiquetas fp8, vllm, sglang, coding, tool-use y conversational; SQNR medio de pesos de 31,55 dB y reduccion del 30,1 % frente a BF16.

## Arquitectura y entrenamiento

La informacion disponible indica que IteraCoder-2B-v4-FP8 es una conversion cuantizada del checkpoint IteraCompute/IteraCoder-2B-v4, que a su vez parte de Qwen/Qwen3.5-2B. La arquitectura subyacente es por tanto la de Qwen3.5 para un modelo de 2B, con torre de vision y un modulo MTP (multi-token prediction) que se mantienen en BF16 tras la cuantizacion. La cuantizacion aplicada es FP8 por bloques de 128x128 sobre los pesos, con un SQNR medio de 31,55 dB y un ahorro de tamano del 30,1 % respecto al BF16.

El esquema de entrenamiento del modelo padre no se detalla en la model card de este checkpoint, pero la documentacion del ecosistema IteraCoder menciona un pipeline de tres etapas compuesto por SFT, ORPO y KL-RLVR. Tampoco se publican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO. La model card indica que las evaluaciones de referencia se han realizado sobre el checkpoint padre en BF16 con decodificacion greedy determinista (`do_sample=False`, `max_new_tokens=4096`, `vllm_half` sobre Tesla T4), y que el modo de razonamiento esta activado por defecto (`enable_thinking=True`).

## Capacidades

- Generacion de codigo: especializacion declarada en coding, con mejoras documentadas en HumanEval y HumanEval+ sobre el modelo base.
- Razonamiento interno: modo de razonamiento activado por defecto mediante etiquetas think, con cierre controlado de dichas etiquetas; la model card reporta una tasa de cierre de 82,3 % en HumanEval+ frente al 57,9 % del base.
- Uso de herramientas y function calling: evaluado en BFCL v3 con un 84,60 % de AST accuracy y una tasa de cierre de etiquetas think del 99,8 %.
- Capacidad multimodal: el pipeline declarado es image-text-to-text y la torre de vision se conserva en BF16, por lo que se admite entrada de imagen junto a texto.
- Conversacional: conversaciones multi-turno en modo chat.
- Multilingue: no disponible (no se enumeran idiomas soportados).
- Agentica: etiquetado como tool-use; no se detalla soporte de planificacion multi-paso mas alla de lo evaluado en BFCL.
- Prediccion multi-token: el modulo MTP se conserva en BF16, lo que permite usar decodificacion especulativa en runtimes que la soporten (no se aportan cifras de aceleracion para esta variante FP8).

## Casos de uso

- Asistencia de programacion local en portatil o equipo de sobremesa: con 2,27 B de parametros y un checkpoint FP8 de 2,96 GiB, el modelo puede ejecutarse en GPUs consumer para autocompletado, explicacion de codigo y correccion de errores sin depender de la nube.
- Agentes de codigo con function calling: con un 84,60 % en BFCL v3, es adecuado como planificador de llamadas a herramientas (ejecutores de tests, lectores de ficheros, APIs HTTP) en un bucle de agente ligero.
- Revision de codigo asistida en CI/CD: puede integrarse como paso de un pipeline para generar pruebas unitarias o sugerencias de parche; la reduccion del 45,3 % en tokens de razonamiento frente al base acelera los tiempos de generacion en lotes grandes.
- Generacion de codigo a partir de capturas o diagramas: al soportar entrada de imagen, permite convertir maquetas de interfaz o diagramas de arquitectura en esqueletos de codigo o estructura de datos.
- Chatbot de soporte tecnico para desarrolladores: modo conversacional con function calling para consultar documentacion, tickets o estado de despliegues en un asistente multi-turno.
- Escenarios de borde (edge) con presupuesto de memoria ajustado: la variante FP8 reduce el peso del modelo una 30,1 % respecto al BF16, lo que permiten despliegues en entornos con poca VRAM usando vLLM o SGLang.
- Evaluacion y reproduccion de investigacion: la model card incluye comandos y ficheros de resultados para reproducir HumanEval+, HumanEval y BFCL v3 de forma determinista, util para estudios comparativos de cuantizacion.

## Benchmarks y rendimiento

Las cifras siguientes corresponden al checkpoint padre IteraCompute/IteraCoder-2B-v4 en BF16, evaluadas con decodificacion greedy (`max_new_tokens=4096`) sobre Tesla T4 con vllm_half, segun la model card. No se han publicado resultados especificos para la variante FP8.

| Benchmark | Tareas | Qwen/Qwen3.5-2B (base) | IteraCoder-2B-v4 (BF16) | Delta | Tokens think (base -> modelo) | Cierre de etiquetas think |
|---|---|---|---|---|---|---|
| EvalPlus HumanEval+ | 164 | 42,70 % | 56,70 % | +14,00 pp | 2128,5 -> 1164,3 (-45,3 %) | 57,9 % -> 82,3 % |
| BFCL v3 (Tool-Use AST) | 1240 | 83,39 % | 84,60 % | +1,21 pp | 167,0 -> 93,1 (-44,3 %) | 99,7 % -> 99,8 % |
| EvalPlus HumanEval (base, 164) | 164 | 43,90 % | 59,10 % | +15,20 pp | no disponible | no disponible |

Desglose por split de BFCL v3 (base -> modelo): simple 86,8 % -> 86,2 %; multiple 90,5 % -> 90,5 %; parallel 80,5 % -> 81,0 %; parallel_multiple 78,0 % -> 77,0 %; irrelevance 78,8 % -> 86,2 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso FP8 ocupa 2,96 GiB; con cache KV, activaciones y margen de ejecucion, cabe holgadamente en GPUs de 8 GB. En vLLM la model card sugiere `--dtype bfloat16 --gpu-memory-utilization 0.90`.
- GPU recomendadas: la model card cita Tesla T4, lo que confirma compatibilidad con hardware de 16 GB de generaciones anteriores; tambien es valida en RTX 4060 Ti 8 GB, RTX 4070 o superiores. Las GPUs de centro de datos (A100, H100) dependen de que el runtime soporte FP8 blockwise en esa arquitectura.
- Cabe en GPU consumer: si, en cualquier GPU con 8 GB o mas de VRAM, siempre que el backend implemente FP8 por bloques.
- Opciones de despliegue: vLLM (comando documentado en la model card) y SGLang, ambas etiquetas presentes; no se documenta conversion a GGUF, Ollama ni TGI para esta variante.
- Latencia y throughput: no se publican cifras para la variante FP8. La model card reporta, para el modelo padre, una reduccion de tokens de razonamiento del 45,3 % en HumanEval+, lo que indica menor tiempo de generacion, pero no ofrece medidas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-2B-v4-FP8 | 2,27 B | no disponible | no publicado; el padre obtiene 56,70 % en HumanEval+ y 84,60 % en BFCL v3 | Apache 2.0 | Hugging Face, libreria transformers |
| Qwen/Qwen3.5-2B | no disponible (modelo base) | no disponible | 42,70 % en HumanEval+ y 83,39 % en BFCL v3 | no disponible en la informacion | Hugging Face |
| IteraCoder-4B-v4 | 4 B | no disponible | cierre del 100 % en tool use con presupuesto ajustado; 2,62 GiB en GGUF | no disponible en la informacion | Hugging Face y GitHub |
| IteraCoder-9B-v3 | 9 B | no disponible | cierre del 100 % en tool use con presupuesto ajustado | no disponible en la informacion | Hugging Face |

La comparativa de terceros con otros modelos de 2B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance de los benchmarks: las cifras publicadas pertenecen al checkpoint padre en BF16; no hay medicion directa de la variante FP8, que puede presentar una degradacion pequena pero no cuantificada. La model card solo garantiza un SQNR medio de 31,55 dB.
- Riesgo de alucinacion: como cualquier modelo de 2B, la capacidad de razonamiento es limitada; el cierre del 82,3 % de etiquetas think en HumanEval+ implica que en un 17,7 % de los casos el razonamiento no se cierra correctamente.
- Degradacion en tareas de tool use: los splits parallel_multiple (77,0 %) e irrelevance (86,2 %) muestran que el rendimiento en composiciones paralelas de herramientas es inferior al 80 %, con una caida de 1 pp frente al base en parallel_multiple.
- Contexto desconocido: no se especifica la longitud de contexto soportada, por lo que no puede garantizarse el uso en tareas de contexto largo.
- Idiomas: no hay lista de idiomas soportados; no se garantiza un buen rendimiento fuera del ingles.
- Cuantizacion: el formato FP8 blockwise requiere backends con soporte especifico (vLLM o SGLang recientes); no se garantiza compatibilidad con llama.cpp ni con herramientas que esperen pesos BF16 o GGUF.
- Licencia: Apache 2.0 permite uso comercial con atribucion, pero el modelo se deriva de Qwen/Qwen3.5-2B, cuya licencia no se detalla en la informacion proporcionada.
- Madurez del repositorio: el checkpoint es muy reciente (creado y actualizado el mismo dia), con 0 descargas y 0 likes; conviene validarlo en el propio caso de uso antes de desplegarlo en produccion.
- Uso comercial del ecosistema: material de la model card con enlaces comerciales de IteraCompute; no afecta a la licencia del modelo, pero conviene distinguirlo de la documentacion tecnica.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v4-FP8
- Modelo padre BF16: https://huggingface.co/IteraCompute/IteraCoder-2B-v4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Familia IteraCoder-27B-v4: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- Familia IteraCoder-9B-v3: https://huggingface.co/IteraCompute/IteraCoder-9B-v3
- Familia IteraCoder-4B-v4: https://huggingface.co/IteraCompute/IteraCoder-4B-v4
- Familia IteraCoder-2B-v3: https://huggingface.co/IteraCompute/IteraCoder-2B-v3
- Plataforma web: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Repositorio de evaluacion y entrenamiento: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Skills de agente: https://github.com/IteraCompute/agent-skills-mcp
- Dataset EvalPlus HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
