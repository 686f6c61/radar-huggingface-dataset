# Abby1591/modular-local-ai-adapters

## Resumen
modular-local-ai-adapters es un conjunto de adaptadores LoRA publicados en formato GGUF por el usuario Abby1591, diseñados para funcionar sobre el modelo base Qwen2.5-Coder-7B-Instruct de Qwen. El repositorio contiene dos adaptadores diferenciados: `agent.gguf`, orientado a agentes autónomos con bucles de lectura, edición y test, y `tools.gguf`, centrado en el formateo de llamadas a herramientas mediante envoltorios JSON. Ambos se entrenaron con Unsloth en una GPU Kaggle T4 a partir de datos generados por el propio proyecto, sin datasets de terceros.

La relevancia del proyecto radica en su enfoque de adaptadores módicos intercambiables para `llama.cpp`: el usuario carga un único adaptador sobre el modelo base cuantizado (Q4_K_M) y ejecuta en hardware de consumidor, como una RTX 3050 de 6 GB. Los adaptadores no se apilan, lo que simplifica el despliegue local de flujos de agente y tool-calling en entornos Windows con `llama-server`. El tamaño del repositorio es de 0,3 GB y su licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (r=16, alpha=32) sobre transformer Qwen2.5-Coder-7B-Instruct |
| Parametros totales | no disponible (tamaño de pesos sin verificar); repo de 0,3 GB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 en `agent.gguf`; 1024 en `tools.gguf` |
| Tipos de cuantizacion | GGUF para los adaptadores; base de referencia Q4_K_M |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Biblioteca | llama.cpp (probado con b13171 en Windows) |
| Modelo base | Qwen/Qwen2.5-Coder-7B-Instruct |

## Arquitectura y entrenamiento
Los adaptadores son LoRA con rango r=16 y alpha=32 entrenados desde cero con Unsloth sobre una Kaggle T4 y convertidos para su uso con `llama.cpp`. `agent.gguf` se entrenó con 1413 filas (865 de agente: 720 trayectorias, 137 de handoff en colmena y 8 de replay; 148 de herramientas; 400 de corrección de errores) durante 4 épocas con etiquetas explícitas y contexto de 4096. `tools.gguf` se entrenó con 156 filas (148 de herramientas y 8 de replay) durante 12 épocas, ajustando también las filas de embeddings y lm_head de la etiqueta `<tool_call>`. Todos los datos fueron generados por el proyecto mediante scripts propios (`gen_agent.py`, `gen_tools.py`, `gen_bugfix.py`, `gen_replay.py`), usando los 7 esquemas exactos de herramientas de OpenCode v2 en formato JSON y renderizados ChatML verificados con `llama-server`.

La innovación técnica principal es la arquitectura de adaptadores intercambiables: se carga un único adaptador a la vez sobre el modelo base, con un bucle de agente multi-paso que va de lectura a edición, test y finalización con la etiqueta `DONE`, más un mecanismo de handoff `agent -> tools`. Las clases de error y el texto de instrucciones de evaluación se mantuvieron aparte del entrenamiento.

## Capacidades
- Generación de código en el dominio de Qwen2.5-Coder-7B-Instruct, base del adaptador.
- Agent workforce multi-paso: bucle read -> edit -> test -> `DONE` con `agent.gguf`.
- Formateo de llamadas a herramientas: emisión de envoltorios `<tool_call>` con JSON compatible con OpenCode v2 mediante `tools.gguf`.
- Integración de handoff entre agente y herramientas.
- Corrección de errores en código, incluida en el entrenamiento de `agent.gguf`.
- Ejecución local en llama.cpp con GPU de consumo.
- No se declaran capacidades multimodales, de audio ni de contexto largo adicional más allá de los límites indicados.

## Casos de uso
- Agente de edición de código en escritorio: con `agent.gguf` y `llama-server`, el modelo ejecuta un bucle de lectura, edición y ejecución de tests hasta emitir `DONE`, adecuado para tareas de refactorización acotadas en una RTX 3050 de 6 GB.
- Orquestación de herramientas en IDE local: con `tools.gguf`, integrar más de 7 esquemas de OpenCode v2 para que el modelo emita llamadas JSON válidas en un entorno de programación asistida.
- Corrección automática de errores: usar las filas de bug-fix de `agent.gguf` como base para pipelines que propongan parches y validen con tests antes de finalizar.
- Despliegue de agentes en CI/CD: cargar el adaptador `agent.gguf` en un `llama-server` y exponerlo como servicio de revisión de código en entornos Windows o Linux.
- Colmena de agentes: usar el handoff `agent -> tools` para que un agente principal delegue la generación de llamadas a un conocimiento especializado en formato de tool-calling.
- Evaluación local de capacidades de agente: reproducir las suites de evaluación `agent` (13/16) y `tools` (16/21) con `llama-server` para validar regresiones antes de cambiar el adaptador.
- Formateo de funciones en aplicaciones de escritorio: con contexto de 1024, `tools.gguf` sirve para tareas de una sola llamada o conversaciones cortas donde la salida debe ceñirse estrictamente a JSON de herramienta.

## Benchmarks y rendimiento
| Adaptador | Suite | Resultado | Base |
|---|---|---|---|
| agent.gguf | held-out `agent` | 13/16 | 0/16 |
| agent.gguf | `generic` | 18/20 | 18/20 |
| tools.gguf | held-out `tools` | 16/21 | 0/21 |
| tools.gguf | `generic` | 18/20 | 18/20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son evaluaciones internas descritas en la model card.

## Requisitos de hardware
- Tamaño del repositorio de adaptadores: 0,3 GB. La VRAM total depende del modelo base Qwen2.5-Coder-7B-Instruct cuantizado en Q4_K_M, referencia de la model card; no se especifica el peso exacto del base en la información disponible.
- GPU de referencia: RTX 3050 6 GB en Windows, según la model card.
- Caben en GPU de consumo con 6 GB o más, incluyendo RTX 3050, 3060, 4060; GPU más grandes como A100 o H100 no están validadas en la documentación pero son compatibles con `llama.cpp`.
- Despliegue con `llama-server` de llama.cpp (probado con b13171). Se indica usar `-ngl 99 -c 4096 -fa on -ctk q8_0 -ctv q8_0 --lora agent.gguf`, sin `-sp` y sin cargar dos `--lora` a la vez.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Adaptador/GGUF | Notas |
|---|---|---|---|---|---|
| modular-local-ai-adapters (agent.gguf) | base 7B + LoRA | 4096 | Apache-2.0 | sí | Enfoque agente multi-paso, eval interna 13/16 |
| modular-local-ai-adapters (tools.gguf) | base 7B + LoRA | 1024 | Apache-2.0 | sí | Enfoque tool-calling OpenCode, eval 16/21 |
| Qwen2.5-Coder-7B-Instruct | 7B | no especificado en la información | Apache-2.0 | base | Modelo de referencia sin adaptadores |
| Otros adaptadores GGUF para Qwen2.5-Coder | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Los adaptadores no deben apilarse: solo se carga un único `--lora` a la vez.
- Contexto reducido en `tools.gguf` (1024 tokens) frente a `agent.gguf` (4096), lo que limita tareas de herramientas con conversaciones largas.
- Dependencia estricta de la versión de `llama.cpp` (probado con b13171) y del formato exacto de los esquemas OpenCode v2 y ChatML.
- El repositorio fuente (`https://github.com/Abby1591/modular-local-ai`) es privado, lo que limita la reproducibilidad de los scripts de generación de datos.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación más allá de las evaluaciones internas.
- Las evaluaciones mostradas son internas y con clases de error y texto de evaluación apartados del entrenamiento; no equivalen a benchmarks públicos.
- Licencia Apache-2.0 heredada del modelo base; no se declaran restricciones comerciales adicionales, pero debe revisarse el cumplimiento de la licencia del base y de los esquemas de herramientas usados.

## Enlaces
- Hugging Face: https://huggingface.co/Abby1591/modular-local-ai-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio fuente (privado): https://github.com/Abby1591/modular-local-ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
