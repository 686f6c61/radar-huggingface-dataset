# Launch80/Qwen3.8-27B-Quark-AWQ-MXFP4-SABER

## Resumen

Qwen3.8-27B-Quark-AWQ-MXFP4-SABER es un conjunto de paquetes de pesos precompilados en formato propio `SBRPACK1` del motor Saber, derivados del checkpoint `amd/Qwen3.8-27B-Quark-AWQ-MXFP4`, que a su vez es una re-cuantizacion con AMD Quark (AWQ, pesos MXFP4) del modelo `Qwen/Qwen3.8-27B`. Lo publica el usuario Launch80 y no constituye un modelo nuevo: es un artefacto de despliegue orientado exclusivamente a GPUs AMD RDNA4 (gfx1201), como las Radeon AI PRO R9700.

El paquete incluye el modelo objetivo (20,8 GB en configuracion tensor-parallel 2, 19,8 GB en TP=1) y un drafter DFlash2 para decodificacion especulativa (7,7 GB), derivado de `tcclaviger/Qwen3.8-27B-DFlash2-FP8` con el `lm_head` del checkpoint objetivo injertado. Los pesos MXFP4 se conservan exactamente como los almacena el checkpoint de AMD (grupo 32, escala E8M0), con `lm_head` en bf16 y parametros de embedding, normas, convoluciones y GDN en bf16 passthrough.

La relevancia es acotada pero clara: permite servir un modelo de 27B con ventana de 262.144 tokens en dos tarjetas RDNA4 de consumo profesional, con decodificacion especulativa que multiplica por 3,5 el throughput en un solo stream (57,9 a 202,9 tok/s). No hay benchmarks de calidad completos sobre estos paquetes; las unicas comprobaciones son pruebas de humo y un GSM8K de 50 items.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con atencion completa, capas GDN (Gated Delta Net) y torre de vision; el checkpoint original es de tipo multimodal |
| Parametros totales | 27B (denominacion del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (`--engine-max-ctx 262144`) |
| Tipos de cuantizacion | Pesos MXFP4 (grupo 32, escala E8M0) en lineales del decoder; activaciones fp8 e4m3 por token (W4A8); KV cache fp8 e4m3; `lm_head` en bf16; drafter con cabeza int2 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `SBRPACK1` (`rank0.pack`/`rank1.pack` + `manifest.json`); no son safetensors ni GGUF |
| Tamano del repo | 56,5 GB |
| Hardware objetivo | AMD RDNA4 (gfx1201) exclusivamente, via motor Saber |
| Tensor parallelism | TP=2 (dos tarjetas) o TP=1 (una tarjeta) |
| Descargas / likes | 98 / 0 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer decoder con atencion completa y capas GDN, con torre de vision que el motor de texto de Saber transporta en bf16 pero no utiliza. AMD lo re-cuantizo con Quark aplicando AWQ sobre pesos MXFP4; las escalas AWQ ya estan plegadas en los pesos y normas del checkpoint. Launch80 re-codifica esos pesos en registros Saber de forma value-exact: la model card afirma que los 608 registros trio por rango son bit-iguales a la dequantizacion propia de Quark, verificados bloque a bloque.

No se aportan datos de entrenamiento (numero de tokens, composicion del dataset, fases de RLHF o DPO) en la informacion disponible; corresponden al modelo Qwen original, no documentados aqui. La innovacion tecnica del paquete es doble: por un lado, la re-codificacion sin perdida a un formato de motor nativo con soporte de tensor parallelism; por otro, el emparejamiento con un drafter DFlash2 que comparte `lm_head` con el objetivo, requisito que el motor impone (rechaza un drafter cuya cabeza difiera). El drafter fue entrenado contra otra cuantizacion del objetivo, lo que reduce la aceptacion a unos 2,8 tokens aceptados por borrador bajo muestreo BetterBench.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con ventana de hasta 262.144 tokens.
- Modo thinking (etiquetas think) segun el checkpoint Qwen3.8 original; las pruebas needle se hicieron con thinking desactivado.
- Tool calling y function calling: verificado en una prueba de humo de 5 prompts de chat y llamada a herramienta.
- Razonamiento matematico basico: GSM8K 50/50 en modo greedy sin drafter, 49/50 con drafter.
- Recuperacion en contexto largo: 20/20 needles a ~35k y ~131k tokens con thinking off.
- Capacidades multimodales: el checkpoint incluye torre de vision, pero el motor de texto de Saber no la usa; no disponible en la practica.
- Decodificacion especulativa con drafter DFlash2 emparejado, con anchos de decodificacion configurables (`--engine-decode-widths 1,5,8`).
- Multilingue: no disponible (no se documentan idiomas).

## Casos de uso

- Servicio de chat en hardware AMD RDNA4: dos Radeon AI PRO R9700 en TP=2 sirven el modelo con 202,9 tok/s por stream con drafter y TTFT p50 de ~47 ms, adecuado para asistentes interactivos de baja latencia en estaciones de trabajo AMD.
- Procesamiento de documentos largos: la ventana de 262.144 tokens y el prefill sostenido (5.160 tok/s a 64k) permiten analizar contratos, informes o bases de codigo completas en una sola pasada.
- Atencion al cliente automatizada multi-turno: con concurrencia 8 y 617,6 tok/s agregados con drafter, un solo par de tarjetas puede sostener varias sesiones simultaneas con contexto largo.
- Agentes con tool calling: la prueba de humo confirma soporte de llamada a herramientas; integrable en pipelines de agentes que requieran contexto extenso y baja latencia de primer token.
- Evaluacion e investigacion en aceleradores AMD: util para medir el rendimiento real de cuantizacion MXFP4 con activaciones fp8 en RDNA4, comparando con las cifras de AMD bajo numericas distintas.
- Despliegue en una sola tarjeta: los paquetes `-tp1` (19,8 GB + 7,7 GB de drafter) permiten servir el modelo en una unica RDNA4 con suficiente VRAM, a costa del throughput de TP=2.
- Extraccion de informacion en contexto masivo: la prueba needle 20/20 a 131k respalda tareas de recuperacion sobre corpus largos, con la cautela de que es una prueba de sanidad y no una evaluacion.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad comparativos; solo pruebas de sanidad y cifras de velocidad. Se reproducen a continuacion las de velocidad (BetterBench `--quick`, 2x Radeon AI PRO R9700, TP=2, 210 W):

| Metrica | Drafter off | Drafter on |
|---|---:|---:|
| Decodificacion mono-stream (tok/s, ponderado) | 57,9 | 202,9 |
| Concurrencia 1 / 2 / 4 / 8 (tok/s agregados) | 57,6 / 111,1 / 201,8 / 334,7 | 185,2 / 293,8 / 455,4 / 617,6 |
| TTFT p50 (ms) | ~41 | ~47 |
| Prefill 2k / 8k / 16k / 32k / 64k (tok/s) | 5326 / 5643 / 5603 / 5536 / 5160 | 5086 / 5428 / 5480 / 5262 / 4972 |

Pruebas de calidad (declaradas como sanidad, no evaluacion):

| Prueba | Resultado |
|---|---|
| GSM8K, 50 items, greedy, sin drafter | 50/50 |
| GSM8K, 50 items, greedy, con drafter | 49/50 |
| Needle test, thinking off | 20/20 a ~35k y ~131k tokens |
| Chat / tool-call smoke test | 5 prompts, sin metricas publicadas |

No se han publicado resultados de benchmarks de calidad completos (MMLU, HumanEval u otros) sobre estos paquetes en la informacion disponible.

## Requisitos de hardware

- GPU: exclusivamente AMD RDNA4 (gfx1201), p. ej. Radeon AI PRO R9700. No funciona en NVIDIA ni en RDNA3.
- VRAM para TP=2: 20,8 GB de pesos objetivo + 7,7 GB de drafter repartidos entre dos tarjetas; con drafter el pool KV a 262k se reduce a 46,7k bloques.
- VRAM para TP=1: 19,8 GB de objetivo + 7,7 GB de drafter en una sola tarjeta; requiere una GPU con al menos ~28 GB utiles para pesos, mas KV fp8.
- No cabe en GPUs de consumo convencionales de 16-24 GB en TP=1 con contexto largo; en TP=2 el reparto por tarjeta es de ~10,4 GB de objetivo.
- Despliegue: unicamente el motor Saber (build de la linea `ws-q27d-drafter`), con `saber serve --engine real`; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: hasta 617,6 tok/s agregados con concurrencia 8 y drafter; 202,9 tok/s mono-stream con drafter; prefill estable en torno a 5.000-5.600 tok/s hasta 64k.
- Latencia: TTFT p50 de ~41 ms sin drafter y ~47 ms con drafter (valores `--quick`, p99 solo indicativo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Saber) | 27B | 262.144 | SBRPACK1, RDNA4, Saber | Apache-2.0 | W4A8, drafter DFlash2, 202,9 tok/s mono-stream |
| amd/Qwen3.8-27B-Quark-AWQ-MXFP4 | 27B | no disponible | MXFP4 Quark, calibrado W4A4 | Apache-2.0 | Checkpoint origen; evaluacion de calidad propia de AMD |
| Qwen/Qwen3.8-27B | 27B | no disponible | safetensors bf16 | Apache-2.0 | Modelo original sin cuantizar; referencia de calidad |
| tcclaviger/Qwen3.8-27B-DFlash2-FP8 | drafter | no disponible | FP8 | Apache-2.0 | Drafter nativo; mayor aceptacion con su par original |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo ni una evaluacion: es un artefacto de pesos para un motor concreto; la calidad hereda del checkpoint Qwen3.8-27B y de la cuantizacion de AMD.
- Numericas distintas de las de calibracion: Saber ejecuta W4A8 (activaciones fp8) y KV fp8, mientras el checkpoint se calibro para W4A4 dinamico y KV bf16; los resultados no reproducen la evaluacion de AMD.
- Sin benchmarks de calidad completos: solo GSM8K de 50 items, needle test y una prueba de humo de 5 prompts.
- Aceptacion del drafter reducida (~2,8 tokens por borrador) por desajuste con la cuantizacion del objetivo; ademas, con drafter el pool KV a 262k baja a 46,7k bloques.
- Compatibilidad rigida: solo RDNA4 gfx1201 y motor Saber; no mezclar paquetes `-tp1` con TP=2, y el motor rechaza un drafter cuya cabeza no coincida byte a byte.
- La torre de vision se transporta pero no se usa; no hay capacidades multimodales reales en este despliegue.
- Idiomas soportados no documentados; sesgos y riesgo de alucinacion no evaluados en esta publicacion.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint AMD y del modelo Qwen original.
- Solo 98 descargas y 0 likes: ecosistema muy reducido, con soporte limitado fuera del repositorio Saber.

## Enlaces

- Hugging Face: https://huggingface.co/Launch80/Qwen3.8-27B-Quark-AWQ-MXFP4-SABER
- Modelo base: https://huggingface.co/amd/Qwen3.8-27B-Quark-AWQ-MXFP4
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter: https://huggingface.co/tcclaviger/Qwen3.8-27B-DFlash2-FP8
- Repositorio del motor Saber: no disponible (enlace no incluido en la model card)
