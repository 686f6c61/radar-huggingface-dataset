# IteraCompute/Agent-Venus-35BA3B-NVFP4

## Resumen

Agent-Venus-35BA3B-NVFP4 es una cuantizacion en precision mixta de tipo NVFP4 del modelo multimodal inclusionAI/Agent-Venus-35BA3B, publicada por IteraCompute bajo licencia Apache-2.0. El modelo original es un modelo de lenguaje multimodal con arquitectura MoE (Qwen4MoeForConditionalGeneration, variante Qwen4-35B-A3B) desarrollado por el equipo Venus de Ant Group, orientado a uso como agente: tool calling, computer use, control de GUI, seguridad de comportamiento y razonamiento multi-paso sobre entradas de imagen y texto. Con alrededor de 56,8B de parametros en el layout (35B de backbone MoE mas 20B de tabla Per-Layer Embedding, 2B de MTP y un codificador visual de 27 bloques), es un modelo de gran tamano que en su version BF16 no cabe en una GPU de consumo.

La relevancia de esta ficha concreta es de compresion: IteraCompute cuantiza los expertos enrutados del FusedMoE a NVFP4 (group_size=16) y comprime la tabla PLE de 20B a FP8-E4M3, reduciendo los pesos residentes en GPU a 24,57 GiB (frente a 105,84 GiB en BF16 upstream) para que el modelo pueda ejecutarse en una sola RTX 5090 de 32 GB con vLLM. La cuantizacion preserva en BF16 nativo todos los subsistemas sensibles: capas Gated DeltaNet y QSA de atencion dispersa, expertos compartidos, routers MoE, codificador visual, embeddings y tensores MTP de decodificacion especulativa.

El modelo base reporta 83,1% en OSWorld-Verified (+21,9 pp sobre Qwen4-35B-A3B), 79,0% en WeaveBench, 85,7% en MCP-Atlas y 86,7% en Terminal-Bench 2.1, con 81,6 de media en 10 benchmarks de seguridad conductual. La cuantizacion NVFP4 conserva una fidelidad de pesos de 20,475 dB de SQNR medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: MoE con 40 capas, 256 expertos enrutados por capa, 30 capas Gated DeltaNet (atencion lineal) y 10 capas QSA de atencion dispersa, mas codificador visual de 27 bloques y MTP |
| Parametros totales | aproximadamente 56,8B en el layout (35B MoE + 20B PLE + 2B MTP + codificador visual); el recuento de parametros no esta verificado |
| Parametros activos | no disponible de forma explicita; el nombre del modelo base indica A3B (aproximadamente 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 (W4A16, group_size=16) en los 80 stacks FusedMoE enrutados, con escalas por bloque FP8-E4M3 y weight_global_scale FP32 por experto; FP8-E4M3 en la tabla PLE; BF16 nativo en el resto de subsistemas |
| Idiomas soportados | ingles y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), con libreria vllm; tamano del repo 46,9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de tipo MoE con atencion mixta. Parte de las capas (30) usan Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente que resulta eficiente para contextos largos, y las otras 10 usan QSA (atencion dispersa con un modulo Indexer). Las capas MoE contienen 256 expertos enrutados por capa, 40 capas en total, con un experto compartido por capa, un router por capa y mezcladores Hyper-Connection. El modelo incorpora ademas un codificador visual de 27 bloques que lo habilita para tareas image-text-to-text, una tabla Per-Layer N-gram Embedding (PLE) de 20B parametros, y tensores de Multi-Token Prediction (MTP) para decodificacion especulativa.

Esta version NVFP4 es una cuantizacion post-entrenamiento producida por IteraCompute a partir del commit f24ab44072b4ab86b52c4c4ea2d2571aaf64b403 del modelo base. Solo se cuantizan los expertos enrutados del FusedMoE (40 capas x 256 expertos, dos proyecciones gate_up y down, 20.480 rebanadas de experto) a NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3, y la tabla PLE a FP8. Todo lo demas (atencion lineal, atencion dispersa, expertos compartidos, routers, codificador visual, embeddings, lm_head y tensores MTP) se mantiene en BF16. El proceso incluye validacion estructural previa, sumas SHA256 y un fichero quantization-run.json. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto multimodal a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento y resolucion de tareas agente de varios pasos.
- Uso de herramientas: tool calling y function calling.
- Computer use y control de interfaz grafica (GUI): el modelo base destaca en OSWorld-Verified con 83,1%.
- Ejecucion de tareas de terminal: 86,7% en Terminal-Bench 2.1.
- Integracion con servidores y protocolos de herramientas de agente: 85,7% en MCP-Atlas.
- Seguridad conductual: 81,6 de media en 10 benchmarks de seguridad.
- Razonamiento multicapa en tareas de agente: 64,3 de media en 20 benchmarks de agente.
- Soporte de decodificacion especulativa mediante tensores MTP preservados en BF16.
- Multilingue en ingles y chino.
- Gestion de contexto largo mediante las capas recurrentes Gated DeltaNet y la atencion dispersa QSA.

## Casos de uso

- Automatizacion de escritorio y control de GUI: el modelo base alcanza 83,1% en OSWorld-Verified, por lo que puede usarse como agente que interpreta capturas de pantalla y ejecuta acciones sobre aplicaciones de escritorio. La cuantizacion NVFP4 permite desplegarlo en una unica RTX 5090 de 32 GB, lo que reduce el coste de hardware para prototipos y produccion ligera.
- Agente de operaciones de terminal y DevSecOps: con 86,7% en Terminal-Bench 2.1, es adecuado para agentes que ejecutan comandos, diagnostican fallos y aplican parches en entornos controlados. El tool calling permite enchufarlo a un sandbox de shell y a un pipeline de CI/CD.
- Orquestacion de herramientas MCP: con 85,7% en MCP-Atlas, puede actuar como orquestador central que llama a servidores MCP (bases de datos, APIs, ficheros) en flujos multi-paso, siendo el modelo la capa de planificacion.
- Atencion al cliente multimodal: el pipeline image-text-to-text permite procesar imagenes de pantalla, capturas de error y texto en conversaciones multi-turno. Las 30 capas Gated DeltaNet y la atencion dispersa QSA estan disenadas para sostener contexto largo de forma eficiente.
- Agentes de automatizacion de procesos de negocio (RPA con IA): combinando computer use y tool calling, el modelo puede rellenar formularios, navegar por interfaces y consultar APIs internas; el despliegue cuantizado a 24,57 GiB de pesos en GPU lo hace viable en estaciones de trabajo con una sola GPU consumer de gama alta.
- Evaluacion de seguridad de agentes: los tensores de seguridad del modelo base (81,6 de media en 10 benchmarks conductuales) permiten usarlo como filtro o evaluador de politicas en pipelines que generan acciones, reduciendo el riesgo de operaciones peligrosas.
- Generacion especulativa en produccion: los tensores MTP se conservan en BF16, por lo que en vLLM puede activarse decodificacion especulativa para mejorar el throughput en cargas de agente con muchas llamadas cortas.

## Benchmarks y rendimiento

Resultados publicados en la model card para el modelo base (no para la version cuantizada):

| Benchmark | Agent-Venus-35BA3B | Qwen4-35B-A3B | Diferencia |
|---|---|---|---|
| OSWorld-Verified | 83,1% | no disponible | +21,9 pp |
| WeaveBench | 79,0% | no disponible | no disponible |
| MCP-Atlas | 85,7% | no disponible | no disponible |
| Terminal-Bench 2.1 | 86,7% | no disponible | no disponible |
| Media 20 benchmarks de agente | 64,3 | 57,3 | +7,0 |
| Media 10 benchmarks de seguridad | 81,6 | no disponible | no disponible |

Metricas de fidelidad de la cuantizacion NVFP4:

| Metrica | Valor |
|---|---|
| SQNR medio de pesos lineales | 20,475 dB |
| SQNR minimo | 20,42 dB |
| RMSE equivalente | aproximadamente 9,47% |
| Pesos residentes en GPU | 24,57 GiB |
| Tamano total en disco | 43,64 GiB (-58,8% frente a 105,84 GiB en BF16) |
| Reduccion de la tabla PLE | 20B en FP8-E4M3, 19,07 GiB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de la version cuantizada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 24,57 GiB de pesos residentes en GPU con configuracion vLLM `--engram-config '{"disk_offload":true}'`, que mantiene la tabla PLE de 19,07 GiB en RAM del host o en SSD NVMe. La memoria adicional para KV cache y activaciones depende de la longitud de contexto y no esta cuantificada en la informacion disponible.
- GPU recomendada: NVIDIA RTX 5090 de 32 GB, unica GPU objetivo declarada en la model card; compatible con arquitectura Blackwell para kernels NVFP4.
- Cabe en GPU consumer si, pero solo en modelos con 32 GB o mas (RTX 5090). No cabe en GPUs de 24 GB con la configuracion completa sin offload adicional.
- Opciones de despliegue: vLLM es la libreria soportada de forma explicita con el formato compressed-tensors NVFP4. No se menciona soporte para llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponible.
- Discos: 43,64 GiB totales en disco; se recomienda NVMe SSD si se usa el modo disk_offload de la tabla PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-NVFP4 (esta ficha) | aproximadamente 56,8B en layout, 24,57 GiB en GPU NVFP4 | no disponible | 83,1% OSWorld-Verified (heredado del base) | Apache-2.0 | Hugging Face, vLLM |
| inclusionAI/Agent-Venus-35BA3B (base BF16) | aproximadamente 56,8B en layout, 105,84 GiB en disco | no disponible | 83,1% OSWorld-Verified, 64,3 media en 20 benchmarks de agente | Apache-2.0 | Hugging Face |
| IteraCompute/Agent-Venus-35BA3B-MXFP4 | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | 57,3 media en 20 benchmarks de agente, 21,9 pp por debajo en OSWorld-Verified | no disponible | Hugging Face |

La alternativa directa en la misma familia es el hermano MXFP4 publicado por IteraCompute, y el modelo de referencia de contexto es Qwen4-35B-A3B, del que Agent-Venus mejora en 19 de 20 benchmarks de agente segun la model card. No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo base incorpora evaluaciones de seguridad conductual pero no se detallan sesgos por idioma, genero o dominio.
- Riesgo de alucinacion: como todo modelo generativo de agentes, puede emitir acciones o llamadas a herramientas incorrectas; en entornos con efectos reales (shell, GUI, APIs) se requiere sandbox y validacion de acciones.
- Limitaciones de idioma: solo se declara soporte de ingles y chino. El rendimiento en castellano u otros idiomas no esta garantizado ni medido.
- Limitaciones de contexto: no se publica la longitud de contexto nominal; aunque la arquitectura Gated DeltaNet facilita contextos largos, el rendimiento real mas alla de la ventana declarada no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion de avisos. Conviene revisar las obligaciones del upstream inclusionAI/Agent-Venus-35BA3B.
- Caveats de produccion: la cuantizacion NVFP4 requiere GPUs Blackwell (RTX 5090 de 32 GB o superiores) para los kernels NVFP4; no esta probada en arquitecturas anteriores. La tabla PLE de 19,07 GiB debe permanecer en RAM o SSD, lo que introduce dependencia de memoria del host y de latencia de E/S. Las metricas de benchmarks son del modelo base BF16, no de esta version cuantizada: no hay evaluaciones publicadas que confirmen la retencion de rendimiento agente tras la cuantizacion. Ademas, el repo tiene 0 descargas y 0 likes y fue creado el 24/12/2026, por lo que no hay historial de uso en comunidad. El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Agent-Venus-35BA3B-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Version MXFP4 hermana: https://huggingface.co/IteraCompute/Agent-Venus-35BA3B-MXFP4
- Coleccion de cuantizaciones NVFP4 y MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Catalogo de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Notebook de Colab citado en la model card: 39_colab_agent_venus_35ba3b_nvfp4_mxfp4.ipynb (ruta relativa dentro del repositorio)
