# Mattres/Nanbeige4.3-3B-EXL3-8.0bpw

## Resumen

Nanbeige4.3-3B-EXL3-8.0bpw es una cuantizacion comunitaria en formato EXL3 (ExLlamaV3) del modelo base Nanbeige/Nanbeige4.3-3B, realizada por el usuario Mattres. El modelo original es un transformer causal de 2.278 millones de parametros con arquitectura "looped" (22 capas con 2 bucles de reutilizacion) y una ventana de contexto de 512K tokens, disenado para generacion de texto, conversacion y uso como agente con soporte de tool calling.

La relevancia de esta publicacion concreta es acotada: segun el propio autor, se trata de la primera conversion EXL3 publicada para el modelo 4.3-3B, pensada para integrar el modelo en el motor ExLlamaV3 (generador nativo en Python, batching dinamico/continuo para multiples agentes, cache KV cuantizada y control de cuantizacion por tensor). El autor advierte explicitamente que en su hardware (RTX 5060 Ti 16 GB, Windows 11) el rendimiento es practicamente identico al de llama.cpp Q8_0, por lo que recomienda las cuantizaciones GGUF oficiales para usos generales y limita esta variante a quien necesite especificamente ExLlamaV3.

La cuantizacion emplea 8.0 bits por peso de media (QTIP trellis, codebook `mul1`), con `lm_head` a 6 bpw y embeddings sin cuantizar en BF16, ocupando 4.56 GB en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal "looped" (`NanbeigeForCausalLM`), 22 capas x 2 bucles |
| Parametros totales | 2.278.034.688 (~2.28B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512K tokens (segun model card) |
| Tipos de cuantizacion | EXL3 8.0 bpw (QTIP trellis, codebook `mul1`); `lm_head` a 6 bpw; embeddings en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 / safetensors (ExLlamaV3), `custom_code` |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de tipo `NanbeigeForCausalLM` con una arquitectura "looped" de 22 capas ejecutadas en 2 bucles, lo que reutiliza los pesos de las capas internas para aumentar la profundidad efectiva sin incrementar el numero de parametros. El modelo tiene aproximadamente 2.28B de parametros y una ventana de contexto declarada de 512K tokens. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion es la cuantizacion EXL3 realizada con exllamav3 1.7.4 mediante `convert.py -i <bf16> -o <out> -w <work> -b 8.0`, usando un corpus de calibracion por defecto de 250 filas x 2048 columnas y escalas de salida automaticas. El objetivo del autor es habilitar el motor ExLlamaV3, que aporta generador nativo en Python, batching continuo para varios agentes, opciones de cache KV cuantizada y control de cuantizacion por tensor. Ademas, el modelo admite decodificacion especulativa con un draft model DFlash2 (tambien cuantizable en EXL3 a 4.0 bpw).

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat que soporta `enable_thinking` y `preserve_thinking`.
- Modo "thinking" (etiquetas think) y modo no-thinking rapido, seleccionable en la plantilla de chat.
- Tool calling / function calling con soporte de `tools` y `tool_call_format` en la plantilla de chat.
- Uso como agente con razonamiento multi-paso, seleccion de herramientas, argumentos y follow-up.
- Capacidades de codigo (escritura, reparacion y SQL), logica y matematicas basicas.
- Extraccion estructurada de datos (JSON, CSV) a partir de documentos.
- Capacidades multilingues limitadas a ingles y chino, con comportamiento observado en ruso en pruebas del autor.
- Contexto largo (probado con prompts de ~44 KB en la suite del autor).
- Decodificacion especulativa con draft model DFlash2 (BF16 o EXL3 4.0 bpw).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 512K tokens, y la plantilla de chat permite desactivar el modo thinking para respuestas rapidas en produccion.
- Agentes con tool calling: integracion en flujos agente-LLM donde el modelo selecciona herramientas, genera argumentos JSON validos (probado con `create_event`) y decide cuando no invocar herramientas.
- Batching de multiples agentes en ExLlamaV3: el motor permite batching dinamico/continuo para servir varias sesiones de agente simultaneamente con cache KV cuantizada, reduciendo el coste de memoria por sesion.
- Extraccion de datos estructurados: conversion de facturas y documentos a JSON o CSV, tarea evaluada en la suite interna del autor y adecuada para pipelines de ingesta documental.
- Generacion y reparacion de codigo en pipelines de CI/CD: el modelo escribe y repara codigo y consultas SQL, y puede integrarse como paso de revision o generacion asistida en herramientas de desarrollo.
- Despliegue local en GPU de consumo con decodificacion especulativa: con la cuantizacion EXL3 8.0 bpw y el draft DFlash2 EXL3 4.0 bpw se alcanzan ~202 t/s en una RTX 5060 Ti 16 GB, lo que permite asistentes locales interactivos.
- Asistente de razonamiento en ingles o chino: activando el modo thinking con la configuracion de muestreo recomendada (0.6 / 0.95 / 20) para tareas de razonamiento y chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de velocidad y una evaluacion interna de calidad:

| Configuracion | Decode t/s | Aceptacion draft |
|---|---:|---:|
| EXL3 8.0 bpw, sin draft | 55.3 | — |
| EXL3 8.0 bpw + DFlash2 BF16 draft, `num_draft_tokens=7` | 181.3–183.5 | 54.6% |
| EXL3 8.0 bpw + DFlash2 EXL3 4.0 bpw draft, `num_draft_tokens=7` | 201.0–204.3 | 54.6% |
| Referencia: llama.cpp Q8_0 oficial GGUF, sin draft | 53.9 | — |
| Referencia: llama.cpp Q8_0 + DFlash2 Q4_K_M GGUF draft | 201.9 | 59.2% |

Condiciones de medicion: RTX 5060 Ti 16 GB, Windows 11, driver 621.47, torch 2.13.0+cu132, Python 3.13, exllamav3 1.7.4, `cache_size=8192` (KV fp16), decodificacion greedy, 65 tokens de prompt a 400 tokens generados, stream unico.

Calidad en suite interna de 25 tareas de agente (auto-graded sobre 23 puntos, modo no-thinking, greedy):

| Modelo | Puntuacion |
|---|---:|
| EXL3 8.0 bpw (esta cuantizacion) | 11.22 / 23 |
| llama.cpp Q8_0 oficial GGUF | 11.38 / 23 |

Diferencias observadas: `parse_duration` 2/9 vs 7/9 tests unitarios, extraccion JSON de facturas 0 vs 0.6; el resto de tareas con el mismo patron pass/fail en la gran mayoria. La salida EXL3 fue algo mas verbosa (3910 vs 2971 tokens generados).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 4.56 GB (4.24 GiB); con cache KV fp16 de 8192 tokens el consumo total cabe en una GPU de 8 GB, y comodamente en 16 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia del autor); cualquier GPU NVIDIA con al menos 8 GB de VRAM para contexto moderado; A100/H100 para contextos muy largos o batching intensivo.
- Cabe en GPU de consumo: si, en RTX 3060/4060/5060 con 8-16 GB y en GPUs superiores.
- Opciones de despliegue: ExLlamaV3 (motor objetivo de esta cuantizacion, con generador Python y batching continuo); para llama.cpp, Ollama o LM Studio el autor recomienda las cuantizaciones GGUF oficiales de Nanbeige.
- Latencia y throughput: ~55 t/s sin draft y ~202 t/s con draft DFlash2 EXL3 4.0 bpw en RTX 5060 Ti 16 GB (single stream, 65 prompt tokens a 400 generados). El bloque completo de 7 tokens draft es el optimo; ventanas de 3-6 suben la aceptacion al 57-75% pero bajan la velocidad a 128-168 t/s; `dynamic_draft_tokens` fue mas lento (123-170 t/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-EXL3-8.0bpw (esta) | 2.28B | 512K | EXL3 8.0 bpw | Apache 2.0 | Solo para ExLlamaV3; ~202 t/s con draft en RTX 5060 Ti |
| Nanbeige/Nanbeige4.3-3B (base BF16) | 2.28B | 512K | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar |
| Nanbeige/Nanbeige4.3-3B-GGUF (oficial) | 2.28B | 512K | GGUF (Q8_0, etc.) | Apache 2.0 | Recomendado por el autor para llama.cpp/Ollama/LM Studio; Q8_0 + draft Q4_K_M ~201.9 t/s |
| Nanbeige/Nanbeige4.3-3B INT4/INT8/FP8 (oficial) | 2.28B | 512K | safetensors | Apache 2.0 | Cuantizaciones oficiales mas simples de desplegar |
| Mattres/Nanbeige4.3-3B-Dflash2-EXL3-4.0bpw | draft | — | EXL3 4.0 bpw | no disponible | Draft model para decodificacion especulativa (540 MiB) |

## Limitaciones y advertencias

- El autor recomienda explicitamente no usar esta cuantizacion salvo que se necesite ExLlamaV3: en su hardware la velocidad es equivalente a llama.cpp Q8_0 y la calidad ligeramente inferior en la suite interna (11.22 vs 11.38 sobre 23).
- No hay barrido publicado de KL o perplejidad para esta conversion; las comprobaciones de calidad son smoke tests y una suite interna de 25 tareas, muestra pequena.
- La salida EXL3 resulto mas verbosa que la de llama.cpp en la suite del autor (3910 vs 2971 tokens), lo que puede afectar coste y latencia en produccion.
- Idiomas oficiales limitados a ingles y chino; el comportamiento en otros idiomas (ruso en las pruebas) no esta garantizado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; en tareas de extraccion JSON de facturas el modelo obtuvo 0 puntos en la suite del autor.
- Requiere `custom_code` y el motor ExLlamaV3 (v1.7.4 o superior); no es directamente usable en llama.cpp, Ollama o LM Studio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Nanbeige4.3-3B, tambien Apache 2.0 segun los metadatos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria extensa de esta conversion.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Mattres/Nanbeige4.3-3B-EXL3-8.0bpw
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF oficiales: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Draft model DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Draft model DFlash2 EXL3 4.0 bpw: https://huggingface.co/Mattres/Nanbeige4.3-3B-Dflash2-EXL3-4.0bpw
- ExLlamaV3 (repositorio): https://github.com/turboderp-org/exllamav3
