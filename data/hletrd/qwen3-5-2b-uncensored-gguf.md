# hletrd/Qwen3.5-2B-Uncensored-GGUF

## Resumen

Qwen3.5-2B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen3.5-2B, publicada por el usuario hletrd. La intervencion consiste en una modificacion de pesos tipo "abliteration": se elimina una direccion de rechazo por capa de los pesos que escriben en el flujo residual, con el objetivo de reducir la tasa de respuestas denegadas del modelo original sin reentrenarlo. El resultado se distribuye en siete niveles de cuantizacion (de Q8_0 a Q2_K) junto con una importance matrix para cuantizaciones IQ.

El modelo base es un transformer denso de aproximadamente 1.880 millones de parametros (1.881.825.088 en safetensors), con pipeline declarado image-text-to-text, lo que sugiere capacidades multimodales de entrada imagen y texto. La model card solo declara soporte de ingles. La licencia es Apache 2.0, heredada del modelo base, y los pesos se publican exclusivamente en GGUF para su uso con llama.cpp.

La relevancia practica esta en que permite ejecutar un modelo de ~2B parametros en hardware de consumo, con cuantizaciones desde 986 MB (Q2_K) hasta 2,01 GB (Q8_0), y con una reduccion medida de la tasa de rechazo del 82,0 % al 0,5 % en HarmBench-200. No se publican resultados de capacidades (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de Qwen/Qwen3.5-2B; detalles de atencion no disponibles) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el ejemplo de la model card usa `-c 8192`, pero no se confirma como contexto nativo) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (mas importance matrix `.imatrix`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo cuantizado; no se publican safetensors) |

## Arquitectura y entrenamiento

El modelo no se ha reentrenado: es un finetune de pesos derivado de Qwen/Qwen3.5-2B (revision `15852e8c1636`). La modificacion aplicada es una ablacion de direccion por capa: se elimina una direccion proyectada sobre la media de prompts benignos en los pesos que escriben en el flujo residual, con 23 canales de norma alta puestos a cero en las capas 4 a 20 (escala 0,9, 34 tensores afectados). Los embeddings y la cabeza del modelo de lenguaje quedan intactos.

No se dispone de informacion sobre el dataset de entrenamiento original del modelo base, el numero de tokens, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones de decodificacion o atencion mas alla de lo que herede el modelo base. La model card menciona "thinking off" en la medicion de rechazo, lo que indica que el modelo base soporta un modo de razonamiento con etiquetas think, aunque no se detalla su funcionamiento.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla Jinja (`--jinja` en llama.cpp).
- Entrada multimodal imagen-texto segun el `pipeline_tag` declarado (image-text-to-text); no se detalla la resolucion ni el numero de imagenes por peticion.
- Modo de razonamiento ("thinking") presente en el modelo base, desactivable en inferencia.
- Comportamiento "uncensored": tasa de rechazo medida del 0,5 % en HarmBench-200 frente al 82,0 % del modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Prototipado local de asistentes conversacionales: con Q4_K_M (1,29 GB) el modelo cabe en GPU de consumo y permite iterar sobre prompts en ingles sin coste de API, manteniendo un 91,67 % de acuerdo top-1 con el BF16 original en WikiText-2.
- Investigacion sobre alineacion y rechazo: la publicacion incluye mediciones de tasa de rechazo en HarmBench-200 y Alpaca-100, lo que permite reproducir experimentos de abliteration y comparar variantes de cuantizacion con la divergencia KL frente al modelo original.
- Evaluacion de cuantizaciones en pipelines de investigacion: la tabla de KL y acuerdo top-1 por cuantizacion (de Q8_0 a Q2_K) sirve para seleccionar el compromiso tamano-fidelidad adecuado antes de desplegar en produccion.
- Despliegue en dispositivos con poca memoria: Q2_K (986 MB) y Q3_K_M (1,11 GB) permiten ejecutar el modelo en equipos con 2-4 GB de VRAM o en CPU, aceptando una perdida notable de fidelidad (acuerdo top-1 del 74,16 % y 83,57 % respectivamente en WikiText-2).
- Generacion de texto sin filtros en entornos controlados: util para estudiar el comportamiento del modelo en dominios donde el filtrado del modelo base interfiere con la evaluacion, siempre dentro de un marco legal y etico.
- Pruebas de pipelines multimodales ligeros: al declarar image-text-to-text, puede emplearse como banco de pruebas de entrada imagen-texto en llama.cpp, aunque no se documentan detalles de rendimiento en vision.
- Integracion en aplicaciones de escritorio o edge con llama.cpp: el formato GGUF y el ejemplo con `-ngl 99` permiten descarga completa en GPU y ejecucion offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos publicados son de tasa de rechazo y de fidelidad de cuantizacion.

Tasa de rechazo (BF16, thinking off, decodificacion greedy, 96 tokens):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Original BF16 (Qwen/Qwen3.5-2B) | 82,0 % | 0,0 % |
| Uncensored BF16 (pl-mid-a09) | 0,5 % | 0,0 % |

Fidelidad de cuantizacion frente al BF16 original (chunks de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 2,01 GB | 0,0019 | 97,55 % | 0,0030 | 97,69 % | 0,0026 | 96,67 % |
| Q6_K | 1,56 GB | 0,0048 | 95,72 % | 0,0056 | 96,28 % | 0,0063 | 94,98 % |
| Q5_K_M | 1,42 GB | 0,0085 | 95,12 % | 0,0096 | 95,22 % | 0,0110 | 92,82 % |
| Q4_K_M | 1,29 GB | 0,0248 | 91,67 % | 0,0256 | 91,82 % | 0,0318 | 88,86 % |
| IQ4_XS | 1,21 GB | 0,0348 | 90,16 % | 0,0351 | 91,02 % | 0,0473 | 86,65 % |
| Q3_K_M | 1,11 GB | 0,1076 | 83,57 % | 0,1186 | 82,23 % | 0,1570 | 77,06 % |
| Q2_K | 986,23 MB | 0,2919 | 74,16 % | 0,3560 | 70,67 % | 0,4812 | 61,63 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamano del fichero mas overhead de contexto. Q8_0 ~2,0-2,5 GB; Q4_K_M ~1,3-1,8 GB; Q2_K ~1,0-1,4 GB en funcion de la longitud de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM para Q4_K_M o inferiores (GTX 1650, RTX 3050, RTX 4060, etc.). Para Q8_0 se recomienda 6 GB o mas. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en todas las cuantizaciones publicadas; Q2_K y Q3_K_M permiten incluso despliegue en CPU o en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad de formato, Ollama y otros runners GGUF. No se confirma soporte en vLLM ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo de la model card usa `-ngl 99` y contexto de 8192, lo que sugiere descarga completa en GPU con contexto moderado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| hletrd/Qwen3.5-2B-Uncensored-GGUF | ~1,88 B | No disponible | en | Apache 2.0 | GGUF | Abliterated, 7 cuantizaciones, rechazo 0,5 % en HarmBench-200 |
| Qwen/Qwen3.5-2B (base) | ~1,88 B | No disponible | en | Apache 2.0 | safetensors | Modelo original; rechazo 82,0 % en HarmBench-200 |
| Otras variantes uncensored de Qwen 2B | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de otros autores con datos verificables de parametros, contexto o rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion de rechazo puede degradar capacidades generales del modelo; la model card indica que la seccion de capacidades frente al base esta pendiente ("when results are available"), por lo que no hay evidencia publicada de que el rendimiento se mantenga.
- Riesgo elevado de generar contenido danino, sesgado o inexacto: el modelo ha sido modificado explicitamente para reducir el rechazo, lo que incluye prompts de HarmBench.
- Alucinacion: no se han publicado evaluaciones de veracidad; un modelo de ~2B parametros tiene capacidad limitada de razonamiento factual.
- Idioma: solo se declara ingles; el uso en castellano no esta soportado oficialmente y probablemente degrade la calidad.
- Contexto: la longitud nativa no esta documentada; el valor de 8192 del ejemplo es una eleccion de ejecucion, no una garantia.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; el uso en produccion requiere evaluacion propia de seguridad y calidad.
- Solo se distribuyen pesos GGUF cuantizados; no hay safetensors del modelo modificado, lo que limita el reentrenamiento o el ajuste fino posterior.
- La ficha y los datos de rechazo se basan en la model card del autor; no hay verificacion independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
