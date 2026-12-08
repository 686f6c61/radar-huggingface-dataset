# amd/Qwen4-35B-A3B-DFlash2-Quark-hip-ep

## Resumen

Qwen4-35B-A3B-DFlash2-Quark-hip-ep es un paquete experimental publicado por AMD que combina el modelo Qwen4-35B-A3B (una arquitectura MoE de 35.000 millones de parámetros totales con 3.000 millones activos, según la nomenclatura del identificador) con un cabezal de decodificación especulativa denominado DFlash2, exportado a ONNX en cuantización int4 y optimizado para el backend hip-ep sobre GPUs integradas de AMD. El modelo base es RadixArk/Qwen4-35B-A3B-Dflash2, y este repositorio constituye una versión cuantizada (int4 RTN, bloques de 32) orientada a ejecución en hardware Strix Halo.

El problema que aborda es el de acelerar la inferencia de un modelo MoE grande en una iGPU consumer mediante decodificación especulativa por bloques: un drafter ligero propone varios tokens candidatos y el modelo objetivo los verifica en una sola pasada multi-fila. AMD reporta una aceleración de hasta 1,71x sobre decodificación plana en un Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), pasando de unos 64 tok/s a unos 109,5 tok/s con el modo de razonamiento activado.

Es relevante ahora porque demuestra que técnicas de decodificación especulativa con rollback de estado y vocabulario de drafter reducido (64k tokens) son viables en GPUs integradas de AMD, un segmento tradicionalmente limitado para modelos de este tamaño. El paquete es explícitamente privado y experimental, e incluye gráficos ONNX, el exportador, el arnés de evaluación y todos los registros de medición del estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B) con drafter especulativo DFlash2 por bloques; grafos ONNX para hip-ep |
| Parametros totales | 35.000 millones (según identificador; no confirmado en la model card) |
| Parametros activos | 3.000 millones (según identificador; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 RTN, bloques de 32 (W4A16 en el drafter) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (+ ficheros .data externos; drafter con .data de 414 MB y .lm_head.data de 75 MB) |

## Arquitectura y entrenamiento

El modelo objetivo es un transformer MoE (Qwen4-35B-A3B) exportado por AMD a ONNX con cuantización int4 RTN en bloques de 32. La innovación principal reside en el drafter DFlash2, un cabezal especulativo por bloques de 7 ranuras que propone hasta k tokens candidatos por iteración. El drafter se exporta en W4A16 ONNX con dos variantes de vocabulario: una completa (5,6 ms por llamada) y una reducida a 65.536 tokens (3,8 ms por llamada, la recomendada). Los grafos objetivo incorporan "taps" que toman la media de los cuatro flujos de hiper-conexión tras las capas 19, 23, 27, 31 y 35, y un mecanismo de rollback de estado (`text_advance_dfl.onnx`) que revierte el estado tras una aceptación parcial.

El proceso de decodificación especulativa funciona así: el drafter genera un bloque de hasta 7 borradores, se cortan en la primera ranura cuya confianza del selector cae por debajo de un umbral t (aplicado a partir del segundo borrador), y el modelo objetivo verifica todas las filas en una sola pasada multi-fila. Sin el rollback de estado, las filas reinyectadas se acumulan y el rendimiento se desploma a 26 tok/s. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento: el modo de razonamiento (thinking) está soportado y se activa o desactiva por configuración, con impactos medidos en el rendimiento especulativo.
- Decodificación especulativa por bloques con hasta 7 borradores por iteración y rollback de estado.
- Verificación multi-fila en una sola pasada del modelo objetivo.
- Ejecución en GPU integrada AMD mediante el backend hip-ep (ROCm).
- Capacidades de visión: el paquete incluye un grafo `vision ONNX` dentro de `target/`, lo que indica soporte multimodal en el modelo objetivo.
- El identificador del modelo sugiere capacidades de código y matemáticas propias de la familia Qwen, pero no se detallan en la model card.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Aceleración de inferencia en hardware consumer AMD: el paquete permite ejecutar un MoE de 35B en una iGPU Strix Halo (Ryzen AI Max+ 395) a ~109 tok/s con razonamiento activado, lo que habilita asistentes locales de baja latencia sin GPU dedicada.
- Despliegue de agentes conversacionales en local: la ventana de contexto no está documentada, pero el uso de decodificación especulativa con verificación multi-fila reduce la latencia por token, algo crítico en bucles de agente con múltiples pasos.
- Investigación en decodificación especulativa: el repositorio incluye el exportador, el arnés (`spec_bench_35b.py`), los grafos y todos los registros JSON de cada ejecución, lo que permite reproducir y extender el estudio con otros drafters o umbrales.
- Prototipado de pipelines ONNX con onnxruntime-genai: los grafos y el `genai_config` permiten integrar el modelo en aplicaciones que ya usan el runtime de generación de ONNX Runtime.
- Evaluación de cuantización int4 en MoE: los grafos y el cuantizador incluidos permiten medir el impacto de la cuantización RTN en bloques de 32 sobre la calidad y la velocidad en hardware AMD.
- Benchmarking de hardware: los registros de latencia por iteración (30,4 ms desglosados en 25,2 ms de verificación, 4,1 ms de drafter y 0,9 ms de avance de estado) sirven como referencia para comparar configuraciones de iGPU y builds de hip-ep.
- Inferencia multimodal local: la presencia de un grafo de visión en `target/` sugiere que el paquete puede emplearse para tareas que combinen texto e imagen, aunque no se detallan en la model card.

## Benchmarks y rendimiento

Los datos provienen de un único prompt ("How long would it take for a ball dropped from 10 meter height to hit the ground?"), 256 tokens nuevos, decodificación greedy, en un Ryzen AI Max+ 395 (Radeon 8060S, gfx1151). No se realizó ninguna ejecución de Spec-Bench.

| Modo | Configuración | Ejecuciones (tok/s) | Media | Plano | Aceleración | Mejor MTP, mismo build |
|---|---|---:|---:|---:|---:|---:|
| thinking on | `dflf:7:t0.6:m1:b` | 109,75 / 109,66 / 109,08 | 109,50 | 63,99 | 1,71x | 94,34 |
| thinking on | `dflf:7:t0.5:m1:b` | 107,66 / 107,29 / 107,61 | 107,52 | — | 1,68x | — |
| thinking off | `dflf:6:t0.55:m1:b` | 101,19 / 101,08 / 101,55 | 101,27 | 64,34 | 1,57x | 93,18 |
| thinking off | `dflf:7:t0.55:m1:b` | 100,12 / 99,73 / 99,06 | 99,64 | — | 1,55x | — |

Desglose por iteración (thinking on, t0.5): 30,4 ms = 25,2 ms de verificación del objetivo + 4,1 ms de llamada al drafter + 0,9 ms de avance de estado, con 3,27 tokens por iteración. Sin rollback, las filas reinyectadas se acumulan y el rendimiento cae a 26 tok/s. Sin gating, la mejor configuración es de 3-4 borradores (99,6 / 99,5 tok/s), con tasas de aceptación por ranura de 0,80, 0,68, 0,44, 0,32, 0,20, 0,13 y 0,08.

## Requisitos de hardware

- GPU: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo iGPU). No se documenta soporte para otras GPUs.
- Sistema operativo: Windows (el arnés se ejecuta en PowerShell).
- Runtime: build de hip-ep con el PR #1862 (los tres commits se incluyen como serie de parches en `export/hip-ep/`) y las DLLs de TheRock.
- Python 3.12 con onnxruntime 1.31, onnx, numpy, tokenizers y jinja2.
- VRAM: no disponible de forma explícita; el repositorio ocupa 43,0 GB, lo que da una idea del espacio de almacenamiento necesario, pero no se detalla el consumo en VRAM durante la inferencia.
- Despliegue: onnxruntime-genai con el backend hip-ep; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~109,5 tok/s con razonamiento activado (1,71x sobre plano) y ~101,3 tok/s sin razonamiento (1,57x sobre plano) en el hardware indicado.
- El checkpoint BF16 del drafter (790 MB) no está incluido y debe obtenerse del repositorio fuente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-Quark-hip-ep (este) | 35B totales / 3B activos (según identificador) | no disponible | Apache 2.0 | Hugging Face (AMD) | Paquete experimental para hip-ep en iGPU AMD |
| RadixArk/Qwen4-35B-A3B-Dflash2 (base) | 35B totales / 3B activos (según identificador) | no disponible | no disponible | Hugging Face | Modelo base sin cuantizar del que deriva este paquete |
| Qwen4-35B-A3B (sin drafter) | 35B totales / 3B activos (según identificador) | no disponible | no disponible | no disponible | Referencia de decodificación plana (~64 tok/s en el mismo hardware) |

No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Paquete explícitamente "privado y experimental": no está pensado para producción y puede contener errores o cambios incompatibles.
- Todos los números de velocidad provienen de un único prompt y 256 tokens generados; no se ejecutó Spec-Bench, por lo que la generalización del rendimiento es limitada.
- Con el modo de razonamiento desactivado, los brazos comparados terminan en longitudes de texto distintas (139-163 tokens), de modo que esas cifras comparan parcialmente textos diferentes.
- La salida especulativa difiere de la decodificación plana a partir del token 83 con razonamiento activado (por empates cercanos en fp16 del objetivo en llamadas multi-fila) y desde el token 1 sin razonamiento.
- El rollback de estado es obligatorio: sin él, el rendimiento cae a 26 tok/s por acumulación de filas reinyectadas.
- El tuner en línea del camino QMoE multi-fila de hip-ep se bloquea tras tres llamadas por número de filas; las mediciones temporizadas se realizan tras un calentamiento completo.
- Dependencia de un build no publicado de hip-ep (PR #1862) y de las DLLs de TheRock; la reproducibilidad requiere compilar esa rama.
- Solo se documenta funcionamiento en Windows sobre Strix Halo; no hay garantías en otras GPUs ni sistemas operativos.
- No se detallan sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el carácter experimental y la falta de validación en benchmarks estándar desaconsejan su uso en producción sin evaluación adicional.
- El checkpoint BF16 del drafter no está incluido en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/amd/Qwen4-35B-A3B-DFlash2-Quark-hip-ep
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- PR de hip-ep #1862: https://github.com/ROCm/hip-ep/pull/1862
