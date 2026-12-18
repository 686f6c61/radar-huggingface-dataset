# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp es una variante cuantizada y fusionada del modelo Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de Qwen con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La ficha corresponde a un derivado publicado por el usuario CreeJee que combina tres lineas de trabajo: la ortogonalizacion de rechazos Heretic v3 de OS-Software, el parche langleak-fix de Baguvics y el Multilingual-Fix v3.2 de LPFchan, todo fusionado en una sola pasada en FP32 sobre el esqueleto MLX `mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp`.

El resultado es un modelo multimodal (image-text-to-text) con cuantizacion de 3 bits en los expertos MoE, 4 bits en el modulo PLE, 8 bits en el tronco y la cabeza, y soporte de decodificacion especulativa MTP/DFlash2. El objetivo practico es ofrecer inferencia local en Apple Silicon con un consumo residente de unos 17,1 GiB gracias al offload a SSD del PLE, lo que lo hace viable en Macs de 16 a 24 GB de memoria unificada.

Su relevancia actual radica en que es un ejemplo de la cadena de derivados que se esta formando alrededor de Qwen4: merges de LoRA correctivas de idioma, eliminacion parcial de rechazos de seguridad y empaquetado en formatos optimizados para hardware de consumo (MLX/Splash, GGUF, Strata, Basalt). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con modulo PLE y cabeza MTP; multimodal image-text-to-text |
| Parametros totales | 35B (denominacion del modelo; recuento no verificado por el autor) |
| Parametros activos | A3B, aproximadamente 3B activos por token (denominacion del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit en expertos MoE (oQ3e), 4-bit con group_size=32 en PLE, 8-bit (gs=64) en tronco, cabeza y MTP; repo de 31,3 GB en disco |
| Idiomas soportados | no disponible (etiqueta `korean` y `multilingual-fix` en los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX, 7 shards, ~29,1 GiB en disco) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de tipo mixture of experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. Sobre esa base se aplican tres modificaciones encadenadas en una unica pasada de fusion en FP32 a partir de pesos BF16 puros: la ortogonalizacion de rechazos Heretic v3 (44 tensores de proyeccion BF16 en las capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados), el parche langleak-fix de Baguvics con scale=1.0 y el Multilingual-Fix v3.2 de LPFchan con rank=37, scale=0.80 sobre `lm_head`.

La cuantizacion se realiza sin doble cuantizacion: los 44 tensores Heretic se fusionan con Baguvics v1.0 en FP32 y se cuantizan a 8 bits con group_size=64, parcheando 132 arrays de tensores. El autor reporta una similitud coseno minima tras la cuantizacion de 0.999932 (media 0.999956) y un minimo previo a la escritura de 0.993984. El esqueleto de cuantizacion es `oQ3e-mtp`: expertos MoE en 3 bits, PLE en 4 bits con group_size=32, tronco, cabeza y MTP en 8 bits, distribuido en 7 shards. El modelo incluye soporte de decodificacion especulativa MTP y DFlash2, y la variante Splash permite `qwen4_ple_ssd_offload: true` para descargar el modulo PLE a SSD y reducir la memoria residente a unos 17,1 GiB.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo conversacional.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, tag `vision`).
- Modo de razonamiento con etiquetas think, con parametros de muestreo diferenciados para thinking/agent mode y non-thinking mode.
- Soporte de agentes y razonamiento multi-paso (etiqueta `mtp`, modo agent).
- Decodificacion especulativa mediante MTP y DFlash2 para acelerar la generacion.
- Capacidades multilingues reforzadas por el merge Multilingual-Fix v3.2 (etiquetas `korean` y `multilingual-fix`).
- Reduccion sustancial o eliminacion de rechazos de seguridad integrados (variante Heretic/abliterated).
- Capacidad de razonamiento, codigo y matematicas heredada del modelo base Qwen4-35B-A3B (no se detallan evaluaciones especificas en la informacion disponible).

## Casos de uso

- Escritura creativa sin filtros: el modelo elimina o reduce los rechazos integrados, lo que permite generar narrativa, dialogos y contenido creativo sin bloqueos de seguridad, siempre bajo responsabilidad del usuario en entornos controlados.
- Investigacion de alineacion y evaluacion de seguridad: al ser una variante abliterated con fusion documentada (44 tensores en capas 18 a 39), sirve como objeto de estudio para medir el efecto de la ortogonalizacion de rechazos sobre el comportamiento del modelo.
- Inferencia local en Mac de 16 a 24 GB: con `qwen4_ple_ssd_offload: true` el consumo residente baja a unos 17,1 GiB, lo que permite ejecutar un MoE de 35B en Apple Silicon de gama consumer mediante oMLX/Splash.
- Asistente conversacional multimodal: al soportar image-text-to-text, puede integrarse en flujos donde el usuario aporta imagenes y texto, con generacion de respuestas en modo thinking o non-thinking segun el caso.
- Agentes y automatizacion multi-paso: el soporte de MTP, DFlash2 y modo agent permite construir pipelines de agentes con decodificacion especulativa para reducir latencia.
- Generacion de codigo y tareas tecnicas: hereda las capacidades de codigo del modelo base Qwen4-35B-A3B, utilizable en pipelines de desarrollo con tool calling si el runtime lo expone.
- Experimentacion multilingue: el parche Multilingual-Fix v3.2 y la etiqueta korean apuntan a mejorar el rendimiento en idiomas distintos del ingles, util para pruebas de calidad multilingue en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de verificacion de la fusion y cuantizacion: similitud coseno minima de 0.999932 y media de 0.999956 tras cuantizar, con minimo previo a la escritura de 0.993984, sobre 132 arrays de tensores parcheados. No hay datos de MMLU, HumanEval, GSM8K ni comparativas de rendimiento.

## Requisitos de hardware

- Memoria residente estimada: unos 17,1 GiB con `qwen4_ple_ssd_offload: true`; el repo ocupa 31,3 GB en disco (7 shards, ~29,1 GiB).
- Hardware objetivo: Apple Silicon con 16 a 24 GB de memoria unificada (recomendado por el autor); tambien viable en Macs de 32 GB o superiores.
- No esta pensado para GPU NVIDIA: el formato es MLX/Splash, exclusivo de Apple Silicon. Existen variantes GGUF y Basalt (CUDA sm_120) en otros repositorios del mismo autor para otros entornos.
- Despliegue: oMLX / Splash con `trust_remote_code: true`, decodificacion especulativa con `RadixArk/Qwen4-35B-A3B-Dflash2` y `qwen4_ple_ssd_offload: true` en Macs de 16 a 32 GB. Comando de ejemplo: `splash serve CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp --kv-format int8`.
- Parametros de muestreo recomendados: thinking/agent mode con temperature=0.75, top_p=0.90, top_k=20, repetition_penalty=1.05, presence_penalty=0.7; non-thinking mode con temperature=0.70, top_p=0.80, top_k=20, repetition_penalty=1.05, presence_penalty=1.5.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp (este) | 35B totales / ~3B activos | no disponible | MoE multimodal, Heretic + Multilingual-Fix, MLX 3-bit | Apache 2.0 | Hugging Face, 168 descargas |
| mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp | 35B / ~3B activos | no disponible | Esqueleto MLX 3-bit sin Heretic ni Multilingual-Fix | no disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / ~3B activos | no disponible | Variante uncensored Heretic sin merge multilingue | no disponible | Hugging Face |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp | 35B / ~3B activos | no disponible | Track estandar Multilingual-Fix sin Heretic | Apache 2.0 | Hugging Face |

La diferencia principal frente al esqueleto `mlx-community` y al track estandar es la incorporacion de la ortogonalizacion Heretic v3 y del parche langleak-fix; frente a la variante Heretic sin merge, anade Multilingual-Fix v3.2 y la fusion single-pass en FP32.

## Limitaciones y advertencias

- Modelo uncensored/abliterated: los rechazos de seguridad integrados estan sustancialmente reducidos o eliminados; el autor lo declara para investigacion, evaluacion de alineacion, escritura creativa y experimentacion local controlada, con responsabilidad total del usuario sobre las salidas.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion tras el merge y la cuantizacion a 3 bits.
- La cuantizacion a 3 bits en los expertos MoE puede degradar la calidad respecto al modelo base en BF16; el autor solo reporta similitud coseno de los tensores fusionados, no calidad de generacion.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en contextos largos.
- Idiomas soportados no disponibles: solo hay etiquetas `korean` y `multilingual-fix`, sin lista oficial de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter uncensored puede incumplir politicas de proveedores o requisitos regulatorios en produccion.
- Exclusivo de Apple Silicon en este formato (MLX/Splash); requiere `trust_remote_code: true`, lo que implica ejecutar codigo remoto.
- El recuento de parametros no esta verificado por el autor; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Repositorio con 0 likes y 168 descargas: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Esqueleto MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante estandar Multilingual-Fix MLX oQ3e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante Heretic MLX 4bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit
- Variante Heretic MLX oQ6e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante Heretic MLX oQ8e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Variante Heretic GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Variante Heretic Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata
- Variante estandar GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variante estandar GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variante estandar Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante estandar Basalt CUDA: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Verificacion estatica de la fusion: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp/blob/main/verification/mlx_heretic_oq3e_static_verify.json
