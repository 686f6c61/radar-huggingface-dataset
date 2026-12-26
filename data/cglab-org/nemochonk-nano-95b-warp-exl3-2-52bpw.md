# cglab-org/NemoChonk-Nano-95B-Warp-EXL3-2.52bpw

## Resumen

NemoChonk-Nano-95B-Warp-EXL3-2.52bpw es una cuantizacion EXL3 de precision mixta por experto del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo MoE de aproximadamente 95,19 B de parametros totales con 7 B activos. La publica el usuario `cglab-org` sobre pesos originales de Mistral, sin poda de expertos (se conservan los 512 expertos enrutados por capa) y sin reutilizacion de pesos de terceros, reduciendo el checkpoint oficial de 59 GiB (MXFP4) a 31,0 GiB, es decir, unos 2,52 bits por peso (bpw).

El interes tecnico esta en la receta de asignacion de bits guiada por saliencia: `lm_head` a 6,0 bpw, capas densas y de atencion perifericas a 5,0 bpw, primeras y ultimas cuatro capas MoE a 3,5 bpw, y expertos enrutados en tres niveles (3,0 / 2,5 / 2,0 bpw). Con esta distribucion entra en una sola GPU de 48 GB o en equipos con 64 GB de memoria unificada (DGX Spark, Strix Halo, Apple Silicon), manteniendo una similitud coseno global del 97,59 % respecto al modelo base.

Es relevante ahora porque demuestra que una cuantizacion agresiva bien calibrada puede perder poco rendimiento real: en la evaluacion del autor, el modelo cuantizado obtiene un promedio ponderado de 83,5 frente a 86,1 del oficial MXFP4, pero mejora el resultado oficial en tool calling (92/100 en TEB Hardmode frente a 91/100) y en seguimiento de instrucciones (96,0 % en IFEVAL frente a 92,4 %). La contrapartida es la dependencia de motores especificos: el formato EXL3 trellis con codebook `mul1` no es compatible con `llama.cpp` (GGUF), `vLLM` ni `SGLang`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con backbone transformer y 512 expertos enrutados por capa; cuantizacion EXL3 trellis |
| Parametros totales | 95,19 B (16.070.999.263 segun metadatos del Hub para los pesos del repo) |
| Parametros activos | ~7 B (A7B) |
| Longitud de contexto | No indicada en la model card; las recetas de servicio usan `--max-seq-len 262144` en WarpGrid y `max_seq_len: 262144` en TabbyAPI (las evaluaciones se ejecutaron con 65536) |
| Tipos de cuantizacion | EXL3 de precision mixta: 6,0 bpw (`lm_head`), 5,0 bpw (atencion periferica y FFN denso), 3,5 bpw (capas MoE primera y ultima cuatro), 3,0 / 2,5 / 2,0 bpw (expertos enrutados por saliencia); media ~2,52 bpw |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (tag Hub `license:other`) |
| Formato de pesos | Safetensors con `custom_code` (EXL3 v1.7.5, codebook `mul1`, `out_scales: auto`, `moe_router_bias_space: score`); tamano del repo 32,3 GB (31,0 GiB de checkpoint) |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos de la familia Mistral 5 (etiqueta `mistral5`, nombre `NemoChonk-Nano-95B-A7B-Preview`) con unos 95,19 B de parametros totales y 7 B activos; el checkpoint de texto omite el codificador de vision y el modulo MTP para contener el uso de VRAM. Sobre esa base, `cglab-org` aplica una cuantizacion post-entrenamiento EXL3 con asignacion de bits por experto guiada por saliencia: `lm_head` en 6,0 bpw, atencion periferica y FFN denso en 5,0 bpw, las cuatro primeras y las cuatro ultimas capas MoE en 3,5 bpw, y los expertos enrutados en tres niveles (3,0 bpw los de mayor saliencia, 2,5 bpw los intermedios, 2,0 bpw los mas frios). Se conservan los 512 expertos enrutados de todas las capas, sin poda.

La calibracion Hessiana se realizo con un conjunto propio compuesto por un 55 % de codigo y contenido tecnico (`nano_coding_cal.safetensors`) para proteger generacion de codigo, razonamiento y trayectorias estructuradas de tool calling. El autor no publica datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esa informacion debe considerarse no disponible en esta ficha. Tampoco se mencionan innovaciones como decodificacion especulativa activa: la receta de evaluacion y servicio usa `--draft-k 0`.

## Capacidades

- Generacion de texto conversacional y de codigo en el rol de modelo de texto.
- Tool calling y function calling: el autor reporta 92/100 en `tool-eval-bench` v3.3.1 Hardmode (109 escenarios).
- Seguimiento de instrucciones medido con IFEVAL: 96,0 %.
- Razonamiento en modo thinking: las evaluaciones gBench se ejecutaron con `--eval-thinking`, es decir, con etiquetas think en la plantilla de chat.
- Capacidad de razonamiento multistep apoyada en el banco de pruebas MMLU-Pro (78,0 %).
- Evaluacion de ejecucion de codigo en CRUXEval (96,0 %) y LiveCodeBench-150 con un intento (62,0 %).
- Multilingue: no confirmado por el autor; el tag de idiomas del Hub no esta disponible.
- Vision y audio: no soportados en este checkpoint (el codificador de vision se omitio respecto al modelo base).
- Capacidad de inferencia en paralelo con hasta 4 slots simultaneos emulados en WarpGrid (`--max-slots 4`).

## Casos de uso

- Atencion al cliente automatizada con conversaciones de varios turnos: los 262.144 tokens de contexto configurados en las recetas de servicio permiten mantener historiales largos y documentos de soporte en la misma ventana, con 96,0 % en IFEVAL.
- Bots y agentes con tool calling en produccion: el 92/100 en TEB Hardmode respalda flujos donde el modelo decide invocar herramientas, encadenar llamadas y estructurar la respuesta de forma fiable.
- Asistentes de programacion locales: el 96,0 % en CRUXEval y el 62,0 % en LCB-150 lo hacen util para autocompletado, generacion de funciones y revision de codigo en un equipo con una sola GPU de 48 GB.
- Despliegue en estaciones de trabajo con memoria unificada: con 31,0 GiB cabe en DGX Spark, Strix Halo o Apple Silicon de 64 GB, permitiendo trabajar sin dependencias de nube en entornos con requisitos de soberania del dato.
- Generacion aumentada por recuperacion (RAG) documental: el contexto largo y las 512 capacidades expertas permiten trabajar sobre corpus tecnicos extensos con un throughput de 55 tok/s por usuario.
- Servidores multiusuario limitados por VRAM: con `--max-slots 4` el modelo ofrece 34,2 tok/s por flujo y ~137 tok/s agregados, suficiente para un backend OpenAI-compatible interno.
- Investigacion sobre cuantizacion de MoE: el checkpoint sirve como objeto de estudio para replicar la asignacion por saliencia y medir el impacto de la precision mixta sobre calidad.

## Benchmarks y rendimiento

Evaluacion head-to-head del autor bajo el mismo motor (WarpGrid, `--max-slots 4 --max-seq-len 65536 --draft-k 0`, temperatura 1,0, top-p 1,0, min-p 0,005) y los mismos arneses (TEB v3.3.1, gBench con `--eval-thinking --attempt-count 1 --max-output-tokens 8192`, `GBENCH_LCB_INCLUDE_SELF_REPAIR=0`):

| Modelo | Tamano | Promedio ponderado | TEB Hardmode (109) | CRUXEval (50) | IFEVAL (50) | MMLU-Pro (50) | LCB-150 (n=1) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original Nano-95B MXFP4 (512E) | 59,0 GiB | 86,1 | 91/100 (198/218) | 98,0 % | 92,4 % | 82,0 % | 72,0 % |
| NemoChonk-Nano-95B-Warp-EXL3-2.52bpw (este) | 31,0 GiB | 83,5 | 92/100 (200/218) | 96,0 % | 96,0 % | 78,0 % | 62,0 % |

Fidelidad de pesos frente al checkpoint base oficial (reconstruyendo los pesos EXL3 contra los tensores BF16 y MXFP4 de Mistral):

| Nivel de tensor | Bits por peso | Similitud coseno | SQNR |
|---|---:|---:|---:|
| `lm_head` | 6,0 | 0,9997 | 31,64 dB |
| Atencion periferica y FFN denso | 5,0 | 0,9992 | 27,76 dB |
| Capas MoE sensibles (primera y ultima cuatro) | 3,5 | 0,9949 | 19,89 dB |
| Expertos enrutados de mayor saliencia | 3,0 | 0,9896 | 16,86 dB |
| Expertos enrutados de saliencia media | 2,5 | 0,9797 | 13,95 dB |
| Expertos enrutados mas frios | 2,0 | 0,9598 | 11,03 dB |

Agregados: 97,59 % de similitud coseno sobre los 95,19 B de parametros y 99,86 % sobre el backbone no MoE de 5,00 B (embedding, `lm_head`, atencion, FFN denso y compartido).

Rendimiento medido en NVIDIA DGX Spark (GB10, WarpGrid CUDA):

- Decodificacion monousuario (`c=1`): 55,0 tok/s de mediana y 57,0 tok/s de pico.
- Decodificacion concurrente (`c=4`): 34,2 tok/s por flujo, ~137 tok/s agregados.
- Tiempo de carga del modelo desde NVMe: ~11 s.

## Requisitos de hardware

- VRAM estimada: 31,0 GiB de pesos; con KV cache y overhead, prever 40-48 GB en inferencia.
- GPU recomendadas por tamano: una sola GPU de 48 GB (por ejemplo, RTX A6000 Ada o L40S) es suficiente; el modelo tambien cabe en una GPU de 80 GB (A100/H100) con margen amplio para contexto largo.
- Equipos de memoria unificada: 64 GB en DGX Spark (GB10), Strix Halo o Apple Silicon M-series.
- Consumo en GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090); las variantes de 32 GB (RTX 5090) quedarian al limite y sin datos de medicion aportados por el autor.
- Motores de despliegue: WarpGrid (recomendado por el autor, con kernels CUDA, ROCm y Metal para EXL3 mixto), ExLlamaV3 (Python, `exllamav3 >= 1.7.5`), TabbyAPI (backend ExLlamaV3). No compatible de forma nativa con `llama.cpp` (que solo soporta GGUF), `vLLM` ni `SGLang`.
- Latencia y throughput: ~55 tok/s en un solo flujo y ~137 tok/s agregados con 4 slots en DGX Spark; no hay mediciones publicadas para otras GPU.
- Carga: ~11 s desde NVMe en DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (evaluacion del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Warp-EXL3-2.52bpw (este) | 95,19 B totales / ~7 B activos | 262.144 en recetas (65536 evaluado) | Promedio ponderado 83,5; TEB 92/100; IFEVAL 96,0 %; MMLU-Pro 78,0 %; LCB-150 62,0 % | mistral-5-ecosystem-open-weight-license | Hugging Face, motor EXL3/WarpGrid/ExLlamaV3 |
| Original Nano-95B MXFP4 (`mistralai/NemoChonk-Nano-95B-A7B-Preview`) | 95,19 B totales / ~7 B activos | no disponible | Promedio ponderado 86,1; TEB 91/100; IFEVAL 92,4 %; MMLU-Pro 82,0 %; LCB-150 72,0 % | mistral-5-ecosystem-open-weight-license | Hugging Face, 59,0 GiB |
| Otros modelos comparables de la misma familia o tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

Diferencias clave frente al checkpoint oficial: menos de la mitad de tamano (31,0 GiB frente a 59,0 GiB), mejor tool calling e IFEVAL, y peor ejecucion de codigo (62,0 % frente a 72,0 % en LCB-150 y 96,0 % frente a 98,0 % en CRUXEval) y algo peor en MMLU-Pro (78,0 % frente a 82,0 %).

## Limitaciones y advertencias

- Sesgos: el conjunto de calibracion tiene un 55 % de codigo y contenido tecnico, lo que puede proteger esa dominancia en detrimento de tareas generales o de otros idiomas.
- Riesgo de alucinacion: no se aportan evaluaciones especificas de veracidad; en un MoE con expertos a 2,0 bpw los expertos frios presentan un SQNR de 11,03 dB y un coseno de 0,9598, la peor fidelidad del checkpoint.
- Degradacion notable en codigo: LCB-150 baja 10 puntos respecto del oficial (62,0 % frente a 72,0 %) y CRUXEval 2 puntos (96,0 % frente a 98,0 %); hay que validar el codigo generado en produccion.
- Contexto e idioma: no se confirma si la ventana es nativa de 262.144 o solo configurada; los benchmarks se ejecutaron con 65.536 tokens, y el modelo no especifica idiomas soportados.
- Sin vision ni audio: el codificador de vision y el modulo MTP se omitieron, por lo que no admite entradas multimodales.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license` requiere revisar `LICENSE.md` antes de uso comercial o redistribucion; no es una licencia Apache/MIT.
- Compatibilidad de motores: el formato EXL3 trellis con codebook `mul1` no funciona en `llama.cpp`, `vLLM` ni `SGLang`; hay que adoptar WarpGrid, ExLlamaV3 o TabbyAPI y validar esas dependencias para produccion.
- Dependencia de kernel personalizado: el Hub marca el modelo como `custom_code`, lo que exige ejecutar codigo remoto al cargarlo; conviene revisar ese codigo antes de desplegarlo en entornos sensibles.
- Datos de evaluacion del propio autor: los numeros provienen de la model card y de un unico arne con semilla 42; no hay evaluaciones independientes ni reproducibilidad verificada externamente.
- Uso en GPU consumer: no hay datos de rendimiento en RTX 4090 o RTX 5090 y el modelo no cabe en 24 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cglab-org/NemoChonk-Nano-95B-Warp-EXL3-2.52bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md (referenciado desde el repo del modelo)
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada
