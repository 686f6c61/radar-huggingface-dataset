# cointeleporting/Relic-Y2K-20B-Chat-heretic-gguf

## Resumen

Relic-Y2K-20B-Chat-heretic-gguf es la cuantizacion en formato GGUF (Q4_K_M) del modelo Relic-Y2K-20B-Chat-heretic, una version "decensored" de GeneralReasoning/Relic-Y2K-20B-Chat publicada por el usuario cointeleporting. Se trata de un modelo de generacion de texto conversacional de 20.356.438.400 parametros totales, orientado a ingles y distribuido bajo licencia Apache 2.0.

El modelo emplea la arquitectura Aion, que combina atencion local y global alternada, y su uso en llama.cpp requiere una compilacion que soporte dicha arquitectura (PR #35159 de ggml-org/llama.cpp). La modificacion "heretic" elimina o reduce los mecanismos de rechazo del modelo base, lo que lo hace relevante para desarrolladores que investigan comportamiento de modelos sin filtros de seguridad, si bien el proyecto tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una adopcion practicamente nula.

El repositorio ocupa 15,0 GB e incluye la plantilla de chat embebida en el archivo GGUF. No se dispone de informacion publicada sobre datos de entrenamiento, benchmarks ni contexto maximo por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aion (atencion local y global alternada) |
| Parametros totales | 20.356.438.400 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso fija -c 8192) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (plantilla de chat embebida) |

## Arquitectura y entrenamiento

El modelo base es GeneralReasoning/Relic-Y2K-20B-Chat, de ~20.356 millones de parametros y arquitectura Aion, caracterizada por alternar capas de atencion local y global. La variante heretic es una version modificada (decensored) del modelo, y la GGUF se genera a partir de una conversion no cuantizada de ngxson/Relic-Y2K-20B-Chat-GGUF, sustituyendo pesos modificados desde el modelo fusionado antes de cuantizar a Q4_K_M.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre tecnicas de decodificacion especulativa o alineamiento. Tampoco se describen los detalles concretos del procedimiento de "abliteration" o modificacion de pesos aplicado en la variante heretic.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-turno (el propio nombre del modelo base incluye "Chat" y "Relic-Y2K").
- Plantilla de chat embebida en el archivo GGUF, lista para usar en llama-server.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Capacidades de agentes y multi-step reasoning: no disponibles (no se documenta).
- Multilingue: solo ingles declarado.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre comportamiento de modelos sin filtros de seguridad: la variante heretic permite estudiar como cambia el comportamiento de rechazo respecto al modelo base, util como sujeto de evaluacion en estudios de alineamiento.
- Pruebas de red teaming en entornos controlados: el modelo puede usarse como generador de respuestas sin censura para construir datasets de evaluacion de sistemas de moderacion.
- Experimentos academicos de reproducibilidad: la ficha enlaza al repositorio principal para informacion de reproduccion, lo que permite comparar cuantizacion Q4_K_M frente al modelo en bf16.
- Inferencia local con llama.cpp: con ~15 GB de repo y cuantizacion Q4_K_M, el modelo puede desplegarse en estaciones de trabajo con GPU de 16-24 GB mediante llama-server con -c 8192.
- Investigacion sobre atencion local/global: al implementar atencion alternada, sirve para evaluar PR #35159 de llama.cpp y medir el rendimiento de la arquitectura Aion en hardware domestico.
- Fines educativos sobre cuantizacion GGUF: el repositorio sirve como ejemplo practico de cuantizacion Q4_K_M y de sustitucion de pesos tras el proceso de abliteration.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 11-13 GB considerando pesos (~10-11 GB para 20,356M parametros a ~4,5 bits efectivos) mas overhead de contexto y capas de atencion.
- GPU recomendadas: RTX 4090 (24 GB) ejecutaria el modelo sin problemas; A100 40/80 GB y H100 resultan holgadas para el modelo y permiten contextos mayores.
- Consumer GPU: cabe en RTX 4090 y RTX 3090 (24 GB); queda justo en GPUs de 16 GB (RTX 4080, RTX 4070 Ti Super) dependiendo del contexto y del backend.
- Despliegue: llama.cpp con soporte de la arquitectura Aion (PR #35159), mediante llama-server con -hf cointeleporting/Relic-Y2K-20B-Chat-heretic-gguf:Q4_K_M. Ollama, vLLM o TGI no se citan como soportados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Relic-Y2K-20B-Chat-heretic-gguf | 20,36 B | no disponible | Aion (atencion local/global) | Apache 2.0 | GGUF en HF |
| GeneralReasoning/Relic-Y2K-20B-Chat | 20,36 B | no disponible | Aion | no disponible en la informacion | Repo principal en HF |
| ngxson/Relic-Y2K-20B-Chat-GGUF | 20,36 B | no disponible | Aion | no disponible en la informacion | Conversion GGUF de referencia |
| cointeleporting/Relic-Y2K-20B-Chat-heretic | 20,36 B | no disponible | Aion | Apache 2.0 | Repo base del heretic |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de la misma categoria.

## Limitaciones y advertencias

- El modelo es una version "decensored": los filtros de seguridad estan reducidos o eliminados, lo que aumenta el riesgo de generar contenido inapropiado y complica su uso en produccion de cara al publico.
- Riesgo de alucinacion: no se documentan evaluaciones de fiabilidad ni de hallucination rate.
- Solo ingles declarado: no se garantiza calidad en castellano ni otros idiomas.
- Longitud de contexto no documentada por el autor; el ejemplo usa 8192 tokens, pero no se confirma el maximo nativo.
- Dependencia de una build especifica de llama.cpp (PR #35159) para la arquitectura Aion; sin ella el modelo no carga.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni senales de mantenimiento.
- Licencia Apache 2.0 pero con origen "heretic" que puede tener implicaciones eticas y de cumplimiento en productos comerciales.
- No hay informacion sobre datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- https://huggingface.co/cointeleporting/Relic-Y2K-20B-Chat-heretic-gguf
- https://huggingface.co/cointeleporting/Relic-Y2K-20B-Chat-heretic
- https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- https://huggingface.co/ngxson/Relic-Y2K-20B-Chat-GGUF
- https://github.com/ggml-org/llama.cpp/pull/35159
