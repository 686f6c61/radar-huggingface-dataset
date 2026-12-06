# AtomicChat/Qwen4-35B-A3B-Looped-AD-Q4

## Resumen

AtomicChat/Qwen4-35B-A3B-Looped-AD-Q4 es una cuantizacion GGUF en Q4_K_M (v2) de un modelo derivado de la familia Qwen4, publicada por AtomicChat. Su particularidad no es el modelo base en si, sino la modificacion del grafo de inferencia: incorpora el llamado "loop patch" de Shokou1 para llama.cpp, que repite las capas 20 a 23 con pesos compartidos, de modo que un mismo fichero de pesos puede ejecutarse en dos modos, inferencia normal o "loop 2x" con un esquema de 44 pasos frente a los 22 del grafo estandar.

El modelo base declarado es AtomicChat/Qwen4-35B-A3B-GGUF, una variante con etiquetado MoE (35B totales, 3B activos segun la nomenclatura A3B), aunque el dato real de parametros en safetensors asciende a 56.376.690.560, es decir, unos 56,4 mil millones, lo que no concuerda con la nomenclatura comercial del nombre. Esta discrepancia debe tenerse en cuenta al planificar el despliegue.

La relevancia de esta publicacion es experimental: el autor documenta de forma transparente que el modo loop no mejora el razonamiento en su panel de pruebas y que reduce el throughput de decodificacion un 7,6 %. Se trata, por tanto, de una ficha util para quien quiera reproducir el experimento de profundidad recurrente en llama.cpp, no de un modelo recomendado para produccion por su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen4 con profundidad recurrente (repeticion de capas 20-23 con pesos compartidos); grafo de 44 pasos en modo loop 2x |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B segun la nomenclatura A3B del nombre (no verificado de forma independiente) |
| Longitud de contexto | No disponible (las pruebas del autor usan contexto 2048) |
| Tipos de cuantizacion | Q4_K_M (v2), con imatrix |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero unico Qwen4-35B-A3B-AD-Q4_K_M-v2.gguf, 38,58 GB) |

## Arquitectura y entrenamiento

El modelo parte de un transformer de la familia Qwen4 con atencion QSA (con buffers K/V e indexer propios por visita de capa) y componentes recurrentes y de convolucion. La innovacion del repositorio es puramente de inferencia, no de entrenamiento: el parche de llama.cpp construye un grafo de 44 pasos en el que los slots 40 a 43 siguen al slot 23 y comparten pesos con los slots 20 a 23, manteniendo buffers separados para cada visita. El autor verifico que ocho decisiones incrementales de siguiente token coincidian con ocho recomputaciones completas del prefijo en ambos modos, y que el modo normal igualaba al build upstream sin parche en las 16 secuencias de tareas probadas, con coincidencia exacta de las 120 probabilidades top-5 en una completacion de 24 tokens.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La cuantizacion Q4_K_M se genero con imatrix. El autor no documenta ninguna fase de ajuste adicional sobre el modelo cuantizado: el "looping" es una reconfiguracion del grafo en tiempo de ejecucion.

## Capacidades

- Generacion de texto conversacional con plantilla de chat compatible con llama.cpp.
- Razonamiento de multiples pasos en modo loop 2x, aunque el autor no aporta evidencia de mejora general.
- Ejecucion de tareas de formato estructurado (JSON, listas) con resultados mixtos: 0/2 de exito estricto en las dos pruebas prespecificadas en ambos modos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no documentadas.
- Capacidades multilingues: no disponibles.
- Modo thinking desactivable mediante la plantilla de chat (las pruebas se hicieron con thinking off).
- Dos modos de inferencia conmutables: normal y loop 2x.

## Casos de uso

- Reproduccion de investigacion sobre profundidad recurrente: el repositorio incluye parche, trazas y scripts para comparar el grafo de 22 pasos con el de 44 en la misma maquina, lo que permite validar hipotesis sobre repeticion de capas sin reentrenar.
- Evaluacion de cuantizaciones Q4_K_M con imatrix: sirve para medir la degradacion de calidad y throughput frente a pesos de mayor precision en un modelo de ~56B.
- Pruebas de formato estructurado: util para estudiar por que un modelo falla en el parseo estricto de JSON pese a dar contenido correcto, como documenta el autor en la prueba de la cola.
- Benchmarking de llama.cpp en GPUs de 48 GB: el repositorio incluye mediciones de prefill y decodificacion en RTX A6000 que se pueden replicar como linea base de rendimiento del motor.
- Desarrollo de herramientas de comparacion de modos: los scripts `run.sh`, `chat.py` y `server.sh` con la bandera `--compare` permiten construir utilidades que contrastan dos configuraciones de inferencia sobre el mismo prompt.
- Docencia sobre inferencia local: el modelo y sus trazas sirven para explicar como se construye un grafo de ejecucion en llama.cpp y como afecta la repeticion de capas al coste computacional.
- Analisis de planificacion y tareas de logica acotada: el autor probo 12 problemas de scheduling con 5, 7 y 9 trabajos, un escenario replicable para estudiar el comportamiento en razonamiento combinatorio.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en una RTX A6000 de 48 GB (Ubuntu 22.04.5, CUDA 12.8.93), con cinco ejecuciones calentadas por modo, 541 tokens de prompt y 64 tokens generados, contexto 2048, decodificacion greedy y cache de prompt desactivada.

| Medicion | Normal | Loop 2x |
|---|---:|---:|
| Prefill mediano, tokens/s | 3076,6 | 2895,3 |
| Decodificacion mediana, tokens/s | 100,28 | 92,68 |
| Pico de memoria GPU muestreado, MiB | 25.078 | 25.096 |
| Pico de RSS del servidor, GiB | 24,19 | 24,19 |

En las dos pruebas prespecificadas con decodificacion greedy, semilla 42 y maximo de 64 tokens, el modo normal acerto el contenido en 2/2 prompts y el modo loop en 1/2; el exito estricto de formato fue 0/2 en ambos modos. En un panel de 16 prompts cortos con limite de 48 tokens, la coincidencia exacta estricta fue de 6/16 en normal y 8/16 en loop, y el autor atribuye ambas coincidencias adicionales a cuestiones de formato. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 25 GB de pico medidos con el fichero Q4_K_M de 38,58 GB en contexto 2048; el pico de RSS del servidor fue de 24,19 GiB.
- GPU recomendadas: RTX A6000 de 48 GB es la plataforma documentada por el autor; cabria en GPUs de 32 GB con margen ajustado y en configuraciones multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB con el contexto probado, dado el pico de 25 GB; requeriria offload parcial a CPU o contextos mas reducidos.
- Opciones de despliegue: llama.cpp con el parche incluido (`llama-qwen4-loop.patch`), scripts `run.sh`, `server.sh` y `chat.py`; el repositorio declara compatibilidad con endpoints. No se documenta soporte en vLLM, TGI ni Ollama.
- Throughput: 100,28 tokens/s de decodificacion en modo normal y 92,68 tokens/s en loop 2x; prefill de 3076,6 y 2895,3 tokens/s respectivamente.
- Latencia: entre 219,8 y 621,7 ms de tiempo de pared del cliente en las pruebas prespecificadas, incluyendo prefill y decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AtomicChat/Qwen4-35B-A3B-Looped-AD-Q4 | 56,4B (nominal 35B-A3B) | No disponible | GGUF Q4_K_M | MIT | Variante experimental con loop 2x |
| AtomicChat/Qwen4-35B-A3B-GGUF | No disponible | No disponible | GGUF | MIT | Modelo base sin parche de bucle |
| Modelos Qwen de la familia equivalente | No disponible | No disponible | safetensors, GGUF | Segun variante | Referencia upstream de la que deriva |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- El propio autor concluye que el panel de 16 prompts "no aporta evidencia de una mejora general del razonamiento" con el modo loop.
- El modo loop reduce el throughput de decodificacion un 7,6 % sin beneficio demostrado de calidad.
- El exito estricto de formato fue 0/2 en ambos modos: el modelo tiende a envolver respuestas JSON en bloques Markdown o a anadir explicaciones.
- En la prueba de la cola, el modo loop roto la secuencia tres veces y devolvio `B,C` en lugar de `A,B`.
- Existe una discrepancia entre el nombre comercial (35B-A3B) y los parametros reales en safetensors (56,4B) que afecta a la planificacion de memoria.
- No hay informacion sobre sesgos, composicion del dataset ni evaluaciones de seguridad.
- No se documentan los idiomas soportados ni el rendimiento multilingue.
- La licencia MIT permite uso comercial, pero el modelo depende de un parche no oficial de llama.cpp, lo que anade riesgo de mantenimiento en produccion.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, sin validacion externa de la comunidad.
- No se documenta soporte en motores de inferencia distintos de llama.cpp parcheado.
- El contexto probado es de solo 2048 tokens; no se conoce el limite real del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Looped-AD-Q4
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Descarga del GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Looped-AD-Q4/resolve/main/Qwen4-35B-A3B-AD-Q4_K_M-v2.gguf
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Sitio de Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
