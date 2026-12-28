# marcelo25/Qwen4-35B-A3B-Basalt-Ampere

## Resumen

Qwen4-35B-A3B-Basalt-Ampere es un paquete autocontenido en formato `.basalt` del modelo Qwen4-35B-A3B, un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos, desarrollado originalmente por Qwen y empaquetado por el usuario marcelo25. El paquete se ha construido a partir de la cuantizacion UD-Q4_K_XL en formato GGUF de unsloth y esta disenado para ejecutarse en GPU de arquitectura Ampere (sm_86), como la RTX 3090, asi como en arquitecturas posteriores.

La relevancia de este paquete radica en que integra en un unico archivo todos los componentes necesarios para la inferencia: pesos cuantizados, tokenizer, protocolo de chat, torre de vision (mmproj) y un borrador especulativo DFlash 2 de RadixArk con su vocabulario de draft. Ademas, almacena las hyper-connections en int8 (`hc8`) para compatibilidad con Ampere, lo que permite desplegar un modelo de 35B con ventana de contexto de hasta 1.048.576 tokens en una GPU de consumo de 24 GB.

El modelo esta publicado bajo licencia Apache-2.0, con 3.623 descargas y 2 likes en Hugging Face, y su fecha de creacion es el 18 de diciembre de 2026, con ultima actualizacion el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer MoE, segun la model card) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); hyper-connections en int8 (`hc8`); KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (35,7 GiB, archivo unico autocontenido); derivado de GGUF UD-Q4_K_XL |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos, identificado en la model card con la arquitectura `qwen4exp`. El paquete Basalt no modifica los pesos del modelo base, sino que los redistribuye en un formato de archivo propio que agrupa pesos, tokenizer, protocolo de chat, torre de vision (mmproj-BF16) y un borrador especulativo DFlash 2 de RadixArk. Las hyper-connections se almacenan en int8 (`hc8`), lo que permite la ejecucion en GPU Ampere (sm_86) y posteriores, mientras que los paquetes NVFP4 y MXFP8 requieren Ada o Blackwell (sm_89+).

La conversion se realizo con la herramienta `tools/convert` de Basalt en modo GGUF con DFlash 2 adjunto, en diciembre de 2026. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. Como innovaciones tecnicas destacables, el paquete incorpora decodificacion especulativa mediante el borrador DFlash 2 con `spec: 8`, soporte de vision dinamica (`vision: "dynamic"`) y gestion de KV cache en int8 con opciones `kv-resident` y `kv-disk` para contextos de hasta 1M tokens.

## Capacidades

- Generacion de texto y razonamiento mediante el modelo base Qwen4-35B-A3B.
- Capacidades de vision, gracias a la torre de vision mmproj-BF16 incluida en el paquete.
- Decodificacion especulativa con DFlash 2, que acelera la generacion single-stream (aproximadamente 145 tokens/s en una RTX 3090).
- Compatibilidad con API estilo OpenAI y Anthropic (`/v1/chat/completions`) a traves del servidor Basalt.
- Gestion flexible de contexto: hasta 1M tokens con KV cache en int8, permitiendo `kv-resident` y `kv-disk` para no requerir toda la cache en VRAM.
- Ejecucion en GPU Ampere (sm_86) y posteriores, incluyendo RTX 3090.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).

## Casos de uso

- Inferencia de larga duracion en GPU de consumo: el paquete permite ejecutar un modelo MoE de 35B en una RTX 3090 de 24 GB colocando aproximadamente 19,6 GiB de pesos en VRAM (expertos residentes con un pequeno complemento en RAM), lo que lo hace adecuado para desarrolladores que no disponen de hardware profesional.
- Analisis de documentos extensos: la ventana de contexto de hasta 1M tokens permite procesar libros completos o repositorios de codigo en una sola pasada, con KV cache en int8 y opciones de `kv-disk` para gestionar la memoria.
- Asistentes con vision: la inclusion de la torre de vision (mmproj) permite tareas de descripcion de imagenes, extraccion de informacion de capturas o soporte multimodal en un unico archivo.
- Generacion de texto acelerada: el borrador DFlash 2 con especulacion de 8 tokens decodifica a unos 145 tokens/s single-stream en una RTX 3090, adecuado para interfaces conversacionales interactivas.
- Despliegue via API compatible con OpenAI y Anthropic: el servidor Basalt expone los endpoints estandar, facilitando la integracion en aplicaciones existentes sin reescribir clientes.
- Prototipado y evaluacion de modelos MoE: investigadores y desarrolladores pueden evaluar el comportamiento de Qwen4-35B-A3B en un entorno de archivo unico sin gestionar multiples shards o dependencias externas.
- Ejecucion en entornos Windows: el lanzador opcional basalt-launcher gestiona el arranque, la espera de `/health` y la parada del servidor, simplificando el despliegue en estaciones de trabajo Windows.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,6 GiB de pesos en VRAM en configuracion con expertos residentes y un pequeno complemento en RAM, segun datos medidos en una RTX 3090 de 24 GB.
- GPU recomendadas: RTX 3090 (24 GB, sm_86) como caso de referencia; tambien compatible con arquitecturas posteriores a Ampere. Los paquetes NVFP4 y MXFP8 requieren Ada o Blackwell (sm_89+), pero este paquete no.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB) y tarjetas similares con 24 GB o mas.
- Opciones de despliegue: servidor Basalt (`basalt serve --config`), con soporte para `basalt-launcher` en Windows. No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: aproximadamente 145 tokens/s single-stream con especulacion DFlash 2 en una RTX 3090 con contexto configurado a 400.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt-Ampere | 35B total / 3B activo | Hasta 1M | Apache-2.0 | `.basalt` (desde GGUF UD-Q4_K_XL) | Paquete unico con vision y drafter DFlash 2; compatible Ampere |
| Qwen4-35B-A3B (base) | 35B total / 3B activo | No disponible | No disponible | No disponible | Modelo original de Qwen |
| unsloth/Qwen4-35B-A3B-GGUF | 35B total / 3B activo | No disponible | No disponible | GGUF (dos shards) | Fuente de los pesos; UD-Q4_K_XL; incluye mmproj-BF16 |
| Paquetes Basalt NVFP4 / MXFP8 | 35B total / 3B activo | No disponible | No disponible | `.basalt` | Requieren Ada o Blackwell (sm_89+), no compatibles con Ampere |

No se dispone de datos de benchmarks para establecer una comparativa de rendimiento numerica.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; no se han publicado evaluaciones al respecto.
- Limitaciones de contexto o idioma: los idiomas soportados no estan especificados. Aunque el contexto soporta hasta 1M tokens, el uso real a 400.000 tokens en una RTX 3090 requiere configurar `kv-resident` y `kv-disk` para que la KV cache no tenga que caber entera en VRAM.
- Restricciones de licencia: Apache-2.0, sin restricciones conocidas para uso comercial segun la licencia publicada; deben respetarse las condiciones de Apache-2.0.
- Caveat de hardware: en Ampere es necesario usar una build de Basalt con soporte Ampere, como Basalt-Ampere (fork independiente para sm_86). Las cuantizaciones NVFP4 y MXFP8 del paquete Basalt no funcionan en Ampere.
- Requisito de contexto: el valor de `max-context` debe ajustarse a las capacidades de la GPU y la RAM disponibles; 400.000 tokens es el valor habitual en la configuracion de ejemplo para RTX 3090.
- Dependencia de herramientas externas: el lanzador basalt-launcher en Windows es opcional; no es necesario para usar el paquete con `basalt serve`.

## Enlaces

- Hugging Face: https://huggingface.co/marcelo25/Qwen4-35B-A3B-Basalt-Ampere
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Fork Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere
- Lanzador basalt-launcher: https://github.com/MarcelodeFreitas/basalt-launcher
- Cuantizacion GGUF de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Borrador DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
