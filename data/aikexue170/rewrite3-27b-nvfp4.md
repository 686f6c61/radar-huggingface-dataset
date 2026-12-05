# aikexue170/rewrite3-27b-nvfp4

## Resumen

rewrite3-27b-nvfp4 es una cuantizacion NVFP4 (W4A4) del modelo rewrite3-27B, un ajuste fino especializado en la reescritura de novelas web chinas. Lo desarrolla el usuario independiente aikexue170 y parte del modelo base Qwen/Qwen3.8-27B, sobre el que se ha aplicado un entrenamiento orientado a una tarea muy concreta: tomar texto degradado por generacion automatica (lo que el autor llama "AIGC deteriorado") y reescribirlo en prosa fluida, con estilo de autor y sin copiar literalmente el original. El modelo esta disenado exclusivamente para chino y su dominio de aplicacion es la novela web.

La propuesta tecnica se apoya en tres pilares. Primero, una cadena de pensamiento especifica de reescritura que mejora la generalizacion frente a la version anterior (rewrite2). Segundo, un discriminador externo, jevnovel3 0.8B, que asigna a cada frase una probabilidad de ser "mala" (estilo AIGC), y que se uso tanto para construir el dataset como para guiar la reescritura. Tercero, un modulo MTP (multi-token prediction) afinado para decodificacion especulativa, que incrementa el throughput.

Este repositorio concreto pesa 19,7 GB (18,3 GiB) y esta pensado para vLLM sobre GPU Blackwell (sm_120), con soporte de tensor cores FP4. El autor lo posiciona como la opcion de menor huella de memoria de la familia, por debajo de FP8 (35,9 GB) e IQ4_XS GGUF (14,4 GB, mas rapido pero con algo menos de calidad). La version publicada es la v3, que corrige un bug de empaquetado del escalar global fusionado en las capas GDN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.8, tag `qwen3_5_text`), con modulo MTP para decodificacion especulativa |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 16384` |
| Tipos de cuantizacion | NVFP4 (W4A4) en este repositorio; la familia incluye BF16, FP8 (W8A8) y GGUF IQ4_XS, Q4_K_M, Q3_K_M, IQ3_XS |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (NVFP4); GGUF en las variantes llama.cpp |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamano del repositorio | 39,4 GB (pesos NVFP4: 19,7 GB / 18,3 GiB) |
| Descargas / likes | 157 / 0 |
| Fecha de creacion | 14 de noviembre de 2026 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-27B (transformer decoder-only, etiquetado internamente como `qwen3_5_text`), al que se anade un modulo MTP afinado para decodificacion especulativa con `qwen3_5_mtp` y 3 tokens especulativos en el ejemplo de vLLM. La cuantizacion NVFP4 (W4A4) se ha realizado con compressed-tensors y requiere GPU Blackwell para aprovechar los tensor cores FP4; la version v3 corrige un bug de empaquetado del escalar global fusionado en las capas GDN que afectaba a la v2.

El entrenamiento parte de un dataset construido en varias fases sobre la base de rewrite2 (20.000 pares de entrada AIGC degradada y salida de novela web humana). Para corregir tres problemas detectados (tendencia a acortar el texto, falta de cadena de pensamiento y mala identificacion de las formulas AIGC), el autor reconstruyo los datos asi: primero se anadio a cada frase la probabilidad de "mala calidad" segun jevnovel3 0.8B; despues se amplio el texto humano con Claude Opus 5.5 para anadir detalle descriptivo sin introducir informacion no inferible; se puntuo de nuevo con jevnovel3 y se hicieron correcciones puntuales con Spark X 2.6 y una ronda final con Kimi K3, hasta que el texto ampliado igualo o supero la puntuacion jevnovel del original humano. Por ultimo, Gemini 4 Argon genero las cadenas de pensamiento a partir de un banco de formulas AIGC, el texto degradado, sus puntuaciones y el texto ampliado, infiriendo el tipo de formula, la estrategia de reescritura y el motivo de cada anadido. No se detalla el volumen final de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Reescritura de prosa en chino: convierte texto degradado por generacion automatica en texto fluido con estilo de autor, evitando copia literal (restriccion dura de no superar 15 caracteres consecutivos identicos al original).
- Cadena de pensamiento especifica de reescritura: razona el tipo de formula AIGC detectada y la estrategia de correccion antes de generar el texto final.
- Deteccion implicita de estilo AIGC: integra en su comportamiento el criterio del discriminador jevnovel3, aunque el discriminador es un modelo externo y no forma parte de estos pesos.
- Decodificacion especulativa MTP: el modulo multi-token prediction permite acelerar la generacion en vLLM y llama.cpp.
- Generacion de texto conversacional multi-turno (pipeline `text-generation`, flag `conversational`).
- Control de longitud mediante instrucciones en el prompt: el autor indica que se puede fijar la longitud deseada para evitar que el modelo alargue el texto.
- Capacidades multilingues: limitadas al chino; no se declara soporte de otros idiomas.
- Tool calling, function calling, vision, audio y modo agente: no disponibles en la informacion proporcionada.

## Casos de uso

- Limpieza de manuscritos de novela web: el modelo recibe capitulos redactados con asistencia de IA y devuelve prosa con estilo humano, controlando la similitud con el original mediante la restriccion de 15 caracteres, lo que lo hace adecuado para editoriales digitales que necesitan reducir la huella AIGC.
- Reescritura de catalogo editorial: plataformas con miles de capitulos generados por modelos generalistas pueden pasar los textos por rewrite3 para homogeneizar el estilo y eliminar formulas repetitivas, usando la variante FP8 como principal y NVFP4 cuando la memoria es limitada.
- Preprocesado en pipelines de publicacion: integrado via vLLM con `--speculative-config` y MTP, el modelo puede procesar lotes de capitulos en servidor con GPU Blackwell, con un throughput superior al de la generacion autoregresiva estandar.
- Deteccion y correccion de "relleno" (水字数): el modelo reconoce parrafos de relleno y los reescribe con contenido sustantivo, gracias al entrenamiento con puntuaciones jevnovel por frase.
- Ajuste de estilo por autor: al poder fijar en el prompt la longitud y las directrices de estilo, sirve para adaptar textos a la voz de un autor concreto en proyectos de ghostwriting asistido.
- Despliegue local en estaciones de trabajo con GPU Blackwell de 24-32 GB: la variante NVFP4 (19,7 GB) permite ejecutar el modelo en una sola GPU consumer de gama alta de la generacion Blackwell, con contexto de hasta 16k segun el ejemplo del autor.
- Evaluacion comparativa de cuantizaciones: util para equipos que quieran medir el impacto de NVFP4 frente a FP8 e IQ4_XS en tareas de reescritura, ya que el autor publica una tabla con JEV, grado de reescritura y tiempo medio por muestra.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre seis prompts, con KV cache en bf16 y la misma maquina, midiendo la puntuacion JEV (probabilidad media de frase "mala", menor es mejor), el grado de reescritura (proporcion de ventanas de 5 caracteres no presentes en el original, mayor es mejor), la copia literal y el tiempo medio. La fila NVFP4 corresponde a la version v2 (previa a la correccion del bug de empaquetado); la v3 no se ha vuelto a medir.

| Formato | JEV medio (menor mejor) | Grado de reescritura (mayor mejor) | Copia mas larga (caracteres) | Copia total | Longitud del texto | Muestras demasiado largas | Tiempo medio |
|---|---|---|---|---|---|---|---|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 0/6 | 43 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: los pesos NVFP4 ocupan 19,7 GB (18,3 GiB); con KV cache en fp8 y contexto de 16k, el autor configura `--gpu-memory-utilization 0.9` y `--max-num-seqs 32`, lo que en la practica exige unos 24 GB o mas de VRAM.
- GPU recomendadas: exclusivamente Blackwell (sm_120) para aprovechar los tensor cores FP4; el autor exige vLLM >= 0.28. Las variantes FP8 (35,9 GB) y BF16 (54,7 GB) cubren GPUs Hopper y anteriores con mas memoria.
- GPU consumer: si, en tarjetas Blackwell de gama alta con 24 GB o mas. Para GPUs de 16 GB el autor recomienda la variante IQ4_XS GGUF (14,4 GB), que permite contexto de 8k.
- Opciones de despliegue: vLLM (recomendado, con `qwen3_5_mtp` y 3 tokens especulativos); llama.cpp para las variantes GGUF (MTP integrado con `--spec-type draft-mtp`); no se mencionan Ollama ni TGI.
- Latencia y throughput: el autor reporta 43 s de media por muestra en NVFP4 frente a 41 s en IQ4_XS y 71 s en FP8, incluyendo pensamiento y texto final, sobre la misma maquina y seis prompts. No se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-27b-nvfp4 (este) | 27,3 B | no disponible (ejemplo con 16k) | Reescritura de novela web china, NVFP4, MTP | Apache 2.0 | Hugging Face y ModelScope |
| rewrite3-27b-fp8 | 27,3 B | no disponible | Misma tarea, cuantizacion FP8, calidad superior segun el autor | Apache 2.0 | Hugging Face y ModelScope |
| rewrite3-27b-iq4xs (GGUF) | 27,3 B | no disponible | Misma tarea, formato GGUF para llama.cpp, casi el doble de rapido | Apache 2.0 | Hugging Face y ModelScope |
| Qwen3.8-27B (base) | 27,3 B | no disponible | Modelo generalista multilingue | no disponible | Hugging Face |

No se dispone de datos de benchmarks estandar que permitan comparar con modelos generalistas de tamano similar; la comparacion disponible se limita a las variantes de cuantizacion de la propia familia.

## Limitaciones y advertencias

- Idiomas: el modelo esta entrenado y declarado solo para chino; su uso en castellano u otros idiomas no esta soportado y previsiblemente dara resultados deficientes.
- Dominio estrecho: esta especializado en reescritura de novela web; no es un modelo generalista y su rendimiento en codigo, matematicas o razonamiento general no esta documentado.
- Dependencia de hardware: la variante NVFP4 requiere GPU Blackwell (sm_120) y vLLM >= 0.28; no funciona en GPUs anteriores sin cambiar de cuantizacion.
- Riesgo de alargamiento: el autor advierte que el modelo puede "anadir relleno para ganar longitud" en algunas muestras; recomienda fijar la longitud en el prompt.
- Riesgo de copia literal: aunque la restriccion de diseno prohibe copiar mas de 15 caracteres consecutivos, la medicion en NVFP4 v2 muestra una copia maxima de 25,5 caracteres y 70,2 caracteres de copia total, por encima de la restriccion declarada.
- Calidad de la cuantizacion: los datos publicados de NVFP4 corresponden a la v2 con bug de empaquetado; la v3 no se ha vuelto a evaluar, por lo que la calidad real de la version actual es una extrapolacion del autor.
- Dependencia de modelos externos en el entrenamiento: el dataset se construyo con Claude Opus 5.5, Spark X 2.6, Kimi K3 y Gemini 4 Argon; las condiciones de uso de esos modelos pueden afectar a la distribucion de los datos derivados.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse sobre novela web china puede reproducir topicos de genero, estereotipos y formulas narrativas de ese corpus.
- Alucinacion: no hay evaluacion publicada de fidelidad factual; en tareas de reescritura el riesgo principal es la invencion de detalles no presentes en el original.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia, no detallada en la informacion disponible, que conviene verificar antes de un despliegue productivo.
- Madurez: 157 descargas y 0 likes en el momento de la consulta; es un proyecto independiente sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aikexue170/rewrite3-27b-nvfp4
- Modelo en ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-nvfp4
- Variante BF16: https://huggingface.co/aikexue170/rewrite3-27b-bf16
- Variante FP8: https://huggingface.co/aikexue170/rewrite3-27b-fp8
- Variante IQ4_XS GGUF: https://huggingface.co/aikexue170/rewrite3-27b-iq4xs
- Variante Q4_K_M GGUF: https://huggingface.co/aikexue170/rewrite3-27b-q4km
- Variante Q3_K_M GGUF: https://huggingface.co/aikexue170/rewrite3-27b-q3km
- Variante IQ3_XS GGUF: https://huggingface.co/aikexue170/rewrite3-27b-iq3xs
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
