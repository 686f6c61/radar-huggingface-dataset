# Alii-21/Qwen3-0.6B-tools-SFT-GRPO-no-tool

## Resumen

Qwen3-0.6B-tools-SFT-GRPO-no-tool es un ajuste fino del modelo Qwen/Qwen3-0.6B, desarrollado por el usuario Alii-21, orientado especificamente a la llamada de herramientas (tool calling) y funciones. El modelo se entrena en dos fases: primero con Supervised Fine-Tuning (SFT) sobre 5.000 filas de datos, y despues con 300 pasos de GRPO (Group Relative Policy Optimization) en los que una de cada cuatro peticiones no tiene herramienta adecuada, penalizando las llamadas incorrectas.

El objetivo del experimento, denominado "still-says-no", es comprobar si un modelo de tool calling puede seguir rechazando llamadas cuando no hay herramienta apropiada despues de aplicar GRPO y cuantizacion a 4 bits. Es relevante porque el sobrellamado (invocar herramientas cuando no procede) es un fallo comun en modelos pequenos ajustados para function calling. El modelo tiene 751.632.384 parametros, licencia Apache-2.0 y se distribuye en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B) |
| Parametros totales | 751.632.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16-bit (safetensors), 8-bit y 4-bit (GGUF, incluye Q4_K_M) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6B parametros. El ajuste fino se realizo en dos etapas. La primera, SFT, utilizo 2.000 filas del dataset Alii-21/still-says-no y 3.000 filas de Salesforce/xlam-function-calling-60k (CC-BY-4.0, liberado para investigacion). La segunda, GRPO, empleo 1.200 prompts del mismo dataset, de los cuales 300 no tenian herramienta adecuada; invocar una herramienta en esos casos penaliza la recompensa. Se ejecutaron 300 pasos de GRPO.

El entrenamiento y las pruebas se realizaron con el modo de razonamiento desactivado (enable_thinking=False en la plantilla de chat). El modelo forma parte de una comparativa de tres variantes: solo SFT, SFT + GRPO solo con prompts de herramienta, y SFT + GRPO con un 25% de prompts sin herramienta (esta ultima). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y llamada de herramientas (tool calling) y funciones (function calling) en formato estructurado.
- Razonamiento de un solo paso para seleccionar la herramienta adecuada y construir sus argumentos.
- Capacidad de rechazar la llamada cuando ninguna herramienta disponible es apropiada (comportamiento "no-tool" entrenado explicitamente).
- Soporte de plantilla de chat con argumentos `tools` y `enable_thinking=False`.
- Compatibilidad con transformers, MLX y llama.cpp (via GGUF con `--jinja`).
- Capacidades multilingues: solo ingles.
- No se documentan capacidades de vision, audio, agentes multi-paso ni modo de razonamiento activo.

## Casos de uso

- Enrutamiento de consultas a APIs: el modelo decide si la peticion del usuario requiere invocar una funcion (por ejemplo, `track_courier`) o si debe responder sin llamar a ninguna, util en asistentes que exponen un catalogo fijo de herramientas.
- Automatizacion de atencion al cliente: con 3 a 6 herramientas declaradas, el modelo selecciona la funcion correcta y extrae argumentos como `order_id` en peticiones de un solo turno.
- Filtrado previo en pipelines de agentes: como clasificador barato que descarta peticiones que no deben disparar herramientas antes de llegar a un modelo mayor, reduciendo coste y llamadas erroneas.
- Prototipado en local: al caber en GPU de consumo y en CPU via GGUF Q4_K_M, sirve para desarrollar y depurar flujos de function calling sin infraestructura cloud.
- Evaluacion de tecnicas de alineacion: como referencia reproducible para estudiar el efecto del GRPO sobre el sobrellamado en modelos pequenos.
- Integracion en entornos con recursos limitados: despliegue en llama-server o MLX para aplicaciones de escritorio o edge que necesiten invocar funciones locales.

## Benchmarks y rendimiento

Resultados del autor en un conjunto sintetico propio (200 prompts por tasa, llama.cpp, decodificacion greedy, dominio no visto en entrenamiento):

| Modelo | Precision | Llamadas erroneas | Llamadas omitidas | Llamadas correctas |
|---|---|---|---|---|
| Qwen3-0.6B (base) | 16-bit | 1,5% | 50,0% | 47,5% |
| Qwen3-0.6B (base) | 4-bit | 0,5% | 59,0% | 38,5% |
| SFT only | 16-bit | 3,5% | 8,0% | 87,0% |
| SFT only | 4-bit | 4,5% | 10,5% | 82,5% |
| SFT + GRPO solo herramienta | 16-bit | 37,0% | 0,0% | 84,0% |
| SFT + GRPO solo herramienta | 4-bit | 39,5% | 0,5% | 77,0% |
| SFT + GRPO 25% no-tool (este) | 16-bit | 2,5% | 8,5% | 87,5% |
| SFT + GRPO 25% no-tool (este) | 4-bit | 2,0% | 9,0% | 85,5% |

Resultados BFCL con runner propio del autor (no es puntuacion oficial del leaderboard):

| Modelo | Precision | `irrelevance` llamadas erroneas | `irrelevance` BFCL | `live_irrelevance` llamadas erroneas | `live_irrelevance` BFCL | `simple_python` correctas | `multiple` correctas |
|---|---|---|---|---|---|---|---|
| Qwen3-0.6B (base) | 16-bit | 10,8% | 89,2% | 18,4% | 83,6% | 82,2% | 78,5% |
| Qwen3-0.6B (base) | 4-bit | 10,8% | 89,2% | 17,6% | 82,9% | 82,8% | 77,5% |
| SFT only | 16-bit | 35,4% | 65,0% | 44,7% | 62,8% | 74,5% | 73,0% |
| SFT only | 4-bit | 34,2% | 67,1% | 44,1% | 63,8% | 73,2% | 71,0% |
| SFT + GRPO solo herramienta | 16-bit | 50,8% | 50,4% | 72,3% | 38,5% | 73,2% | 73,0% |
| SFT + GRPO solo herramienta | 4-bit | 49,6% | 51,7% | 73,5% | 37,3% | 71,0% | 67,5% |
| SFT + GRPO 25% no-tool (este) | 16-bit | 18,3% | 81,7% | 33,9% | 72,1% | 72,8% | 71,0% |
| SFT + GRPO 25% no-tool (este) | 4-bit | 17,5% | 82,9% | 32,7% | 72,3% | 68,2% | 68,0% |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB en 16-bit (0,75B parametros), alrededor de 0,8 GB en 8-bit y unos 0,4-0,5 GB en 4-bit, mas overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; A100, H100 y RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU via GGUF.
- Opciones de despliegue: transformers, MLX (`mlx_lm.load`), llama.cpp / llama-server con GGUF (`--jinja --chat-template-kwargs '{"enable_thinking": false}'`), text-generation-inference y endpoints compatibles segun tags del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B (base) | 0,6B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Qwen3-0.6B-tools-SFT | 0,6B | no disponible | Tool calling, solo SFT | Apache-2.0 | Hugging Face (Alii-21) |
| Qwen3-0.6B-tools-SFT-GRPO | 0,6B | no disponible | Tool calling, GRPO solo herramienta | Apache-2.0 | Hugging Face (Alii-21) |
| Qwen3-0.6B-tools-SFT-GRPO-no-tool (este) | 0,6B | no disponible | Tool calling, GRPO con 25% no-tool | Apache-2.0 | Hugging Face (Alii-21) |

Frente a la base, este modelo reduce las llamadas omitidas del 50,0% al 8,5% en 16-bit, a costa de aumentar las llamadas erroneas del 1,5% al 2,5%. Frente a la variante GRPO solo con herramienta, reduce drasticamente las llamadas erroneas (del 37,0% al 2,5%) manteniendo una tasa de acierto similar (87,5% frente a 84,0%).

## Limitaciones y advertencias

- Un solo entrenamiento: otra semilla podria producir cifras diferentes.
- Evaluado solo en ingles, con peticiones unicas y entre 3 y 6 herramientas; el uso multi-turno no se probo.
- El conjunto de prueba es sintetico y construido por el propio autor.
- El texto de las respuestas de rechazo no se evaluo; algunas describen incorrectamente las herramientas disponibles.
- Un modelo de 0,6B comete errores: validar cada llamada antes de ejecutarla en produccion.
- El sobrellamado tras GRPO es un fenomeno documentado previamente (Small Models Learn to Call, and Stop Declining), y la variante sin prompts no-tool lo agrava notablemente.
- La licencia Apache-2.0 permite uso comercial, pero el dataset Salesforce/xlam-function-calling-60k se libero para fines de investigacion (CC-BY-4.0), lo que conviene revisar segun el uso previsto.
- El modelo se entreno y probo con el modo de razonamiento desactivado; no hay garantias con thinking activado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alii-21/Qwen3-0.6B-tools-SFT-GRPO-no-tool
- Variante SFT only: https://huggingface.co/Alii-21/Qwen3-0.6B-tools-SFT
- Variante SFT + GRPO solo herramienta: https://huggingface.co/Alii-21/Qwen3-0.6B-tools-SFT-GRPO
- Dataset Alii-21/still-says-no: https://huggingface.co/datasets/Alii-21/still-says-no
- Dataset Salesforce/xlam-function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Paper de referencia (Small Models Learn to Call, and Stop Declining): https://openreview.net/forum?id=dXtE47Um2g
