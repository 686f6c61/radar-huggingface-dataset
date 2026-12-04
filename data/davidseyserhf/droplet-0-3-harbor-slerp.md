# DavidSeyserHF/droplet-0.3-harbor-slerp

## Resumen

Droplet-0.3-harbor-slerp es un modelo de lenguaje de 1.434.652.673 parámetros desarrollado por Tide (Viena), publicado bajo licencia Apache-2.0 y afinado a partir de ByteDance/Ouro-1.4B-Thinking. Se trata de un transformer con arquitectura recurrente en profundidad (looped transformer): 24 capas compartidas que se ejecutan hasta cuatro veces por token, con una compuerta de salida temprana que decide cuándo detener la recursión. Este diseño permite aumentar el cómputo por token sin incrementar el número de parámetros únicos, algo relevante para despliegue en hardware modesto.

El modelo está entrenado específicamente como agente de código y de uso de herramientas (tool calling), y es el motor detrás de Harbor, el agente de terminal de Tide. Su formato de chat es ChatML, con etiquetas think para el razonamiento y llamadas a herramientas en JSON al estilo Hermes. El entrenamiento combina ajuste supervisado sobre trazas de agente y uso de herramientas, seguido de GRPO y una fusión SLERP de los pesos resultantes.

Su relevancia actual radica en que ofrece capacidades de agente y function calling en un tamaño de 1,4B parámetros, ejecutable en un portátil, compitiendo en benchmarks de tool use con modelos del mismo orden de magnitud como Qwen3-0.6B o Granite-350M, y acercándose a Qwen3-1.7B en varias tareas de llamada a funciones. El contexto máximo no está especificado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ouro: transformer con profundidad recurrente (looped transformer), 24 capas compartidas, R=4, compuerta de salida temprana (early-exit gate) |
| Parametros totales | 1.434.652.673 |
| Parametros activos | no disponible (no es MoE; las capas se comparten y se reutilizan hasta 4 veces) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo menciona ejecución en bfloat16; el repo contiene safetensors) |
| Idiomas soportados | no disponible (entrenado mayoritariamente en inglés según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 2,9 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Ouro, un transformer con profundidad recurrente: un bloque de 24 capas compartidas que se aplica de forma iterativa hasta cuatro veces por token (R=4), con una compuerta de salida temprana que permite terminar la recursión antes de agotar las iteraciones. Este esquema desacopla el número de parámetros (1,4B únicos) del cómputo efectivo por token, de modo que el modelo puede adaptar su esfuerzo de razonamiento según la dificultad. Requiere `trust_remote_code=True` en Transformers porque la arquitectura no es estándar.

El entrenamiento parte de ByteDance/Ouro-1.4B-Thinking y consta de ajuste supervisado sobre trazas de agente y de uso de herramientas, seguido de GRPO (optimización de política con recompensas) y una fusión SLERP de los pesos. El formato de chat es ChatML con etiquetas think para el razonamiento y llamadas a herramientas en JSON tipo Hermes. La model card indica que el modelo fue entrenado mayoritariamente con datos de agente y código en inglés. No se especifican el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento explícito mediante etiquetas think.
- Generación de código en Python y otros lenguajes, con resultados medidos en EvalPlus (HumanEval, HumanEval+, MBPP).
- Tool calling y function calling en formato JSON estilo Hermes, incluyendo llamadas paralelas y múltiples.
- Uso de herramientas en entornos de agente multi-turno, con integración en el agente de terminal Harbor y el motor Tide.
- Detección de irrelevancia (decidir no llamar a una herramienta cuando ninguna encaja), aunque es su punto más débil según el autor.
- Capacidades multilingües: no disponibles de forma declarada; el entrenamiento se centró en inglés.
- No se declaran capacidades de visión ni de audio.

## Casos de uso

- Agente de terminal y automatización de shell: el modelo está diseñado para Harbor, el agente de terminal de Tide, de modo que puede emitir llamadas a herramientas JSON para ejecutar comandos, leer archivos y encadenar pasos multi-turno en un entorno de línea de comandos.
- Asistente de código en el editor: con 1,4B parámetros y ejecución en bfloat16, puede desplegarse localmente para autocompletar funciones, explicar código y proponer parches, con la ventaja de no requerir GPU de datacenter.
- Pipelines de CI/CD con function calling: su soporte de llamadas paralelas y múltiples (74,0 % en BFCL parallel + multiple) permite integrarlo en flujos que consultan APIs, lanzan tests o abren issues de forma estructurada.
- Automatización de tareas de escritorio o móvil: los resultados en HammerBench EN (69,7 % en single-turn, 46,3 % en multi-turn) lo sitúan como candidato para asistentes que invocan herramientas de aplicaciones en entornos con recursos limitados.
- Prototipado de agentes en portátil: al caber en equipos de consumo y ejecutarse vía MLX en Apple Silicon o CUDA en Linux, sirve para iterar sobre diseños de agente sin coste de infraestructura cloud.
- Extracción y transformación de datos con esquemas: su capacidad de generar JSON de llamada a herramienta permite usarlo para convertir texto libre en llamadas estructuradas a APIs internas, con validación posterior del esquema.
- Enseñanza e investigación sobre arquitecturas recurrentes: al ser un looped transformer de código abierto con pesos Apache-2.0, es útil para estudiar el efecto de la profundidad recurrente y las compuertas de salida temprana en modelos pequeños.

## Benchmarks y rendimiento

Resultados con decodificación greedy (T=0), según la model card.

Function calling, BFCL v4 (AST %, mayor es mejor):

| Tarea | Droplet-0.3 (1,4B) | Qwen3-0.6B | Granite-350M | Qwen3-1.7B |
|---|---|---|---|---|
| Non-live parallel | 85,0 | 67,5 | 70,0 | 88,5 |
| Non-live multiple | 91,0 | 86,0 | 84,5 | 92,5 |
| Parallel + multiple | 74,0 | 69,5 | 55,5 | 80,0 |
| Live multiple | 70,8 | 56,1 | 42,4 | 74,3 |
| Live simple | 69,0 | 61,2 | 61,2 | 76,7 |
| Irrelevance detection | 68,6 | 80,8 | 60,8 | 76,5 |

Uso de herramientas en móvil, HammerBench EN (precisión de nombre de herramienta %, n=300):

| Tarea | Droplet-0.3 | Ouro-1.4B-Thinking | Qwen3-0.6B | Qwen3-1.7B |
|---|---|---|---|---|
| Single-turn | 69,7 | 0,0* | 43,3 | 53,7 |
| Multi-turn | 46,3 | 33,7 | 28,7 | 29,7 |

*Ouro-1.4B-Thinking no tiene entrenamiento de tool calling y responde en texto plano en single-turn.

Código, EvalPlus (pass@1 %, límite de 4.096 tokens; media de tokens de completado entre paréntesis):

| Benchmark | Droplet-0.3 | Ouro-1.4B-Thinking | Qwen3-1.7B (think) | Qwen3-1.7B (no-think) | Qwen3-0.6B (think) |
|---|---|---|---|---|---|
| HumanEval | 73,8 (1.429) | 79,3 (2.000) | 72,6 (2.361) | 62,2 (146) | 38,4 (2.309) |
| HumanEval+ | 68,3 | 75,0 | 68,3 | 57,3 | 36,6 |
| MBPP | 71,2 (1.306) | 76,5 (1.709) | 73,5 (1.809) | 61,4 (84) | 43,1 (1.718) |

Notas del autor: las puntuaciones de BFCL de los modelos comparados provienen del leaderboard oficial de BFCL v4; Droplet-0.3 se evaluó con el evaluador AST oficial en su arnés de vLLM. HammerBench y EvalPlus se ejecutaron en un arnés idéntico de vLLM en bfloat16 para todos los modelos. El autor señala que Droplet-0.3 sacrifica algo de precisión de código respecto a su base a cambio de aproximadamente un 30 % menos de tokens por respuesta y un uso de herramientas mucho más fuerte.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 1,43B parámetros ocupan aproximadamente 2,9 GB de pesos; con caché KV y overhead de ejecución conviene reservar del orden de 4-6 GB, aunque el contexto no está especificado y la cifra exacta no está disponible.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el modelo está pensado para ejecutarse en portátil. En datacenter, A100 o H100 funcionan pero están sobredimensionadas para este tamaño.
- GPU de consumo: cabe en RTX 3060, RTX 4060, RTX 4090 y similares; también en Apple Silicon mediante MLX, que es la vía soportada por el motor Tide.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, vLLM (usado por el autor para los benchmarks), el servidor `tide-server` de Tide con Harbor, y MLX en Apple Silicon. No se confirma soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles de forma numérica. Como referencia indirecta, el autor reporta aproximadamente un 30 % menos de tokens por respuesta que su modelo base en tareas de código.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling (BFCL v4) | Código (HumanEval) | Licencia |
|---|---|---|---|---|---|
| Droplet-0.3-harbor-slerp | 1,43B | no disponible | 69,0-91,0 según tarea | 73,8 | Apache-2.0 |
| Qwen3-1.7B | 1,7B | no disponible en la información | 74,3-92,5 según tarea | 72,6 (think) / 62,2 (no-think) | no disponible en la información |
| Qwen3-0.6B | 0,6B | no disponible en la información | 56,1-86,0 según tarea | 38,4 (think) | no disponible en la información |
| Granite-350M | 0,35B | no disponible en la información | 42,4-84,5 según tarea | no disponible | no disponible en la información |
| Ouro-1.4B-Thinking (base) | 1,43B | no disponible en la información | sin entrenamiento de tool calling | 79,3 | Apache-2.0 |

Droplet-0.3 se sitúa por encima de Qwen3-0.6B y Granite-350M en la mayoría de tareas de function calling, y por debajo de Qwen3-1.7B en casi todas ellas, con la excepción de la detección de irrelevancia, donde Qwen3-0.6B obtiene mejor resultado. Frente a su base Ouro-1.4B-Thinking, gana de forma clara en uso de herramientas pero pierde entre 5 y 6 puntos en HumanEval y MBPP.

## Limitaciones y advertencias

- Es un modelo de 1,4B parámetros: puede equivocarse al adivinar tipos de archivo o argumentos de herramientas e inventar detalles; el autor recomienda darle contexto (adjuntar archivos) y revisar sus ediciones.
- La detección de irrelevancia es su punto más débil (68,6 % en BFCL, por debajo de Qwen3-0.6B con 80,8 %), por lo que puede invocar herramientas cuando ninguna encaja.
- Entrenado mayoritariamente con datos de agente y código en inglés; el rendimiento en castellano u otros idiomas no está documentado.
- La longitud de contexto no está especificada, lo que complica planificar despliegues con documentos largos o historiales extensos.
- Requiere `trust_remote_code=True` en Transformers por la arquitectura recurrente, lo que implica ejecutar código del repositorio y revisarlo antes de usarlo en producción.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar la atribución a Tide y a ByteDance/Ouro-1.4B-Thinking según los términos de la licencia.
- No se han publicado datos sobre sesgos, robustez frente a prompts adversarios ni comportamiento en producción a escala.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, y fue creado en diciembre de 2026; la validación externa es aún inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidSeyserHF/droplet-0.3-harbor-slerp
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Sitio de Tide: https://tidesi.org
- Harbor (agente de terminal): https://harbor.tidesi.org
- Instalador de Harbor: https://harbor.tidesi.org/install.sh
