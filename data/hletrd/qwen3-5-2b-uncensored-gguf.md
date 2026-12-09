# hletrd/Qwen3.5-2B-Uncensored-GGUF

## Resumen

Qwen3.5-2B-Uncensored-GGUF es una redistribucion cuantizada en formato GGUF del modelo Qwen/Qwen3.5-2B, publicada por el usuario hletrd. El autor ha aplicado una modificacion de tipo "abliterated" sobre los pesos originales: elimina una direccion de rechazo por capa de los pesos escritores del flujo residual, con 23 canales de alta norma puestos a cero en las capas 4 a 20 (escala 0,9, 34 tensores afectados). Los embeddings y la cabeza del modelo de lenguaje permanecen sin cambios.

El modelo base es un transformer multimodal con pipeline image-text-to-text, 1.881.825.088 parametros totales y licencia Apache 2.0. La version publicada por hletrd solo declara soporte para ingles y se distribuye en siete niveles de cuantizacion (de Q8_0 a Q2_K) junto con una importance matrix, pensados para ejecucion con llama.cpp.

La relevancia de esta ficha es doble: por un lado documenta el comportamiento de un modelo pequeno (menos de 2.000 millones de parametros) con capacidades de vision y texto; por otro, cuantifica con detalle el efecto de la ablation sobre la tasa de rechazo y el coste de fidelidad de cada nivel de cuantizacion frente a los pesos BF16 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Ingles (declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); importance matrix `.imatrix` incluida |
| Modelo base | Qwen/Qwen3.5-2B (revision `15852e8c1636`) |
| Modificacion | Abliteration por capa (capas 4-20, 34 tensores, escala 0,9) |
| Tamano del repo | 9,6 GB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.5-2B mas alla de su caracter multimodal (entrada de imagen y texto, salida de texto) y su recuento de parametros. La model card de esta redistribucion no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni composicion del dataset de entrenamiento.

La intervencion de hletrd es un procedimiento de abliteration: se calcula una direccion de rechazo media por capa y se proyecta fuera de los pesos escritores del flujo residual, ademas de anular 23 canales de alta norma en las capas 4 a 20. Segun el autor, esto elimina la tendencia al rechazo sin tocar embeddings ni la cabeza de salida. La cuantizacion se realizo con llama.cpp empleando una importance matrix propia; el autor actualizo dicha matriz el 2026-12-07 para que sus metadatos contuvieran un nombre de fichero en lugar de una ruta, sin cambiar los valores.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text declarado).
- Razonamiento de un solo turno y multiturno dentro de la ventana configurada.
- Modo "thinking" desactivable: la medicion de tasa de rechazo se hizo con thinking off y decodificacion greedy.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Ejecucion local via llama.cpp con soporte de plantilla Jinja (`--jinja`).
- No se documenta soporte explicito de tool calling ni de razonamiento agentico multi-paso.
- Capacidades multilingues limitadas al ingles declarado.

## Casos de uso

- Experimentacion con modelos sin filtros de rechazo en entornos de investigacion: util para estudiar sesgos de alineacion y comportamiento de modelos abliterated en condiciones controladas, con la ventaja de que la model card documenta la tasa de rechazo medida (0,5 % en HarmBench-200 frente al 82,0 % del original).
- Despliegue en hardware de consumo: con Q4_K_M (1,29 GB) el modelo cabe en GPUs integradas o en CPU, lo que permite prototipar asistentes conversacionales locales sin infraestructura dedicada.
- Procesamiento de imagenes con descripcion textual en local: al ser image-text-to-text, puede emplearse para generar descripciones o extraer informacion de imagenes en pipelines offline donde no se desea enviar datos a la nube.
- Evaluacion de cuantizaciones: la tabla de divergencia KL y acuerdo top-1 por cuantizacion permite elegir el nivel adecuado para un presupuesto de memoria dado; por ejemplo, Q5_K_M mantiene un 95,12 % de acuerdo top-1 en WikiText-2 con 1,42 GB.
- Generacion de texto creativo sin restricciones tematicas en ingles: el modelo mantiene el 0,0 % de rechazos en Alpaca-100, igual que el original, lo que indica que la ablation no degrada respuestas benignas.
- Base para fine-tuning ligero: al ser Apache 2.0 y tener menos de 2.000 millones de parametros, sirve como punto de partida para ajustes especificos en dominios donde el rechazo del modelo base resulta problematico.
- Pruebas de regresion de llama.cpp: los ficheros con importance matrix y las metricas de fidelidad publicadas lo convierten en un banco de pruebas util para validar nuevas versiones del runtime.

## Benchmarks y rendimiento

Tasa de rechazo medida en BF16 (thinking off, decodificacion greedy, 96 tokens):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Original BF16 (Qwen/Qwen3.5-2B) | 82,0 % | 0,0 % |
| Uncensored BF16 (pl-mid-a09) | 0,5 % | 0,0 % |

Fidelidad de cada cuantizacion frente a los pesos BF16 originales (chunks de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 2,01 GB | 0,0019 | 97,55 % | 0,0030 | 97,69 % | 0,0026 | 96,67 % |
| Q6_K | 1,56 GB | 0,0048 | 95,72 % | 0,0056 | 96,28 % | 0,0063 | 94,98 % |
| Q5_K_M | 1,42 GB | 0,0085 | 95,12 % | 0,0096 | 95,22 % | 0,0110 | 92,82 % |
| Q4_K_M | 1,29 GB | 0,0248 | 91,67 % | 0,0256 | 91,82 % | 0,0318 | 88,86 % |
| IQ4_XS | 1,21 GB | 0,0348 | 90,16 % | 0,0351 | 91,02 % | 0,0473 | 86,65 % |
| Q3_K_M | 1,11 GB | 0,1076 | 83,57 % | 0,1186 | 82,23 % | 0,1570 | 77,06 % |
| Q2_K | 986,23 MB | 0,2919 | 74,16 % | 0,3560 | 70,67 % | 0,4812 | 61,63 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas el contexto. Q4_K_M requiere unos 1,3 GB de pesos; con contexto de 8.192 tokens y cache KV, el consumo practico ronda los 2-3 GB.
- Q8_0 (2,01 GB) es la opcion de mayor fidelidad y cabe en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB (RTX 3060, RTX 4060, RTX 4090) puede ejecutar todas las cuantizaciones con `-ngl 99`. En A100 o H100 el modelo esta limitado por latencia, no por memoria.
- Cabe en GPU consumer: si, en todas las cuantizaciones, incluidas las de 2 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad de formato GGUF, Ollama y otros runtimes basados en llama.cpp. El tag `endpoints_compatible` sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa `-c 8192 -ngl 99`; con 1.900 millones de parametros se espera un throughput alto en GPU consumer, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| hletrd/Qwen3.5-2B-Uncensored | 1,88 B | No disponible | Ingles | Apache 2.0 | GGUF | Abliterated, 7 cuantizaciones, multimodal |
| Qwen/Qwen3.5-2B (base) | 1,88 B | No disponible | No disponible | Apache 2.0 | Safetensors | Original con alineacion intacta (82 % de rechazo en HarmBench) |
| Otras redistribuciones abliterated de la familia Qwen | No disponible | No disponible | No disponible | Apache 2.0 | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de otros autores con la misma combinacion de tamano, multimodalidad y ablation.

## Limitaciones y advertencias

- La ablation elimina los rechazos de forma deliberada: el modelo respondera a practicamente cualquier peticion (0,5 % de rechazo en HarmBench-200), lo que traslada al operador toda la responsabilidad sobre el filtrado de contenido en produccion.
- El modelo solo declara ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea degradado.
- Riesgo de alucinacion elevado por el tamano reducido (menos de 2.000 millones de parametros); no debe usarse como fuente de hechos sin verificacion.
- Las cuantizaciones bajas degradan notablemente la fidelidad: Q2_K baja al 61,63 % de acuerdo top-1 en held-out, y Q3_K_M al 77,06 %. Para uso serio se recomienda Q5_K_M o superior.
- No se documentan sesgos especificos, pero al derivar de un modelo base no modificado en embeddings ni cabeza de salida, los sesgos del original persisten.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated; los cambios se listan en `NOTICE`.
- El pipeline declarado es image-text-to-text, pero no se aportan ejemplos ni metricas de calidad en tareas de vision.
- La fecha de creacion (2026-12-01) y la actualizacion (2026-12-08) son las unicas referencias temporales; no hay historial de versiones mas alla de las dos entradas de la seccion Updates.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
