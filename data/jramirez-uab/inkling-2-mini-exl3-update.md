# JRamirez-UAB/Inkling-2-Mini-EXL3-update

## Resumen

Inkling-2-Mini es un modelo de lenguaje y vision (image-text-to-text) de arquitectura mixta de expertos (MoE) desarrollado por Thinking Machines. Cuenta con 26.400 millones de parametros totales y 3.400 millones de parametros activos por token, distribuidos en 24 capas con 128 expertos enrutados de los cuales se activan 8. La particularidad estructural es que las capas intermedias (6 a 17) se ejecutan tres veces por token, un diseno de transformer con bucles (looped-transformer) que incrementa la profundidad efectiva sin aumentar el numero de parametros.

Esta ficha corresponde a una cuantizacion no oficial de la comunidad, publicada por JRamirez-UAB, en formato EXL3 a 2,30 bits por peso (bpw) generada con exllamav3 1.6.8 y su receta guiada por sensibilidad. El resultado es un unico archivo de 8,42 GB que incluye el modelo de texto, la torre de vision (6 bits) y la cabeza DSpark MTP (4 bits), pensado para ejecutarse en GPUs de 24 GB como la RTX 3090 con una ventana de contexto de 262.144 tokens.

La relevancia de esta version radica en que emplea los mismos nombres de tensor y formato que exllamav3 1.6.8, lo que facilita la compatibilidad con el ecosistema de turboderp, a costa de una mayor divergencia KL (0,0488 / 0,0575 frente a 0,0147 / 0,0156 de la version anterior a 3,00 bpw). Esta marcada como EXPERIMENTAL y su autoria no es oficial de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con transformer en bucle (looped-transformer), vision-language, cabeza DSpark MTP |
| Parametros totales | 26.400 millones (26.4B) |
| Parametros activos | 3.400 millones (3.4B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3 a 2,30 bpw (texto), 6 bits (embeddings y torre de vision), 4 bits (cabeza DSpark MTP) |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 24 capas con 128 expertos enrutados y 8 activos por token. Las capas 6 a 17 se ejecutan tres veces por token, lo que da lugar a un transformer con bucles que multiplica la profundidad de computo efectiva. Incorpora una torre de vision para entrada image-text-to-text y una cabeza DSpark MTP (multi-token prediction) que acelera la decodificacion. Los parametros totales ascienden a 26.4B con 3.4B activos, lo que permite un coste de inferencia por token relativamente bajo.

Esta cuantizacion concreta se ha generado con exllamav3 1.6.8 aplicando su receta guiada por sensibilidad, que cuantiza todos los tensores, incluidos embeddings de tokens, torre de vision y cabeza MTP. Los datos de calibracion empleados por el autor incluyen trazas reales de conversaciones de administracion de sistemas y agentes en espanol, orientadas a su caso de uso de agente local de sysadmin Linux con opencode. No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni la composicion completa de su dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el modelo siempre razona; el parametro `reasoning_effort` (0,0-0,99) modula la extension del razonamiento, pero incluso a 0 razona brevemente.
- Vision: pipeline image-text-to-text, con torre de vision cuantizada a 6 bits.
- Codigo y tareas de administracion de sistemas: entrenado y evaluado por el autor para sysadmin Linux y opencode.
- Tool calling y function calling: orientado a agentes con herramientas, compatible con endpoints de vLLM.
- Razonamiento multi-paso y uso como agente: soporta flujos de agente con llamadas a herramientas.
- Capacidades multilingues: espanol e ingles.
- Prediccion multi-token (DSpark MTP) para acelerar la generacion.
- Contexto largo: hasta 262.144 tokens.

## Casos de uso

- Agente local de administracion de sistemas Linux: el modelo se puede desplegar en una RTX 3090 de 24 GB y usarse con opencode para diagnosticar servicios, interpretar logs y ejecutar comandos con tool calling, aprovechando sus 262.144 tokens de contexto para mantener el estado de la sesion.
- Atencion al cliente en espanol: conversaciones multi-turno con contexto largo gracias a la ventana de 262.144 tokens, con capacidad de razonamiento para resolver consultas complejas.
- Analisis de documentacion tecnica con imagenes: al ser image-text-to-text, puede procesar capturas de pantalla, diagramas de red o interfaces junto con texto para tareas de soporte.
- Generacion y revision de codigo en pipelines: su soporte de tool calling permite integrarlo en flujos de CI/CD para revisiones automatizadas o generacion de parches.
- Asistente de investigacion multilingue: combinacion de espanol e ingles con contexto largo para resumir y relacionar documentos extensos.
- Despliegue en hardware de consumo: cuantizado a 8,42 GB, cabe en GPUs Ampere de 24 GB, lo que permite prototipado local sin infraestructura de datacenter.
- Automatizacion de tareas de razonamiento multi-paso: el modo de razonamiento con `reasoning_effort` ajustable permite equilibrar latencia y profundidad segun la tarea.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de calidad de cuantizacion (divergencia KL) medidos con `qbench` de exllamav3 1.6.8 contra la desquantizacion BF16 de la release NVFP4, en una A40.

| Modelo | Traza de agente opencode (propia) | Traza publica (`qbench_prompts_gen.json`) |
|---|---|---|
| Este repo, 2,30 bpw | 0,0488 | 0,0575 |
| Repo anterior, 3,00 bpw | 0,0147 | 0,0156 |
| Cuantizacion SC de turboderp, 2,10 bpw | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: antes de la cache KV el motor ya ocupa unos 11,8 GB (pesos, cabeza MTP, torre de vision y grafos CUDA); una reserva de 262.144 tokens requiere 5,92 GiB con `k8v4_per_token_head` o 4,35 GiB con `int4_per_token_head`.
- GPU probada: RTX 3090 (24 GB, Ampere, limite de potencia 300 W).
- No cabe en GPUs de 16 GB a 262.144 tokens; no se probo con `--max-model-len` reducido.
- Despliegue: vLLM nightly exacto `0.34.0rc1.dev1136+gcb19fedd8` junto con exllamav3 1.6.8 y el plugin `vllm-quantpack` 0.1.11 o superior; tambien carga con exllamav3 1.6.8 sin vLLM. Un `pip install vllm` estandar, Transformers o SGLang no pueden cargarlo.
- Los kernels CUDA de vLLM nightly para Inkling 2 apuntan a Hopper y posteriores; `vllm-quantpack` anade la ruta EXL3 y carga versiones Ampere de 18 modulos, solo en ese nightly concreto (verifica SHA-256 por archivo).
- Latencia y throughput: no disponibles; solo se ejecuto una peticion de 262.144 tokens con DSpark MTP y una peticion con imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Estado |
|---|---|---|---|---|---|
| Este repo (Inkling-2-Mini EXL3 update) | 26.4B totales, 3.4B activos | 262.144 | EXL3 2,30 bpw, 8,42 GB | Apache-2.0 | Cuantizacion comunitaria experimental |
| JRamirez-UAB/Inkling-2-Mini-EXL3 | 26.4B totales, 3.4B activos | 262.144 | EXL3 3,00 bpw, 12,31 GB | Apache-2.0 | Cuantizacion comunitaria, bateria completa probada |
| thinkingmachines/Inkling-2-Mini | 26.4B totales, 3.4B activos | 262.144 | NVFP4 (BF16 de referencia) | Apache-2.0 | Modelo base oficial |

## Limitaciones y advertencias

- Marcada como EXPERIMENTAL: solo se ejecuto una prueba corta (una peticion de 262.144 tokens con MTP y una peticion con imagen); no se ejecuto la bateria completa de herramientas, tareas de agente, razonamiento, juegos y concurrencia de la version anterior.
- Mayor divergencia KL que la version a 3,00 bpw (0,0488 / 0,0575 frente a 0,0147 / 0,0156), lo que implica mayor perdida de calidad respecto al modelo base.
- Requiere un nightly concreto de vLLM, exllamav3 1.6.8 y el plugin vllm-quantpack 0.1.11 o superior; no funciona con instalaciones genericas.
- El modelo siempre razona: `enable_thinking: false` no tiene efecto; debe usarse `reasoning_effort` y reservar al menos 4.000 tokens de salida.
- No cabe en GPUs de 16 GB a maxima longitud de contexto.
- Calibracion orientada a sysadmin en espanol; el rendimiento en otros dominios o idiomas puede diferir.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de sesgo en la informacion disponible.
- No es una release oficial de Thinking Machines; la licencia Apache-2.0 se hereda del modelo base, con aviso de cambios en `NOTICE`.
- No se incluyen los datos de calibracion (internos) en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JRamirez-UAB/Inkling-2-Mini-EXL3-update
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio anterior: https://huggingface.co/JRamirez-UAB/Inkling-2-Mini-EXL3
- Paper referenciado (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
- Plugin vllm-quantpack: no disponible enlace directo en la informacion proporcionada (instalacion desde PyPI)
