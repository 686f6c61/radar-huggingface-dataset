# goodmai/Raon-1-mini-PV-MACaQ-4bit-Affine-MLX

## Resumen

Raon-1-mini-PV-MACaQ-4bit-Affine-MLX es una cuantizacion de 4 bits del modelo KRAFTON/Raon-1-mini realizada por goodmai, empaquetada en formato MLX para su ejecucion en Apple Silicon mediante el runtime Basalt (Swift 6.4 / MLX). El modelo base es un transformer con atencion hibrida (modulos Raon1RDA y Raon1MLA) y capas MoE apiladas en 3D con 128 expertos por capa en las capas 1 a 24, mas expertos compartidos. Esta version aplica una cuantizacion afines de 4 bits con la tecnica PV-MACaQ (rotacion Walsh-Hadamard en bloques de 64, equilibrado de canales con `pre_scale`, barrido de clip-ratio y pulido de minimos cuadrados P/V en forma cerrada) sobre los modulos de atencion y los expertos MoE enrutados, dejando el backbone y los modulos compartidos en 8 bits y las normas, gates y routers en BF16/F32 nativos.

El interes practico de esta ficha reside en que demuestra una mejora medible de cuantizacion frente a RTN de 4 bits (SQNR medio de 21,51 dB frente a 20,91 dB, reduccion de MSE del 13,4 % en atencion y del 12,8 % en expertos MoE enrutados) manteniendo un peso total de 17,13 GB repartido en 4 shards, lo que permite ejecutar un modelo de escala mini-MoE en hardware Apple Silicon. La model card no documenta contexto, licencia, idiomas ni benchmarks de calidad del modelo base, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion RDA y MLA (`Raon1RDA`, `Raon1MLA`) y capas MoE apiladas en 3D (`MACaQSwitchLinear`) |
| Parametros totales | No disponible (el recuento de parametros del repo esta sin verificar) |
| Parametros activos | No disponible (MoE con 128 expertos por capa en capas 1 a 24, mas expertos compartidos; numero de activos no publicado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine PV-MACaQ (`group_size=64`, `hadamard_block=64`, `scale_dtype=bfloat16`) en 161 modulos de atencion 2D y 72 modulos MoE 3D; 8-bit affine (`group_size=64`) en 77 modulos de backbone y compartidos; BF16/F32 nativo en normas, flujos mHC, conv1d, gates RDA, routers, `reasoning_effort_steering` y `kv_b_proj` |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card indica que cada repositorio de modelo lleva su propia licencia de pesos) |
| Formato de pesos | MLX safetensors, 4 shards, 17,13 GB |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini integra dos tipos de atencion: modulos `Raon1RDA` y `Raon1MLA`, lo que indica una combinacion de atencion lineal de estado (RDA, tipo recurrent/state-space) y atencion multicabezal latente (MLA). Sobre ese tronco se anidan capas MoE: en las capas 1 a 24 hay bloques `MACaQSwitchLinear` con 128 expertos por capa, y ademas existen expertos compartidos (`shared_experts`) por capa. La capa 0 utiliza un MLP denso convencional. Hay tambien flujos mHC (multi-head connections), conv1d, gates escalares RDA y un mecanismo denotado `reasoning_effort_steering` que sugiere control directo del esfuerzo de razonamiento en inferencia.

Esta variante no reentrena el modelo; solo cambia la representacion numerica de los pesos. La cuantizacion PV-MACaQ se aplica en dos frentes: los 161 modulos de atencion 2D y los 72 modulos MoE 3D, con rotacion Walsh-Hadamard en bloques de 64 y `per_expert_pre_scale=true` para equilibrar canales de forma individualizada por experto. Los expertos MoE se decodifican desde pesos originales en MXFP8. Frente a una cuantizacion RTN ingenua de 4 bits, la model card reporta una mejora de SQNR medio de +0,59 dB (de 20,91 a 21,51 dB) y reducciones de MSE del 13,4 % en atencion y 12,8 % en expertos enrutados. La conversion dual-variant tardo 4651,0 s en un entorno Colab. No hay datos publicados sobre el dataset de entrenamiento, numero de tokens ni si el modelo base se alineo con RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con el modelo cuantizado sobre MLX en Apple Silicon.
- Razonamiento y control de esfuerzo de razonamiento mediante el parametro `reasoning_effort_steering` preservado en F32/BF16.
- MoE con enrutamiento a 128 expertos por capa en las capas 1 a 24 mas expertos compartidos, lo que aporta capacidad representacional con activacion dispersa.
- Inferencia local mediante el runtime Basalt con API compatible con OpenAI (`/v1/*`) y Anthropic (`/v1/messages`).
- Integracion con agentes mediante servidor MCP (`basalt serve --mcp`).
- Soporte de tool calling y function calling a traves de la capa de API compatible con OpenAI/Anthropic de Basalt.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Asistente local en macOS: ejecutar el modelo con `basalt serve` en un Mac con chip Apple de gama alta para atender peticiones en un servidor local con API compatible con OpenAI, sin depender de nube.
- Agentes de codigo en escritorio: aprovechar el servidor MCP de Basalt para conectar el modelo a herramientas locales (sh, editores, gestores de ficheros) en flujos de analisis y modificacion de repositorios.
- Razonamiento con esfuerzo controlable: ajustar `reasoning_effort_steering` para tareas que requieren pasos intermedios largos (matematicas, planificacion) frente a respuestas directas en tareas simples, sin cambiar de modelo.
- Flujos batch de clasificacion o extraccion en local: adquirir los 17,13 GB una vez y procesar lotes de documentos en Apple Silicon sin coste por token, con el intercambio OpenAI-compatible para reutilizar clientes ya escritos.
- Prototipado de producto con endpoint Anthropic: emplear `/v1/messages` para conectar herramientas diseñadas para la API de Anthropic sin reescribirlas, probando el modelo en local antes de llevarlo a servidor.
- Validacion de esquemas y respuestas estructuradas: usar tool calling en pipelines de pruebas automatizadas para generar y verificar JSON/XML en local, con latencia predecible en hardware de sobremesa.
- Investigacion sobre cuantizacion: servir el modelo como referencia para reproducir comparativas SQNR/MSE con RTN, K-means o GPTQ sobre la misma arquitectura Raon-1-mini.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos son las metricas de cuantizacion de la model card:

| Metrica | Valor |
|---|---|
| Tamano de salida | 17,13 GB (4 shards) |
| SQNR medio RTN 4-bit | 20,91 dB |
| SQNR medio PV-MACaQ 4-bit | 21,51 dB (+0,59 dB) |
| Reduccion de MSE en atencion vs RTN 4-bit | 13,4 % |
| Reduccion de MSE en expertos MoE enrutados vs RTN 4-bit | 12,8 % |
| Reduccion de MSE global vs RTN 4-bit | 12,8 % |
| Tiempo de conversion dual-variant en Colab | 4651,0 s |

## Requisitos de hardware

- VRAM/unified memory: 17,13 GB de pesos en 4 shards; se recomienda un Mac con al menos 24 GB de memoria unificada para dejar margen a KV cache y buffers, aunque el requisito minimo no esta publicado.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 Pro, Max o Ultra). No es compatible con GPU NVIDIA porque usa runtime MLX.
- Cabe en GPU consumer: si, en Apple Silicon; no se soporta en RTX 4090 ni A100/H100 por depender de MLX.
- Opciones de despliegue: Basalt (v0.23.0 o superior), que expone REST compatible con OpenAI y Anthropic y servidor MCP (`basalt serve --mcp`). No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Raon-1-mini-PV-MACaQ-4bit-Affine-MLX | No disponible | No disponible | No publicado | No disponible | Hugging Face (MLX), 67 descargas |
| KRAFTON/Raon-1-mini | No disponible | No disponible | No publicado | No disponible | Hugging Face |
| Alternativas MoE de 4 bits en MLX | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks para este modelo ni para el modelo base en la informacion proporcionada, de modo que una comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- La ficha no documenta sesgos del modelo base; al ser un derivado de KRAFTON/Raon-1-mini hereda los que tenga ese modelo, no disponibles.
- Modelo de cuantizacion 4 bits sobre atencion y expertos MoE: puede degradar tareas sensibles a precision numerica; las metricas publicadas solo cubren SQNR/MSE y no calidad aguas abajo.
- Contexto maximo, idiomas soportados y rendimiento en tareas especificas estan sin publicar; antes de produccion hay que validar el comportamiento real con la ventana y tareas propias.
- Licencia de los pesos: no disponible. La model card advierte de que cada repositorio de modelo lleva su propia licencia de pesos; hay que comprobar la de KRAFTON/Raon-1-mini antes de uso comercial.
- Dependencia unica de Apple Silicon y Basalt: no hay adaptador para GPU CUDA ni para servidores estandar (vLLM, TGI), lo que restringe despliegue en nube.
- Riesgo de alucinacion desconocido: sin benchmarks de calidad ni evaluacion de alucinacion publicados.
- El recuento de parametros del repositorio figura como no verificado; no se deben inferir tamanos de pesos adicionales a partir de el.
- Los expertos MoE enrutados se decodificaron desde MXFP8 antes de re-cuantizar, de modo que los pesos solapan errores de dos pasos de compresion.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Raon-1-mini-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Runtime Basalt (GitHub): https://github.com/goodmai/basalt
- Release Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index Basalt: https://bas-alt.vercel.app/llms.txt
- ModelScope Index Basalt: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
