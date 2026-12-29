# mradermacher/Sara-1.5-4B-it-i1-GGUF

## Resumen

Sara-1.5-4B-it-i1-GGUF es la version cuantizada en formato GGUF del modelo Nadhari/Sara-1.5-4B-it, un modelo de lenguaje de 4B de parametros orientado al ambito sanitario y clinico. La cuantizacion la ha realizado mradermacher, un autor conocido en el ecosistema de llama.cpp por generar cuantizaciones imatrix (i1) de modelos populares. El modelo base esta especializado en tool calling para el dominio de la salud, con soporte explicito para FHIR, EHR y agentes clinicos, y fue entrenado sobre el dataset Nadhari/MedToolCalling.

La relevancia de esta ficha radica en que permite ejecutar un modelo especializado en tareas clinicas y de integracion con sistemas de historia clinica electronica en hardware de consumo, gracias a la compresion a formatos GGUF de entre 1,2 GB (IQ1_S) y 3,3 GB (Q6_K). El modelo base tiene 3.880.263.168 parametros (aproximadamente 3,9B), lo que lo situa en la categoria de modelos pequenos capaces de correr en GPUs consumer o incluso en CPU con cuantizaciones agresivas.

El repo tiene un tamano total de 48,6 GB porque incluye todo el catalogo de cuantizaciones disponibles, desde IQ1_S hasta Q6_K, ademas del fichero imatrix. La licencia es "mitnc-1.0-with-upstream-terms", que hereda condiciones del modelo base; conviene revisar los terminos de uso antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta) |
| Parametros totales | 3.880.263.168 (~3,9B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas variantes i1 con imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | mitnc-1.0-with-upstream-terms |
| Formato de pesos | GGUF (cuantizaciones), transformers para el modelo base |
| Modelo base | Nadhari/Sara-1.5-4B-it |
| Dataset de entrenamiento | Nadhari/MedToolCalling |
| Tamano del repo | 48,6 GB (incluye todo el catalogo de cuants) |
| Descargas | 289 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un transformer de aproximadamente 3,9B de parametros. El modelo esta especializado en el dominio sanitario y fue entrenado sobre el dataset Nadhari/MedToolCalling, orientado a tool calling en contextos clinicos. Los tags de la model card indican soporte para FHIR (Fast Healthcare Interoperability Resources), EHR (Electronic Health Records) y agentes clinicos, lo que sugiere que el entrenamiento incluyo datos de llamadas a herramientas y funciones relacionadas con sistemas de informacion sanitaria.

La model card hace referencia a que "this is a vision model", aunque no se aportan detalles sobre la arquitectura de vision ni sobre los ficheros mmproj, que segun la nota estarian en el repositorio estatico (mradermacher/Sara-1.5-4B-it-GGUF). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con foco en el dominio sanitario.
- Tool calling y function calling orientado a sistemas clinicos: FHIR, EHR y agentes sanitarios.
- Soporte para agentes y razonamiento multi-paso en contextos de atencion sanitaria.
- Capacidad de vision mencionada en la model card (los ficheros mmproj estan en el repo estatico, no en este repo i1).
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se documentan capacidades especificas de codigo, matematicas avanzadas ni thinking mode.

## Casos de uso

- Integracion con FHIR: el modelo puede generar llamadas estructuradas a APIs FHIR para consultar recursos como Patient, Observation o Encounter, lo que facilita la construccion de agentes que interactuan con servidores FHIR en entornos de desarrollo y pruebas.
- Asistentes de historia clinica electronica (EHR): sirve como motor conversacional para asistentes que consultan, resumen o crean registros clinicos mediante tool calling, aprovechando su entrenamiento sobre MedToolCalling.
- Triage y clasificacion de consultas clinicas: en un pipeline de atencion al paciente, el modelo puede interpretar la consulta inicial y decidir que herramienta o sistema invocar para obtener informacion adicional del paciente.
- Automatizacion de flujos administrativos sanitarios: extraccion de campos de formularios y generacion de llamadas a sistemas de gestion de citas o registros, con la ventaja de ejecutarse en hardware modesto.
- Prototipado de agentes clinicos en local: investigadores que necesiten experimentar con agentes sanitarios pueden desplegar las cuantizaciones Q4_K_M o Q5_K_M en una GPU consumer o en CPU, sin depender de APIs externas.
- Evaluacion de calidad de integrantes de modelos medical: las cuantizaciones permiten comparar el impacto de la compresion en tareas de tool calling clinico, usando el fichero imatrix incluido.
- Despliegue en entornos con restricciones de privacidad: al ser un modelo local en GGUF, puede ejecutarse en infraestructura propia sin enviar datos de pacientes a servicios en la nube, siempre que se cumplan los terminos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente entre 1,2 GB (IQ1_S) y 3,3 GB (Q6_K) solo para los pesos del modelo, mas la memoria adicional para el contexto KV. Las cuantizaciones mas recomendadas (Q4_K_M, 2,6 GB; Q5_K_M, 2,9 GB) requieren alrededor de 3 a 4 GB de VRAM para contextos moderados.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4 y Q5 (RTX 3050, RTX 3060, RTX 4060, GTX 1660 6GB, etc.). Para Q6_K, se recomienda 6 GB o mas. Para despliegue en produccion con mayor concurrencia, GPUs como A10G, L4 o A100 son adecuadas pero sobredimensionadas para un modelo de 3,9B.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas. Las cuantizaciones IQ1/IQ2 caben incluso en GPUs de 2 GB o en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. La libreria indicada es transformers, aunque el formato GGUF es el predominante en este repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependeran de la cuantizacion, la GPU y la longitud de contexto.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria dentro de la documentacion proporcionada. Como referencia estructural, el modelo comparte tamano (~3,9B) con otros modelos pequenos de la familia Llama y Qwen, pero no hay datos de rendimiento que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sara-1.5-4B-it (GGUF i1) | ~3,9B | no disponible | mitnc-1.0-with-upstream-terms | Hugging Face | Especializado en dominio sanitario y tool calling |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al ser un modelo entrenado exclusivamente en ingles (segun metadatos) y sobre un dataset sanitario concreto, su comportamiento fuera de ese dominio puede ser limitado.
- Riesgo de alucinacion: como cualquier LLM de 3,9B, existe riesgo de generacion de informacion clinica incorrecta o de llamadas a herramientas mal formadas. No debe usarse como sustituto de juicio clinico profesional.
- Limitaciones de idioma: soporta unicamente ingles segun los metadatos. No se garantiza un rendimiento adecuado en castellano.
- Restricciones de licencia: la licencia "mitnc-1.0-with-upstream-terms" hereda condiciones del modelo base Nadhari/Sara-1.5-4B-it; es imprescindible revisar el fichero LICENSE del modelo base para conocer las restricciones exactas de uso comercial. La etiqueta "license: other" en el Hub indica que no es una licencia estandar.
- Caveat para produccion: el repo contiene 48,6 GB de cuantizaciones, por lo que conviene descargar solo la variante necesaria. Las cuantizaciones por debajo de Q4 pueden degradar significativamente la calidad en tool calling, tarea sensible a errores de formato.
- Vision: aunque la model card menciona que es un modelo de vision, los ficheros mmproj estan en el repositorio estatico (Sara-1.5-4B-it-GGUF) y no en este repo i1, por lo que para uso multimodal habria que descargarlos por separado.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1 GGUF): https://huggingface.co/mradermacher/Sara-1.5-4B-it-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Sara-1.5-4B-it-GGUF
- Modelo base: https://huggingface.co/Nadhari/Sara-1.5-4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/Nadhari/MedToolCalling
- Pagina de resumen del modelo: https://hf.tst.eu/model#Sara-1.5-4B-it-i1-GGUF
- FAQ de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF de TheBloke (referenciada): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH (empresa del autor de las cuantizaciones): https://www.nethype.de/
