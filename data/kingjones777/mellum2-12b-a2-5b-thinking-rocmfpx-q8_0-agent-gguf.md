# kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-AGENT-GGUF

## Resumen

Mellum2-12B-A2.5B-Thinking es un modelo de lenguaje de arquitectura Mixture-of-Experts desarrollado por JetBrains, orientado a generacion de codigo, completado de codigo y razonamiento. Esta ficha describe una cuantizacion GGUF de 8 bits publicada por el usuario kingjones777, derivada del checkpoint oficial en precision BF16 y adaptada especificamente para GPU AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo).

El artefacto emplea tipos de tensor propietarios de ROCmFPX (ftype 115, `Q8_0_ROCMFPX_AGENT`), con 8,4 bits por peso de media y un tamano de 11,88 GiB. El modelo base declara 12.149.923.072 parametros totales y un diseno MoE con aproximadamente 2.500 millones de parametros activos, segun la nomenclatura A2.5B. Su relevancia radica en que permite ejecutar un MoE de 12B en hardware de memoria unificada de gama alta de consumo, algo que solo es viable con cuantizacion agresiva y soporte de kernel especifico.

Conviene subir una advertencia desde el principio: el archivo no carga con `llama.cpp` estandar. Requiere un fork que incluya tanto la arquitectura `mellum` (no integrada en upstream, PR 23966 pendiente) como los tipos ROCmFP4, ademas de compilar con `-DGGML_HIP=ON` y `-DGPU_TARGETS=gfx1151`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (arquitectura `mellum`, no integrada en llama.cpp upstream) |
| Parametros totales | 12.149.923.072 |
| Parametros activos | ~2.500 millones (segun la nomenclatura A2.5B del modelo base; cifra exacta no disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (8,5 bpw) y ROCmFPX 8-bit (8,25 bpw); routers, normas y escalas en FP32. ftype 115 (`Q8_0_ROCMFPX_AGENT`) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (un solo archivo de 11,88 GiB, 12.754.958.400 bytes, 8,39 bpw) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de JetBrains con 12.149.923.072 parametros totales y aproximadamente 2,5B activos por token. La arquitectura, denominada `mellum` en el ecosistema GGUF, no esta fusionada en `llama.cpp` upstream: existe un PR abierto, el 23966, pendiente de integracion. Esto implica que los conversores y kernels de inferencia deben proceder de un fork.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. De la model card de la cuantizacion se deduce que el checkpoint original se distribuye en BF16 (24.311.969.856 bytes, equivalente a 16 bits por peso) y que la conversion a GGUF Q8_0 se verifico byte a byte contra el blob de origen. El proceso de cuantizacion reparte los tensores en tres grupos: expertos, atencion, cabeza de salida y embedding de entrada en Q8_0 a 8,5 bpw (7,11 GB); expertos y atencion en ROCmFPX de 8 bits a 8,25 bpw (5,62 GB); y routers, normas y escalas en FP32 (18 MB). La variante AGENT conserva mas tensores en Q8_0 real en lugar del tipo empaquetado de 8 bits, lo que segun el autor mejora la aceptacion de borradores MTP en modelos que tienen esa cabeza. Mellum2 no dispone de cabeza MTP, por lo que la diferencia entre las dos variantes de 8 bits es marginal.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento explicito mediante la variante Thinking del modelo base. La model card menciona etiquetas think que consumen presupuesto de generacion.
- Completado y generacion de codigo, con etiquetas de especializacion `code` y `code-completion` en el repositorio.
- Razonamiento aritmetico y de conocimiento factual basico: en las comprobaciones del autor, 17x23 devuelve 391, "capital of Japan" devuelve Tokyo y "days in 2024" devuelve 366, con un presupuesto de 1024 tokens.
- Inferencia conversacional en un solo turno o multi-turno a traves de `llama-server`, con formato compatible con endpoints (`endpoints_compatible`).
- Ejecucion en GPU AMD mediante ROCm con kernels HIP, dirigida a gfx1151.
- Capacidades de tool calling o function calling: no evaluadas ni documentadas en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: la variante se etiqueta AGENT, pero no hay evaluacion publicada que lo respalde.
- Multilingue: solo ingles declarado. No se documentan capacidades de vision ni audio.

## Casos de uso

- Autocompletado de codigo en IDE: el modelo esta etiquetado como `code-completion` y puede servirse localmente con `llama-server`, exponiendo un endpoint compatible con clientes que hablan protocolo OpenAI. Apropiado para equipos que exigen que el codigo no salga de la maquina del desarrollador.
- Asistente de programacion en estaciones de trabajo con Ryzen AI MAX+ 395: con 11,88 GiB de modelos y unos 74 tok/s de decodificacion, un asistente interactivo puede mantenerse residente en la NPU/GPU integrada sin depender de la nube. La memoria unificada del SoC (hasta 128 GB segun configuracion del fabricante) permite coexistir con otras cargas.
- Generacion de explicaciones y documentacion tecnica: el modo Thinking produce trazas de razonamiento antes de la respuesta final, util para generar explicaciones paso a paso de fragmentos de codigo o de decisiones de diseno.
- Prototipado de pipelines de agentes: aunque la evaluacion de tool calling no esta publicada, el formato `endpoints_compatible` permite conectar el servidor a frameworks de agentes y validar empiricamente el comportamiento antes de comprometerse con una integracion en produccion.
- Revision de codigo en pre-commit o CI local: con una cuantizacion de 8 bits y 74 tok/s, es viable un paso de revision que resuma diffs o señale riesgos en entornos self-hosted sin coste por token.
- Investigacion sobre cuantizacion y kernels ROCm: el repositorio sirve como caso de prueba reproducible para tipos ROCmFP4/ROCmFPX sobre gfx1151, con mediciones comparativas de tres variantes (4-bit COHERENT a 104,99 tok/s, 8-bit AGENT a 74,41 tok/s y 8-bit plain a 75,72 tok/s) tomadas con el mismo binario y mediana de tres ejecuciones.
- Evaluacion comparativa de MoE en hardware de consumo: util para estudiar el compromiso precision/rendimiento entre 4 y 8 bits en una arquitectura MoE de 12B, dado que el autor publica bpw y velocidades de decodificacion comparables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones equivalentes.

Lo unico publicado son metricas de eficiencia de la cuantizacion sobre un Ryzen AI MAX+ 395 (gfx1151, ROCm 7.2.4), con mediana de tres ejecuciones y descarte de la de calentamiento:

| Variante | ftype | Tamano | bpw | Decodificacion (mediana) | Rango |
|---|---|---|---|---|---|
| 4-bit COHERENT | 102 | 6,49 GiB | 4,59 | 104,99 tok/s | 104,96 - 105,73 |
| 8-bit AGENT | 115 | 11,88 GiB | 8,39 | 74,41 tok/s | 74,36 - 74,42 |
| 8-bit plain | 111 | 11,70 GiB | 8,27 | 75,72 tok/s | 75,72 - 75,73 |

El autor advierte que la variante AGENT es ligeramente mas lenta que la 8-bit plana (74,41 frente a 75,72 tok/s) y que ninguna de las dos se acerca a los 104,99 tok/s de la 4 bits. Tambien se indica que no se midio perplexity, no se hizo A/B de calidad contra el original, ni se probo contexto largo ni tool calling.

## Requisitos de hardware

- VRAM/memoria unificada: 11,88 GiB para el archivo completo. Con overhead de contexto y buffers de activacion, planificar al menos 14-16 GiB de memoria accesible por la GPU. La variante 4-bit del mismo autor ocupa 6,49 GiB.
- GPU validadas: AMD Ryzen AI MAX+ 395 (Strix Halo, gfx1151). El autor verifico compilacion limpia el 2026-08-27 en gfx1151 con `llama-server` generando texto coherente.
- Otras GPU AMD: no documentadas. El repositorio fija `-DGPU_TARGETS=gfx1151`; otras arquitecturas requeririan recompilar y no estan validadas.
- GPU NVIDIA: no compatibles con esta cuantizacion, ya que los tipos ROCmFP4/ROCmFPX son especificos de ROCm/HIP.
- Cabe en GPU de consumo: si, en equipos con 16 GiB o mas de memoria unificada dedicados a GPU. Los 12,15B totales y 11,88 GiB lo descartan en tarjetas de 8 o 12 GB, incluida RTX 4090, aunque en esa gama habria que recurrir al modelo base en otro formato.
- Opciones de despliegue: exclusivamente `llama.cpp` compilado desde el fork `kingjones30/ROCmFPX` (rama `main`), con `cmake -B build -DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release` y objetivos `llama-server` y `llama-quantize`. No soportado por vLLM, TGI, Ollama ni `llama.cpp` estandar, que devuelve "invalid ggml type 103".
- Latencia y throughput: 74,41 tok/s de decodificacion (mediana) para esta variante en el hardware citado. Latencia de prefill y rendimiento con contexto largo no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato/cuantizacion | Licencia | Rendimiento en gfx1151 |
|---|---|---|---|---|---|---|
| Mellum2-12B-A2.5B ROCmFPX 8-bit AGENT (esta ficha) | 12,15B | ~2,5B | No disponible | GGUF, 11,88 GiB, 8,39 bpw | Apache 2.0 | 74,41 tok/s |
| Mellum2-12B-A2.5B ROCmFPX Q8_0 plain | 12,15B | ~2,5B | No disponible | GGUF, 11,70 GiB, 8,27 bpw | Apache 2.0 | 75,72 tok/s |
| Mellum2-12B-A2.5B ROCmFP4 4-bit COHERENT | 12,15B | ~2,5B | No disponible | GGUF, 6,49 GiB, 4,59 bpw | Apache 2.0 | 104,99 tok/s |
| JetBrains/Mellum2-12B-A2.5B-Thinking (original BF16) | 12,15B | ~2,5B | No disponible | BF16, 24,31 GB | Apache 2.0 | No disponible en gfx1151 |

No hay datos en la informacion proporcionada para comparar contra modelos de otros fabricantes de la misma categoria. Los benchmarks de calidad de Mellum2 frente a alternativas tampoco estan disponibles.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo exige un fork concreto de `llama.cpp`. Upstream ni siquiera reconoce la arquitectura `mellum`. El autor emplaza explicitamente a ignorar los comandos de uso autogenerados por Hugging Face, que no funcionan.
- Dependencia de hardware: los tipos ROCmFPX solo tienen sentido en AMD gfx1151. En otras GPU el archivo es inutilizable sin recalificar o reconvertir.
- Sin evaluacion de calidad: no hay perplexity, ni A/B contra el checkpoint BF16, ni evaluacion de tool calling, ni pruebas de contexto largo. Las comprobaciones publicadas son preguntas de hechos memorizados (una multiplicacion, una capital, un calculo de calendario), que son necesarias pero insuficientes para validar calidad.
- Modo thinking y presupuesto de tokens: con un presupuesto corto, el modelo puede gastarlo integro dentro de las etiquetas think y devolver un contenido vacio. El autor recomienda al menos 1024 tokens; en produccion conviene fijar un presupuesto minimo y monitorizar respuestas vacias.
- Monolingue: solo ingles declarado. No se recomienda para generar o atender peticiones en castellano sin evaluacion previa.
- Sesgos y alucinaciones: no hay evaluacion publicada de sesgos ni de tasa de alucinacion. Dado el uso previsto en codigo, conviene validar todo el codigo generado con tests antes de integrarlo.
- Licencia: Apache 2.0 heredada del modelo base, que permite uso comercial con las obligaciones habituales de atribucion y aviso. El credito del modelo corresponde a sus autores originales.
- Estado del repositorio: 125 descargas y 0 likes en el momento de la consulta, con ultima actualizacion el 2026-12-27. Es un artefacto de comunidad, sin garantia de mantenimiento.
- Vocabulario del archivo: el sufijo AGENT sugiere preparacion para cargas de agente, pero no existe documentacion tecnica que lo respalde ni benchmark que lo cuantifique.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-AGENT-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking
- Variante 4-bit COHERENT: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFP4-GGUF
- Variante 8-bit plain: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-GGUF
- Fork de runtime recomendado: https://github.com/kingjones30/ROCmFPX
- Upstream ROCmFPX: https://github.com/charlie12345/ROCmFPX
- PR de arquitectura `mellum` en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/23966
