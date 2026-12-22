# mradermacher/sakthai-context-3b-merged-v2-GGUF

## Resumen

`sakthai-context-3b-merged-v2-GGUF` es la version cuantizada en formato GGUF del modelo `Nanthasit/sakthai-context-3b-merged-v2`, un modelo de 3.000 millones de parametros derivado de la familia Qwen2.5 y afinado mediante QLoRA para tareas de tool calling, function calling y uso como agente. La cuantizacion la ha realizado mradermacher, un conocido publicador de versiones GGUF de modelos open source, y se distribuye bajo licencia Apache 2.0.

El modelo esta orientado a un caso de uso muy concreto: agentes conversacionales que invocan herramientas externas y necesitan mantener el contexto sin filtrar informacion no deseada (de ahi la etiqueta "zero-leak" presente en la model card). Al estar basado en Qwen2.5, hereda la arquitectura transformer decoder-only de esa familia, aunque la model card no detalla la longitud de contexto efectiva tras el ajuste.

Su relevancia practica radica en que ofrece un modelo de 3B parametros en cuantizaciones que van de 1,4 GB (Q2_K) a 6,3 GB (f16), lo que permite desplegarlo en GPUs de consumo y en entornos con recursos limitados para pipelines de agentes y automatizacion con llamadas a funciones. El repositorio acumula 581 descargas y no tiene likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 3B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); el modelo base esta en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base `Nanthasit/sakthai-context-3b-merged-v2` parte de Qwen2.5 (arquitectura transformer decoder-only con atencion por ventana deslizante y RoPE, segun la familia Qwen2.5) y ha sido ajustado mediante QLoRA, segun las etiquetas de la model card. El proceso de "merged" indica que los adaptadores LoRA se fusionaron en los pesos base para producir un modelo unico listo para inferencia.

La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas destacan el enfoque en tool calling, function calling, comportamiento de agente y "zero-leak", pero no se documenta la metodologia concreta ni los datos utilizados para el ajuste. La cuantizacion GGUF la ha realizado mradermacher con cuantizaciones estaticas (sin imatrix ponderada en el momento de la publicacion).

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: el modelo esta afinado especificamente para invocar funciones y herramientas externas.
- Comportamiento de agente: soporte para razonamiento multi-paso orientado a tareas de agente.
- Etiqueta "zero-leak": orientado a evitar la filtracion de informacion no deseada en el contexto, aunque no se documenta el mecanismo.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking).

## Casos de uso

- Agentes de automatizacion de tareas: el modelo puede encadenar llamadas a funciones para ejecutar flujos multi-paso (consultas a APIs, actualizacion de registros) gracias a su ajuste especifico en function calling.
- Asistentes de atencion al cliente con integracion de herramientas: puede gestionar conversaciones y consultar sistemas internos (estado de pedidos, tickets) mediante tool calling en un modelo de 3B desplegable en infraestructura modesta.
- Pipelines de agentes en entornos con recursos limitados: al caber en cuantizaciones de 1,4-2,3 GB, es viable ejecutarlo en GPUs de consumo o incluso en CPU para prototipos y entornos de desarrollo.
- Automatizacion de tareas internas con control de fugas de informacion: la orientacion "zero-leak" lo hace adecuado para escenarios donde el agente no debe exponer datos sensibles del contexto en sus respuestas.
- Chatbots conversacionales en ingles: soporta conversaciones multi-turno en ingles con un coste de inferencia bajo.
- Evaluacion y prototipado de sistemas de agentes: sirve como modelo de referencia ligero para probar arquitecturas de tool calling antes de escalar a modelos mayores.
- Despliegue en edge o entornos air-gapped: el formato GGUF con llama.cpp permite ejecucion local sin dependencias de nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,4 GB; Q4_K_M ~2,0 GB; Q6_K ~2,6 GB; Q8_0 ~3,4 GB; f16 ~6,3 GB (mas overhead de contexto KV).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4/Q5 (RTX 3050, RTX 4060, GTX 1660); 8 GB o mas para Q8_0 o f16 (RTX 3060, RTX 4060 Ti, RTX 4070).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; el modelo base es compatible con transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponible (no se publican datos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v2-GGUF | 3B | no disponible | Apache 2.0 | GGUF | Afinado para tool calling y agentes |
| Qwen2.5-3B-Instruct | 3B | 32K (segun Qwen2.5) | Apache 2.0 | safetensors, GGUF | Modelo base de la familia; capacidades generales |
| Llama-3.2-3B-Instruct | 3B | 128K | Llama 3.2 Community License | safetensors, GGUF | Alternativa generalista de Meta |
| Phi-3-mini (3.8B) | 3,8B | 128K | MIT | safetensors, GGUF | Enfoque en razonamiento y codigo |

La comparativa con Qwen2.5-3B-Instruct es la mas directa, ya que sakthai deriva de esa familia; la diferencia principal es el ajuste especifico en tool calling y agentes.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen2.5, puede heredar sesgos de los datos de entrenamiento de esa familia.
- Riesgo de alucinacion: no evaluado; los modelos de 3B tienden a alucinar mas que modelos mayores en tareas complejas.
- Limitaciones de contexto o idioma: solo ingles segun la model card; la longitud de contexto efectiva no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen2.5 (tambien Apache 2.0 en la mayoria de variantes).
- Caveats para produccion: no hay benchmarks publicados que respalden el rendimiento; el recuento de parametros no esta verificado; las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun el propio publicador; no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.
- El modelo es una cuantizacion de terceros (mradermacher), no el modelo original del autor; para uso critico conviene validar contra el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/sakthai-context-3b-merged-v2-GGUF
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2
- Pagina de descargas del publicador: https://hf.tst.eu/model#sakthai-context-3b-merged-v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
