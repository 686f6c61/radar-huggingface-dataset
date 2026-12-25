# hletrd/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una coleccion de pesos GGUF cuantizados para llama.cpp del modelo Qwen3.8-27B, publicado por el usuario hletrd. El modelo base es un modelo denso de 27B de parametros, multimodal nativo (texto, imagen y video), desarrollado por Qwen como parte de la generacion Qwen3.8, que segun el autor mejora las capacidades de programacion, trabajo profesional, investigacion y tareas agenticas de largo horizonte.

Esta variante aplica una modificacion sin reentrenamiento ("abliterated" o uncensored) mediante proyeccion libre de entrenamiento para eliminar rechazos del modelo de lenguaje. El codificador de vision no se modifica y se distribuye como proyecto separado (`mmproj-Qwen3.8-27B-Uncensored-Q8_0.gguf`, 0,629 GB). El repositorio incluye diez cuantizaciones (desde Q2_K hasta Q8_0), una matriz de importancia (imatrix) y metricas de divergencia KL frente al modelo BF16 sin censura.

El modelo resulta relevante porque ofrece una via de despliegue local en GPU de consumo con 27B de parametros multimodales en formato GGUF compatible con llama-server, manteniendo licencia Apache-2.0 y soportando ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de vision (arquitectura base de Qwen3.5) |
| Parametros totales | 27.320.697.856 (27B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el servicio alojado menciona 1M, pero no se detalla para los pesos locales) |
| Tipos de cuantizacion | Q2_K, IQ3_S, IQ3_M, Q3_K_M, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0; proyector de vision Q8_0 |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con pesos BF16 completos en el repositorio hermano hletrd/Qwen3.8-27B-Uncensored |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un modelo de lenguaje causal denso con codificador de vision integrado, que cubre comprension de imagen y video. Segun la informacion del autor del modelo base, fue entrenado en dos etapas (preentrenamiento y postentrenamiento) y presenta control flexible de modo de razonamiento (etiquetas think activas por defecto y desactivables por peticion, con `reasoning_effort` y `preserve_thinking`). No se han facilitado datos concretos sobre numero de tokens de entrenamiento, composicion del dataset, ni metodos especificos de RLHF o DPO.

La derivacion "uncensored" se realizo mediante una proyeccion libre de entrenamiento aplicada al modelo de lenguaje para eliminar rechazos, sin reentrenar el codificador de vision. La cuantizacion GGUF se genero con llama.cpp (b12343 o superior) usando una matriz de importancia (`Qwen3.8-27B-Uncensored.imatrix`) y se evaluo la divergencia KL respecto al modelo BF16 sin censura sobre WikiText-2, datos de chat y texto reservado (entre 40 y 80 bloques de 512 tokens). La version de 2026-12-22 reconstruyo los diez GGUF sobre un nuevo proceso de eliminacion de rechazos que se mantiene mas cercano al modelo original.

## Capacidades

- Generacion de texto en ingles y coreano.
- Comprension de imagen y video: diagramas STEM, documentos y videos de hasta una hora de duracion, segun la informacion del modelo base.
- Razonamiento con modo thinking activable y desactivable, con profundidad ajustable mediante `reasoning_effort`.
- Tareas de programacion, trabajo profesional e investigacion.
- Ejecucion agentica y de largo horizonte: planificacion autonoma y manejo de retroalimentacion del entorno.
- Integracion en herramientas de desarrollo y harnesses populares (compatible con endpoints, segun etiquetas del repositorio).
- Soporte de conversacion multiturno mediante plantilla Jinja (`--jinja` en llama-server).
- Respuesta sin rechazos en el modelo de lenguaje (modelo abliterated); el codificador de vision no ha sido modificado.

## Casos de uso

- Asistente de programacion local: usando Q4_K_M (16,876 GB) cabe en una RTX 4090 de 24 GB y permite ejecutar llama-server con soporte de chat y contexto amplio para autocompletado, refactorizacion y generacion de codigo sin depender de nube.
- Analisis de documentos con imagenes: al incluir el proyector de vision Q8_0 (0,629 GB), se pueden procesar capturas de pantalla, diagramas y PDF escaneados para extraer informacion estructurada o responder preguntas sobre el contenido.
- Revision de videos tecnicos: el modelo base admite comprension de videos largos (hasta una hora), aplicable a resumenes de sesiones tecnicas, transcripcion asistida o extraccion de eventos.
- Agentes de automatizacion de largo horizonte: con modo thinking y ejecucion autonoma, se puede emplear en flujos con herramientas externas midiendo la planificacion multi-paso sobre un entorno controlado.
- Atencion al cliente en ingles o coreano: la ventana de contexto, aunque no detallada en la ficha tecnica, y la plantilla conversacional con `--jinja` permiten mantener dialogos multi-turno en esos idiomas.
- Investigacion con datos sensibles sin filtros: casos donde se requiere procesar contenido que el modelo alineado rechazaria (por ejemplo, analisis de seguridad o evaluacion de contenido) y se necesita inferencia local sin salida a servicios externos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece tablas de KL y top-1 frente al BF16, permitiendo escoger un equilibro entre uso de memoria y fidelidad (por ejemplo, IQ4_XS con 0,023005 KL y 94,68% top-1 frente a Q4_K_M con 0,015501 KL y 95,95% top-1).

## Benchmarks y rendimiento

Metricas de cuantizacion (divergencia KL media frente al BF16 sin censura, 80 chunks de WikiText-2, 40 de chat y 40 de texto reservado a 512 tokens; top-1 y respuestas correctas sobre siete prompts en ingles y coreano):

| Build | Pesos (GB) | Mean KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|
| Q2_K | 10,803 | 0,133633 | 86,45% | 6/7 |
| IQ3_S | 12,598 | 0,063002 | 91,32% | 7/7 |
| IQ3_M | 13,117 | 0,051235 | 92,19% | 7/7 |
| Q3_K_M | 13,355 | 0,048001 | 92,33% | 7/7 |
| Q4_K_S | 15,428 | 0,022991 | 94,91% | 7/7 |
| IQ4_XS | 15,545 | 0,023005 | 94,68% | 7/7 |
| Q4_K_M | 16,876 | 0,015501 | 95,95% | 7/7 |
| Q5_K_M | 19,866 | 0,005761 | 97,49% | 7/7 |
| Q6_K | 22,431 | 0,002642 | 98,06% | 7/7 |
| Q8_0 | 29,047 | 0,001366 | 98,92% | 7/7 |

Benchmarks evaluados como BF16 antes de cuantizar, con thinking desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 82,63% | 88,63% | 72,78% | 76,07% | 80,41% |
| Uncensored | 82,92% | 87,95% | 72,44% | 78,13% | 82,62% |

## Requisitos de hardware

- VRAM estimada segun cuantizacion (solo pesos, sin contar contexto ni overhead): de 10,8 GB (Q2_K) a 29,0 GB (Q8_0), pasando por 16,9 GB (Q4_K_M) y 22,4 GB (Q6_K).
- Con el proyector de vision Q8_0 (0,629 GB), Q4_K_M ocupa 17,5 GB, lo que cabe en una GPU de 24 GB (por ejemplo, RTX 4090 o A10G) con margen para contexto.
- En GPUs de 16 GB, las opciones viables son IQ3_S, IQ3_M o Q3_K_M (12,6-13,4 GB de pesos) mas el proyector y contexto.
- Q8_0 (29 GB) requiere una GPU de 32 GB o superior (A100 40GB, H100, L40S con memoria suficiente) o descarga parcial offload a CPU.
- Despliegue: llama.cpp b12343 o superior con `llama-server` (`-hf hletrd/Qwen3.8-27B-Uncensored-GGUF:Q4_K_M -ngl 99 -fa on --jinja`); el parametro `-hf` descarga tambien el proyector de vision. Los pesos BF16 se distribuyen en hletrd/Qwen3.8-27B-Uncensored para uso con Transformers, vLLM o SGLang.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Repositorio de 170,6 GB totales; se descarga solo la variante seleccionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Comentario |
|---|---:|---|---|---|
| Qwen3.8-27B-Uncensored-GGUF (este) | 27B | no disponible | Apache-2.0 | GGUF, multimodal, sin rechazos, id. en y ko |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Apache-2.0 (upstream) | Original con alineamiento de rechazos; pesos en Transformers |
| hletrd/Qwen3.8-27B-Uncensored (BF16) | 27B | no disponible | Apache-2.0 | Mismos pesos sin cuantizar; referencia del BF16 uncensored |
| Otras cuantizaciones GGUF comunitarias de Qwen3.8 series | no disponible | no disponible | Apache-2.0 | No se dispone de datos especificos en la informacion suministrada |

## Limitaciones y advertencias

- La eliminacion de rechazos es solo en el modelo de lenguaje; el codificador de vision es el original del modelo base, por lo que pueden mantenerse los sesgos de seguridad de la vision.
- Los modelos "abliterated" tienden a facilitar contenido sensible o potencialmente inseguro; el uso en produccion debe acompanarse de filtros externos y politicas de moderacion.
- Riesgo de alucinacion inherente a modelos de 27B multimodales; no se han publicado datos de evaluacion de alucinacion en la informacion disponible.
- Idiomas oficiales limitados a ingles y coreano; el rendimiento en castellano no esta documentado y puede ser inferior.
- La licencia Apache-2.0 no impone restricciones de uso comercial, pero el hecho de derivar de un modelo alineado y modificado puede implicar obligaciones de trazabilidad o atribucion adicionales descritas en NOTICE.
- Las cuantizaciones por debajo de 4,5 bpw (Q2_K, IQ3_S, IQ3_M, Q3_K_M) degradan la fidelidad (KL 0,048-0,134); usarlas solo en equipos con memoria limitada.
- La longitud de contexto local en los GGUF no se detalla; el modelo base menciona un contexto de 1M solo para el servicio alojado Qwen Cloud, no para la ejecucion local.
- El paquete de vision debe descargarse aparte; ejecutar llama-server con `-hf` lo descarga automaticamente, pero en despliegues manuales hay que incluirlo.
- Compatible con endpoints, pero el soporte de tool calling en llama-server depende de la plantilla Jinja (`--jinja`).

## Enlaces

- [Repositorio Hugging Face de la ficha](https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF)
- [Modelo base Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Pesos BF16 sin censura: hletrd/Qwen3.8-27B-Uncensored](https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored)
- [Proyector de vision mmproj-Qwen3.8-27B-Uncensored-Q8_0.gguf](https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/mmproj-Qwen3.8-27B-Uncensored-Q8_0.gguf)
- [Matriz de importancia Qwen3.8-27B-Uncensored.imatrix](https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/Qwen3.8-27B-Uncensored.imatrix)
- [BENCHMARKS.md con detalles de evaluacion y tasa de rechazos](https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/BENCHMARKS.md)
- [accuracy-by-size.csv](https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/accuracy-by-size.csv)
- [MANIFEST con checksums](https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/MANIFEST)
- [LICENSE](https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/LICENSE) y [NOTICE](https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/NOTICE)
- [llama.cpp release b12343](https://github.com/ggml-org/llama.cpp/releases/tag/b12343)
- [Qwen Cloud - Qwen3.8-27B Overview](https://www.qwencloud.com/models/qwen3.8-27b) (servicio anunciado, proximamente)
