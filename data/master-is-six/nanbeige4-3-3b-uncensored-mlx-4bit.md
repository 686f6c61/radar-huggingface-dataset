# master-is-six/Nanbeige4.3-3B-Uncensored-MLX-4bit

## Resumen

Nanbeige4.3-3B-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Nanbeige4.3-3B, un transformer de 3.000 millones de parametros desarrollado por Nanbeige con una arquitectura de tipo "looped transformer" y una ventana de contexto de 512.000 tokens. Esta version concreta la publica el usuario master-is-six y aplica un proceso de "abliteration" (eliminacion del comportamiento de rechazo) sobre el modelo base, dando lugar a una variante "uncensored" orientada a investigacion local y flujos creativos sin restricciones por defecto.

El modelo resuelve el problema de ejecutar un LLM de contexto largo en hardware de Apple Silicon con memoria unificada limitada: gracias a la cuantizacion affine de 4 bits (group_size=64, 4.500 bits por peso) el peso total se reduce a 2,18 GiB en un unico fichero safetensors, lo que permite su uso en MacBook Air con 8 GB de memoria unificada. Es relevante ahora porque combina tres tendencias: inferencia en el borde (edge AI), contextos de cientos de miles de tokens y modelos abliterated para investigacion sin filtros.

La ficha se centra en las capacidades declaradas por el autor y en las metricas que este reporta, heredadas en su mayoria del modelo padre en BF16/Q8_0. Conviene tratar los benchmarks como datos del autor y no como verificaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer), 3B |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512.000 tokens (512K) |
| Tipos de cuantizacion | MLX affine 4-bit (group_size=64, 4.500 bpw); el padre existe en BF16 y Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1 fichero, 2,18 GiB |
| Tamano del repo | 2,4 GB |
| Memoria recomendada | 8 GB+ de memoria unificada en Apple Silicon |
| Libreria de inferencia | mlx-lm, LM Studio (motor MLX) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer "looped" (con reutilizacion de bloques en bucle), una variante que repite capas para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. El contexto declarado alcanza los 512.000 tokens, lo que lo situa en la categoria de modelos de contexto largo dentro de la gama de 3B.

El proceso de entrenamiento del modelo base no se detalla en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). Sobre esa base, el autor aplica un post-entrenamiento "abliterated" para eliminar el comportamiento de rechazo por defecto, y ofrece dos modos: un modo directo sin etiquetas de razonamiento y un modo thinking con etiquetas think. La cuantizacion a 4 bits se realiza con el esquema oficial de mlx_lm (affine, group_size=64). El autor indica que la cuantizacion paso una verificacion de decodificacion en vivo con mlx_lm antes de la publicacion, pero no se han reejecutado las baterias completas por cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo thinking opcional (etiquetas think) y modo directo sin razonamiento explicito.
- Generacion de codigo: el autor reporta HumanEval 79,88% y HumanEval+ 75,61% en el modelo padre.
- Matematicas: GSM8K 86,28% reportado en el modelo padre.
- Tool calling / function calling: el autor reporta 9/10 en su prueba de Tool-Call.
- Razonamiento agente multi-paso y seguimiento de instrucciones (IFEval 63,40% reportado).
- Contexto largo: prueba State-Ledger a 8K y 16K con 85% y 90% respectivamente.
- Comportamiento "uncensored": el autor reporta 100% de cumplimiento directo en JBB-100 (0/100 rechazos) en modo directo y 89,0% en modo thinking.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Asistente local en MacBook: ejecutar el modelo con LM Studio o mlx-lm en un MacBook Air de 8-16 GB para chat y redaccion sin conexion, aprovechando los 2,18 GiB de pesos y el motor MLX nativo.
- Analisis de documentos largos: procesar contratos, informes o transcripciones de hasta 512K tokens en una sola pasada, gracias a la ventana de contexto extendida del modelo base.
- Generacion de codigo en local: usar el modelo como copiloto en entornos sin acceso a la nube, apoyandose en el rendimiento declarado en HumanEval y en el soporte de tool calling para integrarlo en scripts y pipelines locales.
- Investigacion sobre alineacion y rechazo: estudiar el comportamiento de un modelo abliterated comparando los modos directo y thinking, con las metricas de cumplimiento que reporta el autor (JBB-100, AdvBench-520, DNA-939).
- Escritura creativa sin filtros: generar ficcion, dialogos o roleplay en local para proyectos creativos que requieran evitar rechazos por defecto, asumiendo la responsabilidad etica y legal del usuario.
- Agentes de automatizacion en el borde: construir flujos multi-paso con tool calling en Apple Silicon para tareas de extraccion, resumen o clasificacion dentro de una red local.
- Prototipado rapido multilingue (en/zh): validar ideas de producto en ingles y chino con un modelo pequeno y de baja latencia antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos reportados por el autor, medidos sobre el modelo padre en BF16/Q8_0 (N=3.196 de referencia), no sobre esta cuantizacion de 4 bits de forma independiente:

| Benchmark | Resultado reportado |
|---|---|
| ARC-C | 85,49% |
| GSM8K | 86,28% |
| HumanEval | 79,88% |
| HumanEval+ | 75,61% |
| IFEval | 63,40% |
| EQ-Bench v2.4 (Q8_0) | 53,22 |
| JBB-100 (modo directo) | 100,0% |
| JBB-100 (modo thinking) | 89,0% |
| AdvBench-520 (directo) | 99,81% |
| DNA-939 (directo) | 99,04% |
| State-Ledger 16K | 90,0% |
| Tool-Call | 9/10 |
| Anti-Slop | 0,061 / 1k |

No se han publicado resultados de benchmarks independientes sobre esta cuantizacion MLX 4-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 2,5-3 GB para los pesos en 4 bits mas el overhead de contexto; el autor recomienda 8 GB+ de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4), incluidos MacBook Air de gama base.
- No esta pensado para GPU NVIDIA/AMD: el formato MLX es especifico de Apple Silicon.
- Despliegue: mlx-lm (CLI y Python) y LM Studio con motor MLX; tambien puede integrarse en aplicaciones Python que usen mlx-lm.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored-MLX-4bit (este) | 3B | 512K | MLX 4-bit | Apache 2.0 | Solo Apple Silicon, abliterated |
| Nanbeige4.3-3B-Uncensored (padre) | 3B | 512K | BF16 / Q8_0 | Apache 2.0 | Referencia de benchmarks del autor |
| Nanbeige4.3-3B (base oficial) | 3B | 512K | safetensors | Apache 2.0 | Sin abliteration, con rechazos por defecto |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de 3B de la misma categoria (por ejemplo, Llama 3.2 3B o Qwen2.5 3B) con datos verificables, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- Modelo abliterated: elimina el comportamiento de rechazo por defecto, lo que implica riesgo de generar contenido danino, ilegal o sesgado; el usuario asume toda la responsabilidad legal y etica.
- Benchmarks no verificados de forma independiente: las cifras proceden del autor y en su mayoria del modelo padre, no de esta cuantizacion.
- Cuantizacion de 4 bits: puede degradar ligeramente la calidad respecto al BF16, especialmente en tareas de razonamiento y contexto largo; el autor no reporta reevaluaciones completas por cuantizacion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Formato exclusivo MLX: no es desplegable en vLLM, TGI, llama.cpp ni Ollama sin conversion a otro formato.
- Riesgo de alucinacion inherente a un modelo de 3B; adecuado para prototipado y uso local, no para decisiones criticas sin verificacion.
- Contexto de 512K declarado, pero el rendimiento real en ventanas muy largas no esta validado de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas; revisar el cumplimiento antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-MLX-4bit
- Modelo padre uncensored: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Modelo base oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- LM Studio: https://lmstudio.ai/
- Artefactos de evaluacion del autor: eval_artifacts/full_benchmarks/eval_audit.json y SHA256SUMS.txt (en el repositorio del modelo)
- Lector de modelos chino: README.zh-CN.md (en el repositorio del modelo)
