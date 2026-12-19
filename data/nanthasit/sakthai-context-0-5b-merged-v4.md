# Nanthasit/sakthai-context-0.5b-merged-v4

## Resumen

SakThai Context 0.5B Merged v4 es un checkpoint fusionado en `bfloat16` derivado de Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario Nanthasit (House of Sak) y afinado sobre el dataset Nanthasit/sakthai-combined-v13. Su objetivo concreto es el function calling y tool use en tailandés e inglés, cubriendo turnos simples, multi-turno, llamadas paralelas y detección de irrelevancia (cuándo no debe invocarse ninguna herramienta). Es una versión de corrección de la regresión introducida en v3, que había caído a un 60,8 % de selección global frente al 91,4 % de la línea base.

El modelo tiene 494.032.768 parámetros (aproximadamente 0,5B), un tamaño de repositorio de 2,0 GB y una arquitectura Qwen2 estándar tipo transformer decoder-only. Se distribuye con licencia Apache 2.0 en formato safetensors y es compatible con text-generation-inference y endpoints de Hugging Face. Su relevancia actual radica en que demuestra que un modelo de 0,5B puede alcanzar un 93,6 % de precisión en selección de herramientas en un benchmark propio de 500 filas, lo que lo hace apto para despliegues en el borde (edge) con recursos muy limitados.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; los resultados de benchmark son declarados por el propio autor y no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), checkpoint fusionado en bfloat16 |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó MAX_LEN=1536) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Dataset de entrenamiento | Nanthasit/sakthai-combined-v13 |
| Benchmark | Nanthasit/sakthai-bench-v2 (500 filas, split test) |
| Libreria | transformers |
| Tamano del repo | 2,0 GB |
| Descargas / likes | 314 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros, y se afina mediante LoRA con rango reducido (rsLoRA, r=16, alpha=32) aplicado a todas las proyecciones de atención y MLP, seguido de fusión de los adaptadores en un checkpoint bfloat16. El entrenamiento se realizó con TRL usando `completion_only_loss=True` (enmascaramiento de pérdida solo en turnos del asistente), empaquetado BFD y `MAX_LEN=1536`, con un sobremuestreo de llamadas paralelas de factor 3 (`PARALLEL_OVERSAMPLE=3`).

El dataset de entrenamiento, Nanthasit/sakthai-combined-v13, contiene 6.237 conversaciones; tras excluir 158 huellas exactas de sakthai-bench-v2 y 302 filas de herramientas reservadas (`web_search`, `get_news_headlines`), quedaron 5.777 conversaciones limpias que generaron 11.087 pares de turno de asistente. Se entrenaron 2 épocas: la primera en una GPU L4 con bfloat16 y lr=2e-4, y la segunda como continuación con warm start a lr=1e-4, sin eventos NaN. La innovación técnica destacable es la paridad total con el formato ChatML de `sakthai_render.py`: las etiquetas `<tools>...</tools>` y `<tool_call>...</tool_call>` usadas en entrenamiento coinciden exactamente con las de inferencia (`eval_bench.py`), con argumentos JSON tipados como objetos y sin cadenas doblemente codificadas.

## Capacidades

- Generación de texto conversacional en tailandés e inglés.
- Function calling y tool use en modo single-turn, multi-turn y llamadas paralelas.
- Detección de irrelevancia: decide correctamente cuándo no debe invocar ninguna herramienta (100 % en la métrica "No Tools" del benchmark del autor).
- Manejo de herramientas no vistas durante el entrenamiento (held-out tools: 90,2 % de selección).
- Razonamiento multi-paso implícito en conversaciones multi-turno (95,7 % de selección en el slice multi-turno).
- Formato estructurado de llamadas mediante etiquetas ChatML `<tools>`/`<tool_call>` con argumentos JSON.
- Compatible con text-generation-inference y endpoints de Hugging Face.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente de atención al cliente en tailandés: el modelo gestiona conversaciones multi-turno (95,7 % de selección en el slice multi-turno) e invoca herramientas como consulta de pedidos o estado de cuenta, con detección de irrelevancia para no lanzar llamadas innecesarias.
- Agente de borde (edge) en dispositivos con poca memoria: con 494M parámetros y pesos bfloat16 de ~1 GB, cabe en GPUs consumer de gama baja y en dispositivos embebidos con 4-8 GB de RAM, ejecutando function calling local sin depender de la nube.
- Orquestación de herramientas en pipelines internos: la tasa de selección del 93,6 % y el 90,2 % en herramientas held-out permiten usarlo como router que decide qué API invocar a partir de la consulta del usuario.
- Llamadas paralelas en flujos de datos: con un 92,7 % de selección en el slice paralelo, puede emitir varias invocaciones simultáneas (por ejemplo, consultar clima y noticias a la vez) en un solo turno.
- Filtrado de consultas fuera de dominio: el 100 % en "No Tools" lo hace adecuado como primera capa que descarta peticiones que no requieren herramienta antes de pasar a un modelo mayor.
- Prototipado de asistentes bilingües tailandés-inglés: sirve como base ligera para experimentar con tool calling en ambos idiomas antes de escalar a modelos de mayor tamaño.
- Evaluación comparativa interna: al publicarse junto al benchmark sakthai-bench-v2 y al leaderboard SakThai, permite reproducir y comparar variantes (v5, 3b-v1) en un entorno controlado.

## Benchmarks y rendimiento

Resultados declarados por el autor en Nanthasit/sakthai-bench-v2 (split test, 500 filas, métrica multiset-selection-v2). No están verificados de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| Overall Selection (multiset-selection-v2) | 93,6 % |
| Overall Strict (name + arguments) | 45,7 % |
| Held-Out Tools Selection (n=41) | 90,2 % (37/41) |
| Parallel Selection | 92,7 % |
| Parallel Arguments | 61,3 % |

Comparación con versiones previas de la misma familia, según la model card:

| Modelo | Overall Sel | Overall Strict / Args | Simple (Sel / Args) | Parallel (Sel / Args) | Irrel (Tools / No Tools) | Held-Out (n=41) | Degen |
|---|---:|---:|---:|---:|---:|---:|---:|
| sakthai-context-0.5b-merged-v4 (este) | 93,6 % | 45,7 % | 93,3 % / 30,0 % | 92,7 % / 61,3 % | 92,7 % / 100,0 % | 90,2 % (37/41) | 0 |
| sakthai-context-0.5b-merged (baseline) | 91,4 % | 45,7 % | 93,3 % / 38,0 % | 84,7 % / 53,3 % | 93,3 % / 100,0 % | 90,2 % (37/41) | 0 |
| sakthai-context-0.5b-merged-v3 (superado) | 60,8 % | 14,7 % | 39,3 % / 14,7 % | 40,7 % / 14,7 % | 89,3 % / 100,0 % | 51,2 % (21/41) | 0 |

Desglose por tipo de conversación: single-turn 92,6 % (311/336), multi-turn 95,7 % (157/164), In-v1 91,5 % (215/235). Reducción de errores frente a la línea base 0.5b-merged: `wrong_value` de 17 a 6 (−65 %), `extra_key` de 12 a 6 (−50 %), `missing_call` de 35 a 25 (−29 %), `missing_key` de 12 a 10.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB para los pesos (494M parámetros × 2 bytes) más overhead de activaciones y KV cache; en la práctica, entre 1,5 y 2,5 GB según longitud de contexto y batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó en una NVIDIA L4. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas de capacidad.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna con 4 GB o más de VRAM, y en CPU con suficiente RAM.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference y endpoints de Hugging Face (etiquetados como compatibles). No se publican pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión previa no oficial.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Merged v4 | 494M | no disponible | Function calling th/en | Apache 2.0 | Hugging Face (314 descargas) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible en la informacion | Instrucciones generales | Apache 2.0 | Hugging Face |
| sakthai-context-0.5b-merged (baseline) | 0,5B | no disponible | Function calling th/en | Apache 2.0 | Hugging Face |
| sakthai-context-0.5b-merged-v3 | 0,5B | no disponible | Function calling th/en | Apache 2.0 | Hugging Face (superado) |

Frente a la línea base 0.5b-merged, v4 mejora la selección global de 91,4 % a 93,6 % y la selección paralela de 84,7 % a 92,7 %, a costa de un ligero descenso en argumentos simples (38,0 % a 30,0 %). Frente a v3, la mejora es sustancial (60,8 % a 93,6 % en selección global). No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmark son declarados por el autor y figuran como no verificados; el benchmark es propio (sakthai-bench-v2), por lo que puede estar sesgado hacia el dominio de entrenamiento.
- La precisión estricta (nombre + argumentos) es solo del 45,7 %, y la de argumentos en llamadas paralelas del 61,3 %: la selección de herramienta es fiable, pero los argumentos generados requieren validación en producción.
- Los argumentos simples caen del 38,0 % (línea base) al 30,0 % (v4), lo que indica una regresión relativa en ese subconjunto.
- La longitud de contexto no está documentada; el entrenamiento usó MAX_LEN=1536, por lo que contextos muy largos pueden degradar el rendimiento.
- Solo se declaran tailandés e inglés; no hay evidencia de capacidades multilingües fuera de esos idiomas.
- Riesgo de alucinación en tool calling: el modelo puede emitir llamadas con valores incorrectos (`wrong_value` sigue siendo el error más frecuente tras la reducción) o claves extra.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no hay restricciones adicionales documentadas.
- Al ser un modelo de 0,5B, su capacidad de razonamiento general y de generación de texto libre es limitada en comparación con modelos de mayor tamaño; está optimizado para function calling, no para tareas abiertas.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue directo en herramientas como llama.cpp u Ollama sin conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador LoRA v4: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v13
- Benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Suite canonica: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Version mas reciente de la familia (adapter): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Version mas reciente de la familia (merged): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
