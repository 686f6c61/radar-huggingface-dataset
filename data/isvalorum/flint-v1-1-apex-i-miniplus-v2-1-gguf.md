# IsValorum/Flint-v1.1-APEX-I-MiniPlus-V2.1-GGUF

## Resumen

Flint-v1.1-APEX-I-MiniPlus-V2.1-GGUF es una cuantizacion GGUF del modelo base RecursiveSI/flint-v1.1, publicada por el usuario IsValorum bajo la serie de cuantizaciones "APEX". No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos comprimidos orientada a inferencia local con llama.cpp y con ecosistema de agentes (V-Agent). El modelo base es de tipo Mixture-of-Experts (MoE), segun los tensores `ffn_*_exps` y `ffn_*_shexp` presentes en el mapa de cuantizacion, con 39.785.287.456 parametros totales declarados en safetensors.

La relevancia de esta publicacion radica en su estrategia de cuantizacion "quirurgica": en lugar de aplicar una precision uniforme, asigna precisiones distintas por grupo de tensores (Q4_K en proyecciones de atencion, Q6_K en `output.weight` y `attn_output`, Q5_K en FFN densa y expertos compartidos, e IQ3_S/IQ3_XXS en expertos enrutados). El resultado es un archivo de 15,37 GiB que busca preservar calidad en las capas mas sensibles mientras reduce drasticamente el peso de los expertos enrutados, que son la mayor parte del modelo.

La licencia declarada es Apache 2.0, lo que facilita su uso comercial, aunque la model card no detalla los terminos del modelo base original. La ficha tecnica del modelo base (arquitectura exacta, contexto, datos de entrenamiento, idiomas) no esta disponible en la informacion proporcionada, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion por capas; detalles completos del modelo base no disponibles |
| Parametros totales | 39.785.287.456 (39,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla por tensor: Q4_K, Q5_K, Q6_K, IQ3_S, IQ3_XXS, F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 16,5 GB (archivo principal MiniPlus: 15,37 GiB) |
| Modelo base | RecursiveSI/flint-v1.1 |
| Cuantizador | IsValorum |
| Descargas | 505 |
| Likes | 3 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts, inferido a partir de la nomenclatura de tensores del mapa de cuantizacion: 49 bloques (`blk.0` a `blk.48`), con proyecciones de atencion (`attn_q`, `attn_k`, `attn_v`, `attn_output`) y un tensor `attn_sinks` en F32 por bloque, lo que sugiere un mecanismo de attention sinks. Los bloques 0 y 1 contienen FFN densa (`ffn_down`, `ffn_gate`, `ffn_up`), mientras que los bloques 2 a 48 incorporan expertos compartidos (`ffn_*_shexp`) y expertos enrutados (`ffn_*_exps`). Esto es consistente con una arquitectura MoE con capas densas iniciales y enrutamiento en el resto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF/DPO. La model card del cuantizador no incluye estos datos y la ficha del modelo base no se proporciona. La innovacion tecnica destacable de esta publicacion es la cuantizacion por capas: los expertos enrutados de las capas centrales (bloques 10 a 40) se cuantizan a IQ3_XXS, los de las capas perifericas (2 a 9 y 41 a 48) a IQ3_S, mientras que atencion y FFN densa reciben Q4_K/Q5_K/Q6_K. Esta asignacion busca mantener la calidad en las rutas mas utilizadas y comprimir agresivamente los expertos menos criticos.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`, tag `conversational`).
- Razonamiento y codigo: los tags del repo incluyen `coding`, `reasoning` y `agentic`, lo que indica que el modelo base esta orientado a tareas de programacion y razonamiento multi-paso.
- Soporte de agentes: disenado para integrarse en flujos de agente (V-Agent) con herramientas MCP para ficheros, comandos, busqueda web, navegador autonomo, descargas HTTP y Hugging Face.
- Compatibilidad con endpoints: tag `endpoints_compatible`, lo que sugiere integracion con APIs compatibles con OpenAI.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no confirmado explicitamente en la model card; la integracion con V-Agent sugiere soporte de herramientas, pero no se detalla el mecanismo nativo.

## Casos de uso

- Agente local de escritorio: integrado en V-Agent (Windows 10/11), el modelo puede ejecutar tareas de ficheros, comandos y busqueda web mediante los siete servidores MCP incluidos, con inferencia local sin telemetria ni cuenta de usuario.
- Asistencia de programacion en local: los tags `coding` y `reasoning` indican uso previsto para generacion y revision de codigo; su tamano de 15,37 GiB permite ejecutarlo en equipos con GPU de gama alta consumer, evitando enviar codigo propietario a la nube.
- Automatizacion de tareas de investigacion: con acceso a busqueda DuckDuckGo y lectura de paginas, el modelo puede resumir y contrastar informacion web en flujos multi-paso, adecuado para investigadores que necesitan privacidad.
- Descarga y gestion de modelos: el agente puede buscar en Hugging Face, estimar ajuste de hardware y descargar ficheros con verificacion SHA-256, usando el propio modelo como motor de decision.
- Procesamiento de documentos: los servidores MCP de ficheros y documentos permiten extraer, transformar y organizar contenido local, con modos de acceso y aprobaciones por accion controladas por el usuario.
- Despliegue en pipelines de CI/CD con llama.cpp: al ser GGUF y compatible con llama.cpp (CUDA, Vulkan, CPU), puede integrarse en entornos de integracion continua para tareas de revision o generacion de codigo sin dependencia de APIs externas.
- Prototipado de agentes con herramientas: util para desarrolladores que quieran probar flujos agenticos con function calling y MCP antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo MiniPlus ocupa 15,37 GiB; para inferencia completa en GPU se recomienda al menos 16 GB de VRAM, dejando margen para el contexto KV cache.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB, justo), A100 40 GB, H100 80 GB para mayor contexto y throughput.
- Cabe en GPU consumer: si, en RTX 4090 con holgura y en RTX 4080 de forma ajustada; en GPUs de 12 GB requeriria offloading parcial a CPU o una cuantizacion mas agresiva (la variante NanoPlus de 12,58 GiB).
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent con motores locales (llama.cpp, Strata/PolyStrata, Strata Rust/RustingStrata, Project Maya opcional). Compatible con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Flint-v1.1-APEX-I-MiniPlus-V2.1 | 39,8 B (MoE) | no disponible | GGUF (15,37 GiB) | Apache 2.0 | Cuantizacion por capas, orientado a agentes |
| Flint-v1.1-APEX-I-NanoPlus-V2.1 | 39,8 B (MoE) | no disponible | GGUF (12,58 GiB) | Apache 2.0 | Variante mas comprimida del mismo base |
| RecursiveSI/flint-v1.1 | 39,8 B (MoE) | no disponible | safetensors | no disponible | Modelo base sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otros autores.

## Limitaciones y advertencias

- La cuantizacion IQ3_XXS en los expertos enrutados de las capas centrales puede degradar la calidad en tareas que dependan de esos expertos; no se han publicado evaluaciones que cuantifiquen la perdida.
- No hay informacion sobre sesgos del modelo base ni sobre su composicion de datos de entrenamiento.
- Riesgo de alucinacion no evaluado; al ser un modelo orientado a agentes con acceso a herramientas, los errores pueden propagarse a acciones reales (comandos, descargas, navegacion).
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano.
- La licencia Apache 2.0 se declara en el repo de cuantizacion, pero no se confirma la licencia del modelo base RecursiveSI/flint-v1.1; verificar antes de uso comercial.
- El uso de V-Agent con herramientas web y APIs remotas implica acceso a redes externas; la inferencia local no requiere cuenta ni telemetria, pero las herramientas opcionales si.
- No se dispone de informacion sobre la longitud de contexto, lo que impide planificar cargas de contexto largo con garantias.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Flint-v1.1-APEX-I-MiniPlus-V2.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Variante NanoPlus: https://huggingface.co/IsValorum/Flint-v1.1-APEX-I-NanoPlus-V2.1-GGUF
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent releases: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum
