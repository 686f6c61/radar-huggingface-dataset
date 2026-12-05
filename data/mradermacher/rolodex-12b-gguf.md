# mradermacher/Rolodex-12B-GGUF

## Resumen

Rolodex-12B es un modelo de lenguaje de 12.000 millones de parametros (según la nomenclatura del autor) desarrollado por polygramme y especializado en busqueda agentica, recuperacion de informacion, memoria y uso de herramientas. La version aqui documentada es una cuantizacion GGUF publicada por mradermacher, que facilita su ejecucion en entornos con recursos limitados mediante llama.cpp y derivados. El modelo base se distribuye con licencia MIT, lo que permite uso comercial sin restricciones adicionales.

La relevancia de este modelo radica en su enfoque: en lugar de competir en conocimiento general, se orienta a tareas de agentes que necesitan consultar fuentes externas, mantener memoria entre pasos y encadenar llamadas a herramientas. Los tags de la model card (agentic-search, retrieval, memory, tool-use, lora, glm) indican que deriva de la familia GLM y que incorpora adaptadores LoRA sobre el modelo base. El idioma declarado es unicamente el ingles.

La ficha tecnica disponible es escasa: no se publican detalles sobre arquitectura interna, longitud de contexto, composicion del dataset de entrenamiento ni resultados de benchmarks. El repositorio GGUF ocupa 792,3 GB e incluye once variantes de cuantizacion, desde Q2_K (45,1 GB) hasta Q8_0 (117,6 GB, dividido en tres partes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de la familia GLM, con adaptadores LoRA) |
| Parametros totales | 110.468.824.832 (dato de safetensors; el nombre comercial indica 12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (tambien disponibles variantes imatrix en el repo i1) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (el modelo base en safetensors/transformers) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Los metadatos indican que se trata de un modelo de la familia GLM con adaptadores LoRA (tags "lora" y "glm"), orientado a tareas de busqueda agentica, recuperacion y memoria. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO.

La unica innovacion tecnica documentada en esta ficha es el proceso de cuantizacion de mradermacher, que genera variantes estaticas (Q2_K a Q8_0) y variantes con imatrix (repositorio i1-GGUF), estas ultimas con mejor relacion calidad/tamano segun el autor. No hay informacion sobre decodificacion especulativa, atencion lineal u otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto conversacional en ingles.
- Busqueda agentica: el modelo esta disenado para formular consultas, interpretar resultados de recuperacion e integrarlos en la respuesta.
- Uso de herramientas (tool calling / function calling), segun los tags de la model card.
- Memoria entre pasos: capacidad declarada de mantener estado a lo largo de interacciones multi-turno y flujos de agente.
- Recuperacion aumentada (RAG): orientado a integrarse en pipelines de retrieval.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Agente de busqueda documental: el modelo puede recibir una pregunta, generar consultas contra un indice vectorial o motor de busqueda, y sintetizar los fragmentos recuperados en una respuesta coherente. Su orientacion a retrieval lo hace adecuado para asistentes internos sobre documentacion corporativa.
- Automatizacion de atencion al cliente con acceso a base de conocimiento: integrado en un pipeline RAG, consulta articulos y responde en ingles; la licencia MIT permite desplegarlo en produccion sin negociacion adicional.
- Orquestacion de herramientas en flujos de trabajo: al soportar tool calling, puede encadenar llamadas a APIs (calendario, CRM, tickets) dentro de un agente multi-paso.
- Investigacion asistida: busqueda iterativa en fuentes web o academicas, con memoria de los hallazgos previos para refinar consultas sucesivas.
- Extraccion y verificacion de datos: dado un conjunto de documentos recuperados, el modelo sintetiza y contrasta informacion, util en tareas de due diligence o auditoria documental.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (73,0 GB) y Q5_K_M (83,5 GB) permiten ejecucion local en estaciones con suficiente RAM o VRAM, util para prototipado de agentes sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente el tamano del archivo de cuantizacion mas un margen para el contexto. Q2_K requiere unos 45 GB, Q4_K_M unos 73 GB y Q8_0 unos 118 GB.
- GPU recomendadas: para Q4_K_M se necesita al menos una GPU con 80 GB (A100 80GB, H100) o reparto entre varias GPU; para Q2_K, dos GPU de 24 GB (RTX 3090/4090) mediante offload parcial a RAM.
- GPU de consumo: una RTX 4090 (24 GB) no puede alojar el modelo completo en ninguna cuantizacion; es posible con offload a RAM del sistema, con latencia notablemente mayor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput: no disponibles. El rendimiento dependera en gran medida del ancho de banda de memoria y del grado de offload CPU/GPU.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas directamente comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos orientados a agentes y tool calling de tamano similar, pero sin cifras de benchmark la comparacion seria especulativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Rolodex-12B (GGUF) | 110.468.824.832 (safetensors) | no disponible | MIT | GGUF, safetensors | Especializado en agentic-search y memoria |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | Sin datos de benchmark publicados en esta ficha |

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no es adecuado para produccion en castellano sin evaluacion previa.
- No se publican benchmarks, por lo que el rendimiento real en tareas de agente, retrieval o tool calling no esta verificado de forma independiente.
- El modelo es un fine-tuning con LoRA sobre un base GLM; puede heredar sesgos y limitaciones del modelo original, no documentadas aqui.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de recuperacion donde puede mezclar informacion de fuentes con conocimiento parametrico.
- El numero de parametros declarado en safetensors (110.468.824.832) no coincide con la nomenclatura "12B" del nombre; conviene verificar el modelo base antes de planificar el despliegue.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion recae en el integrador.
- El repositorio GGUF ocupa 792,3 GB en total; descargar solo la cuantizacion necesaria para evitar consumo innecesario de almacenamiento.
- No hay informacion sobre la longitud de contexto real, lo que impide garantizar el comportamiento en conversaciones o documentos largos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Rolodex-12B-GGUF
- Modelo base: https://huggingface.co/polygramme/Rolodex-12B
- Variantes imatrix: https://huggingface.co/mradermacher/Rolodex-12B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Rolodex-12B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
