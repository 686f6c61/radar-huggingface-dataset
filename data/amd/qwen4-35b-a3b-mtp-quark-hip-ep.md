# amd/Qwen4-35B-A3B-MTP-Quark-hip-ep

## Resumen

Qwen4-35B-A3B-MTP-Quark-hip-ep es un paquete experimental publicado por AMD que combina el modelo Qwen4-35B-A3B (arquitectura MoE, 35 mil millones de parametros totales con 3 mil millones activos) cuantizado a int4 en formato ONNX, junto con una cabeza MTP (multi-token prediction) propia del modelo para habilitar decodificacion especulativa. El objetivo es acelerar la inferencia en GPU integrada AMD Radeon 8060S (gfx1151, plataforma Strix Halo / Ryzen AI Max+ 395) mediante el backend hip-ep de ONNX Runtime GenAI.

El repositorio no es un modelo listo para produccion, sino un artefacto de investigacion que incluye los grafos ONNX del target y del drafter, los parches del kernel hip-ep necesarios para alcanzar el rendimiento reportado, el harness de evaluacion y el registro completo de mediciones. La licencia es Apache 2.0 y el modelo base es Qwen/Qwen4-35B-A3B.

La relevancia actual radica en que demuestra que la decodificacion especulativa con MTP puede aplicarse sobre hardware consumer AMD con cuantizacion int4 W4A16, logrando una aceleracion de 1,44x a 1,50x sobre decodificacion plana en un prompt de prueba, con un throughput de hasta 94,87 tokens por segundo en modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4-35B-A3B) con cabeza MTP de 1 capa para decodificacion especulativa |
| Parametros totales | 35 mil millones (modelo base) |
| Parametros activos | 3 mil millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 RTN (block 32) para target y cabeza MTP; W4A16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos con ficheros .data asociados), onnxruntime-genai |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35 mil millones de parametros totales y 3 mil millones activos por token. Sobre el se anade una cabeza MTP de una capa, exportada como grafo ONNX independiente, que predice multiples tokens futuros y actua como drafter en un esquema de decodificacion especulativa greedy. El target se cuantiza a int4 RTN con bloque de 32 y se exporta como grafo ONNX con backend hip-ep para GPU AMD.

El paquete incluye varias variantes de grafo del target: `text_spec.onnx` (lm_head en cada fila, argmax en GPU), `text_spec_rb.onnx` con `text_advance.onnx` para rollback de estado, y `text_spec_eng_np.onnx` que integra la busqueda engram dentro del grafo del target (configuracion final). Se aportan parches del kernel hip-ep (agrupacion dp4a GEMV para 2 a 8 filas, regla de hilos por fila y GEMV fp16 por fila) que elevan el rendimiento de 77,8 a 94,87 tokens por segundo. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva con modo thinking activable y desactivable.
- Razonamiento multi-paso mediante el modo thinking del modelo base.
- Decodificacion especulativa greedy con cabeza MTP propia (un draft por paso, umbral de probabilidad top-1 de 0,5).
- Rollback de estado para corregir drafts rechazados (`text_spec_rb.onnx` + `text_advance.onnx`).
- Soporte de vocabulario de draft reducido a 65.536 tokens (`mtp_35b_v64k.onnx`) o vocabulario completo (`mtp_35b.onnx`).
- Inclusión de grafo de visión ONNX en el directorio `target/` (capacidad multimodal del modelo base, aunque no se detalla su uso en el estudio).
- Ejecucion sobre GPU integrada AMD via hip-ep y sobre runtime hipgpu 0.5.3.
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Evaluacion de decodificacion especulativa en hardware AMD consumer: el paquete permite reproducir el estudio completo con `scripts/spec_bench_35b.py` sobre Ryzen AI Max+ 395, comparando decodificacion plana frente a MTP con distintas configuraciones de umbral y rollback.
- Desarrollo de kernels para hip-ep: los parches en `export/hip-ep/` (agrupacion dp4a GEMV, regla de hilos por fila, GEMV fp16) sirven como referencia para optimizar la ruta multi-fila de QMoE en GPUs gfx1151.
- Inferencia local de un MoE de 35B en iGPU: con cuantizacion int4 y 43,1 GB de repositorio, el modelo puede ejecutarse en una plataforma Strix Halo sin GPU dedicada, util para prototipos de razonamiento en local.
- Investigacion sobre cabezas MTP: el grafo `mtp_35b_v64k.onnx` con vocabulario de draft reducido permite estudiar el impacto del tamano de vocabulario del drafter en la tasa de aceptacion y en el throughput.
- Benchmarking de latencia por numero de filas: las herramientas de coste y perfilado en `scripts/` permiten medir el coste de la llamada al target en funcion de 1 a 4 filas (15,6 a 24,1 ms), util para ajustar el numero de drafts por paso.
- Reproducibilidad de estudios de cuantizacion: `export/` incluye scripts de construccion, comprobaciones de procedencia y del cuantizador, y el conjunto de retencion del vocabulario de draft, lo que facilita replicar la exportacion int4 RTN.
- Analisis de no determinismo en decodificacion especulativa: el registro `results/RUNLOG.md` documenta diferencias token a token por empates fp16 a 1 ULP, util para quienes evaluan la estabilidad de outputs especulativos.

## Benchmarks y rendimiento

Mediciones del autor sobre un unico prompt ("How long would it take for a ball dropped from 10 meter height to hit the ground?"), 256 tokens nuevos, greedy, en Ryzen AI Max+ 395 (Radeon 8060S, gfx1151). Cada cifra es media de tres procesos independientes con warm-up y una ejecucion cronometrada.

| Modo | Decodificacion plana (tok/s) | MTP (tok/s) | Aceleracion | Ejecuciones |
|---|---:|---:|---:|---|
| Thinking on | 65,66 | 94,87 | 1,44x | 94,39 / 95,10 / 95,11 |
| Thinking off | 66,01 | 94,36 | 1,43x | 95,01 / 94,09 / 93,97 |
| Thinking on, rollback de estado | 63,80 | 95,91 | 1,50x (1,46x vs 65,66) | 96,01 / 95,72 / 96,00 |

Progresion por etapas (thinking on, mejor ajuste MTP de cada etapa):

| Etapa | MTP (tok/s) | Aceleracion |
|---|---:|---:|
| Runtime del paquete (hipgpu 0.5.3), cabeza 64k, 1 draft | 77,80 | 1,24x |
| hip-ep main fda8b41cc + PR #1628 (dp4a verify rows) | 80,97 | 1,29x |
| + GEMV dp4a agrupado a 2..8 filas | 88,12 | 1,40x |
| Target re-exportado (correccion de mascara engram), mismo build | 86,52 | 1,38x |
| + ruta rapida del harness (`--fast`) | 90,39 | 1,39x |
| + regla de hilos del kernel de filas y GEMV fp16 por fila | 94,1 | 1,44x |
| + busqueda engram dentro del grafo del target, umbral reajustado | 94,87 | 1,44x |

Desglose temporal por iteracion de 1,89 tokens (thinking on): 19,86 ms totales, de los cuales 18,17 ms corresponden a la llamada al target, 0,12 ms al host y 1,56 ms a la llamada al drafter. La llamada al target tarda 15,6 / 18,5 / 22,2 / 24,1 ms para 1 / 2 / 3 / 4 filas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. No se ejecuto Spec-Bench.

## Requisitos de hardware

- GPU: AMD Radeon 8060S (gfx1151) en plataforma Ryzen AI Max+ 395 (Strix Halo). Es el unico hardware validado en el estudio.
- Sistema operativo: Windows.
- Runtime: build de hip-ep (se requiere el build `rows-k` para las cifras finales) y las DLLs de runtime TheRock; el runtime del paquete hipgpu 0.5.3 solo ejecuta `text_spec.onnx` y `text_spec_rb.onnx`.
- Software: Python 3.12, onnxruntime 1.31, onnx, numpy, tokenizers, jinja2.
- Memoria: el repositorio ocupa 43,1 GB; la cabeza MTP pesa 489 MB (`.data`) mas 75 MB (`.lm_head.data`) en la variante de vocabulario reducido, y 488 MB en la de vocabulario completo. No se detalla la VRAM total necesaria para el target.
- No se documenta compatibilidad con GPU NVIDIA, Apple Silicon ni consumer GPU tipo RTX 4090.
- Opciones de despliegue: onnxruntime-genai con backend hip-ep; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 94,87 tok/s con MTP y 65,66 tok/s en decodificacion plana (thinking on) sobre el prompt de prueba.
- Latencia por iteracion: 19,86 ms con 1,89 tokens por iteracion en la configuracion final.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria ni datos de rendimiento de alternativas. El unico punto de comparacion interno es la decodificacion plana del mismo modelo (65,66 tok/s) frente a la decodificacion especulativa con MTP (94,87 tok/s).

## Limitaciones y advertencias

- Paquete marcado explicitamente como "private, experimental": no es un artefacto listo para produccion.
- Las cifras de rendimiento provienen de un unico prompt, 256 tokens nuevos y decodificacion greedy; no se ejecuto Spec-Bench, por lo que la generalizacion es limitada.
- La salida especulativa no siempre es identica token a token a la decodificacion plana: los empates fp16 a 1 ULP dependen de la agrupacion de filas (primera diferencia en el token 47 con thinking on).
- El tuner online de la ruta multi-fila QMoE de hip-ep (12 candidatos por numero de filas, bloqueado tras 108 muestras) provoca que los bits de salida del target cambien entre las primeras ejecuciones de un proceso; la decodificacion plana no se ve afectada.
- Requiere Windows, GPU AMD gfx1151 y un build especifico de hip-ep; no hay soporte documentado para otro hardware.
- No se incluyen en el repositorio los binarios de hip-ep, el paquete de pruebas de GPU del fabricante ni los tensores `mtp.*` del checkpoint (1,6 GiB), que deben obtenerse con `export/fetch_tensors.py`.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo base en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el caracter experimental y la dependencia de parches no fusionados en hip-ep desaconsejan su uso en produccion sin validacion adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amd/Qwen4-35B-A3B-MTP-Quark-hip-ep
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion interna del repositorio: `results/RUNLOG.md`, `results/handoff_2026-12-04.md`, `source/SOURCE.md`
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios externos ni demos.
