# HadrianLabs/Inkling-2-Mini-Hadrian-Compact-GGUF

## Resumen

Inkling-2-Mini-Hadrian-Compact-GGUF es una cuantización GGUF en un único archivo del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por Hadrian Labs. El modelo base emplea una arquitectura MoE con capas recurrentes en bucle (`inkling2_loop`), orientada a generación de texto conversacional y razonamiento con ventanas de contexto muy largas: mantiene la ventana completa de 1.048.576 tokens y la plantilla de chat nativa con control de `reasoning_effort`.

El problema que resuelve esta build es de despliegue: los pesos originales en Q8 ocupan unos 21,3 GiB y las cuantizaciones `Q4_K_M` estándar superan los 16,2 GiB, lo que obliga a descargar capas a CPU en GPUs de 16 GB. Esta versión reduce el archivo a 11,97 GiB (12,85 GB) manteniendo la ventana de contexto completa, de modo que cabe al 100 % en VRAM de una GPU de 16 GB con 2,5–3,5 GiB de margen.

Es relevante ahora porque permite ejecutar un modelo MoE de 26.070.390.272 parámetros totales en hardware de consumo (RTX 5060 Ti 16 GB, 4060 Ti 16G, 4080, 5080 o Apple Silicon de 16–24 GB) con velocidades de decodificación de 64 tok/s y prefill de 1.505 tok/s a 32K de contexto, frente a 35 tok/s y 90 tok/s del baseline con offload. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con capas en bucle (`inkling2_loop`, looped-MoE) |
| Parámetros totales | 26.070.390.272 |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (ventana completa conservada en esta build) |
| Tipos de cuantización | GGUF compacto de 11,97 GiB (12,85 GB); el autor compara con builds MXFP4 de 4 bits (13,27 GiB), `Q4_K_M` (16,21 GiB) y `UD-Q8_K_XL` (21,30 GiB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `Hadrian-Inkling-2-Mini-Compact.gguf`, 12.852.396.160 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con una variante denominada `inkling2_loop`, en la que determinadas capas se ejecutan en bucle (loop layers). La model card de esta cuantización no detalla el número de capas, el número de expertos, la dimensión oculta ni el ratio de activación de parámetros; esos datos no están disponibles en la información proporcionada.

Tampoco se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Lo que sí se documenta es la interfaz de control de razonamiento del modelo base: la plantilla de chat soporta el parámetro `reasoning_effort` con los niveles `none`, `minimal`, `low`, `medium`, `high`, `xhigh` y `max`, lo que permite desactivar las trazas de razonamiento largas para obtener respuestas directas más rápidas. La build de Hadrian Labs no modifica los pesos en términos de arquitectura: es una cuantización del modelo base con relación `quantized`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat nativa.
- Razonamiento con control explícito de esfuerzo mediante `reasoning_effort` (siete niveles, de `none` a `max`).
- Generación de código: el autor reporta 68,0 % de `pass@1` en un subconjunto de 50 problemas de HumanEval.
- Contexto largo: ventana de hasta 1.048.576 tokens, con configuraciones prácticas validadas a 32K y 64K en GPU de 16 GB.
- Compatibilidad con el ecosistema `llama.cpp`, Ollama y LM Studio mediante el formato GGUF.
- Capacidad de razonamiento multi-paso implícita en los niveles altos de `reasoning_effort`; no se documenta soporte explícito de tool calling o function calling en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Multilingüismo: limitado a inglés según los metadatos del Hub.

## Casos de uso

- Asistente conversacional local en estación de trabajo: el modelo cabe al 100 % en VRAM de una GPU de 16 GB con 32K–64K de contexto, por lo que puede mantener conversaciones largas sin offload a CPU ni degradación de latencia.
- Generación de código en local para desarrolladores: con 68,0 % de `pass@1` en HumanEval (subconjunto de 50 problemas) y 64 tok/s de decodificación, es viable como autocompletado y generación de funciones en un flujo de trabajo individual sin enviar código a servicios externos.
- Procesamiento de documentos largos: la ventana de 1.048.576 tokens permite ingerir manuales, contratos o bases de código completas en una sola pasada, aunque en la práctica el autor valida configuraciones de 32K y 64K en 16 GB de VRAM.
- Despliegue en Apple Silicon: con 16–24 GB de memoria unificada el modelo corre por Metal, lo que lo hace adecuado para prototipado y demos en portátiles Mac.
- Servidor de inferencia ligero con `llama-server`: el prefill de 1.505 tok/s a 32K de contexto permite servir peticiones con prompts largos en entornos de un solo usuario o equipos pequeños.
- Evaluación comparativa de cuantizaciones: al publicar el autor métricas de perplejidad y velocidad frente a builds MXFP4, `Q4_K_M` y `UD-Q8_K_XL`, sirve como referencia para decidir el equilibrio entre tamaño y calidad en despliegues con VRAM limitada.
- Integración en Ollama o LM Studio: mediante un `Modelfile` de dos líneas se puede exponer el modelo como endpoint local compatible con clientes conversacionales.

## Benchmarks y rendimiento

Datos declarados por el autor, medidos en una NVIDIA RTX 5060 Ti de 16 GB (PCIe Gen 5) con `llama.cpp`, `temperature=0`, `seed=42` y `reasoning_effort="none"`:

| Build | Tamaño de archivo | Ajuste en 16 GB VRAM | Prefill (PP) | Decode (TG) | WikiText-2 PPL (ctx=512) | HumanEval (n=50, pass@1) |
|---|---:|---|---:|---:|---:|---:|
| Hadrian Compact (esta build) | 11,97 GiB | 100 % VRAM (12,4–13,5 GiB) | 1.505,5 t/s | 64,2 t/s | 7,2925 ± 0,1431 (+0,1223) | 68,0 % (34/50) |
| Build estándar MXFP4 de 4 bits | 13,27 GiB | 100 % VRAM (13,7 GiB) | 986,0 t/s | 64,7 t/s | 7,4260 ± 0,1414 (+0,2558) | — |
| Build estándar `Q4_K_M` | 16,21 GiB | Se desborda de 16 GB | — | — | — | — |
| Baseline de referencia `UD-Q8_K_XL` | 21,30 GiB | Se desborda (4 capas en CPU) | 89,5 t/s | 35,0 t/s | 7,1702 ± 0,1389 | 62,0 % (31/50) |

Notas del autor: en WikiText-2 esta build queda a +0,1223 de perplejidad respecto al baseline de 21,30 GiB, menos de la mitad del impacto de la build MXFP4 de 13,27 GiB (+0,2558). La diferencia de +6,0 puntos porcentuales en HumanEval (34/50 frente a 31/50) está dentro del ruido muestral según el test exacto de McNemar bilateral (p = 0,581). No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,97 GiB de pesos; en la práctica 12,4–13,5 GiB ocupados con 32K de contexto y caché KV `q4_0`, o 12,4 GiB con 8K de contexto y caché KV `Q8_0`.
- GPU recomendadas: una GPU de 16 GB (RTX 5060 Ti, RTX 4060 Ti 16G, RTX 4080, RTX 5080) aloja el modelo al 100 % en VRAM con 2,5–3,5 GiB de margen para 32K–64K de contexto.
- GPU de 12 GB (RTX 3060, RTX 4070, RTX 5070): funciona descargando 1–2 capas finales no-loop a CPU, por ejemplo con `-ot "blk\.2[23]\.ffn_.*_exps=CPU"`. El autor advierte de no descargar a CPU las capas intermedias del bucle `blk.6–17`.
- Apple Silicon: funciona por Metal con 16–24 GB o más de memoria unificada.
- Opciones de despliegue: `llama.cpp` (`llama-server`), Ollama (mediante `Modelfile` con `num_ctx 32768`) y LM Studio.
- Requisito de versión: es necesario `llama.cpp` de finales de noviembre de 2026 o posterior, Ollama o LM Studio con soporte de `inkling2_loop`; las builds antiguas devuelven `unknown model architecture`.
- Latencia y throughput: 64,2 tok/s de decodificación y 1.505,5 tok/s de prefill a 32K de contexto en RTX 5060 Ti; el baseline con offload rinde 35 tok/s de decode y 90 tok/s de prefill.
- Verificación de integridad: SHA-256 completo del archivo `afd21a08bf4320d61a06bfe52e1362bb7e2a90884644ad7aab58435f1efd916a`.

## Comparativa con modelos similares

La información disponible solo permite comparar frente a otras cuantizaciones del mismo modelo base, no frente a modelos de otros autores:

| Modelo / build | Parámetros totales | Contexto | Licencia | Tamaño | Rendimiento reportado |
|---|---|---|---|---|---|
| Hadrian Compact (esta build) | 26.070.390.272 | 1.048.576 | Apache 2.0 | 11,97 GiB | PPL 7,2925; HumanEval 68,0 %; 64,2 t/s decode |
| Inkling-2-Mini MXFP4 4 bits | 26.070.390.272 | 1.048.576 | Apache 2.0 | 13,27 GiB | PPL 7,4260; 64,7 t/s decode |
| Inkling-2-Mini `Q4_K_M` | 26.070.390.272 | 1.048.576 | Apache 2.0 | 16,21 GiB | no disponible |
| Inkling-2-Mini `UD-Q8_K_XL` | 26.070.390.272 | 1.048.576 | Apache 2.0 | 21,30 GiB | PPL 7,1702; HumanEval 62,0 %; 35,0 t/s decode |

No hay datos en la información proporcionada para comparar con modelos de otros autores de tamaño o tarea equivalentes.

## Limitaciones y advertencias

- Idiomas: los metadatos declaran únicamente inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Arquitectura reciente: `inkling2_loop` requiere versiones muy recientes de `llama.cpp`, Ollama o LM Studio; sin ellas el modelo no carga.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad; la perplejidad de 7,29 en WikiText-2 y el 68,0 % de HumanEval no informan sobre fiabilidad factual.
- Sesgos: no se documenta ninguna evaluación de sesgos en la información disponible.
- Control de razonamiento: los niveles altos de `reasoning_effort` generan trazas largas que consumen contexto y aumentan la latencia; el autor recomienda `none` para respuestas directas.
- Offload en GPU de 12 GB: descargar a CPU las capas del bucle `blk.6–17` degrada gravemente el rendimiento; solo deben descargarse capas finales no-loop.
- Licencia: Apache 2.0 permite uso comercial, pero el cumplimiento debe verificar también las condiciones del modelo base `thinkingmachines/Inkling-2-Mini`.
- Métricas no verificadas: los resultados de benchmarks están marcados como `verified: false` en el model-index y proceden de mediciones locales del autor en un único equipo.
- Parámetros activos: no disponibles, lo que impide estimar con precisión el coste computacional por token en comparación con otros MoE.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/HadrianLabs/Inkling-2-Mini-Hadrian-Compact-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de Hadrian Labs: https://github.com/hadrian-labs
