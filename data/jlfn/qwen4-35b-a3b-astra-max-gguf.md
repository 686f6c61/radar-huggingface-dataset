# Jlfn/Qwen4-35B-A3B-Astra-Max-GGUF

## Resumen

Qwen4-35B-A3B-Astra-Max (GGUF) es una cuantizacion IQ3_S en formato GGUF para llama.cpp de un modelo MoE de 35.896.231.808 parametros totales, con aproximadamente 3B de parametros activos segun la nomenclatura A3B. Lo publica el usuario Jlfn sobre el modelo base ukisai/Swift-Qwen4-35B-A3B, un derivado de la familia Qwen4 con arquitectura MoE (`qwen4exp`) que incorpora adaptadores LoRA ya fusionados en los pesos (Fable-5 Coding Distill, Pi-Agent v4, MemoryCitation M6 y un adaptador de ajuste de comportamiento).

Su relevancia practica radica en que permite ejecutar un modelo MoE de 35B en una GPU de consumo de 12 GB (RTX 4070 SUPER) gracias a una combinacion de cuantizacion agresiva (IQ3_S), una tabla PLE Q8_0 separada, un proyector de vision BF16 y un drafter DFlash2 para decodificacion especulativa. El repositorio documenta mediciones concretas: 2.768 tok/s de prefill en caliente a 128K de contexto y 211 tok/s de decodificacion en codigo corto con un 77,86 % de aceptacion de borrador.

La ficha se centra en la version cuantizada publicada, no en el modelo original sin cuantizar, cuyas especificaciones completas no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), arquitectura GGUF `qwen4exp` |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | Hasta 128K (perfiles medidos a 32K y 128K) |
| Tipos de cuantizacion | IQ3_S (backbone), Q8_0 (tabla PLE/engram), BF16 (proyector de vision), Q8 (drafter DFlash2) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); 911 tensores en el backbone, 16.613.949.664 bytes |

## Arquitectura y entrenamiento

El backbone es un modelo MoE de arquitectura `qwen4exp` cuantizado a IQ3_S (`general.file_type` 26), derivado del shard 1 de `Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S`. Sobre esa base se han fusionado estaticamente cuatro adaptadores LoRA en 250 tensores objetivo: Fable-5 Coding Distill a escala 1,0, Pi-Agent v4 a 0,5, MemoryCitation M6 a 0,45 y un adaptador de ajuste de comportamiento a 1,0. La fusion emplea TSV-M con amortiguacion ortogonal que preserva la arquitectura (salida de expertos compartidos 0,20, QSA 0,65, GDN gate 0,25) y requantizacion DAQ-Q8_0 en los tensores K/IQ. Se parchearon 250 tensores y se requantizaron 74 tensores K/IQ, dejando intactos los tensores de expertos enrutados IQ3_S. La actualizacion media relativa es del 2,4045 % y el coseno medio de delta es 0,8651. No hace falta cargar ningun adaptador `--lora` en tiempo de ejecucion.

El despliegue se complementa con tres artefactos auxiliares: una tabla PLE (engram) Q8_0 de 21.760.487.616 bytes, un proyector de vision BF16 de 902.822.048 bytes y un drafter DFlash2 Q8 de 431.124.544 bytes para decodificacion especulativa. El autor no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, por lo que esos datos se consideran no disponibles.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con comprobacion documentada de chino tradicional sin caracteres exclusivamente simplificados.
- Generacion de codigo: HumanEval 88,41 % y HumanEval+ 84,76 % segun las pruebas del autor.
- Fusion de adaptadores orientados a codigo (Fable-5 Coding Distill), comportamiento agentico (Pi-Agent v4) y citacion de memoria (MemoryCitation M6).
- Capacidades de vision mediante el proyector BF16 `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Decodificacion especulativa con el drafter DFlash2 Q8 (aceptacion medida del 77,86 % en codigo y 64,71 % en prosa).
- Soporte de modo thinking desactivable (las mediciones se hicieron con thinking off).
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistente de programacion en estacion de trabajo local: con 12 GB de VRAM y el perfil de 128K, el modelo decodifica codigo corto a 211 tok/s, lo que permite autocompletado y generacion de funciones en un IDE sin depender de la nube.
- Revision de codigo y generacion de tests en pipelines de CI: los adaptadores de codigo fusionados y el resultado de HumanEval (88,41 %) lo hacen util para tareas de sintesis y evaluacion automatica de parches.
- Agentes multi-paso con memoria y citacion: el adaptador MemoryCitation M6 y el de comportamiento agentico estan integrados en los pesos, lo que facilita tareas de recuperacion y trazabilidad de fuentes en flujos de trabajo locales.
- Procesamiento de documentos con vision: el proyector BF16 permite pasar imagenes (capturas, diagramas, paginas escaneadas) junto con texto en un mismo contexto de hasta 128K tokens.
- Atencion al cliente bilingue ingles-chino: el soporte de ambos idiomas y la ventana de 128K permiten mantener conversaciones multi-turno con historial extenso.
- Analisis de repositorios grandes: el contexto de 128K y el prefill de 2.768 tok/s en caliente permiten cargar ficheros y fragmentos de codigo extensos en una sola pasada.
- Despliegue en entornos con GPU de consumo: el motor `engine-qwen` y el script `run-engine-qwen.sh` permiten levantar el modelo en una RTX 4070 SUPER de 12 GB con cache MoE de 6000-7000 MiB.

## Benchmarks y rendimiento

Resultados de calidad publicados por el autor:

| Benchmark | Resultado |
|---|---|
| HumanEval | 88,41 % |
| HumanEval+ | 84,76 % |

Rendimiento medido en RTX 4070 SUPER 12 GB (IQ3_S, PLE Q8_0, mmproj BF16, drafter DFlash2 Q8 con `n_max` 7, `p_min` 0,5, cutoff acumulado 0,30, K/V NVFP4, cache MoE 6000 MiB, flash-attn activado, decodificacion greedy, 128 tokens, temperatura 0, thinking off):

| Perfil | Prefill 12K frio / caliente | Decode codigo corto | Aceptacion codigo | Decode prosa corta | Aceptacion prosa |
|---|---:|---:|---:|---:|---:|
| 128K contexto, ubatch 2048, batch 4096 | 2.671,88 / 2.768,11 tok/s | 211,22 tok/s | 77,86 % | 107,17 tok/s | 64,71 % |
| 32K contexto, ubatch 4096, batch 4096 | 2.354,88 / 2.978,52 tok/s | 209,01 tok/s | 77,86 % | 108,82 tok/s | 64,71 % |

El codigo corto acepta 5,43 tokens por paso y la prosa corta 2,38 tokens por paso en ambos perfiles. Una sonda adicional a 128K midio 4K de prefill a 2.300,60 tok/s en caliente (1.634,03 en frio), codigo corto a 208,47 tok/s, prosa corta a 106,62 tok/s y chino tradicional a 96,69 tok/s con 38,06 % de aceptacion.

Con el motor `engine-qwen` en la misma GPU y cache MoE de 7000 MiB, se alcanzaron 2.981,2 tok/s de prefill con un prompt de 2.048 tokens y una mediana de 218,3 tok/s de decodificacion.

## Requisitos de hardware

- VRAM para el backbone IQ3_S: 15,5 GiB segun el autor, con la tabla PLE Q8_0 (21,76 GB) y los expertos enrutados residentes en host y cargados bajo demanda mediante DMA fijado (`GGML_CUDA_REGISTER_HOST=1`).
- GPU de referencia en las mediciones: RTX 4070 SUPER de 12 GB, con perfil de 128K y K/V en NVFP4.
- El modelo cabe en GPU de consumo de 12 GB con el perfil documentado; no se proporcionan requisitos para GPUs de mayor capacidad.
- Opciones de despliegue: llama.cpp (formato nativo GGUF) y el motor propietario `engine-qwen` (binario Linux x86-64 con CUDA y Rust, codigo fuente no publicado).
- Script de lanzamiento: `run-engine-qwen.sh` con la configuracion probada de 12 GB.
- Ajustes clave de rendimiento documentados: flash-attn activado, `--lazy-mode on -ot per_layer_token_embd=CPU`, `GGML_CUDA_REGISTER_HOST=1` y `LLAMA_KV_ROWS_DISABLE=1`.
- Throughput estimado: 211-218 tok/s en codigo corto y 107 tok/s en prosa corta en la RTX 4070 SUPER; prefill de 2.300-2.980 tok/s segun perfil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Astra-Max (este) | 35,9B totales, ~3B activos (A3B) | 128K | Apache 2.0 | GGUF IQ3_S + sidecars | LoRA fusionados, vision, drafter DFlash2 |
| Swift-Qwen4-35B-A3B (base) | 35,9B | No disponible | No disponible | No disponible | Modelo base del que deriva esta cuantizacion |
| Qwen4-35B-A3B-GSQ-RCO-IQ3_S | 35,9B | No disponible | No disponible | GGUF IQ3_S | Cuantizacion intermedia antes de la fusion LoRA |

No se dispone de datos comparativos de rendimiento frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declaran ingles y chino como idiomas soportados; el rendimiento en castellano no esta documentado.
- El rendimiento medido corresponde a una unica GPU (RTX 4070 SUPER 12 GB) y a configuraciones concretas; no hay datos para otras GPU ni para despliegues multi-GPU.
- La cuantizacion IQ3_S implica perdida de precision respecto al modelo base; el autor no publica una comparativa de calidad frente al modelo sin cuantizar.
- El motor `engine-qwen` es un binario propietario sin codigo fuente disponible, lo que limita la auditoria y el soporte en produccion.
- La fusion de LoRA no es reversible en el fichero publicado; no se puede desactivar un adaptador en tiempo de ejecucion.
- La tabla PLE Q8_0 ocupa 21,76 GB en disco y los expertos residen parcialmente en host, por lo que el rendimiento depende de la memoria del sistema y del ancho de banda PCIe.
- Riesgo de alucinacion no cuantificado en la informacion disponible; las comprobaciones de citacion del autor son sondas cualitativas, no benchmarks estandarizados.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los adaptadores fusionados no detallan sus condiciones originales en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jlfn/Qwen4-35B-A3B-Astra-Max-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Grafica de barrido de contexto: https://huggingface.co/Jlfn/Qwen4-35B-A3B-Astra-Max-GGUF/resolve/main/speed-bench/astra_ctx.png
- Grafica de prosa Promessi: https://huggingface.co/Jlfn/Qwen4-35B-A3B-Astra-Max-GGUF/resolve/main/speed-bench/astra_promessi.png
