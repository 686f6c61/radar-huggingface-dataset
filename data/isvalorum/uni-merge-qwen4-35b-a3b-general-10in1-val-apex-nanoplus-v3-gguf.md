# IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-GGUF

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-GGUF es una cuantizacion GGUF del modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, publicada por IsValorum dentro de su serie APEX de cuantizaciones quirurgicas. El modelo base es un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros con aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura A3B del identificador, orientado a tareas generales y multimodal de texto e imagen a texto (pipeline image-text-to-text).

La relevancia de esta publicacion radica en la cuantizacion selectiva por tensor: en lugar de aplicar un esquema uniforme, se asignan precisiones distintas a componentes criticos (proyecciones de atencion K, V y output en Q8_0, embeddings en Q5_K, cabezal de salida en Q6_K y parametros del camino recurrente en BF16) con el objetivo de conservar calidad en las rutas sensibles mientras se reduce el peso total a aproximadamente 22,31 GiB en el tier NanoPlus.

El modelo esta pensado para inferencia local con llama.cpp y el ecosistema GGUF, y el autor ofrece tiers alternativos con distintas huellas de memoria (MiniPlus de 25,12 GiB, NanoPlus de 22,31 GiB, MicroPlus de 20,67 GiB y PicoPlus de 19,48 GiB). La model card tambien documenta integracion con V-Agent, un agente de escritorio para Windows desarrollado por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con ruta recurrente SSM/PLE y atencion; base Qwen4 segun la nomenclatura del identificador |
| Parametros totales | 35B (segun el identificador del modelo base, 35B-A3B) |
| Parametros activos | 3B (segun la nomenclatura A3B del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF quirurgico por tensor: Q8_0 (attn_k, attn_v, attn_output), Q6_K (output.weight), Q5_K (token_embd.weight), Q4_K (attn_q, attn_qkv_gate), BF16 (ple_conv1d, ple_key, ple_value en blk.1); otros tensores no detallados en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf / llama.cpp); incluye mmproj para proyeccion multimodal, segun tags y tamano de repo (104,3 GB) |

## Arquitectura y entrenamiento

El modelo base combina una arquitectura de mezcla de expertos con parametros activos reducidos (aproximadamente 3B de 35B), lo que permite una inferencia mas economica que un modelo denso del mismo tamano total. La tabla de cuantizacion auditada del GGUF revela componentes propios de una arquitectura hibrida: proyecciones de atencion clasicas (attn_q, attn_k, attn_v, attn_output) junto a una proyeccion combinada attn_qkv_gate en 30 capas, parametros de estado recurrente ssm_a en 30 capas y parametros PLE (ple_conv1d, ple_key, ple_value) mantenidos en BF16 en la capa 1. La model card no documenta detalles sobre el numero de capas total, dimensiones de cabeza, numero de expertos por capa ni la funcion exacta del modulo attn_qkv_gate o del modulo PLE.

No se proporciona informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens procesados, la composicion de los datos ni si hubo fases de RLHF o DPO. La cuantizacion se realizo con metodos de calibracion tipo imatrix, segun los tags de la model card (imatrix, ngram), y el autor indica que el calculo se ejecuto en clusters dedicados financiados completamente por el propio autor. La model card menciona que la tabla de mapeo de tensores fue auditada directamente sobre el GGUF fisico y esta disponible en el archivo tensor-map.tsv del repositorio.

## Capacidades

- Generacion de texto y tareas generales de lenguaje, segun la denominacion General-10in1 del modelo base (cabe suponer una coleccion de capacidades de proposito general, aunque no se detallan).
- Entrada multimodal de imagen y texto a texto (pipeline image-text-to-text), con soporte de proyeccion mmproj en el repositorio.
- Razonamiento y capacidades de proposito general derivadas del modelo base, no documentadas en detalle.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: indirectamente si, por la integracion documentada con V-Agent, que ofrece siete servidores MCP (archivos, comandos, busqueda web DuckDuckGo, navegador autonomo, herramientas de escritorio, descargas HTTP y Hugging Face).
- Capacidades multilingues: no disponible (campo de idiomas vacio en la model card).
- Capacidades especiales: la nomenclatura sugiere soporte de generacion especulativa (tag mtp, de multi-token prediction), y el autor distribuye una aplicacion de escritorio con cuatro motores locales (llama.cpp con CUDA/Vulkan/CPU, Strata/PolyStrata, Strata Rust y Project Maya), pero su funcionamiento concreto no se detalla.

## Casos de uso

- Despliegue local en equipos de sobremesa: con 22,31 GiB en el tier NanoPlus, el modelo puede residir en una GPU consumer de 24 GB (por ejemplo, RTX 4090 o RTX 3090) o en sistemas con 32 GB de RAM y offload parcial, permitiendo uso sin dependencias de la nube.
- Agente de escritorio asistido: la integracion con V-Agent permite ejecutar flujos agenticos con acceso a archivos, comandos, busqueda web y navegador bajo controles de aprobacion por accion, usando el GGUF como motor local.
- Analisis de imagenes y documentos: al aceptar entrada de imagen y texto con el archivo mmproj, el modelo puede describir o interpretar capturas de pantalla y documentos escaneados en el mismo entorno local que procesa el texto.
- Evaluacion de cuantizaciones y estudios de degradacion: investigadores interesados en cuantizacion selectiva pueden comparar tiers (MiniPlus, NanoPlus, MicroPlus, PicoPlus) sobre el mismo modelo base para medir el impacto en calidad de distintos esquemas de precision por tensor.
- Integracion mediante llama.cpp en servidores modestos: el formato GGUF es compatible con llama.cpp y las herramientas derivadas, lo que permite exponer una API compatible con OpenAI en una sola GPU o en CPU con Vulkan.
- Prototipado de razonamiento con decodificacion especulativa: si el modelo base soporta prediccion multi-token (tag mtp), puede servir para probar variantes de decodificacion especulativa en llama.cpp con el tier adecuado a la VRAM disponible.
- Despliegue en entornos Windows sin telemetria: V-Agent documenta inferencia local sin cuenta ni telemetria en su README, lo que encaja con casos de uso sensible a la privacidad con el GGUF como motor principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella del tier NanoPlus: 22,31 GiB para los pesos GGUF, ademas del archivo mmproj para multimodal y la cache KV, que depende de la longitud de contexto (no disponible).
- Tiers disponibles: MiniPlus 25,12 GiB, NanoPlus 22,31 GiB, MicroPlus 20,67 GiB y PicoPlus 19,48 GiB. El repositorio completo pesa 104,3 GB por incluir todos los tiers y el mmproj.
- GPU compatibles en principio: cualquier GPU con 24 GB de VRAM o mas (RTX 4090, RTX 3090, A5000) para el tier NanoPlus con contexto corto; los tiers PicoPlus y MicroPlus reducen la presion para GPUs de 16-20 GB segun la cache KV.
- Cabida en consumer GPU: si, el tier PicoPlus (19,48 GiB) puede entrar en una RTX 4090 de 24 GB con margen limitado para el contexto, mientras que un modelo denso de 35B no cabria en una sola GPU consumer.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent como interfaz de escritorio con motores llama.cpp, Strata, Strata Rust y Project Maya; tambien puede usarse cualquier frontend GGUF compatible con llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-GGUF (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (IsValorum) | Cuantizacion GGUF quirurgica con imatrix; 22,31 GiB en NanoPlus |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | 35B totales / 3B activos | no disponible | Apache 2.0 (segun el GGUF derivado) | Hugging Face (inclusionAI) | Modelo base sin cuantizar |
| Tiers VAL-APEX MiniPlus / MicroPlus / PicoPlus | Mismos parametros | no disponible | Apache 2.0 | Hugging Face (IsValorum) | Misma base con distintas huellas (25,12 / 20,67 / 19,48 GiB) |

No se dispone de informacion sobre modelos comparables de otros desarrolladores con la misma arquitectura o tarea dentro de la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion reduce la precision de los pesos y puede introducir degradacion frente al modelo base sin cuantizar; el impacto real no esta medido en la informacion disponible.
- No se detallan sesgos conocidos, idiomas soportados, longitud de contexto ni rendimiento en benchmarks, lo que dificulta la evaluacion previa a produccion.
- La nomenclatura del identificador (Qwen4, 35B-A3B, frankenstein, qwen4exp) sugiere un modelo derivado o experimental; no hay confirmacion independiente en la informacion proporcionada sobre su origen ni sobre el proceso de entrenamiento.
- La model card parece crear una confianza en la cuantizacion y promueve el agente V-Agent del mismo autor; conviene tratar las afirmaciones sobre calidad sin validacion externa.
- Licencia Apache 2.0 heredada de la base: permitida para uso comercial, aunque se recomienda verificar las condiciones del modelo base inclusionAI.
- El repositorio incluye varios tiers y el mmproj, con 104,3 GB totales; con 0 descargas y 0 likes, el modelo no tiene validacion comunitaria.
- El modulo PLE, los parametros ssm_a y la proyeccion attn_qkv_gate sugieren arquitectura hibrida personalizada: la comprobacion de compatibilidad con versiones concretas de llama.cpp es responsabilidad del usuario.
- No hay datos sobre alucinaciones ni sobre el comportamiento en idiomas distintos del entrenado en el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Tier MiniPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-GGUF
- Tier MicroPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-GGUF
- Tier PicoPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-GGUF
- V-Agent (agente de escritorio del autor): https://github.com/IsValorum/V-Agent
- Descargas de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor: https://ko-fi.com/isvalorum
