# mradermacher/mcp-dispatch-qwen3-1.7b-GGUF

## Resumen

mcp-dispatch-qwen3-1.7b-GGUF es la version cuantizada en formato GGUF del modelo mcp-dispatch-qwen3-1.7b, desarrollado originalmente por vivekparikh-ideas y publicado en cuantizaciones estaticas por mradermacher. Se trata de un ajuste fino de Qwen3-1.7B orientado especificamente a la funcion de "dispatch" dentro del protocolo MCP (Model Context Protocol), es decir, a la seleccion y enrutado de herramientas y llamadas de funcion via JSON-RPC. El modelo resuelve el problema de decidir, dado un contexto conversacional y un catalogo de herramientas disponibles, que herramienta invocar y con que parametros.

Con 1.720.574.976 parametros totales (aproximadamente 1,7 mil millones), el modelo pertenece a la categoria de modelos pequenos, lo que lo hace desplegable en hardware de consumo. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales. Esta pensado exclusivamente para ingles y su dominio de especializacion es el tool calling y function calling en el contexto del protocolo MCP.

La relevancia actual del modelo radica en la creciente adopcion del Model Context Protocol como estandar para conectar modelos de lenguaje con herramientas externas. Un modelo pequeno y especializado en dispatch permite construir agentes con latencia baja y coste reducido, delegando la seleccion de herramientas a un modelo compacto en lugar de emplear un modelo grande de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen3-1.7B, un transformer decoder-only de aproximadamente 1,7 mil millones de parametros. La arquitectura subyacente corresponde a la familia Qwen3, aunque la model card no detalla modificaciones estructurales especificas. El ajuste fino se realizo sobre el dataset vivekparikh-ideas/mcp-dispatch-public-test, orientado a tareas de dispatch de herramientas bajo el protocolo MCP.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Las etiquetas del modelo (mcp, model-context-protocol, tool-calling, function-calling, json-rpc) indican que el entrenamiento se centro en la generacion de llamadas de funcion estructuradas en JSON-RPC para la seleccion de herramientas. Esta version concreta es una cuantizacion estatica generada por mradermacher; la model card indica que las cuantizaciones ponderadas con imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Generacion de llamadas de funcion y tool calling en formato JSON-RPC.
- Dispatch de herramientas dentro del protocolo MCP: seleccion de la herramienta adecuada a partir de un catalogo disponible.
- Razonamiento de un solo paso orientado a la seleccion de acciones y parametros.
- Soporte de conversaciones multi-turno en el contexto de invocacion de herramientas.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Enrutado de herramientas en agentes MCP: el modelo recibe el catalogo de herramientas disponibles y la peticion del usuario, y devuelve la llamada JSON-RPC correcta. Su tamano reducido permite ejecutarlo como componente dedicado de dispatch con latencia minima.
- Asistentes de codigo con integracion de herramientas: se puede emplear para decidir que herramienta del entorno de desarrollo invocar (ejecutar tests, consultar repositorio, desplegar) a partir de instrucciones en lenguaje natural.
- Automatizacion de flujos de trabajo con APIs: el modelo traduce peticiones del usuario en llamadas estructuradas a endpoints REST o funciones internas, actuando como capa de interpretacion en pipelines de automatizacion.
- Agentes de atencion al cliente con backends de herramientas: gestiona la seleccion de funciones de consulta de pedidos, estado de cuenta o tickets, manteniendo el contexto de la conversacion.
- Orquestacion de microservicios via JSON-RPC: puede integrarse como router inteligente que decide que servicio invocar segun la peticion, reduciendo la necesidad de logica de enrutado manual.
- Prototipado y experimentacion con MCP: al ser un modelo pequeno y con licencia permisiva, es adecuado para desarrolladores que quieran experimentar con el protocolo en local sin infraestructura costosa.
- Despliegue en entornos con recursos limitados: su tamano permite ejecutarlo en una unica GPU de consumo o incluso en CPU con cuantizaciones bajas, habilitando agentes locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q4_K_M, 1,5 GB con Q6_K, 1,9 GB con Q8_0 y 3,5 GB con f16 (solo pesos; anadir overhead de contexto KV).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones Q4-Q8; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6GB en adelante), e incluso en CPU con cuantizaciones Q4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), TGI y servidores compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia muy baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| mcp-dispatch-qwen3-1.7b-GGUF | 1,72 B | No disponible | MCP / tool calling | Apache 2.0 | GGUF |
| Qwen3-1.7B (base) | 1,72 B | No disponible en esta ficha | Proposito general | Apache 2.0 | safetensors, GGUF |
| Modelos pequenos de tool calling (genericos) | ~1-3 B | Variable | Function calling | Variable | Variable |

La comparativa detallada con alternativas especificas de la misma categoria no esta disponible en la informacion proporcionada. El modelo se distingue del Qwen3-1.7B base por su ajuste fino especifico para dispatch MCP, a costa de perder capacidades generales de generacion.

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera del dominio de dispatch MCP y tool calling puede ser limitado en comparacion con el modelo base.
- Solo ingles: no soporta oficialmente otros idiomas, lo que restringe su uso en entornos multilingues.
- Riesgo de alucinacion en la generacion de llamadas: puede inventar nombres de herramientas o parametros no presentes en el catalogo; se recomienda validacion estricta del JSON-RPC generado.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con conversaciones o catalogos de herramientas muy extensos.
- Cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar la precision en la generacion de JSON estructurado; se recomienda Q4_K_M o superior para produccion.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribucion correspondiente.
- La model card no documenta sesgos especificos; al ser un ajuste fino sobre datos de test publicos, la calidad depende de la representatividad de ese dataset.
- No dispone de cuantizaciones ponderadas con imatrix en el momento de la publicacion, segun indica el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/mcp-dispatch-qwen3-1.7b-GGUF
- Modelo base: https://huggingface.co/vivekparikh-ideas/mcp-dispatch-qwen3-1.7b
- Dataset de entrenamiento: https://huggingface.co/datasets/vivekparikh-ideas/mcp-dispatch-public-test
- Pagina de overview del autor: https://hf.tst.eu/model#mcp-dispatch-qwen3-1.7b-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
