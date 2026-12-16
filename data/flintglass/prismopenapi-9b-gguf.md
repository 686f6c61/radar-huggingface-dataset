# flintglass/PrismOpenAPI-9B-GGUF

## Resumen

PrismOpenAPI-9B-GGUF es la version cuantizada en formato GGUF de PrismOpenAPI-9B, un modelo de generacion de texto de ~8,95 mil millones de parametros especializado en la generacion y validacion de especificaciones OpenAPI 3.1 y esquemas JSON para APIs REST. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo esta disenado para tareas de ingenieria de APIs: a partir de descripciones en lenguaje natural o de esquemas parciales, produce documentos OpenAPI 3.1 validos y coherentes. Segun la model card, alcanza un 95,40 % de All-Pass@1 en el corpus PrismOpenAPI-Hard-Corpus, con un 99,60 % de validez en OpenAPI 3.1.0, lo que supone una mejora de 29,20 puntos respecto al modelo base.

La relevancia de esta publicacion radica en que ofrece una version ejecutable localmente con llama.cpp y Ollama (cuantizacion Q4_K_M de 5,29 GB), lo que facilita su despliegue en entornos sin GPU de gran capacidad para automatizar tareas de documentacion y validacion de APIs. El idioma soportado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada, 5,29 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); el modelo base se distribuye en formato no especificado |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, etc.). Se sabe que PrismOpenAPI-9B es un modelo de generacion de texto de ~8,95 B de parametros afinado sobre un modelo base no identificado en la model card, y que la version GGUF es una conversion directa de ese modelo base mediante llama.cpp.

El ajuste se realizo sobre el dataset flintglass/PrismOpenAPI-Hard-Corpus, orientado a tareas dificiles de generacion de OpenAPI 3.1 y esquemas JSON. La model card reporta una mejora de 29,20 puntos en All-Pass@1 respecto al modelo base, lo que indica un proceso de ajuste supervisado especifico para el dominio de APIs. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de especificaciones OpenAPI 3.1 y documentos YAML/JSON asociados.
- Generacion y validacion de esquemas JSON (JSON Schema).
- Generacion de texto general en ingles, con estilo conversacional.
- Razonamiento orientado a dominio: interpretacion de requisitos de API y traduccion a contratos formales.
- Capacidad de producir salidas estructuralmente validas (99,60 % de validez OpenAPI 3.1.0 segun la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion automatica de documentacion de APIs: a partir de una descripcion funcional en ingles, el modelo produce un documento OpenAPI 3.1 completo con paths, operaciones y esquemas, reduciendo el trabajo manual de documentacion.
- Validacion y correccion de contratos existentes: dado un OpenAPI con errores de esquema o referencias rotas, el modelo puede reescribirlo para cumplir la especificacion 3.1.0, aprovechando su 99,60 % de validez reportada.
- Integracion en pipelines de CI/CD: el GGUF Q4_K_M de 5,29 GB puede ejecutarse con llama.cpp u Ollama en runners con CPU o GPU modesta para validar que los cambios en el codigo de una API mantienen la coherencia del contrato OpenAPI.
- Asistentes para desarrolladores backend: integrado en un IDE o chatbot interno, el modelo ayuda a disenar endpoints REST y esquemas JSON a partir de requisitos en lenguaje natural.
- Generacion de clientes y mocks: a partir de un esquema OpenAPI generado o existente, el modelo puede producir ejemplos de payloads y respuestas JSON coherentes con el contrato, utiles para pruebas y simulaciones.
- Migracion de especificaciones: conversion de descripciones Swagger 2.0 o OpenAPI 3.0 a OpenAPI 3.1, tarea en la que el ajuste especifico al dominio reduce errores estructurales.
- Documentacion de microservicios: generacion masiva de fichas OpenAPI para un conjunto de servicios REST en un monorepo, con salidas en ingles listas para publicar en un portal de desarrolladores.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card, evaluados sobre flintglass/PrismOpenAPI-Hard-Corpus:

| Metrica | Resultado |
|---|---|
| All-Pass@1 | 95,40 % (+29,20 pts vs. base) |
| Valid 3.1.0 | 99,60 % |
| 3.1 Clean | 99,60 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con la cuantizacion Q4_K_M (5,29 GB de pesos), se necesitan aproximadamente 6-7 GB de VRAM o memoria unificada para cargar el modelo y mantener un contexto moderado.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) puede ejecutar la cuantizacion Q4_K_M con comodidad. En entornos de servidor, A100, H100 o L40S permiten mayor throughput y contextos mas largos.
- Cabe en GPU de consumo: si, en GPUs consumer con 8 GB o mas de VRAM; tambien es viable en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp y Ollama (soporte nativo del formato GGUF); tambien es posible servir el modelo base con vLLM o TGI si se dispone de los pesos en safetensors, aunque no se detalla en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| PrismOpenAPI-9B-GGUF | ~8,95 B | no disponible | Apache-2.0 | GGUF | OpenAPI 3.1 / JSON Schema |
| Alternativas generalistas de ~7-9 B | ~7-9 B | variable | variable | safetensors / GGUF | Proposito general |
| Modelos especializados en codigo de ~7-9 B | ~7-9 B | variable | variable | safetensors / GGUF | Codigo general |

No se identifican en la informacion disponible modelos comparables especificamente ajustados para OpenAPI 3.1; la comparativa cuantitativa queda por tanto no disponible.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta ingles; las descripciones de API en castellano u otros idiomas pueden degradar la calidad de las salidas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un ajuste sobre un corpus especifico de OpenAPI, puede sobrerrepresentar patrones de ese dataset.
- Riesgo de alucinacion: aunque la validez estructural reportada es alta (99,60 %), el contenido semantico de los endpoints y esquemas generados debe revisarse; el modelo puede inventar campos o rutas no solicitadas.
- Longitud de contexto: no disponible; esto limita la generacion de especificaciones OpenAPI muy extensas en una sola pasada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales conocidas.
- Caveats para produccion: la model card no documenta el modelo base ni la arquitectura, lo que dificulta evaluar riesgos de seguridad o sesgo heredados; el repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- La unica cuantizacion publicada es Q4_K_M; no hay versiones de mayor precision (Q8, F16) en el repositorio, lo que puede afectar a tareas que requieran maxima fidelidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismOpenAPI-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismOpenAPI-9B
- Dataset de evaluacion y entrenamiento: https://huggingface.co/datasets/flintglass/PrismOpenAPI-Hard-Corpus
- Ejecucion con Ollama: `ollama run hf.co/flintglass/PrismOpenAPI-9B-GGUF:Q4_K_M`
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
