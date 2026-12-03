# JetBrains/Mellum2.1-12B-A2.5B-Instruct-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Instruct-GGUF es la distribucion en formato GGUF del modelo Mellum2.1 Instruct desarrollado por JetBrains, un asistente de tipo Mixture-of-Experts con 12.149.923.072 parametros totales y aproximadamente 2.500 millones de parametros activos por token. El modelo emplea 64 expertos con 8 activados en cada paso y una ventana de contexto de 131.072 tokens, y esta disenado para responder de forma directa sin cadena de pensamiento externalizada.

Este repositorio concreto no contiene pesos nuevos: es la compilacion cuantizada del modelo base, publicada en cinco variantes (BF16, Q8_0, Q6_K, Q4_K_M y MXFP4_MOE) listas para ejecutarse con llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF. Ademas, incluye la cabeza de prediccion multi-token (MTP) del modelo base, que permite decodificacion especulativa en llama.cpp.

Su relevancia practica radica en dos factores: la licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, y la posibilidad de ejecutar un MoE de 12B con contexto de 128K en hardware de consumo gracias a las cuantizaciones de 4 bits, que reducen el peso a entre 7 y 8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), 64 expertos, 8 activados por token, transformer con cabeza MTP |
| Parametros totales | 12.149.923.072 (12,15B) |
| Parametros activos | Aproximadamente 2.500 millones (A2.5B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, MXFP4_MOE (y variantes combinadas con la cabeza MTP) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales: tamano del repositorio 130,5 GB; pipeline text-generation; creado el 2026-11-18 y actualizado el 2026-11-26; 23.212 descargas y 19 likes en el momento de la consulta.

## Arquitectura y entrenamiento

Mellum2.1 Instruct es un modelo transformer con capas de mezcla de expertos: 64 expertos por capa y 8 activados por token, lo que da un total de 12,15B parametros con un coste computacional por token equivalente a un modelo denso de unos 2,5B. El modelo base incorpora una cabeza de prediccion multi-token (MTP), un bloque transformer adicional con la misma forma de atencion y MoE que una capa del modelo, entrenado conjuntamente con el modelo principal para predecir el token siguiente al recien muestreado.

La model card del repositorio GGUF no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion se remite a la model card del modelo base. La innovacion tecnica destacable es la cabeza MTP, que en llama.cpp se usa como borrador especulativo (`--spec-type draft-mtp`): el modelo completo verifica cada token propuesto, de modo que la salida no cambia y la generacion se acelera cuando los borradores se aceptan. El modelo esta disenado para responder de forma directa, sin cadena de pensamiento externalizada.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas directas, sin razonamiento externalizado.
- Razonamiento y generacion de codigo (el modelo esta desarrollado por JetBrains, aunque la model card no enumera benchmarks de codigo).
- Contexto largo de 131.072 tokens, adecuado para conversaciones multi-turno extensas o documentos largos.
- Decodificacion especulativa mediante la cabeza MTP incluida en el repositorio, con aceleracion de generacion en llama.cpp.
- Compatibilidad con API OpenAI a traves de `llama serve` en `http://localhost:9931/v1`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Asistente de codigo en local: con la cuantizacion Q4_K_M (8,1 GB) el modelo cabe en GPUs de consumo y puede ofrecer autocompletado y generacion de funciones en entornos de desarrollo sin enviar codigo a servicios externos, algo relevante para equipos con requisitos de confidencialidad.
- Servidor de chat con API compatible con OpenAI: `llama serve` expone el modelo en un endpoint OpenAI-compatible, lo que permite sustituir llamadas a APIs propietarias en prototipos y herramientas internas sin cambiar el codigo cliente.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo extensas en una sola pasada.
- Despliegue en estaciones de trabajo sin GPU dedicada: la variante MXFP4_MOE (7,0 GB) puede ejecutarse en CPU con llama.cpp u Ollama, habilitando asistentes locales en portatiles de gama media.
- Generacion acelerada en produccion: el uso de la cabeza MTP como borrador especulativo en llama.cpp reduce la latencia de decodificacion sin alterar la salida, util para servicios interactivos con requisitos de tiempo de respuesta.
- Evaluacion e investigacion de MoE: al ser Apache 2.0 y estar disponible en multiples cuantizaciones con metricas de divergencia KL publicadas, sirve para estudiar el impacto de la cuantizacion en modelos MoE con contexto largo.
- Integracion en IDE y herramientas de desarrollo: al proceder de JetBrains y estar orientado a instrucciones, encaja en asistentes de edicion, generacion de tests y explicacion de codigo dentro de flujos de trabajo de desarrollo.

## Benchmarks y rendimiento

La model card del repositorio GGUF no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.); se remite a la model card del modelo base, que no forma parte de la informacion proporcionada. Si se incluyen metricas de fidelidad de cuantizacion medidas contra los logits BF16 en Wikitext-2 con `n_ctx=512`:

| Cuantizacion | Tamano | KLD vs BF16 | Coincidencia top-token |
|---|---|---|---|
| BF16 | 24,3 GB | referencia | referencia |
| Q8_0 | 12,9 GB | 0,010 | 96,2% |
| Q6_K | 10,9 GB | 0,022 | 94,3% |
| Q4_K_M | 8,1 GB | 0,100 | 87,4% |
| MXFP4_MOE | 7,0 GB | 0,166 | 84,3% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 7,0 GB (MXFP4_MOE) y 24,3 GB (BF16) solo para los pesos; a esto hay que sumar la memoria de la cache KV, que crece con el contexto y es significativa con ventanas de hasta 131.072 tokens.
- La cabeza MTP anade 1,8 GB en BF16 si se descarga como archivo separado; las variantes combinadas ocupan entre 7,3 GB (MXFP4_MOE) y 25,2 GB (BF16).
- GPU recomendadas: no especificadas por el autor. Por tamano, las cuantizaciones de 4 bits caben en GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070); Q6_K y Q8_0 requieren 12-16 GB; BF16 requiere GPUs de 24 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, con Q4_K_M o MXFP4_MOE en tarjetas de 8 GB o mas, segun el contexto configurado.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama cli`), Ollama, LM Studio y cualquier runtime compatible con GGUF. El servidor expone una API OpenAI-compatible en `http://localhost:9931/v1`.
- Parametros de muestreo recomendados por el autor: `--temp 0.6 --top-p 0.95 --top-k 20`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la decodificacion especulativa con la cabeza MTP puede aumentar la velocidad de generacion cuando los borradores se aceptan.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de rendimiento de modelos comparables, por lo que la comparacion se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Instruct | 12,15B totales, ~2,5B activos (MoE) | 131.072 | Apache 2.0 | GGUF, safetensors (modelo base) |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Alucinacion: no se han publicado evaluaciones de fiabilidad factual en la informacion disponible; como todo modelo generativo, puede producir contenido incorrecto con aparente seguridad.
- Sesgos: no se documentan analisis de sesgos en la model card del repositorio GGUF.
- Cuantizacion: las variantes de 4 bits pierden fidelidad respecto a BF16 (KLD de 0,100 en Q4_K_M y 0,166 en MXFP4_MOE; coincidencia top-token del 87,4% y 84,3% respectivamente), lo que puede degradar tareas sensibles a la precision.
- Contexto largo: aunque la ventana es de 131.072 tokens, la memoria de la cache KV con contextos muy largos puede exceder la VRAM de GPUs de consumo; las metricas de cuantizacion se midieron con `n_ctx=512`.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene verificar las condiciones del modelo base y de los componentes de terceros.
- Modelo sin cadena de pensamiento: al responder directamente, puede ser menos adecuado para tareas que requieran razonamiento paso a paso explicito.
- Produccion: el repositorio no documenta latencias, throughput ni pruebas de carga; estas deben medirse en el hardware objetivo antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- llama.app: https://llama.app
- JetBrains: https://www.jetbrains.com/
- Wikipedia (JetBrains): https://en.wikipedia.org/wiki/JetBrains
