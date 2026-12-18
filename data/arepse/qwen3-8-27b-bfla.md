# Arepse/Qwen3.8-27B-BFLA

## Resumen

Qwen3.8-27B-BFLA es una variante de servicio del modelo Qwen3.8-27B de Qwen en la que se sustituye la atencion densa por Block-Filtered Long-Context Attention (BFLA) en las capas de atencion global durante la fase de prefill. El autor del paquete es Arepse y los pesos base provienen de Qwen/Qwen3.8-27B, por lo que el modelo mantiene la arquitectura original (transformer hibrido con capas de red delta con compuerta) y unicamente cambia el mecanismo de atencion en prefill. El objetivo es reducir el coste de atencion en contextos largos sin degradar de forma apreciable la calidad.

La relevancia de esta variante es practica: con una ventana de 131.072 tokens en el perfil de servicio publicado, el cuello de botella en cargas agente de muchos turnos es el tiempo hasta el primer token (TTFT). BFLA selecciona un subconjunto de bloques de tokens mediante una politica Ratio-K (ratio objetivo 1/3, minimo 2.048 y maximo 32.768 tokens) y aplica atencion solo sobre ellos, manteniendo la decodificacion con FlashAttention-3 nativa. Segun los datos del autor, esto reduce el tiempo medio por tarea en Terminal Bench 2.1 entre un 13,5 % y un 16,5 % respecto a prefill denso, con una precision ligeramente superior.

El modelo se distribuye como un paquete de despliegue listo para vLLM 0.31 con un operador BFLA precompilado alojado en Hugging Face Hub, bajo licencia Apache 2.0. No es un fine-tune de capacidades nuevas: es un cambio de kernel y de politica de atencion sobre los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion global y capas de red delta con compuerta (gated delta network); atencion global modificada con BFLA en prefill y FlashAttention-3 en decodificacion |
| Parametros totales | 27B (segun el nombre del modelo base Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens en la configuracion de servicio publicada; 262.144 tokens en la evaluacion del paper |
| Tipos de cuantizacion | BF16 (pesos y KV cache); no se documentan otras precisiones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del modelo base Qwen/Qwen3.8-27B mas operador BFLA precompilado y script de lanzamiento (serve.sh) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B combina capas de atencion global con capas de red delta con compuerta, un diseno hibrido que reduce el coste de atencion en secuencias largas. Sobre esa arquitectura, BFLA actua exclusivamente en las capas de atencion global durante el prefill: en lugar de atender a todos los tokens previos, filtra bloques mediante una politica Ratio-K con ratio objetivo de 1/3, un minimo de 2.048 tokens y un maximo de 32.768 tokens seleccionados. La decodificacion y la atencion nativa siguen delegandose en FlashAttention-3, y las capas de red delta con compuerta se conservan sin cambios.

No hay entrenamiento adicional documentado: el paquete reutiliza los pesos de Qwen3.8-27B en un commit fijado (37561816e66b5b9153b1b64c10968c18c1e6f4a0) y anade un operador CUDA precompilado publicado en huggingface.co/kernels/Arepse/bfla. La innovacion tecnica es, por tanto, de inferencia y no de modelado: el paper BFLA (arXiv:2605.12193) describe el mecanismo de filtrado por bloques y sus comparativas frente a FlashPrefill V2 y prefill denso con FlashAttention-3 en LongBench-v2, RULER e InfiniteBench.

## Capacidades

- Generacion de texto en modo conversacional, con soporte de modo de razonamiento activable mediante `enable_thinking` en el chat template.
- Razonamiento multi-paso y uso de herramientas en bucles agente largos: la evaluacion publicada usa Claude Code con un limite de 250 turnos, lo que evidencia soporte para trayectorias de agente extensas.
- Ejecucion de tareas de terminal y shell en entornos tipo Terminal Bench 2.1, con llamadas a herramientas y lectura de resultados intermedios.
- Matematicas basicas y aritmetica en formato de respuesta restringida (el ejemplo de la model card pide responder solo con el entero).
- Contexto largo de hasta 131.072 tokens en el perfil de servicio publicado y 262.144 tokens en la configuracion de evaluacion del paper, con chunked prefill y automatic prefix caching activados.
- Entrada exclusivamente de texto: la model card indica "Input: Text" y en la evaluacion se desactivan explicitamente la lectura directa de imagenes y PDF.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo sobre terminal: el modelo resuelve tareas de Terminal Bench 2.1 con un 75,28 % de pass@1 medio en dos ejecuciones, por lo que es adecuado para pipelines donde un agente ejecuta comandos, inspecciona ficheros y corrige errores en un entorno real.
- Asistentes de programacion con contexto de repositorio: con 131.072 tokens de ventana y prefix caching activado, se puede mantener el arbol de ficheros y el historial de conversacion en el prompt sin reenviar todo el prefijo en cada turno.
- Analisis de documentos largos y registros: la ventana de 131K tokens permite cargar informes extensos o logs completos; BFLA reduce el TTFT en prefill respecto a atencion densa, lo que abarata las primeras respuestas sobre entradas muy largas.
- Procesamiento por lotes con chunked prefill: con `max_num_batched_tokens` de 16.384 por paso de planificador y hasta 4 peticiones concurrentes, encaja en servicios de resumen o extraccion sobre muchos documentos medianos.
- Evaluacion de agentes en entornos simulados: el perfil de servicio con hasta 4 peticiones concurrentes y prefix caching es util para arneses de evaluacion que repiten prefijos de sistema largos entre tareas.
- Servicio de chat con razonamiento desactivable: el parametro `enable_thinking` permite alternar entre respuestas directas de baja latencia y cadenas de razonamiento largas segun el tipo de consulta.
- Despliegue en dos GPU con tensor parallelism: el script `serve.sh` admite `TP_SIZE=2`, lo que permite servir el modelo en BF16 sobre dos aceleradores cuando no hay memoria suficiente en uno solo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| Terminal Bench 2.1 | Mean pass@1 (%, 2 runs) | 75,28 |

Evaluacion comparativa de prefill publicada en la model card (Qwen3.8-27B en BF16, dos H200, vLLM 0.31, tensor parallelism 2, contexto de 262.144 tokens):

| Metrica | Dense (FA3) · Run 1 | BFLA · Run 1 | Dense (FA3) · Run 2 | BFLA · Run 2 |
|---|---:|---:|---:|---:|
| Tareas resueltas | 64/89 | 66/89 | 66/89 | 68/89 |
| Pass@1 | 71,91 % | 74,16 % | 74,16 % | 76,40 % |
| Llamadas al modelo por tarea | 44,0 | 38,3 | 38,2 | 38,6 |
| Tokens de salida por tarea | 67.249 | 67.265 | 65.602 | 71.131 |
| Tokens de razonamiento por tarea | 53.151 | 55.678 | 53.675 | 57.980 |
| Tiempo medio de agente por tarea (min) | 26,8 | 23,1 | 28,3 | 23,6 |

LongBench-v2 (503 preguntas, tres ejecuciones, una peticion activa, prefill sin chunking, limite de salida de 2.048 tokens; datos del paper, tablas 1 y 2):

| Metodo de prefill | Precision | TTFT medio (s) |
|---|---:|---:|
| Dense (FlashAttention-3) | 52,42 % | 10,069 |
| FlashPrefill V2 | 46,45 % | 7,482 |
| BFLA | 51,69 % | 8,206 |

RULER (media de 13 tareas a 32K, 64K y 128K; tablas 3 y 5 del paper):

| Metodo de prefill | Puntuacion global | Aceleracion TTFT a 128K | Aceleracion E2E a 128K |
|---|---:|---:|---:|
| Dense (FA3) | 96,53 | 1,000x | 1,000x |
| FlashPrefill V2 | 92,63 | 1,390x | 1,378x |
| BFLA | 96,28 | 1,253x | 1,243x |

InfiniteBench (media de 12 tareas; tablas 6 y 7 del paper):

| Metodo de prefill | Macro-media | Aceleracion TTFT | Aceleracion E2E |
|---|---:|---:|---:|
| Dense (FA3) | 59,05 | 1,000x | 1,000x |
| FlashPrefill V2 | 55,03 | 1,360x | 1,216x |
| BFLA | 58,56 | 1,243x | 1,136x |

Qwen reporta un 73,0 % en Terminal Bench 2.1 con el arnes Terminus para el modelo base, segun su model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 27B parametros en BF16, los pesos ocupan aproximadamente 54 GB, a lo que hay que sumar la KV cache para 131.072 tokens y los buffers del operador BFLA.
- GPU recomendadas: el autor exige una GPU SM90 (serie Hopper o superior) con memoria suficiente para servir en BF16. La evaluacion del paper se realizo sobre dos NVIDIA H200.
- Configuracion de consumo: no disponible. El requisito de SM90 y el tamano en BF16 descartan, segun los datos publicados, GPU de consumo como la RTX 4090 (SM89).
- Despliegue: vLLM 0.31 con el operador BFLA precompilado cargado desde Hugging Face Hub, script `serve.sh`, soporte de tensor parallelism (`TP_SIZE=2`), chunked prefill, automatic prefix caching y hasta 4 peticiones concurrentes. No se documentan rutas alternativas como llama.cpp, Ollama o TGI.
- Entorno: Linux x86-64, Python 3.12, driver y toolkit compatibles con CUDA 13.0.
- Latencia y throughput: no se publican cifras absolutas de throughput. Si se publican aceleraciones relativas a prefill denso: 1,253x de TTFT y 1,243x E2E a 128K en RULER; 1,243x de TTFT y 1,136x E2E en InfiniteBench; y una reduccion del tiempo medio de agente por tarea del 13,5 % (run 1) y del 16,5 % (run 2) en Terminal Bench 2.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-BFLA | 27B | 131.072 en servicio; 262.144 en evaluacion | 75,28 % pass@1 medio en Terminal Bench 2.1; 51,69 % en LongBench-v2; 96,28 en RULER | Apache 2.0 | Hugging Face (Arepse), requiere SM90 y CUDA 13.0 |
| Qwen3.8-27B (base) | 27B | no disponible | 73,0 % en Terminal Bench 2.1 con arnes Terminus; 52,42 % en LongBench-v2; 96,53 en RULER | Apache 2.0 (segun model card upstream) | Hugging Face (Qwen) |
| Qwen3.8-27B con FlashPrefill V2 | 27B | no disponible | 46,45 % en LongBench-v2; 92,63 en RULER; 55,03 en InfiniteBench | no disponible | no disponible |

La comparativa con FlashPrefill V2 procede de las tablas del paper BFLA, no de un paquete publicado por el autor de esta ficha. Frente a prefill denso, BFLA sacrifica entre 0,25 y 0,49 puntos en RULER e InfiniteBench y 0,73 puntos en LongBench-v2, mientras que FlashPrefill V2 pierde entre 3,9 y 6 puntos con aceleraciones ligeramente mayores.

## Limitaciones y advertencias

- Requisito de hardware estricto: el autor especifica GPU SM90 y CUDA 13.0, lo que excluye GPU de consumo y generaciones anteriores.
- Solo entrada de texto: no hay soporte documentado de vision, audio ni lectura de imagenes o PDF; en la evaluacion de Terminal Bench se desactivan explicitamente esas lecturas.
- Idiomas soportados no disponibles: la model card no declara lista de idiomas, por lo que no se puede asumir cobertura multilingue sin verificacion.
- Perdida de precision en tareas de contexto largo: BFLA queda por debajo de la atencion densa en LongBench-v2, RULER e InfiniteBench, aunque la diferencia es menor que la de FlashPrefill V2.
- Los resultados del model-index estan marcados como no verificados y las comparativas de Terminal Bench provienen del propio autor; Qwen reporta 73,0 % con un arnes distinto (Terminus), por lo que las cifras no son directamente comparables.
- El perfil de servicio publicado limita a 4 peticiones concurrentes y 16.384 tokens por paso de planificador; cargas de mayor concurrencia requieren reajustar la configuracion.
- La licencia Apache 2.0 del paquete de lanzamiento cubre el script y el operador; los pesos y su licencia se rigen por la model card upstream de Qwen3.8-27B.
- El modelo no tiene descargas registradas en el momento de la consulta y el pipeline no esta declarado, lo que reduce la evidencia de uso en produccion por terceros.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion proporcionada; deben evaluarse con el modelo base Qwen3.8-27B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arepse/Qwen3.8-27B-BFLA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Commit fijado de los pesos base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Model card del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Repositorio BFLA: https://github.com/Alicewithrabbit/BFLA
- Operador BFLA precompilado: https://huggingface.co/kernels/Arepse/bfla
- Paper BFLA (pagina de papers): https://huggingface.co/papers/2605.12193
- Paper BFLA (arXiv): https://arxiv.org/abs/2605.12193
- Paper BFLA (HTML v2): https://arxiv.org/html/2605.12193v2
