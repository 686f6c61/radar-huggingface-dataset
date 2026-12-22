# mradermacher/sabi-noema-1.5-GGUF

## Resumen

`sabi-noema-1.5-GGUF` es la coleccion de cuantizaciones GGUF del modelo base `sabicap/sabi-noema-1.5`, publicada por el usuario mradermacher. El modelo original es un transformer de aproximadamente 26.896 millones de parametros (26,9 B) orientado a tareas agenticas, generacion de codigo, uso de herramientas (tool use) y conversacion, segun las etiquetas declaradas en la model card. La arquitectura incorpora atencion hibrida (hybrid-attention) y una innovacion denominada "loopres", aunque la informacion disponible no detalla su funcionamiento interno.

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de cuantizacion (desde Q2_K de 11,2 GB hasta Q8_0 de 28,7 GB), lo que permite desplegarlo en hardware de consumo con llama.cpp u Ollama, algo inviable con los pesos completos en precision original. Ademas, incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte multimodal (vision) en el modelo base. La licencia es Apache 2.0, permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (hybrid-attention) y componente "loopres"; detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (26,9 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16; versiones imatrix en el repo `mradermacher/sabi-noema-1.5-i1-GGUF` |
| Idiomas soportados | Ingles (segun el campo `language: en` de la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base original no especifica formato en la informacion disponible |

## Arquitectura y entrenamiento

La model card del repositorio de cuantizacion no proporciona detalles sobre la arquitectura interna mas alla de las etiquetas `hybrid-attention` y `loopres`, que sugieren un diseno de atencion combinada (posiblemente entre atencion completa y atencion lineal o de ventana deslizante) y algun mecanismo propietario de reutilizacion de capas o estados. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, cabezas, ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se documenta si el modelo emplea mezcla de expertos.

Los unicos datos tecnicos verificables son el recuento de parametros (26,9 B), la presencia de ficheros mmproj para proyeccion multimodal y las etiquetas que indican especializacion en agentes, codigo, tool use y conversacion. Para obtener detalles de arquitectura y entrenamiento seria necesario consultar la model card del modelo base `sabicap/sabi-noema-1.5`, que no se incluye en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta `conversational`).
- Generacion de codigo (etiqueta `coding`).
- Uso de herramientas y function calling (etiqueta `tool-use`).
- Flujos agenticos y razonamiento multi-paso (etiqueta `agentic`).
- Soporte multimodal: los ficheros mmproj-Q8_0 y mmproj-f16 indican capacidad de procesamiento de imagenes (vision), aunque no se detalla el alcance.
- Idioma principal: ingles.
- No se documenta modo de razonamiento explicito (thinking mode), soporte de audio ni otras capacidades especiales.

## Casos de uso

- Asistentes de programacion integrados en IDE: el modelo puede generar y completar codigo en ingles y, gracias a `tool-use`, invocar funciones del entorno (ejecutar tests, consultar documentacion). Su tamano de 26,9 B en Q4_K_M (16,9 GB) permite ejecucion local en GPUs de 24 GB.
- Agentes autonomos de automatizacion: con soporte agentico y multi-paso, puede encadenar llamadas a APIs y herramientas para tareas como extraccion de datos de formularios o gestion de tickets, siempre que el prompt y las herramientas esten en ingles.
- Atencion al cliente en ingles: la etiqueta `conversational` y el formato GGUF permiten desplegar un chatbot en llama.cpp u Ollama con latencia baja en hardware de consumo; la longitud de contexto no esta documentada, por lo que habria que validarla antes de produccion.
- Analisis de imagenes con texto (vision): los ficheros mmproj permiten pasar imagenes junto con instrucciones, util para clasificacion de capturas, extraccion de texto de documentos escaneados o descripcion de diagramas tecnicos.
- Generacion de codigo en pipelines de CI/CD: el modelo puede revisar diffs o generar parches mediante tool calling, integrándose en flujos automatizados donde la licencia Apache 2.0 evita restricciones comerciales.
- Prototipado rapido en estaciones de trabajo sin GPU de datacenter: las cuantizaciones Q3_K_S (12,2 GB) o IQ4_XS (15,6 GB) permiten ejecutar el modelo en una RTX 4090 o incluso en equipos con 16 GB de VRAM, facilitando pruebas locales de agentes antes de escalar a servidores.
- Traduccion o procesamiento de texto solo en ingles: aunque no se declaran otros idiomas, puede usarse para resumen, clasificacion y extraccion de informacion en corpus en ingles con buena calidad en cuantizaciones Q5_K_M o superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~11,2 GB; Q3_K_S ~12,2 GB; IQ4_XS ~15,6 GB; Q4_K_S ~15,7 GB; Q4_K_M ~16,9 GB; Q5_K_M ~19,5 GB; Q6_K ~22,2 GB; Q8_0 ~28,7 GB. Añadir entre 1 y 4 GB adicionales para KV cache segun longitud de contexto.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M con contexto moderado; A100 40/80 GB o H100 para Q8_0 y contextos largos; RTX 3090 (24 GB) equivalente a la 4090 en VRAM.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4 o Q5; en GPUs de 16 GB solo con Q3_K_S o Q2_K y contexto reducido; en GPUs de 12 GB no cabe con calidad aceptable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para el modelo base en precision completa, transformers con vLLM o TGI (no aplicable directamente a estos ficheros GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sabi-noema-1.5-GGUF | 26,9 B | No disponible | Apache 2.0 | GGUF | Agentico, codigo, tool use, vision (mmproj) |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de alternativas en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos de la misma categoria (26-30 B orientados a agentes y codigo) sin inventar datos. Se recomienda consultar la model card del modelo base `sabicap/sabi-noema-1.5` para obtener referencias y benchmarks comparativos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar entrenado principalmente en ingles, es previsible sesgo linguistico y cultural hacia ese idioma.
- Riesgo de alucinacion: no cuantificado; como todo LLM de 26,9 B sin datos de evaluacion publicados, debe validarse en el dominio de uso antes de produccion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el unico idioma declarado es el ingles; no se garantiza un rendimiento aceptable en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base podria tener condiciones adicionales no reflejadas en esta model card.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad; para tareas agenticas o de codigo se recomienda Q4_K_M o superior. Los ficheros mmproj son necesarios para el modo vision y deben descargarse por separado. La fecha de creacion del repositorio (2026-12-19) y el reducido numero de likes (1) sugieren un modelo poco validado por la comunidad; conviene verificar la model card del modelo base antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/sabi-noema-1.5-GGUF
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/sabi-noema-1.5-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#sabi-noema-1.5-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
