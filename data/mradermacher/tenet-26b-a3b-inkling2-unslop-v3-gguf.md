# mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-GGUF

## Resumen

Tenet-26B-A3B-Inkling2-Unslop-v3-GGUF es la distribucion en formato GGUF del modelo Tenet-26B-A3B-Inkling2-Unslop-v3, desarrollado por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un modelo de lenguaje de gran tamano con 26.070.385.152 parametros totales y una arquitectura de mezcla de expertos (MoE) con aproximadamente 3.000 millones de parametros activos, segun indica la nomenclatura A3B. El modelo esta afinado para uso agentico, tool calling y generacion de codigo, con un enfasis declarado en conversacion y casos de uso de tipo "uncensored" y "abliterated".

La relevancia de esta ficha radica en que el repositorio proporciona unicamente los pesos cuantizados en GGUF y un conjunto de metadatos, sin una model card tecnica detallada del autor original. La informacion disponible sobre arquitectura interna, datos de entrenamiento, longitud de contexto y benchmarks es muy limitada, por lo que muchos campos se marcan como no disponibles. El modelo declara soporte para ingles, chino y ruso, licencia Apache 2.0 y compatibilidad con transformers, vLLM y endpoints compatibles.

El paquete incluye cuantizaciones estaticas desde Q2_K hasta Q8_0, ademas de un suplemento multimodal mmproj en Q8_0 y f16, lo que sugiere capacidades de vision, aunque no se detalla su alcance. El repo ocupa 190,5 GB e incluye pesos en safetensors ademas de los GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun nomenclatura A3B; detalles internos no disponibles |
| Parametros totales | 26.070.385.152 |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3, con 26.070 millones de parametros totales y una designacion A3B que sugiere una arquitectura MoE con aproximadamente 3.000 millones de parametros activos por token. No se dispone de detalles sobre el numero de expertos, la dimension oculta, el numero de capas ni el mecanismo de atencion empleado. Los tags del repositorio mencionan "fp8", "vllm" y "basalt", pero no se documenta su significado tecnico concreto.

En cuanto al entrenamiento, los tags y metadatos hacen referencia a GRPO (Group Relative Policy Optimization) y a tres datasets del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Esto sugiere un proceso de ajuste con refuerzo y datos orientados a contraste, evaluacion tipo arena y tareas SQL de tipo incidente, aunque no se especifica el volumen de tokens, la composicion del dataset ni si hubo RLHF/DPO adicional. Los terminos "unslop", "abliterated" y "uncensored" indican un ajuste orientado a reducir rechazos y filtros de seguridad, sin que se detallen las tecnicas exactas empleadas.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento agentico y multi-step reasoning, segun los tags "agentic" y "tool-use".
- Soporte de tool calling / function calling, con compatibilidad declarada con endpoints.
- Generacion de codigo y tareas de programacion, segun el tag "coding".
- Capacidades multimodales, evidenciadas por los ficheros mmproj Q8_0 y f16, aunque no se detalla el tipo de modalidad (vision u otra).
- Modo "uncensored" y "abliterated", orientado a reducir negativas y filtros de seguridad.
- Ajuste con GRPO y datos de tipo SQL/incidente, lo que sugiere capacidad para tareas de bases de datos y analisis de incidentes.
- Compatibilidad con vLLM y transformers para despliegue.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino y ruso, con soporte de tool calling para consultar sistemas internos; su naturaleza "uncensored" requiere supervision adicional en entornos de produccion.
- Generacion de codigo en produccion: el tag "coding" y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para sugerencias de parches, generacion de tests o revision de codigo, con validacion humana obligatoria.
- Agentes autonomos con multi-step reasoning: la orientacion agentica y el soporte de function calling lo hacen adecuado para orquestar tareas que requieren varias llamadas a herramientas, como busqueda, calculo y escritura de ficheros.
- Analisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste especifico para diagnosticar incidentes y generar consultas SQL, util en equipos de SRE y data engineering.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_S (16,2 GB) y Q4_K_M (17,6 GB) permiten ejecucion en GPUs consumer de 24 GB, como la RTX 4090, mediante llama.cpp u Ollama.
- Evaluacion comparativa de modelos "unslop": el dataset Tenet-Unslop-Arena-Bench sugiere su uso en pruebas de arena para comparar respuestas y medir la reduccion de rechazos.
- Procesamiento multilingue en ingles, chino y ruso: util para equipos que necesitan un unico modelo para triage de tickets o resumenes en esos tres idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB (Q2_K), 14,9 GB (IQ4_XS), 16,2-17,6 GB (Q4_K_S/Q4_K_M), 20 GB (Q5_K_M), 23,6 GB (Q6_K) y 27,9 GB (Q8_0), sin contar el suplemento mmproj (0,4-0,7 GB adicionales).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40/80 GB o H100 para Q8_0 y despliegues con contexto largo; GPUs de 16 GB pueden ejecutar Q3_K_M o IQ4_XS con margen limitado.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) con Q4_K_M o Q5_K_M; en RTX 4080 (16 GB) solo con cuantizaciones Q3 o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (segun tags), transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-26B-A3B-Inkling2-Unslop-v3 | 26.070 M | ~3.000 M (A3B) | no disponible | Apache 2.0 | GGUF y safetensors en HF |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con modelos concretos de la misma categoria sin inventar datos.

## Limitaciones y advertencias

- La model card del autor original no esta incluida; la informacion tecnica es escasa y muchos campos quedan sin confirmar.
- El ajuste "abliterated" y "uncensored" implica una reduccion deliberada de filtros de seguridad, lo que aumenta el riesgo de generar contenido inapropiado, peligroso o sesgado en produccion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Longitud de contexto no documentada, lo que impide planificar cargas con ventanas largas.
- Soporte de idiomas limitado a ingles, chino y ruso; el castellano no esta declarado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni documentacion sobre procedencia de datos de entrenamiento.
- El suplemento multimodal mmproj sugiere vision, pero no se especifica que tareas cubre ni su calidad.
- El repo de 190,5 GB incluye multiples cuantizaciones; conviene descargar solo el fichero necesario.
- No hay informacion sobre sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-26B-A3B-Inkling2-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
