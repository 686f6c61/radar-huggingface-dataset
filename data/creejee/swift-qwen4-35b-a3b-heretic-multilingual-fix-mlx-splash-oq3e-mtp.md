# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen

Este repositorio distribuye una variante derivada del modelo Swift-Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) de la familia Qwen4 con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, según la nomenclatura del identificador. La ficha corresponde a un build híbrido para Apple Silicon (MLX/Splash) en cuantización de 3 bits para los expertos (`oQ3e-mtp`), con decodificación especulativa DFlash2 y MTP.

El autor, CreeJee, ha fusionado en una sola pasada en FP32 varias fuentes: la base `ukisai/Swift-Qwen4-35B-A3B`, el derivado `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (abliteración de rechazos en 44 tensores de proyección de las capas 18 a 39), la corrección de fuga multilingüe de `Baguvics` y el `Multilingual-Fix` de `LPFchan` (rango 37, escala 0,80, sobre `lm_head`). El resultado es un modelo multimodal (image-text-to-text) con soporte de visión, orientado a investigación de alineación, escritura creativa y experimentación local controlada.

Su relevancia radica en que permite ejecutar un MoE de 35B con unos 17,1 GiB de memoria residente en Macs de 16 a 24 GB gracias al offload SSD de PLE (Positional Embedding Layer) y a la cuantización selectiva de expertos, algo poco habitual en modelos de esta escala.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo Qwen4 (`qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 35B (según nomenclatura; recuento de parámetros no verificado) |
| Parametros activos | ~3B (A3B, según nomenclatura; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos en 3 bits (`oQ3e`), PLE en 4 bits (`group_size=32`), tronco/cabeza/MTP en 8 bits; KV cache `int8` opcional |
| Idiomas soportados | Multilingüe (tag `multilingual-fix`, `korean`); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards, ~29,1 GiB en disco) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts derivado de la familia Qwen4, con cuantización heterogénea: expertos enrutados en 3 bits, PLE en 4 bits con `group_size=32`, y tronco, cabeza y MTP en 8 bits. La fusión se realizó en una sola pasada en FP32 desde BF16 puro, sin doble cuantización. Los 44 tensores BF16 de proyección afectados por la abliteración (capas 18 a 39) no tocan ninguno de los 40 expertos enrutados, y tras la cuantización a 8 bits con `group_size=64` se parchearon 132 arrays de tensores con un coseno mínimo posterior de 0,999932 y medio de 0,999956.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable es la combinación de decodificación especulativa con `RadixArk/Qwen4-35B-A3B-Dflash2`, MTP (Multi-Token Prediction) y el offload SSD de PLE (`qwen4_ple_ssd_offload: true`), que reduce la memoria residente a unos 17,1 GiB.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y modo thinking (etiquetas think en la model card); se recomienda `temperature=0.75`, `top_p=0.90`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=0.7`.
- Modo no-thinking con `temperature=0.70`, `top_p=0.80`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=1.5`.
- Capacidades multimodales de visión (pipeline `image-text-to-text`, tag `vision`).
- Soporte multilingüe con correcciones específicas de fuga de idioma (`langleak-fix`, `multilingual-fix`) y enfoque en coreano.
- Modo agente y razonamiento multi-paso (tag `swift`, modo Agent).
- Decodificación especulativa con DFlash2 y MTP.
- Comportamiento sin censura (abliterated/heretic): los rechazos integrados están sustancialmente reducidos o eliminados.

## Casos de uso

- Investigación de alineación y evaluación de rechazos: el derivado Heretic permite estudiar cómo se comporta un modelo sin las capas de rechazo estándar, comparando respuestas frente a la versión base.
- Escritura creativa sin restricciones: útil para generar narrativa o guiones donde los filtros de seguridad del modelo base recortan contenido; requiere revisión humana por el riesgo de salidas inapropiadas.
- Experimentación local en Mac de 16 a 24 GB: con el offload SSD de PLE y la cuantización de 3 bits en expertos, se puede ejecutar el modelo en Apple Silicon con memoria unificada limitada.
- Procesamiento de imágenes y texto: el pipeline image-text-to-text permite describir imágenes, extraer información de capturas o documentos escaneados y responder preguntas sobre ellos.
- Asistentes multilingües en coreano y otros idiomas: las correcciones de fuga de idioma (`langleak-fix`, `multilingual-fix`) reducen la mezcla indeseada de idiomas en respuestas, útil para atención al cliente en mercados no anglófonos.
- Prototipado de agentes con decodificación especulativa: la integración con DFlash2 y MTP acelera la generación en flujos de razonamiento multi-paso, adecuada para pruebas de pipelines de agentes en local.
- Evaluación comparativa de cuantizaciones: el repositorio forma parte de una matriz de 40 variantes (oQ3e a oQ8e, GGUF, Strata, Basalt) que permite medir el impacto de la cuantización en calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria residente estimada: ~17,1 GiB con `qwen4_ple_ssd_offload: true`; ~29,1 GiB en disco (7 shards).
- Hardware objetivo: Apple Silicon con memoria unificada de 16 a 24 GB (recomendado), y hasta 64 GB+ para variantes de mayor precisión (oQ5e, oQ6e, oQ8e).
- No cabe en GPUs consumer NVIDIA de 8-12 GB en esta variante MLX; para CUDA existen builds separados (Basalt `sm_120`, GGUF `GSQ-RCO` para 8-16 GB+ VRAM y Unsloth UD para 20-48 GB+ VRAM).
- Opciones de despliegue: `oMLX` / `Splash` (comando `splash serve ... --kv-format int8`), con `trust_remote_code: true`; decodificación especulativa con `RadixArk/Qwen4-35B-A3B-Dflash2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (Swift-Qwen4-35B-A3B Heretic MLX oQ3e) | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX safetensors, 3 bits |
| `ukisai/Swift-Qwen4-35B-A3B` (base) | 35B / ~3B activos | no disponible | no disponible | MLX |
| `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` | 35B / ~3B activos | no disponible | no disponible | MLX |
| `mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp` | 35B / ~3B activos | no disponible | no disponible | MLX, 3 bits |

No hay datos de rendimiento comparativo disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura (abliterated/heretic): los rechazos de seguridad están sustancialmente reducidos o eliminados; puede generar contenido inapropiado o dañino. Uso restringido a investigación, evaluación de alineación y experimentación controlada.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- Longitud de contexto no especificada.
- Licencia Apache 2.0 permite uso comercial, pero el propio autor declara el modelo "AS IS" y exime de responsabilidad sobre las salidas; el uso en producción con contenido sensible requiere filtros adicionales.
- La cuantización de 3 bits en expertos puede degradar la calidad frente a variantes de 5, 6 u 8 bits.
- El recuento de parámetros no está verificado; no se deben inferir tamaño de pesos ni VRAM a partir de él.
- Requiere `trust_remote_code: true`, lo que implica ejecutar código del repositorio.
- Soporte principal para Apple Silicon (MLX/Splash); en otras plataformas hay que usar las variantes GGUF, Strata o Basalt.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Base `ukisai/Swift-Qwen4-35B-A3B`: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Heretic `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Skeleton `mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp`: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp
- LoRA `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA`: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- DFlash2 `RadixArk/Qwen4-35B-A3B-Dflash2`: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante oQ5e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Variante oQ6e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante oQ8e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp
