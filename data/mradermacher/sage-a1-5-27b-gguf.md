# mradermacher/Sage-A1.5-27B-GGUF

## Resumen

Sage-A1.5-27B-GGUF es la version cuantizada en formato GGUF del modelo InternScience/Sage-A1.5-27B, un modelo multimodal de vision y lenguaje (VLM) de 27.320.697.856 parametros (~27,3 B) orientado a tareas agenticas, generacion de codigo y uso de herramientas (tool use). La cuantizacion la ha realizado mradermacher, un conocido autor de conversiones GGUF para llama.cpp, y se publica bajo licencia Apache 2.0.

El modelo es relevante porque combina tres capacidades demandadas en un unico checkpoint: comprension de imagenes (con proyecto multimodal mmproj separado), razonamiento agentico con llamadas a herramientas y generacion de codigo, todo en un tamano de 27 B que puede ejecutarse en GPUs de consumo con cuantizaciones agresivas (Q4_K_S ocupa 16,0 GB; Q2_K baja a 11,4 GB). Ademas, al estar en GGUF es compatible con endpoints y con los principales runtimes locales.

La informacion disponible proviene exclusivamente de los metadatos del Hub y de la model card del cuantizador; el modelo base no aporta detalles sobre arquitectura interna, datos de entrenamiento ni benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (vision-language model); arquitectura interna concreta no disponible |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 (estaticas); versiones imatrix/weighted en el repo i1-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers como libreria declarada; repo base en safetensors no verificado en la informacion disponible) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones, mecanismo de vision). Lo que si se confirma es que se trata de un VLM con soporte de vision y proyecto multimodal (mmproj) separado en los archivos GGUF, lo que implica un codificador de vision emparejado con un modelo de lenguaje de ~27,3 B de parametros.

Respecto al entrenamiento tampoco hay datos: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o entrenamiento con refuerzo. Los tags del modelo (vision, agentic, code, tool-use) sugieren un ajuste especifico para tareas de agentes y codigo, pero no hay informacion proporcionada sobre el proceso de post-entrenamiento ni sobre innovaciones tecnicas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional (pipeline declarado como conversational en los tags).
- Comprension de imagenes y vision: el repo GGUF incluye archivos mmproj (multi-modal supplement) en Q8_0 y f16, necesarios para el modo multimodal.
- Razonamiento orientado a agentes (tag agentic): planificacion multietapa y ejecucion de tareas.
- Uso de herramientas y function calling (tag tool-use).
- Generacion de codigo (tag code).
- Multilingue: limitado a ingles segun el campo language.
- Capacidades especiales adicionales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Agentes autonomos con acceso a herramientas: el modelo puede seleccionar y llamar funciones externas (APIs, busqueda, ejecucion de codigo) en bucles de varios pasos, gracias a su entrenamiento orientado a tool-use y agentic.
- Asistentes de programacion locales: genera codigo y explica fragmentos dentro de editores o IDEs, funcionando integramente en local con las cuantizaciones Q4_K_M (17,1 GB) o Q5_K_M (19,8 GB) para preservar calidad de codigo.
- Analisis de imagenes en flujos de trabajo: extraccion de texto de capturas, interpretacion de graficos o diagramas tecnicos combinando el modelo de lenguaje con el mmproj de vision.
- Automatizacion de tareas documentales: procesar documentos escaneados con componente visual y responder preguntas sobre ellos, con despliegue en servidor via llama.cpp o vLLM.
- Prototipado de agentes en investigación: evaluacion de razonamiento multietapa y uso de herramientas en entornos controlados, con opcion de ejecutar en una unica GPU de 24 GB en Q4_K_S.
- Chat de soporte tecnico en ingles: conversaciones multi-turno con contexto conversacional declarado, desplegable en entornos sin acceso a la nube mediante Ollama o llama.cpp.
- Integracion en pipelines de desarrollo: generacion y revision de codigo con tool calling para invocar linters o tests desde el propio agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): unos 11,4 GB en Q2_K, 16,0-17,1 GB en Q4_K, 19,8 GB en Q5_K_M, 22,6 GB en Q6_K y 29,2 GB en Q8_0. A esto hay que sumar entre 0,7 y 1,0 GB del proyecto multimodal mmproj si se usa vision, mas la memoria del contexto.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, RTX 4090) con cuantizaciones Q4_K_M o inferiores; en 16 GB (RTX 4060 Ti 16 GB, RTX 4080) con Q3_K_L o IQ4_XS ajustando el contexto; en 12 GB solo con Q2_K y contexto reducido.
- GPUs recomendadas para maxima calidad: A100 40/80 GB, H100, o GPUs de 24 GB para Q5/Q6.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con endpoints y cualquier runtime que consuma GGUF; vLLM y TGI requieren pesos safetensors del modelo base, no el GGUF.
- Latencia y throughput estimados: no disponible (no hay medidas publicadas en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Sage-A1.5-27B-GGUF (este) | ~27,3 B | no disponible | Apache 2.0 | GGUF (multiples cuants) y repo base InternScience/Sage-A1.5-27B |
| InternScience/Sage-A1.5-27B (base) | ~27,3 B | no disponible | Apache 2.0 | safetensors en el Hub |
| Sage-A1.5-27B-i1-GGUF (imatrix) | ~27,3 B | no disponible | Apache 2.0 | GGUF con cuantizacion ponderada imatrix |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoria en la informacion proporcionada; la comparativa se limita a variantes del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo no documenta evaluaciones de sesgo en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos de evaluacion de fidelidad en la informacion disponible.
- Idioma: el modelo declara unicamente ingles; su uso en castellano o en otros idiomas no esta garantizado.
- Contexto y arquitectura interna: no disponibles, lo que impide dimensionar cargas de contexto largo sin pruebas propias.
- Licencia: Apache 2.0 permite uso comercial, pero el cuantizador no garantiza el comportamiento del modelo bajo cuantizaciones agresivas (Q2_K y Q3_K_M estan marcadas como de menor calidad por el propio autor).
- Al ser un modelo multimodal, el uso de vision requiere cargar el mmproj adicional; olvidarlo desactiva las capacidades visuales.
- El repo GGUF ocupa 192,6 GB en total: descargar solo los ficheros necesarios para el cuant elegido.
- Para produccion en servidor de alto rendimiento, los cuants GGUF no son la via optima (vLLM y TGI no los usan directamente); convendria partir de los pesos safetensors del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sage-A1.5-27B-GGUF
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Variante imatrix: https://huggingface.co/mradermacher/Sage-A1.5-27B-i1-GGUF
- Pagina del cuantizador para este modelo: https://hf.tst.eu/model#Sage-A1.5-27B-GGUF
- Guia sobre GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuants de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones del cuantizador: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
