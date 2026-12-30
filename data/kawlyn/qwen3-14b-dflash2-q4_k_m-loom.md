# Kawlyn/qwen3-14b-dflash2-q4_k_m-loom

## Resumen

`Kawlyn/qwen3-14b-dflash2-q4_k_m-loom` es un paquete compilado para HRX Loom `v0.3.0` que combina el modelo denso Qwen3-14B (cuantizado en `Q4_K_M` GGUF) con un drafter de decodificacion especulativa DFlash2 de profundidad 3, pensado para GPUs AMD de consumo de las arquitecturas RDNA3 y RDNA4. Lo publica el usuario Kawlyn como bundle listo para `lemonade` / `loom-serve`, con kernels ajustados para `gfx1201` y `gfx1103`.

El objetivo del paquete es acelerar la inferencia del modelo base mediante decodificacion especulativa verificada en hardware AMD no soportado habitualmente por los stacks CUDA de referencia, manteniendo la licencia Apache 2.0 del modelo original. El repo ocupa 10.1 GB e incluye tanto los pesos del modelo base `Qwen3-14B-Q4_K_M` (9.40 GB) como el drafter `Qwen3-14B-DFlash2-GGUF` en `Q4_K_M`, reservando 5.6 GiB de workspace adicional para la verificacion especulativa.

Es relevante ahora por su enfoque en hardware RDNA3/RDNA4 asequible (RX 9070 XT, Legion Go Z1 Extreme, Radeon 780M), donde el autor reporta entre 1.75x y 2.08x de mejora en velocidad respecto a la inferencia densa sin especulacion, con una ventana de conversacion limitada a 4096 tokens por las restricciones de VRAM del build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3: L=40, H=5120, heads=40/8) + drafter especulativo DFlash2 `d=3` |
| Parametros totales | 1.875.055.872 (metadatos del Hub); 14B nominales del modelo base |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en el preset `chat` del build por defecto (15.92 GiB) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (modelo base y drafter) |
| Idiomas soportados | no disponibles (heredados del modelo base Qwen3-14B) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, empaquetado como bundle HRX Loom (`loom-serve`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-14B en configuracion densa: 40 capas, dimension oculta 5120, 40 cabezas de atencion con 8 cabezas KV (GQA). Sobre el se anade un drafter DFlash2 de profundidad 3 (`oneiron-dev/Qwen3-14B-DFlash2-GGUF`, tambien en `Q4_K_M`) que genera borradores de tokens que el modelo principal verifica en paralelo, reduciendo el coste por token generado en tarjetas donde el ancho de banda de memoria es el cuello de botella.

El bundle incluye un parche para RDNA3 (`gfx1103`) en `program/llm.loom` que redirige los lanzamientos de `t16_q8_r32` con `k=17408` (que usaban 207 VGPRs y provocaban el fallo `AMDGPU/052`) a los kernels `t8_q8` existentes, eliminando las dos definiciones no usadas. No se dispone de informacion sobre el dataset de entrenamiento, uso de RLHF/DPO o datos de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y multilingue (heredado de Qwen3-14B; el listado de idiomas no esta detallado en la ficha).
- Razonamiento y modo de pensamiento: la model card reporta "0 think leaks" en las pruebas de usabilidad; el modelo base usa etiquetas think.
- Generacion de codigo: evaluado en el informe con un benchmark propio de codigo (115.3 tok/s en RX 9070 XT).
- Soporte de JSON y tool calling: 8/8 en la evaluacion de usabilidad del autor.
- Seguimiento de instrucciones (IFEval): 10/10 en el informe del autor.
- Decodificacion especulativa integrada mediante DFlash2 (`depth 3`) con ventana de verificacion.
- Capacidad de ejecucion en iGPUs y APUs AMD (RDNA3 `gfx1103`), incluidas configuraciones con GTT.

## Casos de uso

- Asistente de codigo local en GPU AMD de consumo: el bundle esta optimizado y verificado en RX 9070 XT, Legion Go Z1 Extreme y Radeon 780M. La decodificacion especulativa DFlash2 reduce la latencia de generacion de codigo (hasta 115.3 tok/s en la RX 9070 XT segun el autor), lo que lo hace practico para autocompletado y refactorizacion interactiva en editors de codigo.
- Despliegue portatil en consolas de juegos y equipos compactos: el Z1 Extreme con 12 GB GTT y la Radeon 780M iGPU del autor ejecutan el modelo a 19.4 tok/s y 7.9 tok/s respectivamente, lo que permite usar el asistente sin GPU dedicada.
- Agentes locales con tool calling: el soporte de JSON y function calling verificado por el autor (8/8 en herramientas) permite integrar el modelo en flujos de agente en local, con el contexto de 4096 tokens suficiente para tareas de uno o varios pasos cortos.
- Generacion JSON estructurada en pipelines: la evaluacion de IFEval completa (10/10) y la ausencia de fugas de las etiquetas think lo hacen adecuado para tareas de extraccion de datos y salidas con esquema fijo.
- Evaluacion comparativa de inferencia especulativa en hardware AMD: el bundle incluye el drafter y las anotaciones de rendimiento, por lo que sirve como referencia reproducible para estudiar el impacto de DFlash2 en RDNA3/RDNA4.
- Educacion e investigacion en cuantizacion y despliegue GGUF: al incluir base y drafter en un mismo paquete con Loom, permite experimentar con cuantizacion `Q4_K_M` y decodificacion especulativa sin preparar el pipeline de fusión manualmente.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados independientemente):

| Plataforma | Code (tok/s) | Essay (tok/s) | Mejora vs denso | Prefill 1K (tok/s) | TTFT | Carga | Usability |
|---|---|---|---|---|---|---|---|
| RX 9070 XT (RDNA4, Loom FP16) | 115.3 | 77.8 | +83.6 % / 1.84x | 3,459 | 37.6 ms | 2.54 s | 18/18 (8/8 JSON/Tools, 10/10 IFEval, 0 think leaks) |
| Legion Go Z1 Extreme (RDNA3) | 19.4 | 13.9 | +74.8 % / 1.75x | 274.2 | no disponible | 2.49 s | 18/18 |
| Radeon 780M (RDNA3) | 7.9 | 5.8 | +107.9 % / 2.08x | 247.7 | no disponible | 2.66 s | 18/18 |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: 15.92 GiB para el build por defecto, compuesto por 9.4 GiB de pesos, 5.6 GiB de workspace del drafter y 0.7 GiB de cache KV. El autor indica que no cabe en tarjetas de 8 GB (por ejemplo, RX 9060 XT).
- GPUs verificadas: RX 9070 XT (16 GB, `gfx1201`), Legion Go Z1 Extreme (`gfx1103`, 12 GB GTT) y Radeon 780M iGPU (`gfx1103`).
- Cabe en GPU de consumo AMD RDNA3/RDNA4 con 16 GB o 12 GB GTT; no en tarjetas de 8 GB.
- Despliegue: `lemonade pull Kawlyn/qwen3-14b-dflash2-q4_k_m-loom`, con `loom-serve` y libreria `hrx-loom`; tambien puede usarse el GGUF base con `llama.cpp` si se desea prescindir de Loom (compatibilidad con el drafter especulativo no detallada).
- Latencia y throughput estimados: segun los datos del autor, 37.6 ms de TTFT en RX 9070 XT; no se indican metricas de latencia p95 ni uso de memoria pico medidas por terceros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Kawlyn/qwen3-14b-dflash2-q4_k_m-loom` | 14B nominal (1.875B pesos en el repo) | 4.096 tokens en el preset `chat` | Hasta 115.3 tok/s en RX 9070 XT sobre benchmark de código del autor; sin MMLU/HumanEval | Apache 2.0 | Hugging Face, bundle HRX Loom |
| `Qwen/Qwen3-14B` (base) | 14B | Contexto nativo del modelo base (no detallado aqui) | Sin benchmarks publicados en esta ficha | Apache 2.0 | Hugging Face, pesos safetensors |
| `ggml-org/Qwen3-14B-GGUF` | 14B | Configurable en `llama.cpp` | Depende del runtime; sin datos en esta informacion | Apache 2.0 | Hugging Face, GGUF |

No se dispone de modelos comparables directamente en la misma tarea (bundles especulativos optimizados para RDNA3/RDNA4 con drafter integrado) en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 4096 tokens en el preset `chat` por la reserva de 5.6 GiB del drafter; esto restringe tareas con historiales largos o documentos extensos.
- No apto para GPUs de 8 GB ni para hardware CUDA sin adaptacion: el paquete esta validado solo en RDNA3/RDNA4 (`gfx1201`, `gfx1103`) y el parche de kernels es especifico de Loom y de AMD.
- Riesgo de alucinacion propio de los modelos de 14B en tareas abiertas; el token de pensamiento del modelo base puede aparecer segun el prompt, aunque el autor reporta 0 fugas en sus pruebas.
- Sesgos dificiles de evaluar: la model card no detalla composicion de datos ni los idiomas soportados, por lo que no se pueden dar garantias sobre idiomas o dominios concretos.
- Nuevo y poco probado: el repo tiene 0 descargas y 0 likes en el momento de la consulta, y los benchmarks son autoinformados por el autor sin verificacion independiente.
- Licencia Apache 2.0 del modelo base y del paquete, pero se recomienda revisar la licencia de DFlash2 y de los kernels Loom antes de uso comercial en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kawlyn/qwen3-14b-dflash2-q4_k_m-loom
- Modelo base (referencia): https://huggingface.co/Qwen/Qwen3-14B
- Repositorio GGUF base citado por el autor: `ggml-org/Qwen3-14B-GGUF`
- Drafter DFlash2 citado por el autor: `oneiron-dev/Qwen3-14B-DFlash2-GGUF`
- Informe interactivo de benchmarks mencionado: https://lemoncream.paniclab.org/head-to-head/
- Comando de descarga: `lemonade pull Kawlyn/qwen3-14b-dflash2-q4_k_m-loom`
