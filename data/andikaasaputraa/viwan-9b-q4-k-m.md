# Andikaasaputraa/viwan-9b-q4-k-m

## Resumen

VIWAN 1 - 9B es un modelo de lenguaje multimodal de 9.000 millones de parametros desarrollado por el usuario Andikaasaputraa (publicado bajo el identificador Andikaasaputraa/viwan-9b-q4-k-m en Hugging Face). Se distribuye principalmente como un archivo GGUF cuantizado en Q4_K_M de 5,6 GB, pensado para ejecucion local eficiente mediante Ollama. El modelo acepta texto e imagenes, soporta llamadas a herramientas y dispone de un modo de razonamiento paso a paso (thinking mode).

La arquitectura declarada es un transformer denso de 32 capas con atencion hibrida: 8 capas de atencion completa y 24 capas de atencion lineal, con un tamano oculto de 4.096 y un vocabulario de 248.320 tokens. La longitud de contexto anunciada es de 256K tokens (262.144), lo que lo situa en la liga de modelos de contexto largo, aunque con un coste de cache KV contenido gracias a que solo las 8 capas de atencion completa almacenan KV.

El modelo se presenta como versatil para programacion, resolucion de problemas tecnicos, analisis, redaccion y conversacion en indonesio e ingles. Su relevancia actual radica en la combinacion de contexto muy largo, capacidad multimodal y un formato GGUF ligero que permite desplegarlo en GPU de consumo, si bien la informacion publicada es escasa y parte de las especificaciones figuran como "planned" en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (8 capas full-attention + 24 capas linear-attention) |
| Parametros totales | 8.953.803.264 (9B, denso; todos activos por token) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q4_K_M (por defecto), Q8_0, BF16; tag por defecto 6,6-8,7 GB |
| Idiomas soportados | Indonesio e ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ViWan-1.0-9B-Q4_K_M.gguf, 5.629.109.376 bytes); safetensors disponibles en el repo (8.953.803.264 parametros) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 32 capas con un esquema de atencion hibrido: 8 capas de atencion completa con 16 cabezas de consulta y 4 de clave/valor (GQA, head_dim 256) y 24 capas de atencion lineal con 16 cabezas de clave y 32 de valor (head_dim 128, kernel de convolucion 4). El tamano oculto es de 4.096 y la capa MLP intermedia de 12.288. Incorpora una torre de vision de 27 capas con hidden 1.152 y un proyector de 456M en BF16, lo que habilita la entrada de imagenes. El vocabulario es de 248.320 tokens.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que los pesos liberados corresponden a un checkpoint SFT. Tampoco se especifican innovaciones adicionales como decodificacion especulativa; la principal caracteristica tecnica destacable es la atencion hibrida, que reduce el coste de cache KV a 32 KiB por token al almacenar KV solo en las 8 capas de atencion completa.

## Capacidades

- Generacion de texto y conversacion multi-turno en indonesio e ingles.
- Razonamiento paso a paso mediante modo thinking para preguntas que requieren descomposicion.
- Programacion y resolucion de problemas tecnicos.
- Analisis, redaccion y respuesta estructurada y directa.
- Entrada de imagenes (modelo multimodal texto + imagen).
- Llamada a herramientas (tool calling / function calling).
- Comportamiento critico y honesto: indica cuando una suposicion es erronea o la informacion es incompleta, y admite desconocimiento.
- Capacidades multilingues limitadas a indonesio e ingles segun la model card.

## Casos de uso

- Asistencia de programacion en local: el modelo puede generar y explicar funciones en Python y otros lenguajes, integrarse en editores o pipelines de CI/CD mediante tool calling y ejecutarse en una GPU de 16 GB con la cuantizacion Q4_K_M.
- Analisis de documentos largos: con 256K tokens de contexto y un coste de cache KV de solo 8 GiB a plena ventana, es adecuado para resumir o consultar repositorios, informes o transcripciones extensas en una sola pasada.
- Atencion al cliente automatizada en indonesio e ingles: gestiona conversaciones multi-turno con contexto largo y respuestas estructuradas, desplegable via Ollama en infraestructura propia.
- Procesamiento de imagenes con texto: al aceptar entradas visuales, sirve para describir capturas, extraer informacion de diagramas o responder preguntas sobre imagenes dentro de un flujo conversacional.
- Agentes con herramientas: el soporte de tool calling y modo thinking permite construir agentes que consulten APIs, ejecuten comandos o encadenen pasos de razonamiento en tareas de automatizacion.
- Despliegue en hardware de consumo: al caber en 16 GB de VRAM con Q4_K_M y en CPU con aproximadamente 11 GB de RAM, es viable para prototipos, demos y entornos sin GPU de datacenter.
- Razonamiento tecnico asistido: util para depuracion, revision de supuestos y explicaciones criticas cuando la informacion de partida es incompleta.

## Benchmarks y rendimiento

Los resultados publicados corresponden a los pesos completos (no a la variante cuantizada de Ollama) y al checkpoint SFT liberado. Las filas marcadas "(mini)" son conjuntos de evaluacion internos. SWE Verified, SWE Pro, Code (mini) y Cyber (mini) son medias de 3 ejecuciones (avg@3); el resto, de 1 ejecucion (avg@1).

| Benchmark | Puntuacion |
|---|---|
| Visual Coding (mini) | 64,0 |
| General (mini) | 62,2 |
| SWE-bench Verified | 61,1 |
| Code (mini) | 51,6 |
| SWE-bench Pro | 44,6 |
| Terminal Bench 2.1 | 37,1 |
| Toolathlon-Verified | 35,2 |
| Cyber (mini) | 31,3 |
| AutomationBench v1.0.6 | 30,3 |
| OfficeQA | 19,5 |
| JobBench | 18,3 |

Las mediciones propias del modelo (Identity, Custom, Multilingual, GSM8K, MATH, AIME y Speed) figuran como "coming soon" en la model card y no estan disponibles.

## Requisitos de hardware

- VRAM minima para contexto corto (~4K): aproximadamente 8,7 GB, lo que en la practica requiere una GPU de 16 GB.
- RAM para ejecucion solo en CPU con contexto corto: aproximadamente 11 GB.
- VRAM para contexto completo de 256K: aproximadamente 17 GB, lo que en la practica requiere una GPU de 24 GB.
- Cache KV: 32 KiB por token (solo las 8 capas de atencion completa); 128 MiB a 4.096 tokens y 8 GiB a 262.144 tokens.
- GPU recomendadas: no se especifican modelos concretos; por las cifras, encajan GPU de consumo de 16-24 GB (por ejemplo, RTX 4080/4090) y GPU de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, con Q4_K_M en GPU de 16 GB o superior.
- Opciones de despliegue: Ollama (requiere v0.40.15 o superior, tag `NJIR/viwan:1.0-9b`), llama.cpp por el formato GGUF; vLLM o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento medidos de forma independiente ni de modelos comparables identificados en la informacion proporcionada, por lo que la comparativa cuantitativa figura como no disponible. A modo orientativo por categoria (modelo denso de ~9B con contexto largo y multimodal), podrian considerarse alternativas del ecosistema abierto, pero sin datos verificados de este modelo no es posible establecer una comparacion rigurosa de parametros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VIWAN 1 - 9B | 9B denso | 256K | Apache 2.0 | GGUF en Hugging Face y Ollama |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Informacion muy escasa: la model card no detalla datos de entrenamiento, composicion del dataset ni proceso de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos y robustez.
- La arquitectura figura como "planned" en la propia model card ("set by the arch rewrite when the GGUF lands"), lo que sugiere que parte de las especificaciones podrian cambiar.
- Idiomas limitados a indonesio e ingles segun el autor; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de veracidad ni de calibracion publicados.
- Los benchmarks publicados son del checkpoint SFT completo, no de la variante Q4_K_M que se distribuye, por lo que el rendimiento real de la cuantizacion puede diferir.
- Varias filas de evaluacion son conjuntos internos "(mini)", no estandares de la comunidad, lo que limita la comparabilidad.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero al no haber evaluacion de sesgos ni de seguridad, su uso en produccion requiere auditoria propia.
- El contexto de 256K exige aproximadamente 8 GiB adicionales de cache KV, lo que puede superar la VRAM de GPU de consumo en ventanas completas.

## Enlaces

- Hugging Face: https://huggingface.co/Andikaasaputraa/viwan-9b-q4-k-m
- Ollama: `NJIR/viwan:1.0-9b` (tag del modelo en el registro de Ollama)
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
