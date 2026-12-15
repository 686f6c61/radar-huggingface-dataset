# akamotaco/gemma-4-31B-it-FITQ-5.0bpw

## Resumen

Ficha del checkpoint cuantizado `akamotaco/gemma-4-31B-it-FITQ-5.0bpw`, una version de 5,0 bits por peso (bpw) del modelo `google/gemma-4-31B-it` generada con el formato FITQ (Fewest-Instruction Trellis Quantization, version 1.0) de Morrowmake. El modelo base es un transformer denso multimodal de 60 capas y 31.000 millones de parametros, con 256K tokens de contexto nativo y 50 capas de atencion deslizante mas 10 globales con `k_eq_v`.

El checkpoint ocupa un unico contenedor `model.fitq` de 21,737 GB (20,24 GiB en disco, 19,684 GiB de pesos de texto en GPU) e incluye la torre de vision completa en INT8 (356 tensores). Esta disenado para ser compatible con tensor parallelism en configuraciones TP=1, TP=2 y TP=4 gracias a la opcion `--tp-safe 4`, lo que permite repartir los pesos de texto en dos GPU de 16 GB (unos 9,84 GiB por GPU) manteniendo el contexto nativo de 256K.

La relevancia practica del checkpoint es que reduce el modelo original en BF16 a una huella de aproximadamente 20 GiB con perdida de calidad medida y documentada: frente al original BF16, la evaluacion held-out en 6 dominios reporta un incremento de perplejidad de +0,86% en modo A8 y de -0,22% en modo A16, con un Top-1 Match del 88,65% y 90,49% respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (60 capas; 50 de atencion deslizante + 10 globales con `k_eq_v`), torre de vision embebida |
| Parametros totales | 31.000 millones (modelo base `google/gemma-4-31B-it`) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens nativos |
| Tipos de cuantizacion | FITQ 1.0 a 5,0 bpw; mezcla de precisiones guiada por Hessian (`t3p5`, `t4`, `t5`, `t6`, `plain8`, `int8row`); torre de vision en INT8 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor unico `model.fitq` (formato FITQ 1.0); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal de 60 capas con atencion hibrida: 50 capas de atencion deslizante y 10 capas de atencion global, con el mecanismo `k_eq_v` (claves iguales a valores) en las capas globales. Incorpora una torre de vision que en este checkpoint se conserva en INT8 con proyecciones `int8row` y normas y embeddings exactos (356 tensores de vision). El contexto nativo es de 256K tokens.

El proceso de cuantizacion se realizo con el convertidor oficial de `Morrowmake/fitq` sobre el modelo BF16, en una NVIDIA RTX PRO 6000 Blackwell de 96 GB de VRAM, con los parametros `--bpw 5.0 --quality max --vision int8 --tp-safe 4` y esfuerzo `2x`. La calibracion uso un corpus de 6 dominios (chat, code, math, multilingual, structured, tools) de 256 filas por 2.048 tokens, es decir, 524.288 tokens, con redondeo guiado por Hessian bidireccional (`H_in` + `H_out`) y Hessian de la cabeza de salida. El reparto de precisiones sobre los 1.430 tensores es: 409 empaquetados (`t3p5`: 14, `t4`: 67, `t5`: 170, `t6`: 158), 2 `plain8`, 192 `int8row`, 586 exactos y 241 de signos. El 80% de los tensores empaquetados quedan en `t5`/`t6`. La verificacion `fitq verify` pasa sobre los 1.430 tensores con 5.147.872 escalas FP16 finitas y 0 reejecuciones por truncamiento del codificador. La opcion `--tp-safe 4` limita los bloques de rotacion Hadamard en proyecciones particionadas por columnas para que el tensor parallelism no corte bloques de rotacion.

## Capacidades

- Generacion de texto conversacional multimodal (pipeline `image-text-to-text`).
- Razonamiento y matematicas: el dominio `math` de la evaluacion held-out alcanza un Top-1 Match del 98,67% en modo A8.
- Generacion de codigo: dominio `code` con Top-1 Match del 92,80% (A8) y 94,56% (A16).
- Soporte de tool calling / function calling: dominio `tools` con Top-1 Match del 96,27% (A8).
- Salidas estructuradas: dominio `structured` con Top-1 Match del 88,39% (A8).
- Capacidades multilingues: el dominio `multilingual` esta presente en la evaluacion, aunque la lista de idiomas soportados no esta disponible.
- Compatibilidad nativa con tensor parallelism TP=1, TP=2 y TP=4.
- Capacidades especiales adicionales del modelo base (modo thinking, audio, etc.): no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite mantener historiales largos y documentos de referencia en la misma ventana sin truncar. El dominio `chat` de la evaluacion held-out muestra un Top-1 Match del 82,50% en A8 y 84,02% en A16.
- Generacion de codigo en produccion: con Top-1 Match del 92,80% en `code` (A8) y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision, generacion de tests o parcheo asistido.
- Asistentes con function calling: el dominio `tools` alcanza un 96,27% de Top-1 Match en A8, lo que lo hace adecuado para agentes que invocan APIs y ejecutan pasos encadenados.
- Extraccion y generacion de datos estructurados: el dominio `structured` obtiene un 88,39% de Top-1 Match en A8, util para convertir texto libre en JSON, tablas o formularios.
- Razonamiento matematico y resolucion de problemas: el dominio `math` alcanza un 98,67% de Top-1 Match en A8, con 0 flips de alta confianza, adecuado para tutoria o verificacion de calculos.
- Despliegue en infraestructura limitada: al ocupar 19,684 GiB de pesos de texto, cabe en una sola GPU de 24-32 GB o en dos GPU de 16 GB con TP=2 (unos 9,84 GiB por GPU), lo que permite servir un modelo de 31B en hardware de gama media.
- Procesamiento de imagenes y texto combinados: al conservar la torre de vision en INT8, puede usarse en tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Publica una evaluacion held-out de calidad de cuantizacion frente al original BF16 en 6 dominios (48 documentos, 33.087 tokens puntuados, 19.477 tokens de alta confianza con p>=0,90, acumulacion FP32).

Resumen global:

| Modo | Forward KL (media) | KL Macro | KL Mediana | Rev KL (media) | Top-1 Match | Top-5 Match | HC Flips (p>=0,90) | Delta PPL vs original |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FITQ 5.0 bpw, A8 (FP32, 48 docs) | 0,2678 | 0,2290 | 0,1169 | 0,2591 | 88,65% | 97,41% | 1,46% (285) | +0,86% |
| FITQ 5.0 bpw, A16 (FP32, 48 docs) | 0,1834 | 0,1649 | 0,0566 | 0,1792 | 90,49% | 98,24% | 0,94% (183) | -0,22% |

Por dominio en modo A8:

| Dominio | Docs | Tokens puntuados | KL media | KL macro | Rev KL | Top-1 | HC Flips | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| chat | 8 | 8.931 | 0,3794 | 0,3673 | 0,3683 | 82,50% | 1,55% (63) | -1,33% |
| code | 8 | 5.513 | 0,1752 | 0,1563 | 0,1534 | 92,80% | 1,22% (51) | -6,62% |
| math | 8 | 6.415 | 0,0116 | 0,0145 | 0,0113 | 98,67% | 0,00% (0) | -0,74% |
| multilingual | 8 | 6.093 | 0,5264 | 0,6423 | 0,5216 | 80,75% | 4,18% (110) | +6,89% |
| structured | 8 | 3.910 | 0,2731 | 0,1617 | 0,2621 | 88,39% | 2,17% (51) | +9,93% |
| tools | 8 | 2.225 | 0,0705 | 0,0317 | 0,0736 | 96,27% | 0,56% (10) | +2,38% |

Por dominio en modo A16 (solo datos disponibles parcialmente en la informacion proporcionada):

| Dominio | Docs | Tokens puntuados | KL media | KL macro | Rev KL | Top-1 | HC Flips | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| chat | 8 | 8.931 | 0,2974 | 0,2895 | 0,2945 | 84,02% | 1,13% (46) | +1,21% |
| code | 8 | 5.513 | 0,1363 | 0,1174 | 0,1152 | 94,56% | 0,89% (37) | -6,16% |
| math, multilingual, structured, tools | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 19,684 GiB de pesos de texto en GPU; el contenedor completo en disco ocupa 21,737 GB (20,24 GiB). Con contexto de 256K hay que sumar la cache KV, no cuantificada en esta informacion.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) fue la usada para la conversion. Para inferencia, una GPU de 24-32 GB o un sistema con memoria unificada de 32 GB+ puede alojar el modelo completo.
- Multi-GPU: con TP=2, unos 9,84 GiB de pesos de texto por GPU, compatible con 2x 16 GB o 2x 20 GB. Soporta TP=1, TP=2 y TP=4.
- Cabe en GPU consumer: si, en tarjetas de 24 GB (RTX 3090, RTX 4090) o 32 GB (RTX 5090), siempre que se ajuste la cache KV al contexto deseado.
- Opciones de despliegue: la model card solo documenta la libreria `fitq` y el convertidor `Morrowmake/fitq`; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Los unicos datos comparativos son frente al modelo original `google/gemma-4-31B-it` en BF16, con los resultados de la tabla de benchmarks anterior (Delta PPL de +0,86% en A8 y -0,22% en A16, Top-1 Match de 88,65% y 90,49%).

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `akamotaco/gemma-4-31B-it-FITQ-5.0bpw` | 31B denso | 256K | FITQ 5,0 bpw | Apache 2.0 | Hugging Face (43 descargas, 0 likes) |
| `google/gemma-4-31B-it` (original BF16) | 31B denso | 256K | BF16 | No disponible en la informacion | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: en modo A8 el Delta PPL global es +0,86% y el Top-1 Match baja al 88,65%; en modo A16 el Delta PPL es -0,22% con Top-1 Match del 90,49%.
- Los dominios mas afectados son `multilingual` (Delta PPL +6,89%, 4,18% de flips de alta confianza) y `structured` (Delta PPL +9,93%, 2,17% de flips), por lo que conviene validar la calidad en esos casos antes de produccion.
- La lista de idiomas soportados no esta disponible; el comportamiento multilingue es el mas degradado en la evaluacion.
- La licencia es Apache 2.0 segun la model card, pero no se detallan restricciones adicionales del modelo base en la informacion proporcionada.
- El formato FITQ 1.0 es propio de `Morrowmake/fitq`; no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita las opciones de despliegue a las herramientas de ese ecosistema.
- El checkpoint tiene un uso muy bajo (43 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que no hay validacion comunitaria extensa.
- No se han publicado datos de latencia, throughput ni requisitos de cache KV para el contexto de 256K.
- Riesgo de alucinacion y sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/akamotaco/gemma-4-31B-it-FITQ-5.0bpw
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio del formato FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- SHA-256 de `model.fitq`: `5534a4fb9dc93a7c85938e6d77f3d55ce16df08ed92662c0fc2b0c4ccb55d8f3`
- SHA-256 de los pesos: `c21058188b12894b26341cc2a9e9a3950bc8055c00e5325b01e9bccb9c9fa775`
