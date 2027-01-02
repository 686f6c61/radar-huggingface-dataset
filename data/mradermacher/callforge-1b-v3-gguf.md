# mradermacher/CallForge-1B-v3-GGUF

## Resumen

CallForge-1B-v3-GGUF es la version cuantizada en formato GGUF del modelo CallForge-1B-v3, publicado por el usuario mradermacher a partir del modelo base solomoniw/CallForge-1B-v3. Se trata de un modelo de 1B de parametros orientado especificamente a tool calling y function calling, con soporte declarado de contexto largo y entrenado (o adaptado mediante LoRA) sobre el dataset Team-ACE/ToolACE.

El modelo esta pensado para escenarios donde un LLM pequeno debe decidir que funcion invocar, generar los argumentos correctos en JSON y encadenar llamadas dentro de flujos de agentes, todo ello con un coste computacional minimo. Su relevancia actual radica en que permite desplegar capacidades de function calling en entornos con recursos muy limitados (CPU, GPUs de gama baja, edge) y con licencia Apache 2.0, sin depender de APIs externas.

La ficha se centra en la version GGUF distribuida por mradermacher, que incluye 12 variantes de cuantizacion desde Q2_K (0,6 GB) hasta f16 (2,3 GB), lo que facilita su ejecucion con llama.cpp, Ollama y otros runtimes compatibles con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | Aproximadamente 1B (segun el nombre del modelo; no verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (la model card incluye la etiqueta "long-context", sin cifra concreta) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, normalizacion o tokenizador). Los metadatos indican que el modelo base es solomoniw/CallForge-1B-v3 y que la version distribuida por mradermacher es una conversion a GGUF de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1), sin cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicacion.

El entrenamiento o ajuste se asocia al dataset Team-ACE/ToolACE, un conjunto de datos orientado a tool calling, y la model card incluye la etiqueta "lora", lo que sugiere que el modelo se obtuvo mediante adaptacion LoRA sobre una base de 1B. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de funciones y generacion de argumentos estructurados.
- Soporte declarado de contexto largo (etiqueta "long-context", sin cifra de tokens).
- Integracion con flujos de agentes y razonamiento multi-paso orientado al uso de herramientas.
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede decidir que herramienta invocar (consulta de pedidos, gestion de devoluciones) con una ventana de contexto declarada como larga; su tamano de 1B permite ejecutarlo en servidores modestos.
- Orquestacion de agentes en local: en pipelines de agentes donde cada paso requiere elegir una funcion y construir su JSON, las cuantizaciones Q4_K_M (0,8 GB) ofrecen un equilibrio entre calidad y velocidad para ejecucion en CPU o GPU de gama baja.
- Automatizacion de tareas internas: integracion via function calling con APIs internas (calendario, correo, bases de datos) en entornos con requisitos de privacidad, al no depender de servicios externos.
- Prototipado rapido de asistentes con herramientas: gracias a que el repo incluye 12 cuantizaciones, un desarrollador puede probar desde Q2_K (0,6 GB) para entornos muy restringidos hasta Q8_0 (1,3 GB) para maxima calidad.
- Enrutamiento de consultas en sistemas RAG: el modelo puede seleccionar la herramienta de recuperacion adecuada o generar la consulta estructurada antes de invocar un buscador vectorial.
- Evaluacion de modelos de tool calling en investigacion: como referencia pequena y de licencia Apache 2.0, es util para comparar estrategias de prompting de herramientas o para servir de baseline en experimentos de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,8 GB en cuantizaciones Q2_K a Q4_K_M; 0,9-1,0 GB en Q5 y Q6; 1,3 GB en Q8_0; 2,3 GB en f16 (tamano de archivo como referencia; el consumo real depende del runtime y del contexto).
- GPU recomendadas: cualquier GPU consumer con 2-4 GB de VRAM es suficiente para las cuantizaciones habituales (por ejemplo, GTX 1650, RTX 3050, RTX 3060); en GPUs de datacenter como A100 o H100 el modelo quedaria infrautilizado.
- Cabe en GPU consumer: si, con holgura en tarjetas de 4 GB o mas; tambien puede ejecutarse en CPU dado su tamano.
- Opciones de despliegue: llama.cpp, Ollama, y otros runtimes compatibles con GGUF; el modelo base (solomoniw/CallForge-1B-v3) es utilizable con la libreria transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Las cuantizaciones Q4_K_S y Q4_K_M estan marcadas por el autor como "fast, recommended".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CallForge-1B-v3-GGUF | ~1B | No disponible ("long-context") | Tool/function calling | Apache 2.0 | GGUF en HF (mradermacher) y base en HF (solomoniw) |
| Alternativas de ~1B especializadas en tool calling | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables concretos en la documentacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo esta etiquetado unicamente para ingles; el rendimiento en castellano no esta garantizado.
- Contexto: aunque se etiqueta como "long-context", no se publica la longitud exacta de la ventana, por lo que no se debe asumir un valor concreto en produccion.
- Riesgo de alucinacion en llamadas a herramientas: como todo modelo pequeno de function calling, puede generar nombres de funciones o argumentos invalidos; se recomienda validar el esquema JSON en el cliente.
- Cuantizaciones agresivas: las variantes Q2_K y Q3 pueden degradar notablemente la precision en la generacion de argumentos; el propio autor marca Q3_K_M como "lower quality".
- Cuantizaciones ponderadas/imatrix no disponibles segun la model card.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (solomoniw/CallForge-1B-v3) y del dataset ToolACE para obligaciones adicionales.
- El recuento de parametros de 1B procede del nombre del modelo y no esta verificado en la informacion disponible.
- No se ofrecen datos de benchmarks, latencia ni throughput, por lo que cualquier decision de produccion deberia acompanarse de una evaluacion propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CallForge-1B-v3-GGUF
- Modelo base: https://huggingface.co/solomoniw/CallForge-1B-v3
- Dataset: https://huggingface.co/datasets/Team-ACE/ToolACE
- Pagina de descargas del autor: https://hf.tst.eu/model#CallForge-1B-v3-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
