# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp es una mezcla (merge) de pesos publicada por el usuario CreeJee sobre la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. El repositorio combina cuatro linajes: el modelo base ukisai/Swift-Qwen4-35B-A3B, la variante sin censura OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, el esqueleto cuantizado en MLX mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp y dos LoRA de correccion (Baguvics langleak-fix y LPFchan Multilingual-Fix v3.2).

El resultado es un checkpoint en formato MLX de 6 bits para expertos y PLE, con tronco, cabeza y MTP en 8 bits, pensado para ejecutarse en Apple Silicon mediante oMLX/Splash. La fusion se realiza en una sola pasada en FP32 a partir de BF16 puro, sin doble cuantizacion, parcheando 132 arrays de tensores con una similitud coseno minima posterior a la cuantizacion de 0,999932.

Su relevancia radica en que ofrece una variante sin rechazos integrados (refusal-orthogonalized) con correcciones multilingues y de fuga de contexto largo, empaquetada para Macs de 48-64 GB de memoria unificada y con soporte de decodificacion especulativa DFlash2 y MTP. Es un modelo de investigacion y experimentacion local controlada, no un modelo listo para produccion sin auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con MTP y soporte de vision; cuantizacion MLX |
| Parametros totales | 35B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | 3B (segun denominacion A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e-mtp: 6 bits en expertos MoE y PLE, 8 bits en tronco, cabeza y MTP; grupo gs=64 |
| Idiomas soportados | no disponible (etiqueta korean y multilingual-fix en los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, ~45,4 GiB en disco |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos de la familia Qwen4 con 35B parametros totales y 3B activos, mas una cabeza MTP (multi-token prediction) para decodificacion especulativa. El pipeline declarado es image-text-to-text, por lo que incorpora torre de vision. El esqueleto cuantizado procede de mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp, generado con oMLX v0.8.6rc2.

El proceso de fusion es un unico pase en FP32 desde BF16 puro: se combinan 44 tensores de proyeccion BF16 de Heretic v3 (capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados) con Baguvics langleak-fix (scale=1,0) y LPFchan Multilingual-Fix v3.2 (rank=37, scale=0,80, aplicado en lm_head). No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en los modelos de origen. La innovacion tecnica destacable es la ausencia de doble cuantizacion y la preservacion de fidelidad numerica: coseno minimo posterior a la cuantizacion de 0,999932 y media de 0,999956, con minimo pre-escritura T1 de 0,993984.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y modo thinking configurable (parametros de muestreo distintos para thinking/agent y non-thinking).
- Capacidades de vision e image-text-to-text.
- Soporte multilingue con correcciones especificas (Multilingual-Fix v3.2, etiqueta korean).
- Correccion de fuga de contexto largo (langleak-fix).
- Modo agente y razonamiento multi-paso (etiqueta agent mode en la guia de muestreo).
- Decodificacion especulativa mediante MTP y DFlash2.
- Sin rechazos integrados (uncensored/abliterated): las negativas de seguridad estandar estan sustancialmente reducidas o eliminadas.
- Soporte de tool calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Escritura creativa sin restricciones: el modelo ha eliminado las negativas de seguridad integradas, lo que permite generar narrativa adulta o temas sensibles en entornos locales controlados sin bloqueos del sistema.
- Evaluacion de alineacion y seguridad: investigadores pueden usar la variante Heretic como objeto de estudio para medir el efecto de la ortogonalizacion de rechazos sobre el comportamiento del modelo.
- Razonamiento multimodal en Mac: al soportar image-text-to-text y ejecutarse en Apple Silicon, sirve para tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados y analisis visual en local.
- Asistente conversacional multilingue: las correcciones Multilingual-Fix y la etiqueta korean lo orientan a conversaciones en varios idiomas con menos regresiones linguisticas que el modelo base.
- Procesamiento de contexto largo: langleak-fix corrige fugas de contexto, util para resumen de documentos extensos y analisis de conversaciones largas, siempre que la ventana real lo permita (dato no disponible).
- Prototipado de agentes con decodificacion especulativa: la integracion de MTP y DFlash2 acelera la generacion en bucles de razonamiento multi-paso, adecuado para experimentos de agentes en hardware de consumo Apple.
- Investigacion de cuantizacion: el checkpoint documenta metricas de fidelidad (coseno 0,999932 minimo), lo que lo convierte en referencia para estudiar el impacto de la cuantizacion 6/8 bits en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria residente estimada: ~28,7 GiB con qwen4_ple_ssd_offload activado; ~45,4 GiB en disco (10 shards).
- Hardware recomendado: Mac con 48-64 GB de memoria unificada; en Macs de 16-32 GB se recomienda activar qwen4_ple_ssd_offload.
- Cabe en GPU de consumo: no aplica directamente, es un checkpoint MLX para Apple Silicon; existen variantes GGUF del mismo autor para CUDA con rangos de 8-48 GB de VRAM segun cuantizacion.
- Opciones de despliegue: oMLX/Splash (comando `splash serve ... --kv-format int8`), con trust_remote_code activado; decodificacion especulativa con RadixArk/Qwen4-35B-A3B-Dflash2.
- Ajustes de muestreo recomendados: thinking/agent con temperature=0,75, top_p=0,90, top_k=20, repetition_penalty=1,05, presence_penalty=0,7; non-thinking con temperature=0,70, top_p=0,80, top_k=20, repetition_penalty=1,05, presence_penalty=1,5.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp | 35B totales / 3B activos | no disponible | Apache 2.0 | Merge sin censura, 6 bits MLX, vision, MTP |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | Modelo base de la familia, con rechazos estandar |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | no disponible | no disponible | Variante Heretic v3 sin censura, fuente de los tensores fusionados |
| mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp | 35B / 3B | no disponible | no disponible | Esqueleto cuantizado MLX 6 bits usado como base de esta fusion |

## Limitaciones y advertencias

- El modelo elimina o reduce sustancialmente las negativas de seguridad integradas; no es apto para despliegue en produccion orientado a usuarios sin filtros externos.
- Riesgo elevado de alucinacion y de generacion de contenido danino, dado el caracter uncensored/abliterated.
- La fusion se realizo sobre pesos cuantizados en 6/8 bits; aunque las metricas de coseno son altas, existe perdida numerica frente al BF16 original.
- La longitud de contexto real no esta documentada; no debe asumirse una ventana concreta.
- Los idiomas soportados no estan listados oficialmente; las correcciones multilingues son heuristicas de merge, no garantia de calidad por idioma.
- Licencia Apache 2.0 con descargo de responsabilidad del autor: se distribuye "AS IS" para investigacion, evaluacion de alineacion, escritura creativa y experimentacion local controlada; el usuario asume toda la responsabilidad sobre las salidas.
- El recuento de parametros no esta verificado por la plataforma; el tamano de 35B/3B procede de la denominacion del modelo.
- Requiere trust_remote_code en oMLX/Splash, lo que implica ejecutar codigo del repositorio.
- El checkpoint es especifico de Apple Silicon (MLX); no es directamente utilizable en CUDA sin recurrir a las variantes GGUF del mismo autor.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Esqueleto MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Decodificador especulativo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante oQ3e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante oQ4e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante oQ5e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Variante oQ8e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Variantes oMLX oQh v2 Trellis: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ2h-ngram-mtp
- Variante GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variante GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Verificacion estatica: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp/blob/main/verification/mlx_heretic_oQ6e_mtp_static_verify.json
