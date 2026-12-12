# greg-gajda/o11y-1-flash-GGUF

## Resumen

o11y-1-flash en formato GGUF es la versión cuantizada del modelo `grafanalabs/o11y-1-flash`, un fine-tune de 27 000 millones de parámetros sobre `Qwen/Qwen3.8-27B` desarrollado por Grafana Labs y orientado especificamente a agentes de observabilidad. El modelo está diseñado para crear y modificar dashboards de Grafana, escribir consultas (PromQL, LogQL, etc.), investigar incidentes y analizar telemetria mediante llamadas a herramientas, por ejemplo a traves del servidor MCP de Grafana. Esta ficha cubre la cuantizacion no oficial publicada por greg-gajda, que ofrece los formatos Q5_K_M y Q6_K generados con llama.cpp e importance matrix.

La relevancia de esta publicacion es doble: por un lado, pone al alcance de equipos con hardware modesto un modelo especializado de 27B en observabilidad, un nicho tradicionalmente cubierto por asistentes propietarios; por otro, lo hace en formato GGUF compatible con llama.cpp, Ollama y otros runners ligeros, manteniendo el soporte de tool calling mediante la plantilla Jinja embebida. El modelo base conserva el modo de razonamiento de Qwen3.8 y una ventana de contexto de hasta 262 144 tokens, lo que permite manejar trazas largas, logs extensos y conversaciones multi-turno con telemetria.

Es importante señalar que esta cuantizacion es solo de texto: el modelo original es vision-language, pero los GGUF publicados no incluyen el proyector de visión (`mmproj`), por lo que las capacidades multimodales no están disponibles en estos ficheros. La licencia es Apache 2.0, igual que el modelo original, y la cuantizacion no está afiliada ni respaldada por Grafana Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), con modo de razonamiento |
| Parametros totales | 27 000 millones (27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 262 144 tokens |
| Tipos de cuantizacion | Q5_K_M (19,6 GB), Q6_K (22,4 GB); importance matrix de 23 MB |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados del modelo base Qwen3.8) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de `Qwen/Qwen3.8-27B`, un transformer denso de 27B parámetros con modo de razonamiento (thinking mode) activado por defecto y ventana de contexto de hasta 262 144 tokens. Grafana Labs lo ha especializado para tareas de observabilidad: generacion y modificacion de dashboards, escritura de consultas, investigacion de incidentes y analisis de telemetria mediante tool calling, con integracion prevista con el servidor MCP de Grafana. No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; para ello debe consultarse la model card original de `grafanalabs/o11y-1-flash`.

La cuantizacion de greg-gajda se ha realizado con llama.cpp (version 1.1.1-dev, build 13011, commit `8ebee8b13`, compilado con GNU 15.2.0 para Linux x86_64). El proceso parte de los safetensors originales convertidos a GGUF BF16 con `convert_hf_to_gguf.py`, calcula una importance matrix con `llama-imatrix` usando el fichero de calibracion `Qwen3.8-27B-calibration-v6.txt` de bartowski (configuracion por defecto) y genera los cuantizados con `llama-quantize --imatrix`. La plantilla de chat Jinja queda embebida en el GGUF, lo que habilita el tool calling en llama.cpp con el flag `--jinja`.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) activado por defecto.
- Creacion y modificacion de dashboards de Grafana mediante llamadas a herramientas.
- Escritura de consultas de observabilidad (PromQL, LogQL y similares) a partir de lenguaje natural.
- Investigacion de incidentes y correlacion de senales de telemetria.
- Tool calling / function calling compatible con el servidor MCP de Grafana y con la plantilla Jinja embebida.
- Razonamiento agentico multi-turno con contexto largo (hasta 262 144 tokens) para trazas, logs y conversaciones extensas.
- Capacidades multilingues: no detalladas en la informacion disponible; se heredan del modelo base Qwen3.8.
- Vision: el modelo original es vision-language, pero esta cuantizacion GGUF es solo texto (no incluye `mmproj`).

## Casos de uso

- Asistente de guardia para operaciones (on-call): el modelo puede recibir contexto de alertas, logs y metricas en una ventana de hasta 262 144 tokens y proponer hipotesis de causa raiz, reduciendo el tiempo medio de diagnostico en incidentes.
- Generacion asistida de dashboards: a partir de una descripcion en lenguaje natural ("panel de latencia p99 por servicio con desglose por region"), el modelo emite las llamadas necesarias para crear o modificar paneles en Grafana via MCP.
- Autoria de consultas PromQL/LogQL: util para equipos que no dominan la sintaxis, ya que traduce preguntas operativas en consultas ejecutables y explicables.
- Analisis de telemetria en pipelines de post-mortem: el modelo puede resumir trazas y logs largos y extraer patrones relevantes para la revision posterior al incidente.
- Integracion en chatbots internos de plataforma: desplegado con llama.cpp u Ollama, sirve como backend de un asistente de observabilidad para equipos de SRE y platform engineering.
- Automatizacion de tareas de mantenimiento de alertas: el modelo puede proponer cambios en reglas de alerting, siempre que la escritura se valide y autorice fuera del modelo con una cuenta de servicio de alcance minimo.
- Formacion y onboarding: como tutor interactivo que explica consultas y dashboards existentes a nuevos miembros del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta cuantizacion. La model card indica explicitamente que los cuantizados no se han evaluado por separado y que los resultados del modelo original corresponden a la version BF16. Para cifras de referencia debe consultarse la model card de `grafanalabs/o11y-1-flash`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB para Q5_K_M y 23 GB para Q6_K, mas overhead de contexto KV; con `-c 32768` el consumo adicional de KV cache puede ser significativo y conviene ajustarlo al presupuesto de memoria.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegues con contexto largo; RTX 4090 (24 GB) puede alojar Q5_K_M con contexto moderado.
- GPU de consumo: Q5_K_M (19,6 GB) es viable en RTX 4090 de 24 GB; Q6_K (22,4 GB) queda muy ajustado y deja poco margen para KV cache. En GPUs de 16 GB o menos no cabe en VRAM y requeriria offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y cualquier runner compatible con GGUF; el flag `--jinja` es necesario para tool calling.
- Parametros de muestreo recomendados por el autor: `--temp 1.0 --top-p 0.95 --top-k 20`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| o11y-1-flash (GGUF, esta ficha) | 27B | 262 144 | Observabilidad y agentes Grafana | Apache 2.0 | GGUF |
| Qwen3.8-27B (base) | 27B | 262 144 | Proposito general, vision-language | No disponible en la informacion | Safetensors |
| Modelos de observabilidad propietarios | No disponible | No disponible | Asistentes de monitorizacion | Propietaria | API |

La comparacion con alternativas especializadas en observabilidad es limitada porque no se dispone de datos publicos de benchmarks ni de especificaciones comparables en la informacion proporcionada. Frente al modelo base Qwen3.8-27B, o11y-1-flash anade especializacion en Grafana y tool calling para MCP, pero esta cuantizacion pierde la capacidad de vision.

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta afiliada ni respaldada por Grafana Labs; para produccion conviene evaluar tambien el modelo original en BF16.
- Solo texto: no incluye proyector de vision (`mmproj`), por lo que las capacidades multimodales del modelo original no estan disponibles.
- Riesgo de alucinacion: puede generar consultas incorrectas, malinterpretar telemetria o extraer conclusiones no respaldadas por los datos.
- Acciones en produccion: cualquier escritura en dashboards, cambios de alerting o actualizaciones de incidentes deben validarse y autorizarse fuera del modelo, idealmente con un token de cuenta de servicio de alcance minimo.
- Perdida de precision por cuantizacion: los cuantizados Q5_K_M y Q6_K no se han evaluado por separado; la degradacion respecto a BF16 no esta cuantificada.
- Contexto largo: aunque el modelo soporta 262 144 tokens, en la practica el limite lo impone la memoria disponible para KV cache.
- Idiomas: no se detalla la cobertura linguistica en la informacion disponible; se hereda del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribucion a Grafana Labs, al equipo Qwen y a los autores de la cuantizacion y calibracion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/greg-gajda/o11y-1-flash-GGUF
- Modelo original: https://huggingface.co/grafanalabs/o11y-1-flash
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Servidor MCP de Grafana: https://github.com/grafana/mcp-grafana
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/8ebee8b13
- Calibracion de bartowski: https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
