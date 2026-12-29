# keptn/gemma4-31b-exl3

## Resumen

`keptn/gemma4-31b-exl3` es una cuantizacion comunitaria de `google/gemma-4-31B-it` realizada por el equipo KTQuant y publicada bajo el identificador `keptn`. No es un modelo nuevo: es un reempaquetado del modelo multimodal de Google (texto e imagen) en contenedores propietarios `.rad` con el metodo KTQ-v1 (Knapsack Trellis Quant), pensado para ejecutarse en el runtime Radiance 2.13.0 o superior sobre GPUs AMD RDNA4 (por ejemplo, Radeon AI PRO R9700).

El objetivo es reducir el peso de 58,26 GiB en BF16 a un rango de entre 17,40 GiB y 28,92 GiB segun el nivel de compresion elegido, manteniendo las torres de vision y video en BF16, los embeddings `token_embd` sin perdida y el borrador MTP de 4 capas propio de Google para decodificacion especulativa (hasta 6 tokens especulativos y un 4,72x de aceleracion en decodificacion con 2x R9700).

Su relevancia ahora es practica: permite servir un modelo de 31B con vision y contexto de 262K en una sola tarjeta de 32 GB o en dos tarjetas de 16-32 GB, algo imposible con los pesos BF16 originales, a cambio de una perdida medible en KLD y una dependencia fuerte de un stack de inferencia especifico (Radiance + radiance-ktq) que no es compatible con vLLM, llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de `google/gemma-4-31B-it` (torres de vision y video en BF16, LM con 60 capas y borrador MTP de 4 capas); detalles internos de atencion y FFN no disponibles |
| Parametros totales | 31B (segun el nombre del modelo base); desglose exacto por torre no disponible |
| Parametros activos | No es MoE segun la informacion disponible |
| Longitud de contexto | Hasta 262.144 tokens en TP2; 131.072 tokens en TP1 (`m425`, `m362`) segun la configuracion recomendada |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant) con asignacion de 0,125 bits y contenedores hibridos `cub` + `mad`/`hout`; activaciones FP16 puras; sin pesos `a8g128`; KV cache en `i8` en los perfiles recomendados; pesos BF16 en torres de vision/video y `token_embd` |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base es de Google, pero la ficha no lista idiomas) |
| Licencia | `gemma` (Gemma Terms of Use) |
| Formato de pesos | `.rad` (contenedores propietarios de Radiance); tamano de repo 359,3 GB; sumas de verificacion en `SHA256SUMS` |

Ademas, cinco variantes publicadas en el mismo repositorio con tamanos exactos:

| Variante | Tamano exacto |
|---|---|
| `gemma4-31b-ktq-v1-m687.rad` | 28,92 GiB |
| `gemma4-31b-ktq-v1-m575.rad` | 24,87 GiB |
| `gemma4-31b-ktq-v1-m487.rad` | 21,77 GiB |
| `gemma4-31b-ktq-v1-m425.rad` | 19,53 GiB |
| `gemma4-31b-ktq-v1-m362.rad` | 17,40 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `google/gemma-4-31B-it`: un transformer multimodal de 31B de parametros con capacidad de entrada imagen-texto y texto-video, 60 capas en el modelo de lenguaje y una cabeza LM con `softcap=30.0` en orden natural. La cuantizacion no altera la arquitectura: sustituye los pesos lineales por representaciones KTQ-v1 con un presupuesto de bits asignado por programacion dinamica tipo mochila (Knapsack DP) a 0,125 bits de granularidad entre las 60 capas, y usa contenedores hibridos `cub` (matrices densas) y `mad`/`hout` segun el tipo de tensor. Las activaciones se mantienen en FP16 puro y las torres de vision y video, junto con `token_embd`, se conservan en BF16 sin cuantizar.

Un elemento innovador clave es la preservacion del borrador MTP (multi-token prediction) de 4 capas de Google, que habilita decodificacion especulativa con `num-speculative-tokens: 6` y mantiene paridad exacta de tokens respecto a `spec=0`. El autor indica que el modelo base fue entrenado con RL sobre su plantilla nativa `<|turn>` (etiquetas think para el modo de razonamiento), por lo que la evaluacion de KLD se hace sobre documentos formateados con esa plantilla y no sobre texto plano.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, etapas de RLHF/DPO) en el material proporcionado. Tampoco se detalla el proceso de calibracion usado para derivar los factores KTQ-v1, mas alla de que el conjunto de evaluacion no se solapa con el de calibracion.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y en modo pensamiento (etiquetas think), con la plantilla nativa de Gemma 4.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), con torres de vision y video conservadas en BF16; el autor reporta OCR de vision en BF16 verificado en vivo.
- Procesamiento de video como modalidad de entrada, segun las torres BF16 preservadas en los contenedores.
- Llamadas a herramientas y function calling estructurado (verificado en la prueba en vivo con TP2).
- Flujos de agente y razonamiento multietapa mediante tool calls y modo pensamiento.
- Contexto largo: ventana verificada de 115,3K tokens en la prueba de aguja (needle) y configuracion recomendada de 262K en TP2.
- Decodificacion especulativa integrada con el borrador MTP de 4 capas (hasta 6 tokens especulativos, 4,72x de mejora en decodificacion).
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta capturas o fotos del usuario junto con texto y mantiene conversaciones multi-turno largas gracias a su ventana de 131K-262K tokens; la cuantizacion permite servirlo en una sola GPU de 32 GB en produccion.
- Analisis de documentos con OCR: la torre de vision en BF16 permite extraer texto de imagenes y combinarlo con razonamiento posterior; util en digitalizacion de facturas o formularios en flujos internos.
- Agentes con tool calling: el modelo soporta llamadas estructuradas a funciones y razonamiento multietapa (verificado en la prueba en vivo), adecuado para orquestar APIs en tareas de investigacion o automatizacion.
- Asistentes sobre codigo base o documentacion extensa: con 115K tokens de contexto verificados en la prueba de aguja, se puede inyectar un repositorio o manual completo y razonar sobre el sin trocear.
- Analisis de video o secuencias de imagenes: las torres de video se mantienen en BF16 y permiten tareas de descripcion o extraccion de informacion en clips cortos.
- Despliegue en hardware AMD RDNA4 on-premise: el caso de uso principal es servir un 31B multimodal en GPUs Radeon AI PRO R9700 o equivalentes, con TP1 en 32 GB o TP2 en dos tarjetas de 16-32 GB, algo que no cabe con los pesos BF16.
- Generacion aumentada por recuperacion con contexto largo: la combinacion de 262K de ventana y decodificacion especulativa 4,72x reduce el coste sobre corpus extensos ya indexados.

## Benchmarks y rendimiento

Los datos publicados son evaluaciones de fidelidad de cuantizacion (KLD de vocabulario completo frente a una referencia BF16 en el benchmark de chat nativo de Gemma 4, 35.602 posiciones, PPL de referencia 8,689) y rendimiento medido en RDNA4. No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Modelo / nivel | Tamano | KLD medio | Top-1 | PPL | KLD en razonamiento (ot+s1k) / Top-1 |
|---|---:|---:|---:|---:|---:|
| Referencia BF16 | 58,26 GiB | 0,000000 | 100,00% | 8,689 | 0,000000 / 100,00% |
| `m687` | 28,92 GiB | 0,018882 | 98,60% | 8,726 | 0,000735 / 99,48% |
| `m575` | 24,87 GiB | 0,031604 | 98,07% | 8,702 | 0,001008 / 99,28% |
| `m487` | 21,77 GiB | 0,041701 | 97,40% | 8,874 | 0,003547 / 99,05% |
| `m425` | 19,53 GiB | 0,052883 | 96,67% | 8,725 | 0,004722 / 98,49% |
| `m362` | 17,40 GiB | 0,088735 | 95,30% | 8,676 | 0,012619 / 97,63% |

Mediciones en vivo reportadas por el autor:

| Configuracion | Contexto | KV | Tokens/s en decodificacion | Notas |
|---|---|---:|---:|---|
| TP2, `m487`, R9700 x2 | 131K | i8 | 233,8 | MTP `spec=6`; 49,5 tok/s con `spec=0` (4,72x); prefill 1.703,7 tok/s en aguja de 115,3K |
| TP1, `m425`, 1x R9700 32 GB | 32K | i8 | 101,2 | Pools de 20,96 GiB de VRAM, 0 errores en runtime |

## Requisitos de hardware

- VRAM para pesos: entre 17,40 GiB (`m362`) y 28,92 GiB (`m687`) segun variante; hay que sumar KV cache (`i8` en los perfiles recomendados) y buffers de runtime.
- Perfiles recomendados por variante: `m687` y `m575` para 2x 32 GB en TP2; `m487` para 2x 16-32 GB en TP2; `m425` para una sola tarjeta de 32 GB en TP1 con `vision-tower-placement: ram`; `m362` para 1x 24 GB o 2x 16 GB.
- Cabe en GPU de consumo: no hay soporte documentado para GPUs NVIDIA de consumo; el runtime apunta a AMD RDNA4 (Radeon AI PRO R9700 mencionada explicitamente). Otras tarjetas de 24-32 GB con RDNA4 podrian encajar en `m362` o `m425`, pero no se confirma en la informacion disponible.
- GPUs validadas: Radeon AI PRO R9700 (`gfx1201`), configuraciones TP1, TP2 y TP4 en las pruebas publicadas. A100, H100 o RTX 4090 no aparecen en la ficha.
- Opciones de despliegue: exclusivamente Radiance 2.13.0+ con `radiance-ktq` `r0.7.14+` y variable de entorno `RADIANCE_KTQ_PREFILL=f16`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Nota de configuracion: no usar `tp: 3`, ya que 32 cabezas de atencion no son divisibles entre 3.
- Latencia y throughput: prefill de 1.703,7 tok/s en una aguja de 115,3K tokens (TP2) y decodificacion de 233,8 tok/s con `spec=6` en TP2; 101,2 tok/s en TP1 con `spec=6` y 32K de contexto.

## Comparativa con modelos similares

No hay datos de benchmarks de tareas para comparar de forma equitativa con otros modelos. La comparativa se limita a la relacion con el modelo base y otras cuantizaciones no disponibles en la informacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `keptn/gemma4-31b-exl3` (KTQ-v1) | 31B | 131K-262K | KLD medio 0,0189-0,0887 frente a BF16; Top-1 95,3-98,6% | gemma | Hugging Face, solo runtime Radiance |
| `google/gemma-4-31B-it` (BF16) | 31B | No disponible | Referencia (KLD 0, Top-1 100%) | gemma | Hugging Face, runtime estandar |
| Otras cuantizaciones comunitarias del mismo base (GGUF, AWQ, etc.) | 31B | No disponible | No disponible | gemma | No disponible en la informacion |
| Modelos comparables de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dependencia total de un runtime no estandar: los pesos `.rad` solo se cargan con Radiance 2.13.0+ y `radiance-ktq` r0.7.14+, lo que excluye vLLM, llama.cpp, Ollama y TGI; portabilidad practicamente nula.
- Licencia `gemma`: los Gemma Terms of Use imponen condiciones de uso comercial, redistribucion y notificacion; conviene revisarlos antes de un despliegue en produccion.
- Perdida de calidad medible: incluso en `m687` la KLD media es 0,018882 y el Top-1 baja al 98,60%; en `m362` la KLD sube a 0,088735 y el Top-1 al 95,30%, con KLD de razonamiento de 0,012619. La perdida en p99.9 (hasta 10,71 en `m362`) es relevante para tareas sensibles a la precision.
- El repo ocupa 359,3 GB al contener las cinco variantes; descargar solo la variante deseada para no necesitar ese espacio.
- Requiere GPU AMD RDNA4 para el rendimiento declarado; el rendimiento en otras arquitecturas no esta documentado.
- No hay informacion sobre sesgos, alucinacion o cobertura de idiomas del base en el material proporcionado; las advertencias habituales de un modelo generativo multimodal siguen aplicando.
- La evaluacion del autor usa un conjunto de calibracion distinto del de evaluacion, pero no se documenta el metodo de calibracion ni su variabilidad entre ejecuciones.
- La variante `tp: 3` esta explicitamente prohibida por la forma de las cabezas de atencion; una configuracion mal puesta puede fallar al arrancar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/gemma4-31b-exl3
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Runtime Radiance: https://git.stilldeadco.de/radiance/radiance-ro
- Plugin `radiance-ktq`: https://git.stilldeadco.de/ktquant/radiance-ktq
- Checksums: `SHA256SUMS` en el repositorio de Hugging Face
- Contacto citado por el autor: mail@ktquant.org (`@keptn42`, `@Hero422`)
