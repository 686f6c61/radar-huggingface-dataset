# 1bit-MONSTER/Qwen3.8-27B-GGUF-loom

## Resumen

Qwen3.8-27B-GGUF-loom es un paquete de despliegue para el checkpoint GGUF `Qwen3.8-27B-UD-Q4_K_XL.gguf` de unsloth, empaquetado por el autor 1bit-MONSTER para el runtime Loom sobre hardware AMD. No se trata de un modelo nuevo ni de un fine-tune: es el mismo checkpoint GGUF sin modificar, acompañado de programas `.loom` y una tarjeta `model.json` que permiten servirlo con `loom-serve`. El paquete se generó en una máquina AMD Ryzen AI Max+ 395 "Strix Halo" (GPU Radeon 8060S, gfx1151) con el flujo de trabajo loom-skills.

El modelo subyacente es Qwen3.8-27B, con 27.000 millones de parámetros y una ventana de contexto de 262.144 tokens por petición según la model card. El paquete añade decodificación especulativa mediante MTP (multi-token prediction) con profundidad 3 activada por defecto, soporte de tool calling estilo OpenAI, modo de razonamiento configurable con cuatro niveles de esfuerzo y una API compatible con `/v1/chat/completions`.

Su relevancia es fundamentalmente práctica: demuestra y cuantifica el rendimiento de Loom frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina, con mejoras de entre el 12 % y el 23 % en decodificación y del 75 % al 84 % en prefill. Está pensado para desarrolladores que quieran ejecutar un modelo de 27B en un mini-PC con memoria unificada AMD, no en GPUs discretas de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo subyacente Qwen3.8-27B); paquete de despliegue Loom con MTP para decodificación especulativa |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens por petición |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, cuantización dinámica de Unsloth); otras no disponibles en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint `Qwen3.8-27B-UD-Q4_K_XL.gguf`) empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: sirve el GGUF de unsloth tal cual. La capa técnica diferencial está en el runtime Loom, que compila y ejecuta el grafo del modelo sobre AMD ROCm mediante IREE, con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). Incorpora decodificación especulativa basada en MTP con profundidad 3, activada por defecto en las mediciones de un solo flujo.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni las fases de alineación (RLHF/DPO) del modelo Qwen3.8-27B subyacente en la información proporcionada. La model card solo documenta el empaquetado y las mediciones de rendimiento, no el entrenamiento.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto; se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.
- Control granular del esfuerzo de razonamiento mediante `reasoning_effort`: low, medium, high y xhigh (valor por defecto xhigh).
- Tool calling estilo OpenAI, con campos `tools` y `tool_calls` en la API.
- Decodificación especulativa MTP con profundidad 3 activada por defecto.
- Concurrencia de hasta 4 peticiones simultáneas.
- Muestreo configurable con `temperature`, `top_p`, `top_k` y `seed`.
- Límite de salida de 4.096 tokens por petición (preset `max_tokens`).
- Entrada de imagen no soportada por Loom, aunque el modelo upstream sí la tenga.
- Audio no aplicable.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre estación de trabajo AMD: con 262.144 tokens de contexto se puede cargar un repositorio mediano completo y mantener conversaciones multi-turno sobre él sin truncar; el prefill de 519 tok/s en documentos de 1k y 459 tok/s en 32k hace viable la indexación repetida.
- Servicio de chat interno para equipos pequeños: la API compatible con OpenAI permite apuntar clientes existentes (SDK de OpenAI, LangChain) al endpoint local; con 4 peticiones concurrentes y 26 tok/s por flujo cubre un grupo reducido de usuarios.
- Automatización de agentes con tool calling: el soporte de `tools`/`tool_calls` y el modo de razonamiento configurable permiten construir pipelines de varios pasos donde el modelo decide qué función invocar y con qué argumentos.
- Procesamiento de documentos largos en local: informes, contratos o expedientes de decenas de miles de tokens se pueden resumir o extraer con una sola petición gracias a la ventana de 262k y a un prefill superior a 500 tok/s en documentos de 1k a 16k.
- Evaluación y benchmarking de runtimes AMD: el paquete incluye la metodología completa (prompts, ajustes, máquina, fecha) y sirve como referencia reproducible para comparar Loom contra llama.cpp ROCm en gfx1151.
- Prototipado de aplicaciones de razonamiento: los cuatro niveles de `reasoning_effort` permiten ajustar el coste computacional por consulta, usando xhigh para problemas complejos y low para consultas simples sin cambiar de modelo.
- Despliegue en hardware de consumo con memoria unificada: un Ryzen AI Max+ 395 con 128 GB de memoria compartida ejecuta el modelo cuantizado a Q4 sin GPU discreta, lo que habilita entornos de desarrollo sin conexión.

## Benchmarks y rendimiento

Mediciones de la model card en AMD Ryzen AI Max+ 395 (Radeon 8060S, Puppy 26.04), mismo GGUF, misma sesión, mediana de 1 sesión, 2026-12-03:

| Métrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 21,7 | 26,2 | +21 % | 13,5 | 194 % ‡ |
| Decode tok/s, contexto 2k | 21,3 | 26,1 | +23 % | 13,4 | 195 % ‡ |
| Decode tok/s, contexto 32k | 20,1 | 22,5 | +12 % | 12,0 | 188 % ‡ |
| Prefill tok/s, documento 1k | 286,7 | 519,2 | +81 % | 880,4 | 59 % |
| Prefill tok/s, documento 2k | 294,6 | 516,5 | +75 % | 876,9 | 59 % |
| Prefill tok/s, documento 8k | 294,2 | 542,2 | +84 % | 856,7 | 63 % |
| Prefill tok/s, documento 16k | 275,6 | 506,4 | +84 % | 831,1 | 61 % |
| Prefill tok/s, documento 32k | 251,6 | 459,6 | +83 % | 784,3 | 59 % |
| 4 flujos, decode agregado tok/s | 39,5 | 46,4 | +17 % | 53,7 | 86 % |
| Tokens especulativos aceptados | — | — | — | n/a | n/a |

Notas de metodología: Loom usó MTP profundidad 3 en las filas de un flujo y llama.cpp ROCm sin drafting; los 4 flujos se midieron sin drafting en ambos motores. El roofline se estima con 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W. El símbolo ‡ indica medición por encima del techo modelado. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el GGUF UD-Q4_K_XL de 27B requiere aproximadamente 16-17 GB en pesos; el pool de memoria de Loom se reserva por adelantado con `--pool_backing=fixed`, por lo que conviene dimensionar la memoria unificada con holgura para el contexto (262k tokens de KV cache añaden varios GB).
- GPU de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), memoria unificada; es la única configuración medida.
- GPU discretas: no se han publicado mediciones para A100, H100 ni RTX 4090 con este paquete.
- Consumer GPU: cabe en GPUs con 24 GB o más de VRAM para la cuantización Q4, aunque el paquete está optimizado para el backend ROCm de AMD.
- Despliegue: `hrx-loom[hf]==0.3.0` instalado con pipx; `loom-fetch` para materializar el paquete y `loom-serve` para servirlo. En hosts con memlock de 8 MiB hay que lanzar con `systemd-run` y `SystemCallFilter=~io_uring_setup` o subir `ulimit -l`.
- Latencia y throughput medidos: 26,2 tok/s de decode en prompt corto, 22,5 tok/s con 32k de contexto, 519 tok/s de prefill en 1k y 46,4 tok/s agregados con 4 flujos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-GGUF-loom (este) | 27B | 262.144 | MIT | GGUF + Loom | Optimizado para ROCm/Strix Halo; MTP profundidad 3; 26,2 tok/s decode medidos |
| unsloth/Qwen3.8-27B-GGUF | 27B | no disponible | no disponible | GGUF | Checkpoint base sin empaquetar; requiere runtime propio (llama.cpp, Ollama) |
| llama.cpp ROCm (ejecutando el mismo GGUF) | 27B | según configuración | MIT (runtime) | GGUF | Referencia de comparación en la model card: 21,7 tok/s decode, 286,7 tok/s prefill |

No se dispone de datos de otros modelos de 27B comparables (por ejemplo, variantes de la familia Qwen o Mistral de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- El paquete no modifica los pesos: hereda todos los sesgos y riesgos de alucinación del modelo Qwen3.8-27B subyacente, sobre los que la model card no aporta información.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe sin evaluación propia.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream la tenga.
- Concurrencia limitada a 4 peticiones simultáneas y salida máxima de 4.096 tokens por petición (preset); ambos límites pueden requerir ajuste para cargas de producción.
- Las mediciones provienen de una sola sesión (mediana de 1) en una única máquina y fecha; la propia model card advierte de un ruido de ±3 % entre ejecuciones del mismo motor.
- Las filas de un solo flujo comparan configuraciones distintas (Loom con MTP, llama.cpp sin drafting), por lo que el margen no aísla únicamente la diferencia de runtime.
- Los valores marcados con ‡ superan el techo roofline modelado, lo que indica que la estimación de ancho de banda o el modelo de rendimiento no capturan del todo el comportamiento real.
- El despliegue requiere ajustes de sistema (memlock, io_uring) que pueden fallar en hosts estándar; la documentación ofrece una alternativa con `systemd-run` sin root.
- No se han publicado evaluaciones de calidad (benchmarks académicos) en la información disponible, solo rendimiento de inferencia.
- Licencia MIT declarada por el autor del paquete; conviene verificar la licencia del checkpoint base de unsloth antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-GGUF-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
