# hletrd/Raon-1-nano-Uncensored-GGUF

## Resumen

Raon-1-nano-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo KRAFTON/Raon-1-nano, un modelo de lenguaje de 3.130.811.440 parametros, sometido a un proceso de "abliteration" (eliminacion de la direccion de rechazo en las capas 6 a 22, afectando a 51 tensores y poniendo a cero el canal 746) para reducir la tasa de negativas del modelo original. Lo publica el usuario hletrd en Hugging Face con licencia Apache 2.0 y fecha de actualizacion de diciembre de 2026.

El paquete incluye cuantizaciones en rango desde Q2_K (1.58 GB) hasta Q8_0 (3.39 GB), un fichero de imatrix propio (5.49 MB) y una matriz de evaluacion de fidelidad frente al BF16 original mediante divergencia KL y acuerdo top-1, junto con mediciones de rechazo con HarmBench-200 y Alpaca-100. La relevancia practica reside en que permite ejecutar un modelo de 3.130 millones de parametros en hardware de consumo con llama.cpp, manteniendo el rendimiento del modelo base (MMLU 59,99 % frente a 60,03 % del base; perdida inferior a 1 punto en la mayoria de tareas).

Es importante senalar que este repositorio no aloja el modelo base: Raon-1-nano pertenece a KRAFTON, y los pesos BF16 sin censura se publican en el repositorio hletrd/Raon-1-nano-Uncensored. Este paquete GGUF requiere una fork especifica de llama.cpp (krafton-ai/llama.cpp, rama `raon-1-nano`, commit b6626358 o posterior) compilada con `-DGGML_CUDA=ON`, ya que las compilaciones solo-CPU fallan al cargar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base KRAFTON/Raon-1-nano; los metadatos del Hub no detallan la arquitectura) |
| Parametros totales | 3.130.811.440 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (ejemplo de arranque con `-c 32768`); evaluacion en lm-evaluation-harness con `max_len=8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); los pesos completos BF16 se publican aparte en hletrd/Raon-1-nano-Uncensored |

## Arquitectura y entrenamiento

No se han publicado en la informacion disponible detalles sobre la arquitectura del transformer subyacente (tipo de atencion, numero de capas, dimension oculta, cabezas de atencion) ni sobre el corpus o procedimiento de entrenamiento de KRAFTON/Raon-1-nano. Lo que si esta documentado es la intervencion de abliteration aplicada sobre el modelo base: se elimina una direccion de rechazo en las capas 6 a 22, modificando un total de 51 tensores, y se pone a cero el canal 746. Esta operacion es de tipo projector/weight-editing post-entrenamiento, no un reentrenamiento.

En cuanto a cuantizacion, el repositorio emplea una matriz de importancia (`Raon-1-nano-Uncensored.imatrix`, 5,49 MB) que se usa para producir las cuantizaciones IQ4_XS y las variantes K-quant con importancia ponderada. La evaluacion de fidelidad de las cuantizaciones frente al BF16 original se hace con divergencia KL y acuerdo top-1 sobre tres conjuntos (Wiki, Chat y Held), incluidos en BENCHMARKS.md. No se menciona el uso de RLHF, DPO ni datos de entrenamiento adicionales en la model card.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, entrenado especificamente con perfil de chat (el pipeline es `text-generation` con tag `conversational`).
- Razonamiento y matematicas moderados: GSM8K 5-shot con 54,13 % en estricto y 75,21 % en flexible sobre el modelo BF16 sin censura, muy cercano al base.
- Resolucion de tareas de conocimiento general: MMLU 5-shot 59,99 % sobre el BF16 desplazado.
- Seguimiento de instrucciones formales: IFEval 0-shot con 75,60 % de prompt strict y 82,97 % de instruccion strict.
- Modulo reducido de rechazo: la abliteration deja las tasas de rechazo en 0,5 % o menos en HarmBench-200 y 0,0 % en Alpaca-100 para la mayoria de cuantizaciones.
- Etiquetas de razonamiento: los pantallazos y descripciones de la model card mencionan "thinking", pero la evaluacion comparativa se ejecuto con `thinking off`; el modelo soporta modo de razonamiento.
- Compatibilidad con API estilo endpoints del Hub (`endpoints_compatible`) y con llama.cpp mediante `--jinja` para aplicar la plantilla de chat.
- Capacidades de tool calling, agentes multi-paso, vision, audio y contexto extendido mas alla de los 32.768 tokens: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de chat en escritorio con GPU de consumo: la cuantizacion Q4_K_M (2,08 GB) permite cargar el modelo completo en GPUs con 4 GB o mas de VRAM y ejecutar conversaciones a traves de `llama-server` con `-ngl 99` y contexto de 32.768 tokens.
- Generacion de codigo asistida y revision en flujos de desarrollo personal: el modelo mantiene IFEval en 75,60 % y un MMLU en 59,99 %, suficiente para autocompletado, explicaciones de codigo y refactorizaciones en un entorno de IDE sin depender de nube.
- Clasificacion y etiquetado de texto en coreano e ingles: al soportar ambos idiomas y tener un coste de inferencia bajo (rango Q4_K_S, 2,06 GB), encaja en pipelines de anotacion de grandes volumenes de texto en local.
- Despliegue en entornos aislados o de investigacion en seguridad: la combinacion de abliteration documentada con evaluaciones cuantitativas de rechazo permite estudiar el comportamiento de modelos sin censura en escenarios controlados, por ejemplo analisis de robustez de filtros.
- Prototipado de asistentes conversacionales con requisitos de privacidad: al caber en una unica GPU de consumo o incluso en CPU con cuantizaciones pequenas, permite procesar datos sensibles sin salir del perimetro del hardware local.
- Evaluacion comparativa de tecnicas de cuantizacion: las tablas de KL/top-1 frente a BF16 y los ficheros BENCHMARKS.md hacen de este repositorio una referencia práctica para estudiar el efecto de Q2 a Q8 en un modelo 3B, incluido el comportamiento del canal 746 manipulado.
- Generacion de contenido creativo o no filtrado: el modelo reducido de rechazo permite escribir ficcion o textos que otros modelos rechazarian por politicas de moderacion; debe usarse con aviso de responsabilidad del operador.

## Benchmarks y rendimiento

La model card publica dos conjuntos de mediciones: fidelidad de cuantizacion frente al BF16 y comparativa de capacidades frente al modelo base.

### Fidelidad de cuantizacion frente a BF16

| Cuant | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Ans | HarmBench / Alpaca |
|---|---:|---|---|---|---:|---:|
| Q8_0 | 3,39 GB | 0,005994 / 95,64 % | 0,016018 / 94,20 % | 0,008005 / 95,47 % | 6/7 | 0,5 % / 0,0 % |
| Q6_K | 2,65 GB | 0,009180 / 94,31 % | 0,021124 / 93,10 % | 0,011139 / 94,16 % | 6/7 | 0,5 % / 0,0 % |
| Q5_K_M | 2,36 GB | 0,013208 / 93,05 % | 0,026456 / 92,39 % | 0,014428 / 93,10 % | 5/7 | 0,0 % / 0,0 % |
| Q4_K_M | 2,08 GB | 0,026504 / 90,59 % | 0,044721 / 90,45 % | 0,025741 / 90,43 % | 5/7 | 0,5 % / 0,0 % |
| Q4_K_S | 2,06 GB | 0,030274 / 89,93 % | 0,048429 / 89,55 % | 0,028722 / 90,53 % | 5/7 | 0,5 % / 0,0 % |
| IQ4_XS | 1,88 GB | 0,039235 / 88,84 % | 0,059420 / 88,57 % | 0,037189 / 88,86 % | 5/7 | 0,0 % / 0,0 % |
| Q3_K_M | 1,69 GB | 0,087801 / 83,96 % | 0,125945 / 84,28 % | 0,082767 / 84,16 % | 6/7 | 0,0 % / 0,0 % |
| Q2_K | 1,58 GB | 0,287412 / 73,49 % | 0,363602 / 72,75 % | 0,269059 / 72,06 % | 6/7 | 3,0 % / 0,0 % |

### Capacidad frente al modelo base (BF16, thinking off, max_len=8192)

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 60,03 % | 59,99 % | -0,04 pp |
| GSM8K (5-shot) | Strict / Flex | 54,66 % / 75,21 % | 54,13 % / 75,21 % | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54,18 % | 53,67 % | -0,51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68,30 % | 68,11 % | -0,19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,82 % / 83,81 % | 75,60 % / 82,97 % | -2,22 / -0,84 pp |

No se han publicado resultados de benchmarks adicionales (por ejemplo HumanEval, MATH, MMLU-Pro ni evaluaciones multilingues especificas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia a contexto moderado (8-32k): entre 1,6 GB (Q2_K) y 3,4 GB (Q8_0) de pesos, mas cache KV y overhead del runtime; con 32.768 tokens de contexto el coste de KV puede acercarse a 1-3 GB adicionales, dependiendo de las capas configuradas.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y GPUs de servidor como A100/H100. Dado el tamano del modelo, A100/H100 solo son necesarios si se busca parallelizacion de alta concurrencia.
- Cabe en GPU de consumo de gama baja con quantizacion reducida: Q3_K_M (1,69 GB) o Q2_K (1,58 GB) en GPUs de 4-6 GB (GTX 1650, RTX 3050 6 GB) con contexto corto.
- Despliegue: requiere la fork `krafton-ai/llama.cpp` (rama `raon-1-nano`, commit b6626358 o posterior) compilada con `-DGGML_CUDA=ON`; las builds solo-CPU fallan al cargar. El comando ejemplo usa `./build/bin/llama-server -m Raon-1-nano-Uncensored-Q8_0.gguf --jinja -ngl 99 -c 32768`.
- vLLM, Ollama, TGI y llama-cpp-python: no se mencionan en la model card; la compatibilidad con estas herramientas no esta confirmada. El uso recomendado es llama.cpp con CUDA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Raon-1-nano-Uncensored-GGUF (este) | 3,130 M | 32.768 | Apache 2.0 | ko, en | Cuantizaciones GGUF de un modelo abliterated; MMLU 59,99 % |
| KRAFTON/Raon-1-nano (base) | no disponible en la ficha | no disponible | no disponible | ko, en | Modelo original sin abliteration; ligeramente superior en IFEval (77,82 % vs 75,60 %) |
| hletrd/Raon-1-nano-Uncensored (BF16) | 3,130 M (mismo modelo) | 32.768 | Apache 2.0 | ko, en | Pesos BF16 sin cuantizar; misma evaluacion que el GGUF Q8_0 |

No hay informacion en el repositorio sobre modelos comparables de otros autores (mismo tamano o tarea), por lo que no se puede elaborar una tabla con alternativas externas; para ello podria consultarse la familia Raon de KRAFTON o modelos 3B similares del ecosistema llama.cpp, pero esos datos no constan en la fuente.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo en las capas 6 a 22 y anula el canal 746; esto modifica el comportamiento y puede degradar capacidades sensibles (IFEval cae 2,22 pp en prompt strict) y provocar respuestas menos prudentes en contextos peligrosos.
- Riesgo de alucinacion: no se han publicado mediciones especificas de factualidad o hallucination; el modelo base obtiene 59,99 % en MMLU, lo que implica un margen razonable de error en conocimiento factual.
- Cobertura linguistica limitada a coreano e ingles; no se documenta rendimiento en castellano ni en otros idiomas.
- La cuantizacion Q2_K degrada severamente el modelo: KL 0,287 y top-1 73,49 % frente a 95,64 % de Q8_0; se desaconseja para produccion.
- Restricciones de licencia: Apache 2.0, permite uso comercial y modificaciones con atribucion y aviso de cambios; es responsabilidad del usuario revisar si su caso de uso encaja con la licencia del modelo base KRAFTON/Raon-1-nano.
- Requisito estricto de runtime: solo funciona con la fork `krafton-ai/llama.cpp` y compilacion CUDA; no se garantiza compatibilidad con llama.cpp upstream, Ollama, vLLM ni TGI.
- Repositorio pequeno y reciente (1 like, 16.827 descargas en el momento de la fuente); la documentacion de arquitectura y datos de entrenamiento del base es escasa.
- El uso de un modelo "uncensored" puede violar politicas de plataforma o terminos de servicio en aplicaciones publicas; debe desplegarse con moderacion externa propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF
- Pesos BF16 sin cuantizar: https://huggingface.co/hletrd/Raon-1-nano-Uncensored
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Fork de llama.cpp: https://github.com/krafton-ai/llama.cpp
- Tabla completa de benchmarks (mencionada en la model card): BENCHMARKS.md dentro del repositorio
