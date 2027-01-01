# mradermacher/Nostos-0.6B-GGUF

## Resumen

Nostos-0.6B es un modelo de lenguaje pequeno (596.049.920 parametros) desarrollado por LaertesAI y distribuido en formato GGUF por mradermacher. Su proposito principal es el uso de herramientas (tool calling y function calling), la generacion de JSON estructurado y la abstencion controlada, orientado a agentes y despliegue local en entornos con recursos limitados como edge AI, Ollama, LM Studio o vLLM.

El modelo esta etiquetado como qwen3, lo que indica que su base arquitectonica deriva de la familia Qwen3. Con solo ~0,6B de parametros, esta disenado para escenarios de agente donde la latencia y el consumo de memoria son criticos: coding agents como Cline, Continue Dev u OpenCode, integracion con el protocolo MCP (Model Context Protocol) y despliegues embebidos.

Su relevancia actual radica en la creciente demanda de SLMs capaces de manejar el bucle de razonamiento de un agente (seleccion de herramienta, esquema JSON, abstencion cuando no aplica) sin requerir GPUs de gama alta. La licencia Apache-2.0 y los cuantizados GGUF desde 0,4 GB lo hacen accesible para uso comercial y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, de |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo base), GGUF (cuantizados) |

## Arquitectura y entrenamiento

La model card no documenta en detalle la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion (RLHF/DPO). El unico dato estructural disponible es la etiqueta qwen3, que sugiere una base de transformer derivada de la familia Qwen3, junto con el numero de parametros (596.049.920). No se especifica la longitud de contexto, la composicion del dataset ni si existio entrenamiento con refuerzo.

Las capacidades destacadas por los tags (tool-calling, function-calling, json, abstention, agent-harness) apuntan a un entrenamiento orientado especificamente al uso de herramientas y a la produccion de salidas estructuradas, probablemente mediante ajuste fino supervisado sobre trazas de agentes. No hay informacion publica sobre la innovacion tecnica ni sobre tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y aleman.
- Tool calling y function calling: seleccion de herramientas y emision de argumentos estructurados.
- Generacion de JSON valido para integracion en pipelines y APIs.
- Abstencion controlada: el modelo puede declinar responder cuando la informacion es insuficiente, una propiedad clave en agentes.
- Soporte de agent harness y razonamiento multi-paso en bucles de agente.
- Integracion con el protocolo MCP (Model Context Protocol).
- Orientado a coding agents (Cline, Continue Dev, OpenCode).
- Compatible con Ollama, LM Studio, vLLM y llama.cpp via GGUF.

## Casos de uso

- Coding agents en local: el modelo actua como controlador del bucle de herramienta dentro de Cline, Continue Dev u OpenCode, decidiendo que herramienta invocar y generando argumentos JSON, con la ventaja de ejecutarse en una GPU de consumo o incluso CPU.
- Despliegue en edge AI: con cuantizados Q4_K_M de ~0,5 GB, cabe en dispositivos con poca memoria y puede gestionar tareas de agente en entornos sin conexion o con latencia restringida.
- Orquestacion de herramientas MCP: la etiqueta mcp indica compatibilidad con el protocolo, permitiendo conectar el modelo a servidores de herramientas estandarizados en un pipeline de agente.
- Generacion de salidas JSON en pipelines: produce JSON estructurado que se valida e integra en sistemas de automatizacion, reduciendo la necesidad de post-procesado.
- Asistentes conversacionales en ingles y aleman: soporte multilingue limitado a estos dos idiomas para atencion al cliente o asistentes internos con requisitos de memoria minimos.
- Prototipado rapido de agentes en investigacion: su tamano permite iterar rapidamente sobre esquemas de tool calling y evaluar comportamiento de abstencion sin costes de infraestructura elevados.
- Evaluacion de politicas de abstencion: la capacidad de declinar responder es util para sistemas que deben evitar alucinaciones en dominios con informacion insuficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB con cuantizados Q2_K a Q5_K_M; ~0,6 GB con Q6_K; ~0,7 GB con Q8_0; ~1,3 GB con f16 (el f16 ocupa el doble que los cuantizados de 4-5 bits).
- Cabe holgadamente en GPUs de consumo: cualquier GPU con 2 GB o mas (RTX 3060, RTX 4090, portatiles con GPU integrada de gama media) y tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (los tags incluyen vllm y endpoints_compatible), y transformers para el modelo base en safetensors.
- No se dispone de datos de latencia ni throughput medidos en la informacion proporcionada. Dado el tamano de 0,6B, se espera una latencia baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nostos-0.6B | 596M | no disponible | apache-2.0 | GGUF en HF (mradermacher) |
| Modelos de 0,5B de la familia Qwen | no disponible en la informacion | no disponible | no disponible | no disponible |
| Alternativas SLM para tool calling | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos concretos de modelos comparables de la misma categoria para una comparativa detallada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y aleman: no hay soporte documentado de castellano ni de otros idiomas.
- Sesgos conocidos no documentados en la model card; al ser un modelo derivado de Qwen3, pueden heredarse sesgos de la base.
- Riesgo de alucinacion: aunque incluye capacidad de abstencion, no hay benchmarks publicados que cuantifiquen su fiabilidad; debe validarse en produccion.
- Falta de informacion sobre contexto maximo, datos de entrenamiento y alineacion, lo que dificulta evaluar su robustez.
- No hay resultados de benchmarks publicados, por lo que el rendimiento real frente a alternativas es desconocido.
- Es un cuantizado estatico: no existen (segun el autor) cuantizados ponderados/imatrix; si se necesitan, deben solicitarse en la comunidad.
- Licencia Apache-2.0 permisible para uso comercial, pero conviene verificar las condiciones del modelo base original (LaertesAI/Nostos-0.6B).

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/mradermacher/Nostos-0.6B-GGUF
- Modelo base: https://huggingface.co/LaertesAI/Nostos-0.6B
- Pagina de overview del cuantizador: https://hf.tst.eu/model#Nostos-0.6B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizados (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
