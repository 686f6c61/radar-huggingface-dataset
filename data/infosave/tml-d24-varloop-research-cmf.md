# infosave/TML-d24-varloop-research-cmf

## Resumen

TML-d24-varloop-research-cmf es la versión cuantizada y empaquetada en formato CMF del modelo TML-d24-varloop-research de Thinking Machines, un transformer con mezcla de expertos (MoE) de 26.400 millones de parámetros totales en el que las 12 capas centrales se ejecutan un número variable de veces en tiempo de inferencia. El modelo original es la variante de investigación "variable-looped" de Inkling 2 Mini, y este paquete lo distribuye como un único fichero de 15,12 GB para `cortiq`, un motor de inferencia escrito en Rust que no depende de Python ni de frameworks de aprendizaje automático.

El interés de esta ficha está en dos frentes. Por un lado, el mecanismo de bucles variables: el número de pasadas por las capas centrales es un conmutador en tiempo de ejecución (`--loops`), de modo que el mismo fichero ofrece entre 3.400 millones de parámetros activos por token (1 pasada) y 7.400 millones (5 pasadas), con un intercambio medido entre latencia y perplejidad. Por otro, el empaquetado: un único fichero CMF que contiene el modelo de lenguaje y el drafter DSpark de decodificación especulativa (la torre de visión no está incluida), ejecutable sobre CUDA, Vulkan, DX12, Metal y CPU.

La cuantización es de 4 bits para los expertos enrutados y las matrices densas de atención, con cabeza en 8 bits y drafter en 8 bits, partiendo de los expertos NVFP4 (capas 0-19) y MXFP8 (20-23) del release original. La licencia es Apache 2.0 y los idiomas declarados son inglés, ruso y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas centrales en bucle variable (looped transformer), 24 capas, 12 de ellas repetibles |
| Parametros totales | 26,4 mil millones |
| Parametros activos | 3,4 mil millones por token a 1 pasada; 5,4 a 3 pasadas; 7,4 a 5 pasadas (cada pasada añade ~1 mil millones) |
| Longitud de contexto | No disponible de forma explícita; se han medido prompts de hasta 32.768 tokens (lectura en 32,0 s en L4) |
| Tipos de cuantizacion | 4 bits (q4tp) en expertos enrutados, atención y matrices densas; cabeza 8 bits; drafter 8 bits; embeddings f16; routers, convoluciones, proyecciones de posición relativa y compuertas f32 |
| Idiomas soportados | Inglés, ruso, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (fichero único, contenedor propio de cortiq); el modelo base usa NVFP4/MXFP8 en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos en el que las 12 capas centrales se ejecutan repetidamente un número configurable de veces. El modelo base se entrenó con entre 1 y 5 pasadas, con predominio de 3 pasadas en el post-entrenamiento, lo que explica que 3 pasadas sea el valor por defecto y el punto de mejor equilibrio entre calidad y coste. Cada pasada adicional incrementa en aproximadamente 1.000 millones los parámetros activos por token, de ahí el rango de 3,4 a 7,4 mil millones.

El release original distribuye los expertos enrutados en NVFP4 (capas 0-19) y MXFP8 (capas 20-23); esta versión los decodifica y recodifica a q4tp. La atención, su compuerta de salida y las proyecciones de posición relativa se redondean con GPTQ sobre 3.072 tokens de prosa, Rust y Python ajenos a los textos de evaluación. El paquete incluye además el drafter DSpark para decodificación especulativa, que propone tokens verificados por el modelo en una sola llamada. No se dispone de información sobre el volumen total de tokens de entrenamiento ni sobre la composición exacta del dataset ni sobre las etapas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento: el modo de múltiples pasadas mejora la perplejidad (9,930 a 1 pasada frente a 9,218 a 5 pasadas en WikiText-2), lo que se traduce en mejor modelado de tareas de razonamiento complejo.
- Generación de código: medido con 78,2 tok/s con decodificación especulativa DSpark en código, frente a 50,6 tok/s sin ella.
- Generación de JSON estructurado: 68,7 tok/s con DSpark.
- Tool calling y function calling: etiquetado explícitamente en el modelo.
- Razonamiento multi-paso y agentes: la gestión de turnos permite que un agente continúe sin releer todo su prompt, leyendo solo lo nuevo.
- Multilingüe: inglés, ruso y chino.
- Decodificación especulativa integrada mediante el drafter DSpark.
- Conmutación en tiempo de ejecución del número de pasadas (1 a 5) para ajustar latencia y calidad.
- Ejecución sobre múltiples backends: CUDA, Vulkan, DX12, Metal y CPU.

## Casos de uso

- Razonamiento matemático y demostraciones: con `--loops 5` el modelo activa 7,4 mil millones de parámetros por token y alcanza la menor perplejidad medida (9,218), adecuado para tareas donde la precisión prima sobre la latencia, como la demostración de infinitud de primos que propone la propia model card.
- Generación de código en producción: el drafter DSpark eleva el throughput a 78,2 tok/s en código en una L4, lo que permite integrarlo en pipelines de revisión o autocompletado con latencia aceptable.
- Salida de JSON estructurado para APIs: 68,7 tok/s con DSpark en JSON, útil para extracción de datos, generación de respuestas de API y validación de esquemas.
- Agentes conversacionales multi-turno: la gestión incremental de turnos evita releer el prompt completo en cada paso, lo que reduce el coste de contexto en agentes de larga duración.
- Despliegue en hardware de consumo: el fichero de 15,12 GB cabe en una tarjeta de 24 GB (L4, RTX 4090, MacBook Air M4) y, con gestión híbrida de expertos, en tarjetas de 12 GB como la RTX 3060.
- Atención al cliente multilingüe: cobertura de inglés, ruso y chino con contexto largo (prompts de 32.768 tokens leídos en 32 s en L4).
- Inferencia en el borde sin Python: el motor cortiq en Rust permite desplegar en entornos sin stack de Python ni frameworks de ML, sobre CUDA, Vulkan, Metal o CPU.
- Prototipado rápido con ajuste de calidad/latencia: el conmutador `--loops` permite pasar de 98,5 tok/s (1 pasada) a 34,7 tok/s (5 pasadas) sin cambiar de fichero.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (12 ventanas de 512 tokens, CUDA, 3 pasadas salvo indicación):

| passes | WikiText-2 ppl | Referencia f32 | Decodificación, tok/s (L4) | Primer token tras 2.048 tokens, s | RTX PRO 6000: decodificación, tok/s |
|---:|---:|---:|---:|---:|---:|
| 1 | 9,930 | 9,784 | 98,5 | 0,61 | 271,0 |
| 2 | 9,627 | — | 66,7 | 0,99 | 174,6 |
| 3 | 9,239 | 9,134 | 50,6 | 1,37 | 127,9 |
| 4 | 9,231 | — | 41,4 | 1,80 | 101,3 |
| 5 | 9,218 | 9,118 | 34,7 | 2,21 | 83,9 |

Rendimiento por backend y caso (3 pasadas):

| Escenario | Medición |
|---|---|
| NVIDIA L4, CUDA, 3 pasadas | 50,9 tok/s; prompt de 2.048 tokens en 1,38 s; prompt de 32.768 tokens en 32,0 s |
| NVIDIA L4, CUDA, DSpark en código | 78,2 tok/s (frente a 50,6 sin DSpark) |
| NVIDIA L4, CUDA, DSpark en JSON | 68,7 tok/s |
| NVIDIA RTX PRO 6000 Blackwell | 129,5 tok/s; prompt de 2.048 tokens en 0,26 s; con DSpark en código, 232,1 tok/s |
| NVIDIA L4, Vulkan | 35,7 tok/s |
| MacBook Air M4 (24 GB), Metal | 25,1 tok/s |
| MacBook Air M4, CPU | 10,8 tok/s |

Calidad de la cuantización frente a la referencia f32:

| Métrica | q4tp (15,12 GB) | Referencia f32 (19,53 GB) |
|---|---|---|
| WikiText-2 ppl (512 tokens) | 9,239 | 9,134 |
| Perplejidad en Rust | 3,047 | 3,030 |
| Perplejidad en Python | 2,883 | 2,857 |
| WikiText-2, ventanas de 4.096 tokens | 7,580 | 7,499 |
| Vulkan (L4), WikiText-2 ppl | 9,237 | — |
| Vulkan (L4), ventanas de 4.096 tokens | 7,576 | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM: 15,12 GB para cargar el fichero completo en una sola tarjeta. Cabe en GPUs de 24 GB (NVIDIA L4, RTX 4090, RTX PRO 6000, Apple M4 de 24 GB).
- Tarjetas menores de 15,1 GB: con CUDA y cortiq 0.9.24 o superior, las capas densas, la cabeza y el drafter permanecen en la tarjeta y los expertos enrutados se reparten según frecuencia de acceso, con los menos usados en memoria de host mapeada. La página hermana Inkling-2-Mini-cmf reporta 63,3 tok/s en una RTX 3060 de 12 GB con este esquema; este fichero no se midió en tarjeta menor.
- GPUs recomendadas: NVIDIA L4 (50,9 tok/s a 3 pasadas), RTX PRO 6000 Blackwell (129,5 tok/s, 232,1 tok/s con DSpark en código). Apple M4 con Metal (25,1 tok/s) y CPU (10,8 tok/s).
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 4090, RTX 3090) y, con gestión híbrida de expertos, en tarjetas de 12 GB.
- Opciones de despliegue: cortiq 0.9.24 o superior (motor Rust, binarios precompilados para Linux, macOS y Windows); backends CUDA, Vulkan, DX12, Metal y CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Variables de entorno relevantes: `CMF_GPU`, `CMF_INKLING_PASSES`, `CMF_MAX_SEQ`, `CMF_GPU_VRAM_MB`, `CMF_HYB_HOST_EXPERTS`.
- Latencia y throughput: ver tabla de benchmarks. Primer token tras 2.048 tokens entre 0,61 s (1 pasada) y 2,21 s (5 pasadas) en L4; 0,26 s en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos por token | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|---|
| TML-d24-varloop-research-cmf (este) | 26,4 B | 3,4-7,4 B según pasadas | Hasta 32.768 tokens medidos | Apache 2.0 | CMF / cortiq | Bucles variables, DSpark, 15,12 GB |
| TML-d24-varloop-research (base) | 26,4 B | 3,4-7,4 B | No disponible | Apache 2.0 | Safetensors NVFP4/MXFP8 | Referencia f32, 19,53 GB |
| Inkling-2-Mini-cmf | No disponible | No disponible | No disponible | No disponible | CMF / cortiq | Modelo hermano; 63,3 tok/s en RTX 3060 de 12 GB |

No se dispone de datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) para comparar con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo base es un release de investigación ("research"), no un modelo afinado para producción; su comportamiento fuera de los idiomas declarados no está garantizado.
- Idiomas limitados a inglés, ruso y chino; no se declara soporte de español ni de otras lenguas.
- La torre de visión no está incluida en el fichero CMF, por lo que no hay capacidades multimodales en este paquete.
- La perplejidad depende del número de pasadas: a 1 pasada sube a 9,930 frente a 9,239 a 3 pasadas y 9,218 a 5; usar menos pasadas degrada la calidad.
- El modelo se entrenó predominantemente con 3 pasadas, por lo que otros recuentos pueden no reflejar el rendimiento de un modelo entrenado específicamente para ellos.
- La cuantización q4tp introduce una degradación medible frente a la referencia f32 (9,239 frente a 9,134 en WikiText-2; 3,047 frente a 3,030 en Rust), pequeña pero no nula.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- No se documentan sesgos conocidos en la información disponible.
- El formato CMF y el motor cortiq son específicos de este ecosistema; no hay compatibilidad declarada con vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- En tarjetas menores de 15,1 GB, los expertos en memoria de host incrementan la latencia por el tráfico de bus; este fichero no se midió en esas condiciones.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Thinking Machines antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/TML-d24-varloop-research-cmf
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Repositorio del motor cortiq y formato CMF: https://github.com/infosave2007/cmf
- Binarios precompilados de cortiq: https://github.com/infosave2007/cmf/releases
- Modelo hermano Inkling-2-Mini-cmf: https://huggingface.co/infosave/Inkling-2-Mini-cmf
- Gráfica de pasadas frente a perplejidad y velocidad: https://huggingface.co/infosave/TML-d24-varloop-research-cmf/resolve/main/assets/passes_en.png
- PR de transformers con el recuento de pasadas: transformers PR #51050
