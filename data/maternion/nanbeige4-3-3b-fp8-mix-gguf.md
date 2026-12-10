# maternion/Nanbeige4.3-3B-FP8-MIX-GGUF

## Resumen

Nanbeige4.3-3B-FP8-MIX-GGUF es una cuantizacion en formato GGUF del modelo Nanbeige4.3-3B-FP8, publicado por el usuario maternion. El modelo original lo desarrolla Nanbeige, un laboratorio chino que mantiene una familia de modelos orientados a tareas de agente y razonamiento. Este repositorio concreto empaqueta los pesos en GGUF con mezcla de cuantizaciones (fp8 y q8_0) para poder ejecutar el modelo con llama.cpp, manteniendo compatibilidad con motores como SGLang y vLLM.

El modelo base es un transformer de aproximadamente 4.170 millones de parametros totales (3B de parametros no de embedding, segun la model card), con una ventana de contexto de hasta 524.288 tokens (512K). Esta pensado para cargas de trabajo de agente, uso de herramientas y razonamiento multi-paso, con soporte de modo thinking y plantilla de chat configurable.

Su relevancia practica radica en que permite desplegar un modelo de 3B con contexto muy largo en hardware modesto gracias a la cuantizacion GGUF, y a la vez conservar las capacidades de tool calling y razonamiento del modelo original. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de atencion no disponibles) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | hasta 524.288 tokens (512K) |
| Tipos de cuantizacion | mezcla GGUF: fp8 y q8_0 (repositorio MIX); el modelo base ofrece FP8, INT8, INT4 y GGUF |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 5,4 GB); el modelo base FP8 ocupa 4,84 GiB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer con hasta 512K tokens de contexto y 3B parametros no de embedding. La model card del modelo base FP8 describe una cuantizacion de pesos por bloques finos de 128x128 en FP8 (E4M3) con cuantizacion dinamica de activaciones, y cache KV en fp8_e4m3, orientada a GPUs NVIDIA con Tensor Cores FP8 nativos (Hopper, Ada Lovelace y Blackwell).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La plantilla de chat incluye opciones `enable_thinking` y `preserve_thinking`, lo que indica que el modelo fue entrenado con trazas de razonamiento y soporte de uso de herramientas. Esta version GGUF de maternion combina cuantizaciones fp8 y q8_0 para equilibrar tamano y fidelidad en llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo thinking activable o desactivable mediante `enable_thinking`.
- Uso de herramientas (tool calling / function calling) con formato XML recomendado y JSON alternativo.
- Razonamiento multi-paso y flujos de agente, con `preserve_thinking` para conservar trazas entre turnos.
- Contexto largo de hasta 512K tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Tareas de codigo y agentes de programacion segun los escenarios indicados en la model card.
- Compatibilidad con API compatible con OpenAI a traves de SGLang y vLLM.

## Casos de uso

- Agentes de codigo en produccion: con `preserve_thinking` activado y tool calling en formato XML, el modelo puede encadenar pasos de edicion, ejecucion de tests y correccion dentro de un pipeline de CI/CD, manteniendo el razonamiento entre turnos.
- Atencion al cliente automatizada: la ventana de 512K tokens permite gestionar conversaciones multi-turno con historial extenso y documentacion de producto adjunta sin truncar contexto.
- Analisis de documentos largos: resumen y extraccion de informacion de contratos, informes o expedientes que superan los 100.000 tokens en una sola pasada.
- Asistentes de oficina multi-turno: la model card recomienda `preserve_thinking` para tareas de oficina, lo que encaja con asistentes que gestionan correo, calendario y documentos a lo largo de sesiones largas.
- Despliegue en hardware de consumo: al estar en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU de gama media o incluso en CPU, util para prototipos y entornos sin aceleradores de datacenter.
- Razonamiento matematico y logico: el modo thinking permite generar cadenas de razonamiento antes de responder, apropiado para problemas de varios pasos.
- Servicio de inferencia compatible con OpenAI: mediante SGLang o vLLM se expone un endpoint `/v1` que permite integrar el modelo en aplicaciones existentes sin cambiar el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 5,4 GB; con cuantizacion q8_0 el modelo ronda los 4-5 GB de pesos, por lo que la inferencia completa cabe en GPUs con 8 GB o mas, dejando margen para cache KV.
- El contexto de 512K tokens exige mucha memoria para la cache KV; con fp8_e4m3 la cache es mas compacta, pero contextos muy largos requieren GPUs de datacenter con 40-80 GB.
- GPUs recomendadas para FP8 nativo: NVIDIA H100, H800, H20, L40S, RTX 4090 y Blackwell (SM89+).
- En consumer GPU: cabe en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8-12 GB para contextos moderados; en CPU via llama.cpp es viable con RAM suficiente.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; SGLang y vLLM para el modelo FP8 con `--kv-cache-dtype fp8_e4m3` y parsers `nanbeige` de razonamiento y tool calling.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-FP8-MIX-GGUF (este) | 4.170 M totales | 512K | Apache 2.0 | GGUF (fp8/q8_0) | Cuantizacion de terceros, orientada a llama.cpp |
| Nanbeige4.3-3B (base) | 3B no embedding | 512K | Apache 2.0 | BF16, FP8, INT8, INT4, GGUF, DFlash2 | Modelo oficial con todos los formatos |
| Nanbeige4.3-3B-FP8 | 3B no embedding | 512K | Apache 2.0 | FP8 | Version oficial para SGLang y vLLM |
| Alternativas de 3B con contexto largo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en tareas de conocimiento factual y contextos muy largos.
- La cuantizacion GGUF mixta (fp8/q8_0) puede introducir degradacion respecto al modelo BF16 original, sobre todo en razonamiento complejo.
- El contexto de 512K es costoso en memoria; sin GPUs con suficiente VRAM la ventana efectiva se reduce drasticamente.
- Es una cuantizacion no oficial publicada por un tercero (maternion); conviene validar la calidad frente al modelo base antes de usarla en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datasets de entrenamiento, no documentadas aqui.
- El modelo esta marcado como conversacional y orientado a agentes; no se documentan capacidades de vision ni audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/maternion/Nanbeige4.3-3B-FP8-MIX-GGUF
- Modelo base FP8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-FP8
- Modelo base BF16: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Version INT8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT8
- Version INT4: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Version GGUF oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Version DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Organizacion en Hugging Face: https://huggingface.co/Nanbeige
- ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub: https://github.com/Nanbeige/
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
