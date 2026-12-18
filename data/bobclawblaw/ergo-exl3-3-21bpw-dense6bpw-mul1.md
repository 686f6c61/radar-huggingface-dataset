# BobClawblaw/Ergo-EXL3-3.21bpw-dense6bpw-mul1

## Resumen

Ergo-EXL3-3.21bpw-dense6bpw-mul1 es una cuantizacion mixta de precision calibrada con Hessian (formato EXL3, codebook `mul1`) del modelo base `Amazon-FMR/Ergo-bf16`, un transformer MoE de 1,1 billones de parametros totales y 55.000 millones activos, con 64 capas, 256 expertos enrutados mas un experto compartido y una ventana de contexto de 1 millon de tokens. Lo publica el usuario BobClawblaw en Hugging Face como derivado cuantizado del modelo de Amazon FMR.

El objetivo declarado es reducir el peso en disco de los 2,06 TiB del checkpoint BF16 original a 431,54 GiB repartidos en 65 shards, de modo que el modelo quepa en una unica estacion Apple M5 Ultra con 512 GB de memoria unificada, ejecutandose sobre Metal 4 con el motor TensorFold. La asignacion de bits es heterogenea: 6,0 bpw para las proyecciones densas (atencion, MLP de la capa 0 y los 63 expertos compartidos) y una media de 3,2143 bpw para los expertos enrutados de las 63 capas MoE, con capas criticas elevadas a 3,5 y 4,0 bpw.

Su relevancia practica es que propone una alternativa de despliegue local de un modelo frontera de un billon de parametros sin GPUs de centro de datos: segun la model card, supera al MXFP4 oficial de Amazon (583,1 GiB) con una divergencia KL 1,87 veces menor sobre 65.472 tokens de evaluacion disjuntos, manteniendo 95,38 % de acuerdo top-1 con el modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (64 capas, 256 expertos enrutados + 1 experto compartido) |
| Parametros totales | 229.392.465.664 (metadatos del Hub); 1,1 T segun la model card del modelo base |
| Parametros activos | 55.000 millones (segun la model card) |
| Longitud de contexto | 1.000.000 tokens (modelo base); receta verificada con 131.072 tokens de KV en INT8 |
| Tipos de cuantizacion | EXL3 `mul1` mixta: 6,0 bpw denso y 3,2143 bpw medio en expertos enrutados (3,0 / 3,5 / 4,0 bpw por capa); embeddings en FP32, `output.weight` en BF16 (convertible a Q8/64 al cargar), routers y normas en FP32/BF16 |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (`license: other`) |
| Formato de pesos | safetensors (65 shards, 431,54 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 64 capas, 256 expertos enrutados por capa mas un experto compartido, y 1,1 billones de parametros totales con 55.000 millones activos por token. La cuantizacion EXL3 emplea un codebook `mul1` calibrado con informacion de segundo orden (Hessiano) sobre el checkpoint BF16 original, con una frontera de precision explicita: todas las proyecciones de atencion (`wqkv`, `wo`), el MLP denso de la capa 0 y los 63 expertos compartidos se mantienen a 6,0 bpw; los expertos enrutados se degradan a 3,0 bpw en 37 capas, 3,0/3,5 bpw en 12 capas tempranas y de atencion global, y 3,5/4,0 bpw en 14 capas intermedias sensibles (L11, L15-L24, L27-L28, L31). Los embeddings, las normas, las escalas de salida por experto y los routers MoE (`gate_kernel`, `router_bias`) quedan sin cuantizar en FP32 o BF16.

No hay informacion disponible sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica del derivado es la propia receta de cuantizacion mixta orientada a memoria unificada de Apple Silicon, junto con la integracion en el motor TensorFold (rama `ergo-metal-showcase`) y el uso de un drafter especulativo separado, `Amazon-FMR/Ergo-dspark`, que acelera la decodificacion.

## Capacidades

- Generacion de texto y razonamiento logico: la model card reporta 10/10 en pruebas de logica tanto con modo Thinking Off como con Thinking On.
- Modo de razonamiento extendido (Thinking On), con presupuestos de hasta 50.176 tokens de salida en las pruebas realizadas.
- Salida estructurada: 18/18 de adherencia a esquemas y rechazo con codigo 400 ante regex invalidas.
- Tool calling / function calling: 5/5 aciertos en la bateria de verificacion del autor.
- Razonamiento multi-paso y uso como agente, apoyado en contexto largo de hasta 1M tokens en el modelo base.
- Codificacion y matematicas: no hay benchmarks publicados en la informacion disponible que lo confirmen de forma especifica.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa compatible con el drafter `Ergo-dspark` (paridad exacta 4/4 en las pruebas, 1,38x de aceleracion).
- Vision y audio: no disponibles.

## Casos de uso

- Asistencia de razonamiento de largo alcance en local: con 1M de contexto en el modelo base y 131K de KV en INT8 en la receta verificada, el modelo puede analizar documentos extensos, libros tecnicos o bases de codigo completas en una sola pasada sin salir de una estacion de trabajo Apple.
- Automatizacion de agentes con tool calling: los 5/5 aciertos en tool calling y la salida estructurada verificada permiten integrarlo como planificador en pipelines de agentes que invocan APIs y herramientas externas.
- Generacion de salida estructurada para integracion en backend: la adherencia 18/18 a esquemas lo hace apto para rellenar JSON validado en flujos de extraccion de datos o formularios, con rechazo explicito de esquemas invalidos.
- Analisis de codigo y revision de repositorios: el contexto de 1M tokens permite cargar un repositorio mediano completo y hacer preguntas sobre arquitectura, dependencias o cambios, aunque no hay benchmarks de codigo publicados.
- Despliegue en estaciones de trabajo sin GPU de centro de datos: la receta de una unica M5 Ultra con 512 GB (445,2 GiB cableados, 0 pageouts) habilita servir un modelo de 1,1T en entornos con requisitos de soberania de datos o sin acceso a la nube.
- Decodificacion especulativa en produccion: combinado con `Ergo-dspark` como drafter, el modelo alcanza 28,6 tok/s frente a 20,8 tok/s en modo plano (1,38x) en la configuracion medida, util para reducir latencia en cargas interactivas.
- Reanudacion rapida de conversaciones largas: la cache de prompt de 4 GiB permite reanudar con 0,387 s de TTFT sobre 4.608 tokens cacheados frente a 12,897 s en frio, adecuado para sesiones multi-turno con contexto persistente.

## Benchmarks y rendimiento

Evaluacion en FP64 sobre el vocabulario completo de 262.144 tokens y 65.472 tokens de evaluacion disjuntos frente al modelo BF16 de referencia:

| Metrica | MXFP4 oficial (Amazon-FMR/Ergo) | Ergo-EXL3-3.21bpw-dense6bpw-mul1 | Ergo-EXL3-4.0bpw-mcg |
|---|---:|---:|---:|
| Huella en disco | 583,1 GiB | 431,54 GiB (65 shards) | 553 GiB |
| Cabe en 1x Mac 512 GB | No | Si (445,2 / 450,6 GiB, 0 pageouts) | No |
| KL forward global | 0,0270 | 0,01447 (1,87x menor que MXFP4) | 0,00811 |
| Acuerdo top-1 | 95,87 % | 95,38 % | 96,45 % |
| Acuerdo top-5 | no disponible | 99,950 % | 99,979 % |
| Perplejidad (gold 5,5436) | no disponible | 5,5755 (+0,575 %) | 5,5549 (+0,206 %) |

Rendimiento medido en 1x M5 Ultra 512 GB con TensorFold, KV INT8, `q8_64` en la salida, `Ergo-dspark`, contexto 131.072 y cache de prompt de 4 GiB:

| Prueba | Resultado |
|---|---|
| Logica Thinking Off (max_tokens 4096) | 10/10 @ 26,6 tok/s |
| Logica Thinking On (max_tokens 50176) | 10/10 @ 29,7 tok/s (pico 36,2 tok/s) |
| Salida estructurada | 18/18 obedece, 12/12 `drafted == plain` |
| Tool calling | 5/5 correctos |
| Paridad especulativa (`Ergo-dspark`) | 4/4 exacta, 28,6 vs 20,8 tok/s (1,38x) |
| Prefill en frio | 636,3 (2,6K), 798,0 (11,0K), 765,9 (43,2K), 676,7 (87,7K) tok/s |
| Reanudacion con cache caliente (4,6K tok) | 0,387 s TTFT (4.608/4.647 cacheados) vs 12,897 s en frio |
| Memoria / swap | 445,2 / 450,6 GiB cableados, 0 pageouts |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 431,54 GiB en disco; 445,2 GiB cableados en ejecucion con 131K de KV en INT8, cache de prompt de 4 GiB y el drafter `Ergo-dspark` en Q4/64.
- GPU recomendada: una unica Apple M5 Ultra con 512 GB de memoria unificada es el objetivo de diseno y la configuracion verificada. No hay datos de despliegue en GPUs NVIDIA.
- Cabe en GPU de consumo: no. Ni siquiera el modelo cuantizado cabe en GPUs consumer (24-48 GB); la variante de 2x M5 Ultra (4,0 bpw, 553 GiB) tampoco cabe en una sola maquina de 512 GB.
- Opciones de despliegue: motor TensorFold (rama `ergo-metal-showcase`, commit `f0ffb059c`) sobre Metal 4; recetas de despliegue en `BobClawblaw/ergo-exl3-m5-ultra` y `BobClawblaw/ergo-exl3-2x-m5-ultra`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 26,6-29,7 tok/s de generacion (pico 36,2 tok/s con Thinking On), 676-798 tok/s de prefill en frio, 0,387 s de TTFT con cache caliente de 4,6K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Huella | Calidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ergo-EXL3-3.21bpw-dense6bpw-mul1 (este) | 1,1 T totales / 55 B activos | 1M (131K KV verificado) | 431,54 GiB | KL 0,01447, top-1 95,38 % | amazon-ergo-open-weight-license | Hugging Face, 65 shards |
| Amazon-FMR/Ergo (MXFP4 oficial) | 1,1 T / 55 B activos | 1M | 583,1 GiB | KL 0,0270, top-1 95,87 % | amazon-ergo-open-weight-license | Hugging Face |
| Ergo-EXL3-4.0bpw-mcg | 1,1 T / 55 B activos | 1M | 553 GiB | KL 0,00811, top-1 96,45 % | amazon-ergo-open-weight-license | Hugging Face (requiere 2x M5 Ultra) |
| Amazon-FMR/Ergo-bf16 (referencia) | 1,1 T / 55 B activos | 1M | 2,06 TiB | gold (perplejidad 5,5436) | amazon-ergo-open-weight-license | Hugging Face |

No hay comparativas publicadas frente a otros modelos MoE de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- La licencia `amazon-ergo-open-weight-license` es de tipo "other": hay que revisar `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones no estan detalladas en la informacion proporcionada.
- El modelo esta disenado y verificado exclusivamente para Apple Silicon con Metal 4 y el motor TensorFold; no hay evidencia de funcionamiento en CUDA, vLLM o llama.cpp.
- La cuantizacion introduce una degradacion medible: perplejidad +0,575 % y acuerdo top-1 del 95,38 % frente al BF16, con divergencia KL de 0,01447. Aunque es mejor que el MXFP4 oficial, no es equivalente al modelo sin cuantizar.
- Los expertos enrutados a 3,0 bpw en 37 capas pueden degradar tareas especializadas no cubiertas por las pruebas del autor (solo logica, salida estructurada, tool calling y paridad especulativa).
- Las pruebas reportadas son baterias pequenas (10/10, 18/18, 5/5, 4/4) sin benchmarks academicos estandar; el rendimiento en codigo, matematicas o multilingue no esta verificado.
- Riesgo de alucinacion no cuantificado: no hay datos de evaluacion de factualidad ni de calibracion de confianza.
- El repo ocupa 463,4 GB y requiere descarga y almacenamiento de gran capacidad; la ejecucion exige 445,2 GiB cableados, lo que deja poco margen en una maquina de 512 GB.
- Idiomas soportados no disponibles: no se puede asumir buen rendimiento fuera del ingles sin verificacion.
- La receta de 2x M5 Ultra (4,0 bpw) no cabe en una sola maquina de 512 GB, por lo que la mejora de calidad tiene un coste de hardware significativo.
- El modelo fue creado en diciembre de 2026 y cuenta con 48 descargas y 0 likes: es un derivado de la comunidad sin validacion externa amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ergo-EXL3-3.21bpw-dense6bpw-mul1
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Drafter especulativo recomendado: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Variante 4,0 bpw para 2x M5 Ultra: https://huggingface.co/BobClawblaw/Ergo-EXL3-4.0bpw-mcg
- Receta de despliegue en 1x M5 Ultra: https://github.com/BobClawblaw/ergo-exl3-m5-ultra
- Receta de despliegue en 2x M5 Ultra: https://github.com/BobClawblaw/ergo-exl3-2x-m5-ultra
- Motor TensorFold (rama Metal): https://github.com/BobClawblaw/TensorFold/tree/ergo-metal-showcase
- Mirror de recetas: https://recipes.c21r.com/
- Mirror de la receta de 1x M5 Ultra: https://recipes.c21r.com/recipe/ergo-exl3-m5-ultra/
- Mirror de la receta de 2x M5 Ultra: https://recipes.c21r.com/recipe/ergo-exl3-2x-m5-ultra/
- Mirror de TensorFold: https://recipes.c21r.com/BobClawblaw/TensorFold/
