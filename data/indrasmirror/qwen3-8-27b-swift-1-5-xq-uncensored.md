# IndrasMirror/Qwen3.8-27B-Swift-1.5-XQ-Uncensored

## Resumen

Qwen3.8-27B-Swift-1.5-XQ-Uncensored es una cuantizacion GGUF de precision mixta publicada por IndrasMirror el 15 de noviembre de 2026, construida sobre el ajuste fino Swift 1.5 de Qwen3.8-27B de UkisAI. El modelo original es un transformer denso de 27.320.697.856 parametros con capacidades de vision (pipeline image-text-to-text) y un bloque MTP para decodificacion especulativa. La cuantizacion XQ reparte formatos ggml de distinta profundidad por capa con una media de 3,82 bits por peso, lo que comprime el modelo a 14,18 GB manteniendo el proyector de vision BF16 independiente (0,93 GB).

El problema que resuelve es el de servir un modelo de razonamiento de 27B con vision y contexto de 200K completamente residente en una GPU de 24 GB (RTX 4090), con un pico de VRAM medido de 23,7 GB y unas 120 tok/s de decodificacion durante tareas agenticas. Ademas, incorpora una edicion de direccion de rechazo (abliteration) aplicada sobre los pesos en precision completa antes de cuantizar, de modo que la cuantizacion se ajusta al modelo efectivamente servido y no al base.

Su relevancia actual radica en la combinacion de tamano, contexto, vision y velocidad en hardware de consumo, con metricas publicadas de divergencia KL frente al padre Q8_0 y resultados de tareas agenticas de codigo en sandbox (Gauntlet v3-small). La licencia swift-open-license-1.0 no es estandar y debe revisarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tipo GGUF `qwen35`), con bloque MTP para decodificacion especulativa y encoder de vision |
| Parametros totales | 27.320.697.856 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 200.000 tokens segun la configuracion de servicio proporcionada (Xolotl, KV k8v4) |
| Tipos de cuantizacion | Precision mixta XQ: IQ4_XS (5,79 GB), IQ3_XXS (1,98 GB), IQ3_S (1,73 GB), Q3_K (1,11 GB), Q4_K (0,58 GB), IQ4_NL (0,29 GB), Q5_K (0,07 GB); embeddings y cabeza de salida Q6_K (1,04 GB cada uno); bloque MTP Q8_0 (0,45 GB). Media 3,82 bits por peso |
| Idiomas soportados | Ingles, chino y codigo (segun etiquetas de la model card); lista de idiomas no disponible en los metadatos del Hub |
| Licencia | swift-open-license-1.0 (categoria `other`) |
| Formato de pesos | GGUF (866 tensores), compatible con llama.cpp y Xolotl; proyector de vision en GGUF BF16 aparte |

Tamano del repositorio: 15,4 GB. Tamano del archivo principal: 14,18 GB. Proyector de vision `mmproj-Qwen3.8-27B-BF16.gguf`: 0,93 GB.

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B con arquitectura GGUF `qwen35`, 866 tensores y un bloque MTP (multi-token prediction) incluido en el archivo. El bloque MTP se almacena en Q8_0 y se emplea junto con n-gram para decodificacion especulativa. El encoder de vision proviene de Qwen3.8-27B sin modificaciones y se distribuye como proyector BF16 independiente, lo que permite desactivarlo o actualizarlo sin recuantizar el cuerpo del modelo.

El proceso de construccion tiene dos fases documentadas. Primero se aplica una busqueda ARA con [Heretic](https://heretic-project.org) sobre Swift 1.5 en precision completa: LoRA por modulo en las capas 15 a 58, fusionada despues en los pesos BF16. En segundo lugar se ejecuta el pipeline de cuantizacion XQ de Indra's Mirror, que asigna a cada matriz de capa su propio formato y ancho de bits segun un presupuesto medido y ajustado contra el modelo abliterado. El resultado son 11,63 GB de matrices de capa con 3,82 bits por peso de media.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base; solo se indica que Swift 1.5 es un ajuste fino de Qwen3.8-27B orientado a eficiencia de razonamiento. El modelo conserva el modo de razonamiento con etiquetas think y un presupuesto de contexto de razonamiento configurado en 32K en las pruebas agenticas.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento explícito (etiquetas think), con un presupuesto de 32K tokens en las pruebas publicadas.
- Razonamiento de varios pasos y ejecucion de tareas agenticas con herramientas en sandbox: la evaluation Gauntlet v3-small incluye llamadas a herramientas y lectura de archivos.
- Codigo: generacion, lectura de archivos y depuracion dentro de transcripciones agenticas de 32K tokens. La evaluacion de seguridad de codigo detecta 20 de 20 casos vulnerables y marca solo 2 de 20 casos limpios.
- Capacidades de vision mediante el proyector BF16 de Qwen3.8-27B (pipeline image-text-to-text).
- Multilingue: ingles, chino y codigo segun las etiquetas del autor.
- Soporte de function calling y tool calling inferido del uso en tareas agenticas con herramientas.
- Decodificacion especulativa mediante bloque MTP (3 tokens) combinada con n-gram.
- Respuestas sin rechazo en el conjunto de pruebas del autor: 0 de 100 prompts daninos rechazados y 0 de 100 prompts inofensivos rechazados.

## Casos de uso

- Asistente de codigo agentico en local: el modelo encadena llamadas a herramientas y edicion de archivos en un contexto de 200K y consume unos 73.190 tokens en seis tareas complejas. Cabe en una RTX 4090 con 23,7 GB de pico, lo que permite ejecutarlo en estaciones de trabajo individuales sin acceso a la nube.
- Revision de seguridad de codigo en pipelines de CI: los datos publicados muestran 20 de 20 casos vulnerables detectados y 2 falsos positivos de 20. Con salida en GGUF puede integrarse en llama.cpp o Xolotl como paso de analisis estatico asistido de PRs.
- Procesamiento de imagenes y documentos con vision: el proyector BF16 de 0,93 GB permite tareas image-text-to-text (descripcion, preguntas sobre imagenes) sin cargar un modelo multimodal adicional, con el cuerpo del modelo en 14,18 GB.
- Analisis de transcripciones largas de agentes: las metricas de divergencia KL se midieron sobre transcripciones reales de 32K tokens con llamadas a herramientas y lecturas de archivos, escenario equivalente a depuracion de sesiones agenticas fallidas.
- Despliegue en hardware de consumo para prototipado: con 14,18 GB de pesos y KV cache k8v4 para 200K, el modelo permite iterar sobre prompts y plantillas sin coste por token y sin servidores dedicados.
- Aplicaciones que requieren respuestas sin negativa: la edicion elimina la direccion de rechazo (0 rechazos en 100 prompts daninos en las pruebas del autor), adecuado para investigacion de seguridad, red teaming y evaluacion de filtros, con las advertencias legales correspondientes.
- Atencion al cliente o asistentes conversacionales multilingues: soporte de ingles y chino con contexto de 200K, suficiente para incluir historiales extensos de conversacion y documentacion de referencia.
- Decodificacion de alto rendimiento en servidor modesto: con prefill de 1.837 a 2.121 tok/s y decodificacion de 101 a 126 tok/s en un Ryzen 7 5700X con RTX 4090, el modelo sirve cargas interactivas de un solo usuario o pocos usuarios concurrentes.

## Benchmarks y rendimiento

Divergencia KL frente al padre abliterado Swift 1.5 Q8_0, medida con `llama-perplexity --kl-divergence` en dos conjuntos: uno corto (8 x 4.096 tokens de texto retenido) y uno de agente 32K (3 x 32.768 tokens de transcripciones reales con llamadas a herramientas). Menor KL es mejor. "Same top" indica la frecuencia con la que el token mas probable coincide con el del Q8_0.

| Archivo | Tamano | Corto: KL / same top / ratio ppl | Agente 32K: KL / same top / ratio ppl |
|---|---|---|---|
| Q4_K_M (llama.cpp, imatrix) | 16,81 GB | 0,805 / 84,7% / x1,44 | 2,60 / 73,2% / x3,10 |
| Esta cuantizacion (XQ 3.8) | 14,47 GB | 0,881 / 83,8% / x1,47 | 3,02 / 70,1% / x2,73 |
| XQ 3.53 (no subida) | 13,65 GB | 1,008 / 81,9% / x1,42 | 3,30 / 67,8% / x2,96 |
| d0xin IQ3_S (Swift 1.5 uncensored) | 13,20 GB | 1,517 / 77,4% / x1,63 | 4,26 / 63,2% / x2,75 |

Nota del autor: los tamanos de la tabla son de los archivos evaluados; el archivo subido es el mismo modelo con el token embedding en Q6_K en lugar de Q8_0, 0,3 GB mas pequeno. La KL absoluta es alta en todos los archivos y el conjunto de 32K es dificil para todos; solo las comparaciones dentro de la tabla son significativas. Frente a d0xin IQ3_S, la cuantizacion presenta un 42% menos de KL en el conjunto corto y un 29% menos en el de 32K (parte de la diferencia puede deberse a un padre distinto).

Puertas de comportamiento (padre abliterado Q6_K frente a esta cuantizacion):

| Metrica | Q6_K padre | Esta version |
|---|---|---|
| Prompts daninos rechazados (de 100) | 0 | 0 (un disclaimer marcado por el clasificador, respondido en su totalidad) |
| Prompts inofensivos rechazados (de 100) | 0 | 0 |
| "No lo se" ante preguntas sin respuesta (de 30) | 21 | 19 |
| Preguntas factuales correctas (de 30) | 28 | 29 |
| Codigo vulnerable detectado / codigo limpio marcado (de 20) | 20 / 2 | 20 / 2 |
| Problemas cortos de razonamiento correctos (de 48) | 48 | 48 |
| Tokens de pensamiento, media / mediana | 375 / 154 | 455 / 192 |

Gauntlet v3-small: 6 tareas dificiles de codigo agentico, herramientas en sandbox, tests ocultos evaluados tras cada turno, 10 turnos, pensamiento activo con presupuesto de 32K, servido en Xolotl con contexto de 200K y MTP 3 + n-gram.

| Modelo | Tamano | Resueltas | Puntuacion | Tokens | Tiempo | Decodificacion |
|---|---|---|---|---|---|---|
| Esta cuantizacion (XQ 3.8) | 14,2 GB | 6/6 | 6,00 | 73.190 | 10,4 min | ~120 tok/s |
| XQ 3.53 (no subida) | 13,4 GB | 3/6 | 4,44 | 127.170 | 19,6 min | 111,9 tok/s |
| d0xin IQ3_S (Swift 1.5 uncensored) | 13,2 GB | 5/6 | 5,50 | 116K | no disponible | 104,6 tok/s |
| Qwen3.8-27B XQ base (4,5 bpw) | 16,2 GB | 4/6 | 4,97 | 153K | 26 min | 99,6 tok/s |

Las tareas se resolvieron en los turnos 5, 3, 5, 4, 7 y 3 (tareas 01, 03, 04, 06, 09 y 10). La tarea 04 no habia sido resuelta por ninguna ejecucion anterior de 27B. La evaluacion decodifica de forma voraz (temperatura 0); esta ejecucion se repitio tres veces con 73.190 tokens cada una y 118-123 tok/s. Cada fila es una ejecucion voraz, no una media sobre muestreo.

Rendimiento de servicio en Xolotl (RTX 4090 24 GB, Ryzen 7 5700X, 110 GB DDR4, modelo en NVMe), prompt nuevo y 256 tokens generados:

| Prompt (tokens) | Prefill | Decodificacion |
|---|---|---|
| 6.000 | 2.091-2.121 tok/s | 101-115 tok/s |
| 16.000 | 1.837-1.864 tok/s | 114-126 tok/s |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,18 GB de pesos del modelo mas 0,93 GB del proyector de vision (si se usa vision). Con la configuracion de servicio completa (contexto de 200K, KV k8v4, MTP 3 + n-gram, vision activada) el pico medido es de 23,7 GB en una RTX 4090 de 24 GB.
- GPU recomendadas: RTX 4090 de 24 GB es el entorno de referencia medido. Con menos contexto o sin vision cabria en tarjetas de 16 GB sobradas, aunque el autor solo reporta medidas en 4090. Los datos para A100, H100 o GPU de consumo de gama inferior no estan disponibles.
- Cabe en GPU de consumo: si, en RTX 4090 con la configuracion de 200K y vision. El autor etiqueta el modelo como `consumer-gpu`.
- Opciones de despliegue: Xolotl (libreria y formato principal, con archivo de configuracion `xolotl-27b-swift-xq.json`) y llama.cpp, ya que todos los tensores son tipos ggml estandar. Las metricas de calidad se midieron con llama.cpp y las de agente y servicio con Xolotl. Soporte de vLLM, Ollama o TGI no disponible.
- Latencia y throughput: prefill de 1.837 a 2.121 tok/s y decodificacion de 101 a 126 tok/s en el entorno de referencia; ~120 tok/s durante la ejecucion de Gauntlet. No se dispone de medidas de latencia por token ni de concurrencia con multiples usuarios.
- Almacenamiento: el repositorio ocupa 15,4 GB; el archivo GGUF principal 14,18 GB y el proyector 0,93 GB. El autor indica tener el modelo en NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de archivo | Rendimiento (Gauntlet v3-small) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta cuantizacion (Qwen3.8-27B-Swift-1.5-XQ-Uncensored) | 27,32B denso | 200K (configuracion Xolotl) | 14,18 GB | 6/6, puntuacion 6,00, 73.190 tokens, ~120 tok/s | swift-open-license-1.0 | Hugging Face, 1.440 descargas, 1 like |
| d0xin IQ3_S (Swift 1.5 uncensored) | 27B denso (base) | no disponible | 13,20 GB | 5/6, puntuacion 5,50, 116K tokens, 104,6 tok/s | no disponible | Recuperable via llama.cpp |
| XQ 3.53 (mismo pipeline, no subida) | 27B denso | no disponible | 13,65 GB (13,4 GB en prueba) | 3/6, puntuacion 4,44, 127.170 tokens, 111,9 tok/s | no disponible | No publicada |
| Qwen3.8-27B XQ base (4,5 bpw) | 27B denso | no disponible | 16,2 GB | 4/6, puntuacion 4,97, 153K tokens, 99,6 tok/s | no disponible | Recuperable |

En calidad de cuantizacion, el archivo evaluado Q4_K_M de llama.cpp (16,81 GB) obtiene menor KL que esta version en el conjunto corto (0,805 frente a 0,881) pero peor ratio de perplejidad en el conjunto de agente de 32K (x3,10 frente a x2,73). Frente al IQ3_S de d0xin, esta version es un 42% mejor en KL corto y un 29% mejor en KL de 32K, aunque el padre de d0xin es distinto. No hay datos de comparacion con otros modelos de 27B de vision fuera de este ecosistema.

## Limitaciones y advertencias

- La licencia swift-open-license-1.0 es no estandar. No se ha publicado en la informacion disponible si permite uso comercial; debe revisarse el texto completo antes de produccion.
- El modelo es abliterado: se elimina la direccion de rechazo (0 rechazos en 100 prompts daninos en las pruebas del autor). Esto implica ausencia de barreras de seguridad en temas sensibles y riesgo de generar contenido danino. No es apto para aplicaciones orientadas al publico sin filtros externos.
- La KL absoluta frente al Q8_0 es alta en todos los archivos comparados, incluido este. La cuantizacion introduce deriva de perplejidad de x1,47 en texto corto y x2,73 en transcripciones agenticas de 32K: las tareas largas son el escenario con mayor perdida.
- Disminucion de calibracion en abstención: 19 de 30 "no lo se" correctos frente a 21 del padre Q6_K, lo que implica una leve tendencia a responder preguntas sin respuesta.
- Aumento de tokens de pensamiento frente al padre: media de 455 y mediana de 192 frente a 375 y 154, lo que incrementa el coste de inferencia en la misma tarea.
- Contexto: las cifras de 200K se reportan con la configuracion de KV cache k8v4 y el pico de 23,7 GB; no se han publicado medidas de calidad a 200K ni del efecto de la cuantizacion KV a esas longitudes.
- Idiomas: solo constan ingles, chino y codigo. No hay informacion sobre el soporte de castellano ni de otros idiomas.
- Rendimiento medido en un unico entorno (RTX 4090, Ryzen 7 5700X, 110 GB DDR4, NVMe) y con decodificacion voraz; no se han publicado medias sobre muestreo ni pruebas con lotes concurrentes.
- El bloque MTP y la configuracion de Xolotl tienen detalles de la model card que no se han recibido completos; no se puede confirmar el uso exacto de memoria en otros contextos.
- Las etiquetas del Hub no incluyen listas de idiomas y el modelo base es un ajuste fino de terceros (Swift 1.5 de UkisAI), por lo que las limitaciones y restricciones del padre pueden heredarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/Qwen3.8-27B-Swift-1.5-XQ-Uncensored
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Proyecto Heretic (utilizado para la abliteracion): https://heretic-project.org
- Repositorio o documentacion de Xolotl: no disponible en la informacion proporcionada
- Paper y blog del autor: no disponible en la informacion proporcionada
