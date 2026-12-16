# blackboxai-org/BLACKBOX-Tool-2B

## Resumen

BLACKBOX Tool 2B es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-2B orientado especificamente a la llamada de herramientas (tool calling) y function calling. Lo desarrolla blackboxai-org y se distribuye bajo licencia Apache 2.0. El modelo parte de la arquitectura Qwen3.5-2B (pipeline image-text-to-text, tag `qwen3_5`) y se ha entrenado sobre el dataset Team-ACE/ToolACE para mejorar la precision en tareas de invocacion de funciones evaluadas con el benchmark BFCL V4.

La propuesta de valor es concreta: segun la model card, el modelo reduce los errores en tareas single-turn Non-Live de BFCL V4 en un 59,7% respecto al modelo base, pasando de 66,42% a 86,47% de precision en 133 tareas (+20,05 puntos). En una muestra completa de 400 tareas held-out en 14 categorias de BFCL V4, alcanza 66,25% frente al 60,08% del base (+6,17 puntos).

Es relevante ahora porque demuestra que un ajuste fino ligero (LoRA de rango 16, 616 pasos, ~23 minutos en una sola NVIDIA A100) sobre un modelo de 2.274 millones de parametros puede mejorar de forma medible las capacidades de tool calling de un modelo pequeno, haciendolo util para despliegues en produccion con requisitos de VRAM reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B, tag `qwen3_5`) |
| Parametros totales | 2.274.069.824 (~2,27 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen3.5-2B, un transformer de aproximadamente 2,27 mil millones de parametros con pipeline declarado `image-text-to-text` y tag `qwen3_5`. No se detallan en la informacion disponible innovaciones arquitectonicas propias del finetune; el cambio respecto al base es exclusivamente de ajuste de pesos.

El entrenamiento consistio en un LoRA de rango 16 durante 616 pasos con tasa de aprendizaje constante de `2e-5`, seguido de la fusion del adaptador en los pesos base. Se utilizo el dataset Team-ACE/ToolACE: de 4.750 conversaciones se filtraron solapamientos con el benchmark y se entrenaron 2.464 conversaciones que contienen 4.894 respuestas del asistente. El proceso completo duro aproximadamente 23 minutos en una NVIDIA A100. No se menciona RLHF ni DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling directo, con soporte para multiples llamadas a herramientas en una sola respuesta (por ejemplo, dos llamadas paralelas para consultar el clima en dos ciudades).
- Razonamiento multi-paso orientado a agentes, evaluado en categorias BFCL V4.
- Capacidad de elegir entre varias herramientas y construir argumentos correctos (tarea Non-Live Multiple).
- Generacion de llamadas a funciones Python (tarea Simple Python).
- Capacidad de modo thinking deshabilitado, que segun la model card produce las llamadas a herramientas directamente.
- Soporte de etiquetas think (segun la referencia a "thinking disabled" en la model card).

## Casos de uso

- Atencion al cliente automatizada con agentes: el modelo puede emitir multiples llamadas a herramientas en una misma respuesta, lo que permite consultar sistemas internos en paralelo (por ejemplo, estado de pedido y saldo) dentro de un flujo conversacional.
- Orquestacion de APIs en pipelines de agentes: con un 86,47% de precision en tareas single-turn Non-Live de BFCL V4, es adecuado como capa de seleccion de herramientas en agentes que deciden que endpoint invocar.
- Generacion de llamadas a funciones Python: con 95,24% de precision en la tarea Simple Python, puede integrarse en asistentes de codigo que generan invocaciones a funciones con argumentos correctos.
- Enrutamiento de herramientas en sistemas multi-tool: con 95,00% de precision en la tarea de eleccion entre herramientas, sirve para decidir que herramienta usar cuando hay varias disponibles.
- Despliegue en entornos con VRAM limitada: al ser un modelo de 2,27 B en BF16 (~4,6 GB de repo), puede ejecutarse en GPUs de consumo para tareas de tool calling en produccion.
- Prototipado rapido de agentes: el coste de entrenamiento bajo (23 minutos en una A100) y la licencia Apache 2.0 facilitan reproducir y adaptar el ajuste a dominios propios.
- Evaluacion y benchmarking de tool calling: util como referencia para comparar recetas de finetune sobre Qwen3.5-2B en BFCL V4.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con el evaluador de BFCL de Berkeley, con thinking deshabilitado y comparando una ejecucion de Tool 2B frente a la media de tres ejecuciones de Qwen3.5-2B:

| Muestra BFCL V4 | Tareas | Qwen3.5-2B | BLACKBOX Tool 2B | Ganancia |
|---|---:|---:|---:|---:|
| Non-Live single-turn | 133 | 66,42% | 86,47% | +20,05 pts |
| All single-turn | 310 | 71,72% | 80,32% | +8,60 pts |
| Full held-out sample | 400 | 60,08% | 66,25% | +6,17 pts |

| Tarea especifica | Tareas | Qwen3.5-2B | BLACKBOX Tool 2B |
|---|---:|---:|---:|
| Simple Python | 42 | 73,81% | 95,24% |
| Non-Live Multiple | 20 | 70,00% | 95,00% |

En la muestra completa de 400 tareas held-out en 14 categorias, Tool 2B resolvio 265 tareas; en single-turn resolvio 249 de 310, reduciendo errores un 30,4%. En Simple Python y Non-Live Multiple mantuvo las 45 respuestas correctas del base y corrigio 14 de sus 17 errores. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,6 GB solo de pesos, mas overhead de activaciones y contexto; en la practica se recomienda al menos 6-8 GB de VRAM en BF16.
- GPU recomendadas: NVIDIA A100 (usada para el entrenamiento), H100, o GPUs de consumo con suficiente VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 (por ejemplo RTX 3070/4060 Ti o superiores); en cuantizacion de 4 bits cabria en GPUs de 4-6 GB, aunque los tipos de cuantizacion publicados no estan disponibles.
- Opciones de despliegue: Transformers (libreria declarada), con PyTorch 2.10 y Transformers 5.3 segun el ejemplo de la model card; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL V4 Non-Live single-turn | BFCL V4 full held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BLACKBOX Tool 2B | 2,27 B | no disponible | 86,47% | 66,25% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2,27 B | no disponible | 66,42% | 60,08% | Apache 2.0 | Hugging Face |
| Alternativas de tool calling de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos en la informacion disponible es frente al modelo base Qwen3.5-2B, del que deriva.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse solo en ingles y sobre ToolACE, el comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; en tool calling, el riesgo se traduce en llamadas a herramientas inexistentes o argumentos incorrectos, especialmente fuera de las categorias evaluadas.
- Limitaciones de contexto o idioma: el modelo declara unicamente ingles (`language: [en]`); la longitud de contexto no esta disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio incluye la licencia de Qwen; conviene revisar los terminos de la licencia de Qwen3.5-2B ademas de la Apache 2.0.
- Caveats para produccion: los resultados de BFCL se obtuvieron con thinking deshabilitado y con llamada directa a herramientas; el rendimiento con thinking activado u otros formatos de prompt no esta documentado. El modelo tiene muy pocas descargas (84) y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es escasa.
- El modelo se publico el 2026-12-13; los datos de benchmarks corresponden a la model card del autor y no se han verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blackboxai-org/BLACKBOX-Tool-2B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset Team-ACE/ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Blog de la receta de tool calling de BLACKBOX: https://www.blackbox.ai/blog/autotune-agentic-fine-tuning
- Leaderboard BFCL (Berkeley): https://gorilla.cs.berkeley.edu/leaderboard.html
- Licencia en el repositorio: https://huggingface.co/blackboxai-org/BLACKBOX-Tool-2B/blob/main/LICENSE
