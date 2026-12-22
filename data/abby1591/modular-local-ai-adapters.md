# Abby1591/modular-local-ai-adapters

## Resumen

`Abby1591/modular-local-ai-adapters` es un repositorio de adaptadores LoRA en formato GGUF para el modelo base Qwen/Qwen2.5-Coder-7B-Instruct (Apache-2.0), desarrollado por Abby1591. No es un modelo independiente, sino un conjunto de dos adaptadores (`agent.gguf` y `tools.gguf`) entrenados desde cero con Unsloth sobre una GPU Kaggle T4 y convertidos para su uso con `llama.cpp`, con pruebas realizadas en Windows sobre una RTX 3050 de 6 GB con el base cuantizado en Q4_K_M.

El objetivo es dotar a un modelo de código de 7B de capacidades de agente y de formateo de llamadas a herramientas que el base no tiene de serie: el adaptador `agent.gguf` implementa un bucle multi-paso de lectura, edición, prueba y finalización con los 7 esquemas nativos de herramientas de OpenCode, mientras que `tools.gguf` se centra únicamente en emitir envoltorios `<tool_call>` con el formato JSON de OpenCode v2. Ambos adaptadores se intercambian, nunca se apilan: debe cargarse exactamente uno a la vez.

Es relevante porque demuestra un flujo completo de ajuste fino local de bajo coste (LoRA r=16, alpha=32, datos autogenerados) que convierte un modelo de código estándar en un agente funcional ejecutable en GPUs de consumo, con métricas de evaluación publicadas sobre conjuntos reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen2.5-Coder-7B-Instruct (adaptador GGUF) |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 (`agent.gguf`), 1024 (`tools.gguf`) |
| Tipos de cuantizacion | GGUF (adaptadores LoRA); base probado en Q4_K_M |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptadores LoRA para `llama.cpp`) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 16 y alpha 32 con etiquetas explícitas, entrenados con Unsloth sobre una GPU Kaggle T4 y convertidos a GGUF para `llama.cpp` (probado con la build b13171). El adaptador `agent.gguf` se entrenó con 605 filas de trayectorias de agente más 8 filas de replay, durante 6 épocas y con contexto de 4096; las clases de errores de evaluación y la redacción de instrucciones quedaron reservadas fuera del entrenamiento. El adaptador `tools.gguf` se entrenó con 148 filas de herramientas más 8 filas de replay, durante 12 épocas, con contexto de 1024, y en él se entrenaron también las filas de embeddings y `lm_head` de la etiqueta `<tool_call>`.

Todos los datos de entrenamiento fueron autogenerados por el propio proyecto (`data/gen_agent.py`, `data/gen_tools.py`, `data/gen_replay.py`), sin datasets de terceros. Los esquemas de herramientas son los 7 esquemas exactos de OpenCode (`data/opencode_tools.json`) y las filas se verificaron como renderizados ChatML token-exactos frente a `llama-server`. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto y código sobre el modelo base Qwen2.5-Coder-7B-Instruct.
- Bucle de agente multi-paso: lectura, edición, prueba y finalización con la etiqueta `DONE` (`agent.gguf`).
- Llamada a herramientas con los 7 esquemas nativos de OpenCode.
- Formateo de llamadas a herramientas mediante envoltorios `<tool_call>` en JSON de OpenCode v2 (`tools.gguf`).
- Razonamiento multi-paso orientado a tareas de edición de código y ejecución de pruebas.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Agente de edición de código local: cargando `agent.gguf` con `llama-server` sobre el base Q4_K_M, el modelo ejecuta un bucle leer-editar-probar hasta emitir `DONE`, adecuado para tareas acotadas de refactorización o corrección de errores en un repositorio local.
- Integración con OpenCode: el adaptador emite exactamente los 7 esquemas de herramientas de OpenCode, por lo que puede conectarse a ese entorno sin reentrenar el formato de llamadas.
- Automatización de pruebas y corrección de errores: el bucle multi-paso permite que el modelo lea el fallo de un test, edite el archivo y vuelva a probar, con contexto de 4096 tokens suficiente para archivos y salidas de test moderados.
- Despliegue en estación de trabajo con GPU de consumo: probado en RTX 3050 de 6 GB con Q4_K_M, sirve para prototipos de agentes en equipos sin GPU de datacenter.
- Formateo de llamadas a herramientas en pipelines propios: `tools.gguf` con contexto de 1024 y 16/21 en el conjunto reservado de herramientas puede usarse como capa de formateo cuando solo se necesita emitir JSON de herramientas válido.
- Evaluación comparativa de adaptadores: el repositorio publica métricas sobre conjuntos reservados (`agent` 10/16 frente a 0/16 del base; `tools` 16/21 frente a 0/21 del base), útil como referencia para experimentos de ajuste fino local.

## Benchmarks y rendimiento

| Adaptador | Conjunto | Resultado adaptador | Base |
|---|---|---|---|
| `agent.gguf` | `agent` (reservado) | 10/16 | 0/16 |
| `agent.gguf` | `generic` (reservado) | 18/20 | 18/20 |
| `tools.gguf` | `tools` (reservado) | 16/21 | 0/21 |
| `tools.gguf` | `generic` (reservado) | 18/20 | 18/20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor probó el base Q4_K_M con `agent.gguf` en una RTX 3050 de 6 GB.
- GPU recomendadas: RTX 3050 6 GB (probada); el base de 7B en Q4_K_M cabe en GPUs de consumo con 6 GB o más.
- Cabe en GPU de consumo: sí, al menos en RTX 3050 de 6 GB según la prueba del autor.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--lora`), build b13171 probada en Windows.
- Latencia y throughput: no disponibles.
- Nota de despliegue: no pasar `-sp` y no pasar dos archivos `--lora` a la vez; los adaptadores se intercambian, nunca se apilan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Abby1591/modular-local-ai-adapters` | LoRA sobre 7B | 4096 / 1024 | 10/16 agent, 16/21 tools (reservados) | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible en esta ficha | 0/16 agent, 0/21 tools (reservados) | Apache-2.0 | Hugging Face |
| Otros adaptadores LoRA para Qwen2.5-Coder-7B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre alternativas comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Los adaptadores se intercambian y nunca se apilan: cargar dos `--lora` a la vez no está soportado.
- El contexto de `tools.gguf` está limitado a 1024 tokens; `agent.gguf` a 4096.
- El rendimiento en el conjunto `generic` no mejora respecto al base (18/20 en ambos), lo que sugiere que el ajuste está especializado en agente y herramientas y puede degradar otras tareas si se usa fuera de ese dominio.
- El adaptador `agent.gguf` solo acierta 10/16 en su conjunto reservado: no es fiable para tareas de agente complejas o fuera de distribución.
- Los datos de entrenamiento son autogenerados y de volumen reducido (605 + 8 filas y 148 + 8 filas), con riesgo de sobreajuste al formato de OpenCode.
- Riesgo de alucinación en llamadas a herramientas y ediciones de código: no se documentan salvaguardas.
- Idiomas soportados no disponibles; el entrenamiento se realizó con renderizados ChatML en inglés según los ejemplos.
- El repositorio fuente (`https://github.com/Abby1591/modular-local-ai`) es privado, lo que limita la reproducibilidad.
- Licencia Apache-2.0 heredada del base; verificar obligaciones de atribución en uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Abby1591/modular-local-ai-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio fuente (privado): https://github.com/Abby1591/modular-local-ai
