# kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8-3.05bpw

## Resumen

Qwen3.8-Flash-Next-EXL3-INT8-3.05bpw es una cuantización de 3,05 bits por peso del modelo multimodal Qwen3.8-Flash-Next, publicada por el usuario independiente kusuriya-labs. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales de Qwen (modelo base Qwen/Qwen3.8-Flash-Next) al formato EXL3-INT8, una variante del formato trellis de ExLlamaV3 en la que el codebook se modifica para que cada peso decodificado caiga en una rejilla INT8 fija. El resultado son unos 26.190 millones de parámetros almacenados en aproximadamente 80 GB de pesos, de los cuales 32,6 GB corresponden únicamente a la tabla de embeddings N-gram (PLE).

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo multimodal de unos 26.000 millones de parámetros con requisitos de memoria muy inferiores a los de sus pesos en BF16, lo que lo hace viable en configuraciones de GPU de consumo y de gama profesional. Por otro, ilustra las tensiones del ecosistema de cuantización: el formato EXL3-INT8 no es cargable por ExLlamaV3 estándar ni por vLLM o Transformers, y requiere el runtime específico shelf del propio autor, además de una tabla PLE complementaria descargada por separado.

El repositorio tiene 86 descargas y 1 like, y su model card advierte de que será consolidado en un repositorio unificado (kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8, revisión 3.05bpw) con fecha límite de eliminación del 31 de diciembre de 2026. La licencia es la Qwen Community License 1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) y embeddings N-gram (PLE); el modelo base Qwen3.8-Flash-Next incluye vision y MTP |
| Parametros totales | 26.187.931.136 |
| Parametros activos | no disponible (el modelo base es MoE, pero la model card no detalla el reparto de expertos activos) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | EXL3-INT8 3,05 bpw (lineales del LM y expertos enrutados); LM head a 5 bits; vision y MTP a 5 y 3 bits; tabla N-gram en EXL3 trellis estándar (no INT8); embeddings, normas y controles sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license: other, license_name: qwen-community-1.0) |
| Formato de pesos | safetensors (EXL3-INT8, no compatible con Transformers, vLLM ni ExLlamaV3 estándar) |

## Arquitectura y entrenamiento

Esta publicación no entrena ningún modelo: es una cuantización post-entrenamiento del checkpoint Qwen/Qwen3.8-Flash-Next. La arquitectura subyacente es un transformer multimodal con mezcla de expertos (los expertos enrutados aparecen explícitamente en la tabla de contenidos de la model card) y con una tabla de embeddings N-gram (PLE, probablemente "prompt lookup embedding") de 32,6 GB que actúa como memoria asociativa de secuencias. El modelo base incluye además módulos de visión y de decodificación especulativa MTP (multi-token prediction), ambos cuantizados a 5 y 3 bits respectivamente en esta versión.

La innovación técnica de esta ficha es el propio formato EXL3-INT8. Sobre el trellis de ExLlamaV3, el cuantizador cambia el codebook multiplicando el estado del trellis por la constante de 24 bits 0xDCD12D (una instrucción `v_mul_u32_u24`), suma los cuatro bytes del producto y obtiene el peso INT8 como `q = (B - 509) >> 2`, con valor real `q * 4 * 887 * 2^-17`. El multiplicador se guarda en el tensor `.mul1` de cada capa lineal (valor 0x00DCD12D en lugar del 0x83DCD12D estándar) y `quantization_config.json` declara `"codebook": "exl3-int8"`. La calibración utilizó 250 secuencias de 2048 tokens. Al ser el codebook parte de la cuantización, el checkpoint no es convertible desde un EXL3 estándar ni puede decodificarse con el multiplicador estándar: hacerlo produciría pesos corruptos.

## Capacidades

- Generación de texto conversacional y razonamiento de propósito general, heredados del modelo base Qwen3.8-Flash-Next.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con módulo de visión cuantizado a 5 bits.
- Mezcla de expertos con expertos enrutados cuantizados a 3,05 bpw, lo que sugiere un modelo de gran capacidad efectiva con coste de memoria reducido.
- Decodificación especulativa mediante el módulo MTP (3 bits en esta cuantización) y compatibilidad con un drafter DFlash2 separado a 4 bpw para acelerar la generación.
- Memoria N-gram (PLE) para recuperación de secuencias largas o patrones repetidos, con tabla de 32,6 GB.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada; la model card no lo menciona para esta cuantización.

## Casos de uso

- Despliegue de un modelo multimodal de 26.000 millones de parámetros en hardware de gama profesional: la cuantización a 3,05 bpw reduce el peso de los lineales del LM a una fracción de su tamaño en BF16, lo que permite servir el modelo en un par de GPU AMD Radeon Pro V620 o R9700 con reparto por capas, como demuestran las pruebas del autor.
- Inferencia de visión y lenguaje en local con ROCm: el formato está pensado para el runtime shelf sobre AMD RDNA4, de modo que equipos con GPU AMD (no solo NVIDIA) pueden ejecutar un modelo image-text-to-text de este tamaño sin depender de CUDA.
- Aceleración de generación con decodificación especulativa: combinando este checkpoint con el drafter DFlash2 a 4 bpw y siete borradores, el autor midió 87,56 tok/s de decodificación frente a 36,64 tok/s en modo greedy, lo que lo hace adecuado para asistentes interactivos de baja latencia.
- Investigación en cuantización extrema: sirve como caso de estudio reproducible de cómo un codebook INT8 afecta a la divergencia KL (0,1530 de KLD macro y 86,88 % de acuerdo top-1 frente a BF16 en 21 casos) en comparación con un EXL3 estándar a los mismos bits (0,1314 / 89,99 %).
- Procesamiento por lotes con contexto largo en prefill: con 1.516 tok/s de prefill en dos R9700 y 258–412 tok/s en el path FP16 sobre V620, es viable para tareas de resumen o análisis de documentos extensos en entornos con GPU AMD.
- Evaluación de compatibilidad de runtimes: útil para equipos que desarrollan o adaptan runtimes de inferencia (shelf, ExLlamaV3 parcheado) y necesitan un checkpoint real de referencia con expertos MoE agrupados y tabla PLE externa.

## Benchmarks y rendimiento

| Metrica | Este checkpoint (EXL3-INT8 3,05 bpw) | EXL3 estándar 3,05 bpw (referencia) |
|---|---|---|
| KLD macro frente a BF16 (21 casos, 32.359 posiciones) | 0,1530 | 0,1314 |
| Acuerdo top-1 | 0,8688 | 0,8999 |
| Prefill 512 tokens (FP16, 2x V620) | 258 tok/s | 258 tok/s |
| Prefill 2048 tokens (FP16, 2x V620) | 412 tok/s | 412 tok/s |
| Prefill 8192 tokens (FP16, 2x V620) | 389 tok/s | 389 tok/s |
| Decodificación (FP16, 2x V620) | 25 tok/s | 25 tok/s |
| Prefill (2x R9700, EP=2, TP=1, 2048 tokens) | 1.516 tok/s (mediana de 3 ejecuciones) | no disponible |
| Decodificación greedy (2x R9700, 128 tokens) | 36,64 tok/s | no disponible |
| Decodificación con drafter DFlash2 (7 borradores) | 87,56 tok/s (rango 84,21–90,05) | no disponible |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor señala además que el caso `wiki2_r7` es un valor atípico claro para la rejilla INT8 (0,601 frente a 0,158) y que su causa no está analizada. Las cifras de 2x R9700 corresponden a una revisión histórica anterior a las correcciones de carga de PLE y de orden de filas, por lo que no identifican qué tabla PLE se usó.

## Requisitos de hardware

- Tamaño total del repositorio: 92,5 GB; pesos efectivos en disco de aproximadamente 80 GB, de los cuales 32,6 GB son la tabla N-gram.
- VRAM estimada: los lineales del LM y los expertos enrutados a 3,05 bpw ocupan una fracción pequeña del total, pero la tabla PLE puede mantenerse en RAM del host (el autor la ejecuta así en las pruebas con V620). Con reparto por capas en 2 GPU es posible; el autor cita 2x V620 (gfx1030) y 2x R9700 como configuraciones validadas.
- GPU recomendadas: AMD Radeon Pro V620 y R9700 (ROCm, gfx1030 y RDNA4) son las validadas por el autor. Para NVIDIA no hay validación publicada en esta model card.
- ¿Cabe en GPU de consumo? No hay datos publicados para RTX 4090 u otras GPU de consumo; el tamaño de 80 GB y la dependencia de ROCm/shelf hacen improbable un despliegue en una sola GPU de consumo sin offload a RAM.
- Opciones de despliegue: exclusivamente el runtime shelf (github.com/kusuriya-labs/shelf), con soporte de expertos MoE EXL3-INT8 agrupados en AMD RDNA4 fusionado en el PR #14. Requiere descargar la tabla PLE complementaria Qwen3.8-Flash-Next-PLE-Ngram4 y colocar su `ngram_manifest.json` y sus `table_*.safetensors` en el directorio del modelo. No es cargable por vLLM, Transformers, llama.cpp, Ollama, TGI ni ExLlamaV3 estándar.
- Latencia y throughput: ver la tabla de benchmarks; en 2x R9700 con EP=2 y TP=1, 1.516 tok/s de prefill y 36,64 tok/s de decodificación greedy, que suben a 87,56 tok/s con el drafter DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-EXL3-INT8-3.05bpw (este) | 26,19 B | no disponible | EXL3-INT8 3,05 bpw, safetensors | Qwen Community 1.0 | Hugging Face, 86 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | BF16 original | Qwen Community 1.0 | Hugging Face (modelo oficial) |
| Cuantizacion EXL3 estandar 3,05 bpw del mismo modelo | 26,19 B | no disponible | EXL3 trellis estándar | Qwen Community 1.0 | Referenciada en la model card, sin URL |
| Otros modelos de ~26 B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más informativa es con la cuantización EXL3 estándar del mismo modelo base, que obtiene mejor KLD (0,1314 frente a 0,1530) y mejor acuerdo top-1 (89,99 % frente a 86,88 %), aunque el autor advierte que son ejecuciones de cuantización distintas y la diferencia mezcla el efecto del codebook con ruido de cuantización entre ejecuciones. No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El formato EXL3-INT8 no es compatible con ExLlamaV3 estándar: cargarlo con el multiplicador por defecto produce pesos corruptos y salida basura. Solo funciona con el runtime shelf y, en las pruebas originales, con una build parcheada de ExLlamaV3 para ROCm.
- No es convertible desde un checkpoint EXL3 estándar: el codebook forma parte de la cuantización, por lo que hay que partir del modelo original y recuantizar.
- Requiere una tabla PLE externa (Qwen3.8-Flash-Next-PLE-Ngram4); la tabla N-gram estándar incluida en el repo no es legible por shelf. Sin la tabla correcta el modelo no arranca o produce resultados incorrectos.
- El repositorio está en proceso de consolidación y será eliminado después del 31 de diciembre de 2026; las descargas nuevas deben apuntar a la revisión 3.05bpw del repositorio unificado.
- La cuantización a 3,05 bpw introduce degradación medible: KLD macro de 0,1530 y un caso atípico (`wiki2_r7`, 0,601) sin causa analizada. No se recomienda para tareas que exijan fidelidad máxima al modelo original.
- No hay datos publicados de sesgos, tasas de alucinación ni rendimiento por idioma para esta cuantización; la model card remite al modelo base para las afirmaciones de calidad, que no describen esta conversión.
- Las cifras de rendimiento en 2x R9700 provienen de una revisión histórica anterior a las correcciones de carga de PLE y de orden de filas, y los IDs generados podían variar entre ejecuciones.
- La licencia Qwen Community License 1.0 impone condiciones adicionales al uso comercial; hay que revisar el archivo LICENSE antes de desplegar en producción.
- El soporte de ROCm y RDNA4 es específico del runtime shelf; no hay validación publicada en CUDA ni en GPU NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8-3.05bpw
- Repositorio unificado (revisión 3.05bpw): https://huggingface.co/kusuriya-labs/Qwen3.8-Flash-Next-EXL3-INT8/tree/3.05bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Tabla PLE complementaria: https://huggingface.co/kusuriya-labs/Qwen3.8-Flash-Next-PLE-Ngram4
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- Commit de validación de la tabla PLE: https://github.com/kusuriya-labs/shelf/commit/1fb31fd963cc4c71210aa0c9c461679af150be71
- Guía multi-GPU de shelf: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/user/multi-gpu.md
- Benchmark de shelf: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/perf/current.md
- PR de soporte de expertos MoE EXL3-INT8 en RDNA4: https://github.com/kusuriya-labs/shelf/pull/14
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
