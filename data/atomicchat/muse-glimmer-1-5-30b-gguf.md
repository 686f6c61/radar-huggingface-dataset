# AtomicChat/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la coleccion de cuantizaciones en formato GGUF, generadas por AtomicChat, del modelo multimodal Muse-Glimmer 1.5 30B de meta-models. El modelo base es un modelo de imagen-texto a texto (pipeline `image-text-to-text`) de aproximadamente 27.850 millones de parametros, distribuido bajo licencia Apache 2.0. Esta publicacion no contiene los pesos originales, sino versiones cuantizadas en precision mixta (imatrix, GSQ, RCO) optimizadas para ejecucion local con llama.cpp y con soporte de decodificacion especulativa (dflash2).

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~28B en hardware de consumo: el repositorio ofrece ficheros desde 7,21 GB hasta 12,52 GB (y variantes mayores), con metricas de fidelidad frente a BF16 medidas en acuerdo top-1 y divergencia KL sobre muestras de texto y codigo. Es, por tanto, una via practica para desplegar localmente un modelo conversacional con vision sin necesidad de GPUs de centro de datos.

El repositorio acumula 133.558 descargas y 35 likes, con actualizacion en diciembre de 2026, y declara compatibilidad con endpoints y con el cliente Atomic Chat ademas de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal imagen-texto a texto; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en precision mixta: IQ2_XXS (variantes XS, S, RM, RL, RXS, M, L) e IQ3_S; metodos imatrix, GSQ y RCO |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, para llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones) ni el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico verificable es que se trata de un modelo multimodal de entrada imagen-texto y salida texto, con 27.854.794.240 parametros en los pesos completos segun los metadatos del Hub, y que el modelo base es `meta-models/Muse-Glimmer-1.5-30B` en revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion. AtomicChat aplica matrices de importancia (imatrix) y dos esquemas propietarios, GSQ (redondeo) y RCO (asignacion de precision por capas), para producir ficheros de 2 y 3 bits con perdida reducida frente a BF16. Ademas, el modelo esta preparado para decodificacion especulativa mediante dflash2, lo que permite acelerar la generacion en llama.cpp. El repositorio tambien incluye una variante "Uncensored" en una pagina separada.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta `conversational`).
- Comprension de imagenes combinada con texto (pipeline `image-text-to-text`), es decir, entrada de imagen mas prompt textual y salida de texto.
- Generacion de codigo: la model card reporta metricas especificas de fidelidad sobre muestras de codigo, lo que indica capacidad de modelado de codigo.
- Ejecucion local en llama.cpp con decodificacion especulativa (dflash2).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su exposicion como API.
- Capacidades multilingues: no disponible.
- Tool calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local con vision en estacion de trabajo: el modelo acepta imagen y texto, por lo que puede usarse para describir capturas, extraer informacion de documentos escaneados o responder preguntas sobre imagenes desde una aplicacion de escritorio con llama.cpp y una GPU de consumo.
- Chat conversacional privado sin conexion: con ficheros de 7,46-10,65 GB cabe en GPUs de 8-12 GB, lo que permite desplegar un asistente conversacional en equipos personales sin enviar datos a la nube.
- Generacion y revision de codigo en local: las metricas de acuerdo top-1 sobre muestras de codigo (hasta 90,634% con IQ3_S_RCO de 10,65 GB) indican que la cuantizacion conserva el comportamiento del modelo en tareas de codigo, adecuado para autocompletado y explicacion de fragmentos en IDE.
- Servicio de inferencia autohospedado con API compatible: la etiqueta `endpoints_compatible` permite exponer el modelo mediante un servidor local y consumirlo desde aplicaciones internas con latencia controlada.
- Prototipado de aplicaciones multimodales en investigacion: al ser Apache 2.0 y ejecutable en hardware modesto, sirve para validar pipelines de imagen-texto antes de escalar a modelos mayores.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica un indice de mediciones (`gsq-results.json`) con top-1 y KL por fichero, util para comparar esquemas GSQ frente a RCO en un caso real de ~28B.
- Despliegue en entornos con GPU limitada mediante decodificacion especulativa: el soporte dflash2 permite reducir latencia en llama.cpp cuando el presupuesto de VRAM es ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion frente a BF16 (acuerdo top-1 y divergencia KL) sobre dos muestras, una de texto y otra de codigo:

| Fichero | GB en disco | Text top-1 | Text KL | Code top-1 | Code KL |
|---|---:|---:|---:|---:|---:|
| GSQ-RCO IQ2_XXS_XS | 7,46 | 77,511% | 0,452002 | 79,955% | 0,420337 |
| GSQ-RCO IQ2_XXS_S | 7,95 | 81,500% | 0,313409 | 82,252% | 0,319388 |
| RCO IQ2_XXS_RM | 8,70 | 84,983% | 0,193622 | 85,630% | 0,209463 |
| RCO IQ2_XXS_RL | 9,80 | 88,795% | 0,115503 | 88,924% | 0,131727 |
| RCO IQ3_S_RCO | 10,65 | 90,451% | 0,081397 | 90,634% | 0,092646 |

La model card indica ademas que, en su prueba con H100, el fichero GSQ-RCO de 7,95 GB igualo al BF16 en el 81,50% de las predicciones de siguiente token, frente al 76,23% de IQ2_XXS a tamano casi identico.

## Requisitos de hardware

- VRAM estimada: entre ~8 GB (ficheros de 7,21-7,46 GB) y ~12 GB (fichero IQ3_S de 12,52 GB), mas el margen para la cache KV y el contexto, que depende de la longitud de contexto configurada (no disponible).
- GPU recomendadas: la model card menciona pruebas en H100; para uso local son adecuadas GPUs de 12-16 GB o superiores. No se especifican modelos concretos de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando las variantes IQ2_XXS de 7,21-7,95 GB; con 12 GB o mas se puede usar IQ3_S_RCO de 10,65 GB.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF), Atomic Chat y servidores compatibles con endpoints; decodificacion especulativa dflash2 en llama.cpp.
- Latencia y throughput: no disponibles. La model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada, por lo que no es posible construir una comparativa con cifras verificables. Como referencia estructural, el propio repositorio compara internamente distintas cuantizaciones del mismo modelo (GSQ-RCO frente a RCO y frente a IQ2_XXS estandar) en las metricas de fidelidad de la tabla anterior.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta evaluacion de sesgos del modelo base ni de las cuantizaciones.
- Riesgo de alucinacion: no cuantificado en la informacion disponible. Las cuantizaciones de 2 bits (IQ2_XXS) degradan la fidelidad frente a BF16 (top-1 de 77,5% en el fichero de 7,46 GB), lo que puede aumentar errores en tareas sensibles.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan publicados; no se puede asumir cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` y de la variante "Uncensored", que se distribuye en una pagina separada con condiciones propias.
- Caveat de produccion: las metricas de fidelidad se calcularon sobre dos muestras (texto y codigo) y no sustituyen a una evaluacion de tareas; para produccion conviene validar con el propio conjunto de datos.
- El repositorio ocupa 296,0 GB en total por incluir multiples variantes; descargar solo el fichero necesario.
- La informacion de arquitectura, contexto y rendimiento del modelo base no esta disponible en esta ficha; debe consultarse la model card del modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante Uncensored: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Indice de mediciones GSQ: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF/blob/main/gsq-results.json
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API no censurada: https://aimlapi.com/uncensored-ai-api
