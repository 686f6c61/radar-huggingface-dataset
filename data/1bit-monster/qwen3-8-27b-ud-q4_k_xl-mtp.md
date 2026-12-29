# 1bit-MONSTER/Qwen3.8-27B-UD-Q4_K_XL-MTP

## Resumen
Este repositorio es un paquete de inferencia para Qwen3.8-27B, un modelo de lenguaje de 27.320.697.856 parámetros publicado por Qwen y cuantizado a GGUF. Lo distribuye el usuario 1bit-MONSTER bajo licencia Apache 2.0 y combina dos ficheros: una cuantización dinámica Q4_K_XL del modelo base y una cabeza borrador MTP (multi-token prediction) para decodificación especulativa.

El objetivo es reducir el coste de memoria y acelerar la generación en hardware de consumo, concretamente en la iGPU AMD Strix Halo con backend Vulkan. La combinación documentada eleva la velocidad de decodificación de unos 12,2 tok/s sin decodificación especulativa hasta 28,3-35,0 tok/s con la cabeza MTP activada.

Es relevante porque muestra el patrón de despliegue de un modelo grande cuantizado con un borrador especulativo emparejado, pero el propio autor clasifica el bundle como rechazado para publicación y advierte de un problema de procedencia sin resolver en el fichero de pesos principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (no se documenta el detalle en esta ficha; es una cuantización GGUF de Qwen/Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_XL dinámica (Unsloth Dynamic 2.0) para el modelo base; Q4_0 para la cabeza draft MTP |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.8-27B-UD-Q4_K_XL.gguf` y `MTP/mtp-Qwen3.8-27B-Q4_0.gguf`) |

## Arquitectura y entrenamiento
No hay información sobre el entrenamiento del modelo base en esta ficha: ni tokens, ni composición del dataset, ni técnica de alineación. El repositorio no crea pesos nuevos; reempaqueta dos ficheros que Unsloth publica por separado y documenta los parámetros de ejecución medidos en una GPU integrada AMD Strix Halo con backend Vulkan.

La innovación operativa es el emparejamiento de la cuantización dinámica Q4_K_XL con una cabeza MTP del mismo modelo base. La decodificación especulativa usa `--spec-type draft-mtp -md MTP/mtp-Qwen3.8-27B-Q4_0.gguf` con longitud máxima de borrador de 3. El autor indica que la calidad de la cuantización se mide con `llama-perplexity --kl-divergence`: el fichero de este repositorio (sha256 3f227079…) registra KLD 0.0081 y 95,3 % de coincidencia top-1, pero con referencia no documentada. La reconstrucción actual de Unsloth del mismo tipo de cuantización (sha256 2a5f3565…, 17,66 GB, bytes distintos) registra KLD 0.00524 y 96,94 % frente a `base-bf16.kld`.

## Capacidades
- Generación de texto conversacional en formato GGUF vía `llama.cpp`/`llama-server` y motor 1bit (`1bit serve`).
- Decodificación especulativa mediante cabeza MTP (`--spec-type draft-mtp`, borrador de hasta 3 tokens).
- Ejecución en Vulkan (backend medido) y ROCm (el autor indica que Vulkan rindió mejor en este emparejamiento).
- Compatibilidad con `endpoints_compatible` según los metadatos del Hub.
- Capacidades de razonamiento, código, matemáticas, tool calling o multimodalidad: no disponibles en la información proporcionada.

## Casos de uso
- Inferencia local en hardware AMD de consumo: usar `llama-server` con Vulkan y la cabeza MTP permite generar a 29-36 tok/s en Strix Halo, adecuado para asistentes locales interactivos.
- Asistente de código en portátil con iGPU: el benchmark de `1bit serve --mtp` reporta 35,0 tok/s en prompts de código, frente a 12,2 tok/s sin borrador.
- Chat multiusuario en un único sistema Strix Halo: la cuantización Q4_K_XL reduce el peso del modelo a 17,56 GB, manteniendo un KLD de 0,0081 medido en el instrumento del autor.
- Pruebas de calidad de cuantizaciones: el flujo `llama-perplexity --kl-divergence` documentado sirve para comparar cuantizaciones GGUF del mismo modelo base.
- Evaluación de decodificación especulativa en producción: el emparejamiento modelo+borrador Q4_0 permite medir la ganancia de throughput antes de desplegar en servidor.
- Prototipado de pipelines 1bit: los comandos `1bit serve --mtp` y `llama-server` están documentados para reproducir las mediaciones.

## Benchmarks y rendimiento

| Prueba | Resultado | Estado MTP |
|---|---|---|
| Decodificación, `llama.cpp` Vulkan, Strix Halo | 29-36 tok/s | activado (`--spec-type draft-mtp`, borrador máximo 3) |
| Decodificación vía `1bit serve --mtp` (código / prosa / prompts cortos) | 35,0 / 28,3 / 28,9 tok/s | activado (mismo borrador, longitud por defecto 3) |
| Decodificación vía `1bit serve` | 12,2 tok/s | desactivado |
| Prefill | no medido | no disponible |

| Fila de calidad | KLD medio | Coincidencia top-1 | Referencia | Instrumento |
|---|---|---|---|---|
| `Qwen3.8-27B-UD-Q4_K_XL.gguf` de este repo (sha256 3f227079…) | 0,0081 | 95,3 % | no documentada | `llama-perplexity --kl-divergence`, Strix Halo, Vulkan |
| Reconstrucción actual de Unsloth (sha256 2a5f3565…, no son los bytes de este repo) | 0,00524 | 96,94 % | `base-bf16.kld` (sha256 22ab9aac…), 16 × 512 = 4.080 posiciones, vocabulario de 248.320 tokens | `llama-perplexity --kl-divergence`, GPU, build `5776842df` |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: el fichero base ocupa 17.559.178.144 bytes (~17,56 GB) y la cabeza MTP 1.369.590.656 bytes (~1,37 GB); el total de pesos ronda los 18,9 GB, más overhead de contexto y KV cache.
- GPU recomendadas: no hay recomendación oficial; todas las mediciones del autor se hicieron en iGPU AMD Strix Halo con Vulkan.
- ¿Cabe en consumer GPU? El bundle de ~18,9 GB no cabe en GPUs de 16 GB; cabría en tarjetas de 24 GB como RTX 4090 o 3090 con margen para contexto moderado, y con holgura en A100/H100 de 40/80 GB. En Strix Halo la ejecución se validó con memoria unificada.
- Opciones de despliegue: `llama.cpp` (`llama-server`, build Vulkan) y el motor propio 1bit (`1bit serve --mtp`); ROCm está soportado pero el autor midió peor rendimiento que Vulkan.
- Latencia y throughput: decodificación de 29-36 tok/s en `llama.cpp` Vulkan con MTP activado y 12,2 tok/s sin él; prefill no medido.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye modelos comparables con parámetros y contexto verificables. El único punto de comparación documentado es la reconstrucción actual de Unsloth del mismo tipo de cuantización (`unsloth/Qwen3.8-27B-GGUF`, sha256 2a5f3565…, 17,66 GB), que reporta KLD 0,00524 y 96,94 % frente a 0,0081 y 95,3 % de los bytes de este repositorio.

## Limitaciones y advertencias
- **Bundle clasificado como `declined`**: el autor indica que es un paquete superado, no una release vigente, y recomienda usar `1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF`.
- **Procedencia no documentada del fichero principal**: el GGUF base declara `general.quantized_by = Unsloth` y base `Qwen/Qwen3.8-27B`, pero no existe línea de comandos del cuantizador en registros y ninguna revisión de `unsloth/Qwen3.8-27B-GGUF` publica esos bytes exactos (revisado el 2026-12-01). No hay receta, mapa por tensor ni hash de origen.
- **Fila de calidad sin referencia**: el KLD 0,0081 y el 95,3 % se midieron contra un fichero de referencia no conservado y sin la línea de comandos del run; el autor lo marca como `quality-row-reference-unrecorded`.
- **Cabeza MTP**: es una re-copia byte a byte de `unsloth/Qwen3.8-27B-GGUF` @ `4af51b35`, no se ha cuantizado aquí.
- **Datos no disponibles**: contexto, idiomas, arquitectura detallada del base, licencia del modelo base más allá del campo Apache 2.0 del repo, y rendimiento de prefill.
- **Métricas de velocidad no comparables**: las mediciones se hicieron en Strix Halo + Vulkan y en builds distintas; no se extrapolan a otras GPUs.
- **Uso comercial**: Apache 2.0 permite uso comercial en principio, pero el propio autor marca el bundle como no vigente, por lo que no es la opción recomendada para producción.
- **Sesgos y alucinaciones**: no hay información proporcionada sobre sesgos ni tasas de alucinación.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-UD-Q4_K_XL-MTP
- Release recomendada por el autor: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF
- Colección de variantes Qwen3.8: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Incidencia de trazabilidad del motor: https://github.com/1bit-MONSTER/engine/issues/3723
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
