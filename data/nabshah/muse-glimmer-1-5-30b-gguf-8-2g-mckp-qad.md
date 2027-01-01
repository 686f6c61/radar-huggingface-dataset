# nabshah/Muse-Glimmer-1.5-30B-GGUF-8.2G-MCKP-QAD

## Resumen

Muse-Glimmer-1.5-30B-GGUF-8.2G-MCKP-QAD es una cuantizacion GGUF de precision mixta y destilada tras cuantizacion (QAD) del modelo meta-models/Muse-Glimmer-1.5-30B, un transformer de 27,85 millones de millones de parametros (27,7B en el backbone de texto). La publica el usuario nabshah y esta disenada para comprimir el modelo a 8,15 GiB (8,76 GB, 2,51 bits por peso) manteniendo la fidelidad del BF16 original en tareas de razonamiento matematico, codigo y uso de herramientas.

Su relevancia practica es que permite ejecutar un modelo de ~28B parametros con contexto de hasta 131K tokens (segun los benchmarks declarados) en Macs de Apple Silicon con 16 GB de RAM y en GPUs de 12 a 16 GB, dejando entre 3,5 y 4 GiB libres para cache KV. Se apoya en llama.cpp y conserva la arquitectura nativa muse_glimmer, por lo que es compatible con los ficheros auxiliares de vision y decodificacion especulativa del repositorio oficial de Meta.

La licencia declarada es Apache-2.0 y el repositorio ocupa 8,8 GB. No obstante, la model card no detalla los datos de entrenamiento del modelo base, los idiomas soportados ni la longitud de contexto maxima oficial del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura nativa muse_glimmer), compatible con llama.cpp |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131K tokens citados en el benchmark AIME 2026; el uso recomendado en llama.cpp es de 32768 tokens con Flash Attention |
| Tipos de cuantizacion | GGUF IQ2 familia (iq2, iq2_s, iq2_xs) con precision mixta sensibilidad-guiada y destilacion post-cuantizacion; 2,51 bpw |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es meta-models/Muse-Glimmer-1.5-30B, un transformer de 27,7B parametros que la model card identifica con la arquitectura muse_glimmer y que soporta razonamiento en modo extended thinking (el parametro reasoning_effort=xhigh aparece en los ajustes recomendados). El modelo original incorpora ademas soporte multimodal de vision y video mediante un proyector mmproj y decodificacion especulativa DFlash-2, ambos disponibles como archivos companeros del repositorio oficial de Meta.

Esta variante es una cuantizacion GGUF de 2,51 bits por peso (8,15 GiB) construida con cuantizacion de precision mixta guiada por sensibilidad y destilacion post-cuantizacion (QAD), segun indica el autor. No se proporcionan datos sobre los tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplicaron RLHF o DPO. La model card menciona un informe tecnico en preparacion que detallara el proceso de cuantizacion.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, endpoints_compatible).
- Razonamiento matematico avanzado: 90% de pass@1 en AIME 2026 con 131K de contexto y esfuerzo de razonamiento xhigh.
- Generacion de codigo: evaluada con MBPP en el conjunto de calibracion de cuantizacion.
- Uso de herramientas y salida JSON: dominio especifico Tool/JSON evaluado en la fidelidad de cuantizacion.
- Soporte de razonamiento extendido mediante reasoning_effort=xhigh.
- Vision y video: compatibles con el proyector mmproj-Muse-Glimmer-1.5-30B-INT4.gguf (1,66 GB) del repositorio oficial.
- Decodificacion especulativa: compatible con dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf (1,88 GB) del repositorio oficial.
- Multilingue: no disponible.

## Casos de uso

- Razonamiento matematico y resolucion de problemas tipo competicion: el modelo alcanza 90% de pass@1 en AIME 2026 segun el autor, lo que lo hace util para prototipos de tutoria de matematicas avanzada en una maquina de 16 GB.
- Asistentes de codigo locales: con fidelidad de cuantizacion de 90,14% Top-1 en MBPP, puede generar y revisar codigo en entornos de desarrollo sin conexion a la nube.
- Agentes con tool calling y JSON: el dominio Tool/JSON mantiene 90,68% de Top-1 y KLD 0,09503 frente al BF16, adecuado para pipelines de llamada a funciones y salida estructurada.
- Ejecucion en Macs de Apple Silicon de 16 GB: verificado en M1 Pro con 23,04 tok/s de prefill y 6,57 tok/s de decode, util para uso personal en portatiles.
- Procesamiento de documentos largos: con contexto configurable hasta 32768 tokens en llama.cpp y 131K citados en benchmarks, sirve para resumen y analisis de documentos extensos en local.
- Prototipado de vision por computador: combinado con el archivo mmproj de Meta, permite tareas de descripcion de imagenes y video en hardware de gama consumer.
- Inferencia acelerada con especulacion: usando el archivo DFlash-2 se puede reducir la latencia de decodificacion en escenarios interactivos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por el Hub):

| Prueba | Metrica | Valor |
|---|---|---|
| AIME 2026 (MathArena/aime_2026, 131K ctx, xhigh) | Pass@1 | 90,00% (27/30) |
| 4-Domain Calibration Holdout (WT2 + Math CoT + MBPP + Tool/JSON) | Mean Forward KLD | 0,13348 |
| 4-Domain Calibration Holdout | Mean Top-1 Agreement | 88,49% |
| Math CoT | KLD / Top-1 | 0,06964 / 91,81% |
| Code (MBPP) | KLD / Top-1 | 0,13026 / 90,14% |
| Tool / JSON | KLD / Top-1 | 0,09503 / 90,68% |
| Prose (WikiText-2) | KLD / Top-1 | 0,23901 / 81,34% |

Comparativa en la model card frente a otras cuantizaciones del mismo modelo base:

| Cuantizacion | Formato | Tamano | KLD (multi-dominio) | Top-1 | AIME 2026 |
|---|---|---|---|---|---|
| AtomicChat GSQ-RCO IQ2_XXS_S | GGUF | 7,95 GB / 7,40 GiB | 0,313 (texto) | 81,5% | — |
| AtomicChat RCO IQ2_XXS_RM | GGUF | 8,70 GB / 8,10 GiB | 0,194 (texto) | 85,0% | — |
| magnitudedev IQ2_XXS (QAD) | GGUF | 8,63 GB / 8,03 GiB | 0,1381 (6-dominio) | 88,45% | — |
| **Esta: 8.2G-MCKP-ScaleQAD** | GGUF (2,51 bpw) | 8,76 GB / 8,15 GiB | 0,1335 (4-dominio) | 88,49% | 90,0% (pass@1) |
| oracomputing Ora-2.5bpw (v2) | GGUF (2,55 bpw) | 8,88 GB / 8,27 GiB | — (WT2 PPL 9,41) | — | 95,4% (avg@8) |
| unsloth UD-IQ2_XXS | GGUF | 10,74 GB / 10,00 GiB | 0,067 | — | 97,1% (avg@8) |
| ISTA-DASLab GSQ-RCO-IQ2_XS | GGUF | 10,99 GB / 10,23 GiB | — | — | 94,2% (avg@8) |

Nota del autor: los conjuntos KLD difieren ligeramente entre repositorios y los JSON completos de los 30 problemas de AIME 2026 se incluyen en el repositorio.

## Requisitos de hardware

- VRAM estimada: ~8,2 GiB para los pesos GGUF; con 32768 tokens de contexto y Flash Attention se recomienda dejar 3,5 a 4 GiB libres para cache KV, por lo que 12 a 16 GB de VRAM/RAM son el objetivo.
- Verificado en Apple M1 Pro de 16 GB con Metal y -ngl 99: 12,32 s de carga, 23,04 tok/s de prefill, 6,57 tok/s de decode, 0 reallocs de grafo.
- GPUs recomendadas: cualquier GPU con 12 GB o mas (RTX 3060 12GB, RTX 4070 Ti, RTX 4090, A100, H100). Cabe en GPUs consumer con 12-16 GB en cuantizacion completa, aunque con poco margen para contextos muy largos.
- Opciones de despliegue: llama.cpp (llama-server con API compatible OpenAI, llama-completion), Ollama y cualquier runtime que soporte GGUF con la arquitectura muse_glimmer.
- Parametros de muestreo recomendados por el autor: temperature=1.0, top_p=0.95, top_k=64, reasoning_effort=xhigh.
- Se pueden anadir 1,66 GB (mmproj de vision) y 1,88 GB (DFlash-2 de decodificacion especulativa) del repositorio oficial, lo que aumenta los requisitos de memoria.

## Comparativa con modelos similares

| Modelo / cuantizacion | Parametros | Contexto | Licencia | Tamano | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF-8.2G-MCKP-QAD | ~27,85B | 131K citados, 32K recomendado | Apache-2.0 | 8,76 GB | Cuantizacion QAD de 2,51 bpw, autores nabshah |
| muse-glimmer base meta-models/Muse-Glimmer-1.5-30B | ~27,85B | no disponible | Apache-2.0 (declarada) | BF16 (no disponible en esta ficha) | Modelo original de Meta |
| unsloth UD-IQ2_XXS (mismo base) | ~27,85B | mismo | Apache-2.0 | 10,74 GB | Mayor KLD mejor (0,067) pero 2 GB mas pesado |
| oracomputing Ora-2.5bpw v2 (mismo base) | ~27,85B | mismo | Apache-2.0 | 8,88 GB | AIME 2026 95,4% avg@8 |

## Limitaciones y advertencias

- Cuantizacion a 2,51 bpw: la fidelidad frente a BF16 cae a 81,34% Top-1 en prosa (WikiText-2) y KLD 0,23901, con degradacion notable en generacion de texto general aunque mucho menor en matematicas y codigo.
- Los resultados de benchmarks son declarados por el autor de la cuantizacion y no han sido verificados por el Hub; las metricas AIME usan pass@1 (27/30) frente a avg@8 en modelos comparables, lo que no es directamente comparable.
- Riesgo de alucinacion inherente a modelos conversacionales de este tamano, agravado por la compresion extrema.
- La model card no detalla los datos de entrenamiento, sesgos conocidos ni idiomas soportados del modelo base.
- El uso de 131K de contexto no esta confirmado oficialmente por Meta; el ejemplo en llama.cpp usa 32768 tokens.
- Aunque la licencia es Apache-2.0, conviene verificar la licencia del modelo base en su repositorio oficial antes de uso comercial en produccion.
- Los archivos companeros de vision y decodificacion especulativa suman ~3,5 GB extra, lo que puede exceder presupuestos de 16 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nabshah/Muse-Glimmer-1.5-30B-GGUF-8.2G-MCKP-QAD
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio oficial GGUF con archivos companeros: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Dataset del benchmark AIME 2026: https://huggingface.co/datasets/MathArena/aime_2026
