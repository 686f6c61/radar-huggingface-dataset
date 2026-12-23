# ijmh/Glimmer-Code-Python-LoRA

## Resumen

Glimmer Code · Python LoRA es un adaptador LoRA de rango 8 publicado por el usuario ijmh sobre el modelo base Muse-Glimmer-1.5-30B-Slim-GGUF. Su propósito es especializar un modelo de 30.000 millones de parámetros en la generación y reparación de expresiones cortas de Python, así como en consultas SQLite y trazado de código. El adaptador pesa 5,17 MB y se distribuye en formato GGUF para su uso con llama.cpp, lo que permite aplicarlo sobre una cuantización IQ2 del modelo base de 7,99 GB.

La relevancia de esta ficha radica en que documenta un caso de especialización mediante LoRA de bajo rango sobre un modelo grande cuantizado agresivamente, con evaluación reproducible en una GPU de consumo de 12 GB (RTX 3060). El autor publica resultados detallados frente al modelo base y frente a respuestas guardadas de GPT-6 Luna en 54 tareas, incluyendo tiempos de inferencia y consumo de memoria.

Se trata de un artefacto experimental con 0 descargas y 0 likes en el momento de la consulta, orientado a un nicho muy concreto (expresiones Python breves) y con una evaluación de alcance limitado que el propio autor advierte que no permite establecer paridad general en programación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8) sobre transformer del modelo base Muse-Glimmer-1.5-30B-Slim |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 30B (recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | 16.384 tokens en las pruebas locales; estudio adicional a 128K |
| Tipos de cuantizacion | Adaptador en GGUF; base en IQ2 (7,99 GB) y comparado con Ora 2.5 bpw |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador: glimmer-slim-python-r8.gguf) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 sobre la capa de salida del modelo base Muse-Glimmer-1.5-30B-Slim, una variante cuantizada en IQ2 con vocabulario inglés remapeado. El autor indica explícitamente que el adaptador depende de ese vocabulario remapeado de Slim y que es incompatible con Glimmer de vocabulario completo, Mix-12G y Ora. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable no está en la arquitectura del modelo sino en el enfoque de especialización: un adaptador de 5,17 MB que modifica el comportamiento de un modelo de 30B cuantizado a IQ2 para tareas de expresiones Python cortas, con un coste de memoria adicional mínimo. Las pruebas se realizaron con llama.cpp b13494, todas las 53 capas en GPU, KV cache Q8_0, Flash Attention y prompt lookup 4/8, con decodificación greedy y un límite de 4.096 tokens de respuesta.

## Capacidades

- Generación y reparación de expresiones cortas de Python (12 completions y 12 repairs en el conjunto de evaluación).
- Generación de consultas SQLite de solo lectura.
- Trazado de código: predicción del valor de retorno de funciones Python (muestra de CRUXEval-O).
- Razonamiento de bajo esfuerzo con modo de razonamiento incluido en el recuento de tokens.
- Soporte de formato de expresión estricto, que favorece al adaptador especializado según el autor.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Reparación automática de expresiones Python en pipelines de CI: el adaptador corrige errores puntuales como off-by-one en límites de reintento, con un coste de 5,17 MB sobre un modelo ya desplegado.
- Generación de consultas SQLite de solo lectura: útil para asistentes de consulta sobre bases de datos sintéticas o de análisis, donde el adaptador recuperó consultas como latest_parcel_station.
- Trazado y depuración de código: predicción del valor de retorno de funciones Python para asistencia en revisión de código o generación de tests.
- Despliegue en GPU de consumo: cabe en una RTX 3060 de 12 GB con 53 capas en GPU y unos 3.900 MiB libres, lo que permite prototipado local sin infraestructura de datacenter.
- Evaluación comparativa de adaptadores LoRA: el repositorio incluye resultados, tiempos y respuestas individuales que sirven como referencia metodológica para medir especialización de bajo rango.
- Asistencia en entornos con presupuesto de memoria ajustado: al ser un adaptador GGUF de 5,17 MB sobre una base IQ2 de 7,99 GB, es adecuado para escenarios donde no cabe un modelo de 30B en precisión completa.
- Procesamiento de contexto largo en tareas de reparación: el estudio a 128K con ocho reparaciones sintéticas obtuvo 7/8 con el grader original, lo que permite explorar ventanas extensas en GPU de 12 GB.

## Benchmarks y rendimiento

| Suite (primer intento) | Slim base | Slim + Python LoRA | GPT-6 Luna |
|---|---:|---:|---:|
| Expresiones Python | 22/24 | 23/24 | 23/24 |
| Consultas SQLite | 4/6 | 5/6 | 6/6 |
| Muestra CRUXEval-O | 20/24 | 20/24 | 22/24 |

| Suite | Modelo local | tok/s mediana | Espera mediana | Tiempo total | Cortes | Min libre MiB |
|---|---|---:|---:|---:|---:|---:|
| Expresiones Python | Base | 26,01 | 21,76 s | 570,4 s | 0 | 3.926 |
| Expresiones Python | Con LoRA | 26,26 | 20,14 s | 606,3 s | 0 | 3.891 |
| Consultas SQLite | Base | 26,86 | 14,32 s | 90,4 s | 0 | 3.939 |
| Consultas SQLite | Con LoRA | 26,51 | 15,50 s | 99,5 s | 0 | 3.973 |
| Muestra CRUXEval-O | Base | 23,69 | 5,90 s | 462,7 s | 2 | 3.932 |
| Muestra CRUXEval-O | Con LoRA | 23,60 | 6,35 s | 278,3 s | 1 | 3.914 |

En el estudio local a 16K con 24 tareas Python más cinco preguntas de código y herramientas y dos búsquedas TypeScript, Slim + LoRA obtuvo 23/24 en Python y Ora 2.5 bpw 22/24; ambos pasaron las siete tareas adicionales. En el estudio a 128K, Slim + LoRA pasó 7/8 reparaciones sintéticas con el grader original, y una comprensión de conjunto rechazada pasó sus ocho comprobaciones de entrada tras una reescritura sintáctica equivalente.

## Requisitos de hardware

- VRAM estimada: base IQ2 de 7,99 GB más adaptador de 5,17 MB; en RTX 3060 de 12 GB quedaron entre 3.891 y 3.973 MiB libres durante las pruebas.
- GPU recomendadas: RTX 3060 de 12 GB validada por el autor; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB con las 53 capas en GPU.
- Opciones de despliegue: llama.cpp b13494 (validado), con KV cache Q8_0, Flash Attention y prompt lookup 4/8; no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: mediana de 23,6 a 26,9 tok/s según suite; espera mediana entre 5,90 s y 21,76 s; tiempos totales entre 90,4 s y 606,3 s por suite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Python (24 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slim + Python LoRA | Base 30B + LoRA r8 | 16K (probado), 128K (estudio) | 23/24 | Apache 2.0 | Hugging Face (0 descargas) |
| Slim base | Base 30B | 16K (probado) | 22/24 | Apache 2.0 | Hugging Face |
| Ora 2.5 bpw | No disponible | 16K (comparado) | 22/24 | No disponible | Hugging Face |
| GPT-6 Luna | No disponible | No disponible | 23/24 | Propietaria | API |

La comparación con GPT-6 Luna es una comparación de respuestas guardadas, con prompts ciegos y el mismo grader, pero sin presupuesto de tokens ni tiempos emparejados; el autor advierte que no permite establecer paridad general en programación.

## Limitaciones y advertencias

- El adaptador depende del vocabulario inglés remapeado de Slim y es incompatible con Glimmer de vocabulario completo, Mix-12G y Ora.
- La evaluación es pequeña y especializada (54 tareas); el propio autor indica que no establece paridad general en programación.
- El grader acotado acepta solo un subconjunto limitado de Python y puede rechazar soluciones válidas; las comprobaciones individuales están distribuidas de forma desigual.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no documentado; las pruebas muestran fallos concretos como rechazar box-A en sticker o usar RANK() donde se requería DENSE_RANK().
- Limitación de idioma: solo inglés.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el modelo base y sus cuantizaciones deben verificarse por separado.
- Caveat de producción: 0 descargas y 0 likes; el autor no documenta validación fuera de una única RTX 3060 ni de llama.cpp b13494.
- El recuento de parámetros del modelo base está sin verificar y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Los tiempos provienen de una sola ejecución por configuración.

## Enlaces

- Hugging Face: https://huggingface.co/ijmh/Glimmer-Code-Python-LoRA
- Modelo base: https://huggingface.co/ijmh/Muse-Glimmer-1.5-30B-Slim-GGUF
- Reproducción: ./REPRODUCE.md
- Respuestas individuales: ./results.json
- Tiempos: ./timings.csv
- Comparación offline: ./benchmark.html
- Comparación local 16K: ./benchmarks/local-16k.md
- Estudio 128K: ./benchmarks/context.md
- Comparación de cuatro modelos: ./benchmarks/relay.md
- CRUXEval: https://github.com/facebookresearch/cruxeval
