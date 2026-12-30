# ggufvault/granite-4.1-8b-i1-GGUF

## Resumen

Granite-4.1-8B i1-GGUF es un repositorio de cuantizaciones GGUF del modelo base ibm-granite/granite-4.1-8b, publicado por ggufvault el 24 de diciembre de 2026. El modelo original, desarrollado por IBM, es un LLM causal de 8,79 mil millones de parametros y 128K tokens de contexto, orientado a generacion de texto conversacional con soporte explicito de tool calling y uso de documentos via plantilla de chat XML.

Esta edicion concreta ofrece cuantizaciones no lineales IQ4_NL e IQ4_XS generadas con llama.cpp e imatrix (perfil "i1-GGUF"), con proteccion de tensores de salida y embeddings en Q8_0. El corpus de calibracion, denominado "bartowski_v6", mezcla conversacion multi-turno, function calling, cadenas de razonamiento matematicas y codigo, lo que busca preservar el comportamiento de la plantilla original para herramientas y documentos dentro del espacio reducido de una cuantizacion de 4 bits.

El interes practico es la ejecucion local en hardware de consumo (Ollama, llama.cpp, LM Studio, Jan, Open WebUI) con licencia Apache-2.0, sin restricciones de uso comercial conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal) |
| Parametros totales | 8.791.592.960 (8,79B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS (iMatrix); tensor-protected con Q8_0 en salida y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Plantilla de chat | Jinja2 embebida en el GGUF (compatible con `--jinja`) |
| Tokens de parada / EOS | `<\|end_of_text\|>` |
| Tamano del repo | 10,7 GB |
| Descargas | 1616 |
| Likes | 0 |
| Modelo base | ibm-granite/granite-4.1-8b |
| Pipeline | text-generation |
| Creado / actualizado | 2026-12-24 / 2026-12-29 |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de 8,79B parametros (clase GraniteForCausalLM) con ventana de contexto maxima de 131.072 tokens. Esta edicion no reentrena el modelo: solo reempaqueta sus pesos en GGUF mediante llama.cpp, aplicando un perfil de cuantizacion no lineal IQ4_NL / IQ4_XS con matrices de importancia (imatrix) calculadas sobre un corpus mixto. La proteccion de tensores de salida y embeddings en Q8_0 sigue el esquema habitual de los perfiles GGUFVAULT para reducir la degradacion en capas sensibles.

El corpus de calibracion es el llamado GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Su objetivo es que la cuantizacion conserve, de forma estratificada, la calidad en conversacion multi-turno, llamadas a funciones, razonamiento matematico paso a paso y fragmentos de codigo. No se proporcionan en la informacion disponible datos sobre el preentrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO, innovaciones de atencion). Tampoco se detalla ninguna tecnica de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional con plantilla Jinja2 incrustada en el archivo GGUF.
- Tool calling y function calling siguiendo el formato XML `<tools></tools>` y `<tool_call></tool_call>` con argumentos en JSON, definido en la plantilla.
- Respuestas fundamentadas en documentos: la plantilla incluye bloques `<documents></documents>` con instruccion explicita de alinearse a los hechos suministrados y de declarar cuando la respuesta no esta en los documentos.
- Razonamiento matematico: el corpus de calibracion incluye openai/gsm8k, lo que sugiere capacidad para problemas aritmeticos de varios pasos.
- Generacion de codigo: el corpus incluye python_code_instructions_18k_alpaca.
- Ventana de 128K tokens que permite procesar contextos largos en una sola pasada.
- Compatible con flujos de agentes multi-turno a traves del mecanismo de tool calling; no se documenta un modo de pensamiento (thinking) explicito ni soporte nativo de vision o audio en la informacion disponible.
- Idiomas: no disponible.

## Casos de uso

- Atencion al cliente automatizada: la plantilla de chat soporta turnos multiples y la ventana de 128K permite mantener el historial de una conversacion larga sin truncar. El formato de llamada a herramientas facilita consultar APIs internas (pedidos, facturas) de forma estructurada y auditable.
- RAG o asistente sobre documentacion interna: la plantilla incorpora bloques de documentos con instrucciones anti-alucinacion explicitas ("strictly aligning with the facts in the provided documents"), lo que encaja con un pipeline que inyecte fragmentos recuperados de un vector store.
- Automatizacion de agentes en local: la combinacion de tool calling en XML con GGUF permite levantarlo en Ollama o LM Studio y conectarle herramientas locales sin enviar datos a terceros.
- Generacion de codigo en desarrollo: el corpus de calibracion incluye instrucciones de codigo Python, de modo que puede asistir en autocompletado y explicacion de fragmentos integrado en editores o pipelines internos de CI.
- Resolucion de problemas matematicos paso a paso: la inclusion de GSM8K en la calibracion busca conservar la capacidad de razonamiento aritmetico en cuantizacion de 4 bits, util para tutores o validadores automaticos.
- Resumen y extraccion de informacion en documentos largos: la ventana de 131.072 tokens permite cargar contratos, informes o transcripciones completas y pedir resumenes o extracciones estructuradas.
- Prototipado de aplicaciones sin GPU dedicada: al ser GGUF IQ4 de 4 bits, cabe en portatiles con GPU de consumo o incluso CPU con llama.cpp, lo que reduce el coste inicial de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. El repositorio etiqueta con `eval-results` pero la model card no incluye tabla de resultados (MMLU, HumanEval, GSM8K, etc.) ni comparativa con modelos similares. La unica referencia de evaluacion indirecta es el corpus de calibracion (OpenHermes-2.5, GSM8K, python_code_instructions_18k_alpaca), que no constituye una evaluacion de rendimiento.

## Requisitos de hardware

- VRAM estimada: con cuantizaciones IQ4_XS e IQ4_NL de aproximadamente 4 bits por peso sobre 8,79B parametros, el peso ronda los 4,5-5 GB; sumado a la cache KV, el consumo tipico se situa en torno a 6-8 GB para contextos moderados.
- Contexto largo (128K): la cache KV crece de forma lineal con el contexto; con ventanas de decenas de miles de tokens puede superar los 10-15 GB segun la configuracion de cuantizacion de cache K/V.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para margen amplio con contexto largo; GPU de 8-12 GB suficientes para contextos moderados.
- Consumer GPU: si cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4070 Ti; en tarjetas de 8 GB funciona con contexto reducido o cuantizacion de cache.
- CPU: viable con llama.cpp en procesadores con 16 GB o mas de RAM, con throughput menor que en GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card). No se cita vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/granite-4.1-8b-i1-GGUF | 8,79B | 131.072 | Apache-2.0 | GGUF (este repo) | Cuantizacion IQ4 no lineal con imatrix |
| ggufvault/granite-4.1-8b-GGUF | 8,79B | 131.072 | Apache-2.0 | GGUF (repositorio alterno) | K-quants estandard (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| ibm-granite/granite-4.1-8b | 8,79B | 131.072 | Apache-2.0 | Pesos originales (transformers) | Modelo base sin cuantizar |
| Otras familias de 8B | no disponible | no disponible | no disponible | no disponible | Sin datos comparativos publicados en la informacion disponible |

No se han proporcionado benchmarks que permitan comparar el rendimiento efectivo frente a otras cuantizaciones ni frente a modelos de tamano similar; la unica comparacion objetivable es la de los tres elementos de la misma familia anteriores.

## Limitaciones y advertencias

- Ausencia de benchmarks publicados: no hay datos de MMLU, HumanEval, GSM8K ni de perplejidad tras la cuantizacion, por lo que la perdida de calidad frente al modelo original es desconocida.
- Riesgo de alucinacion: sin resultados de evaluacion, no se puede acotar el error de factualidad; en tareas abiertas debe asumirse el riesgo habitual de un LLM de 8B en 4 bits.
- Sesgos conocidos: no disponibles. No se aporta informacion sobre sesgos demograficos, culturales o linguisticos del modelo base.
- Idiomas: el repositorio no declara idiomas soportados; no hay garantias de rendimiento fuera del ingles.
- Contexto largo: la ventana de 128K puede verse degradada por la cuantizacion IQ4 y por la memoria consumida por la cache KV; debe validarse en casos concretos.
- Restricciones de licencia: Apache-2.0, que permite uso comercial, redistribucion y modificacion con atribucion y conservacion del aviso de licencia. No se han identificado restricciones adicionales en la informacion disponible.
- Produccion: el repositorio lo mantiene un tercero (ggufvault) y no el autor original (IBM); para entornos criticos conviene fijar una revision concreta del archivo (`revision` en el Hub) por si el repositorio se actualiza o se retira.
- Fecha de actualizacion del repo: 2026-12-29; versión muy reciente, con 0 likes y 1616 descargas, lo que indica poca validacion por parte de la comunidad.
- No se documenta compatibilidad con vLLM ni TGI, solo con el ecosistema llama.cpp.
- El chat template depende de instalar `--jinja` en el runtime; sin ello, el formato de tool calling y documentos no se aplica correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/granite-4.1-8b-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Version con K-quants estandard: https://huggingface.co/ggufvault/granite-4.1-8b-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Otros enlaces (papers, blogs, demos): no disponible en la informacion proporcionada.
