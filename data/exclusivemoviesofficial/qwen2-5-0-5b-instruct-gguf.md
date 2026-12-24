# ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-GGUF es la version cuantizada en formato GGUF del modelo instruct de 0,49 mil millones de parametros de la familia Qwen2.5, desarrollada por el equipo Qwen de Alibaba Cloud. Este repositorio concreto es una republicacion realizada por ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD) de los pesos oficiales de `Qwen/Qwen2.5-0.5B-Instruct-GGUF` en la revision `9217f5db79a29953eb74d5343926648285ec7e67`; diez ficheros son identicos byte a byte al original y se anaden dos conversiones propias (`qwen2.5-0.5b-instruct-fp16-conv.gguf` y `qwen2.5-0.5b-instruct-q4_k_m-conv.gguf`). El modelo no ha sido entrenado ni modificado por el republicador.

El modelo base es un transformer causal con RoPE, SwiGLU, RMSNorm, sesgo QKV en la atencion y embeddings de palabras atados, con 24 capas y atencion GQA (14 cabezas de consulta, 2 de clave-valor). Su interes practico es que esta pensado para ejecutarse en CPU y GPU consumer: con apenas 0,36B parametros no-embedding cabe en cualquier portatil y permite generacion de texto, codigo y matematicas basicas con tool calling y salidas JSON estructuradas. Es relevante ahora como opcion ultraligera para prototipado local, agentes pequenos y entornos sin GPU, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, sesgo QKV y embeddings atados; 24 capas, GQA 14/2 |
| Parametros totales | 494.032.768 (0,49B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (generacion hasta 8.192 tokens) |
| Tipos de cuantizacion | q2_K, q3_K_M, q4_0, q4_K_M, q5_0, q5_K_M, q6_K, q8_0; ademas fp16 y q4_k_m en las conversiones anadidas por el republicador |
| Idiomas soportados | Mas de 29 idiomas segun la model card original (incluido castellano); el metadato del Hub declara solo `en` |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Parametros no-embedding | 0,36B |
| Tamano del repo | 6,8 GB |
| Pipeline | text-generation (conversacional) |

## Arquitectura y entrenamiento

Arquitectura transformer causal de 24 capas con attention de grupo de consultas (GQA) de 14 cabezas Q y 2 cabezas KV, RoPE para posicionamiento, SwiGLU como activacion en el FFN, RMSNorm y embeddings de palabras atados. Los pesos completos suman 494.032.768 parametros, de los cuales 0,36B son no-embedding. La model card heredada indica que el modelo original paso por preentrenamiento y post-entrenamiento (instruct), aunque no se detallan el numero de tokens, la composicion del dataset ni la tecnica de alineacion (RLHF/DPO).

La familia Qwen2.5, segun la model card, introduce mejoras en conocimiento, codigo y matematicas mediante modelos expertos especializados, mejor seguimiento de instrucciones, generacion de textos largos (mas de 8K tokens), comprension de datos estructurados y generacion de salidas JSON, y mayor robustez ante diversidad de prompts de sistema. El contexto completo es de 32.768 tokens con hasta 8.192 de generacion. No se documenta ninguna innovacion especifica de decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno en modo chat.
- Generacion de codigo y resolucion de problemas matematicos basicos (mejora atribuida a los modelos expertos de la familia Qwen2.5).
- Seguimiento de instrucciones y generacion de textos largos (mas de 8K tokens).
- Comprension de datos estructurados (tablas) y generacion de salidas estructuradas, especialmente JSON.
- Empleo de prompts de sistema variados y mejor condicionamiento para chatbots y role-play.
- Capacidad multilingue declarada de mas de 29 idiomas en la model card (incluido castellano), aunque el metadato del Hub solo etiqueta `en`.
- Compatible con endpoints (tag `endpoints_compatible`).
- No dispone de vision, audio ni modo thinking segun la informacion disponible.

## Casos de uso

- Chatbots de bajo coste en local: el modelo cabe en cualquier CPU/GPU y sostiene conversaciones multi-turno; adecuado para demos o prototipos donde no hay presupuesto de GPU.
- Generacion de respuestas en tiempo real en dispositivos embebidos: con 0,36B parametros no-embedding y cuantizacion q4_K_M se ejecuta en Raspberry Pi o mini-PC, sirviendo para asistentes de voz o clasificacion de intenciones.
- Extraccion de datos estructurados (JSON) de texto libre: su mejora declarada en salidas estructuradas lo hace util para pipelines de normalizacion de facturas, formularios o logs hacia sistemas downstream.
- Enrutado y preprocesado en pipelines con LLMs mayores: puede actuar de clasificador de intent o agente "router" antes de llamar a un modelo mas grande, ahorrando coste.
- Generacion de codigo auxiliar y autocompletado en editores: su capacidad de codigo y su ventana de 32.768 tokens permiten analizar ficheros completos, aunque en tareas complejas sera necesario un modelo mayor.
- Traduccion y reformulacion ligera en local: la model card original declara soporte multilingue (>29 idiomas); util para traducciones de baja criticidad sin salida a la nube.
- Agente simple con tool calling: puede integrarse en frameworks tipo llama.cpp/LangChain para ejecutar llamadas a APIs (tags de conversacion y compatibilidad con endpoints), siempre que no se exija razonamiento multi-paso complejo.
- Educacion y aprendizaje interactivo offline: capacidades basicas de matematicas y explicacion para entornos sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original remite al blog de Qwen (`qwenlm.github.io/blog/qwen2.5/`) y a las tablas de cuantizacion (`qwen.readthedocs.io/en/latest/benchmark/quantization_benchmark.html`) y de velocidad (`qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html`), pero no incluye cifras en el propio repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en q4_K_M (0,36B parametros no-embedding, pesos de ~300-500 MB) y aproximadamente 1-1,2 GB en fp16 (494M parametros a 16 bits).
- GPU recomendadas: cualquier GPU consumer con >=2 GB de VRAM (RTX 30/40 de gama baja, GTX 1660, iGPU modernas); A100/H100 innecesarias salvo por throughput masivo.
- Cabe en consumer GPU: si, en practicamente todas, ademas de en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, y cualquier runtime compatible con GGUF; compatible con endpoints segun el tag del Hub. vLLM y TGI no trabajan nativamente con GGUF (requieren versiones no cuantizadas o soporte experimental).
- Latencia y throughput estimados: no disponible de forma cuantitativa en la informacion proporcionada; la model card original enlaza a tablas de velocidad no incluidas en el repositorio.
- El repositorio ocupa 6,8 GB en total por contener todas las cuantizaciones; basta descargar una sola para ejecutar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (este GGUF) | 0,49B | 32.768 tokens | Apache 2.0 | GGUF | Hub / llama.cpp / Ollama |
| Qwen/Qwen2.5-0.5B-Instruct-GGUF (fuente oficial) | 0,49B | 32.768 tokens | Apache 2.0 | GGUF | Hub |
| Qwen/Qwen2.5-0.5B-Instruct (no GGUF) | 0,49B | 32.768 tokens | Apache 2.0 | safetensors | Hub / Transformers |

El repositorio analizado es una copia del primero de la tabla, con dos ficheros GGUF adicionales generados por el republicador. Otros modelos comparables de otros fabricantes (por ejemplo, Gemma 2B o Llama 3.2 1B) no se han incluido en la informacion proporcionada, por lo que sus cifras no estan disponibles.

## Limitaciones y advertencias

- Riesgo de alucinacion alto: con 0,49B parametros el conocimiento factual es muy limitado y no conviene usar el modelo como fuente fiable.
- Contexto nominal de 32.768 tokens pero calidad de recuperacion decreciente; el propio mapa original recomienda hasta 8K de generacion.
- Multilingue: la model card original declara mas de 29 idiomas, pero el metadato del Hub etiqueta solo `en`, y a este tamano el rendimiento en castellano sera limitado.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el republicador no ofrece garantias ni evaluaciones propias; toda afirmacion de entrenamiento o rendimiento es del equipo Qwen.
- Los ficheros `-conv.gguf` anadidos por ExclusiveMoviesOfficial no proceden del repositorio oficial; conviene verificar su conversion antes de produccion.
- Repositorio con 0 likes y creado recientemente; es preferible descargar los pesos desde el repositorio oficial `Qwen/Qwen2.5-0.5B-Instruct-GGUF` salvo que se necesiten los ficheros extra.
- No apto para tareas que requieran razonamiento multi-paso complejo, generacion de codigo avanzada o agentes autonomos de produccion.

## Enlaces

- Repositorio: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct-GGUF
- Repositorio oficial GGUF: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Guia llama.cpp: https://qwen.readthedocs.io/en/latest/run_locally/llama.cpp.html
- Benchmarks de cuantizacion: https://qwen.readthedocs.io/en/latest/benchmark/quantization_benchmark.html
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Nota de procedencia del republicador: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct-GGUF/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
