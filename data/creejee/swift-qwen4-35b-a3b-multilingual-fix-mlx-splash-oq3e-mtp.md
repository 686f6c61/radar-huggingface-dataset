# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp es un derivado comunitario del modelo Qwen4-35B-A3B, un transformer MoE (mixture of experts) con capacidades de vision, publicado por el usuario CreeJee. Se trata de un merge de cuatro checkpoints: el modelo base ukisai/Swift-Qwen4-35B-A3B, una cuantizacion MLX oQ3e-mtp de mlx-community y dos LoRA de correccion (langleak-fix de Baguvics y Multilingual-Fix de LPFchan). El resultado es un paquete optimizado para Apple Silicon que combina las mejoras de fuga de contexto y multilingues con una cuantizacion agresiva de 3 bits en los expertos enrutados.

El modelo resuelve el problema de ejecutar un MoE de 35.000 millones de parametros totales (3.000 millones activos) en Macs con memoria unificada de 16 a 24 GB gracias a una combinacion de cuantizacion (`oQ3e-mtp`), descarga del PLE a SSD (`qwen4_ple_ssd_offload`) y decodificacion especulativa con MTP y DFlash2. Su relevancia radica en que integra correcciones de idioma y de fuga de contexto en un unico artefacto listo para el motor Splash/oMLX, con un peso en disco de unos 29,1 GiB y una residencia en memoria de unos 17,1 GiB.

La ficha cubre exclusivamente informacion presente en la model card y en los metadatos de Hugging Face; los datos no disponibles se marcan explicitamente como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia qwen4_moe) con atencion/GDN en el tronco; PLE (N-gram) en cuantizacion de 4 bits con `group_size=32`; soporte MTP y DFlash2 para decodificacion especulativa |
| Parametros totales | 35B segun la nomenclatura del modelo (el recuento de parametros no esta verificado) |
| Parametros activos | 3B segun la nomenclatura del modelo (no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos MoE enrutados a 3 bits (`oQ3e`); tronco y `lm_head` en 8 bits (`group_size=64`); PLE en 4 bits (`group_size=32`) |
| Idiomas soportados | no disponible (tags indican "korean" y "multilingual-fix") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, ~29,1 GiB en disco |

## Arquitectura y entrenamiento

El modelo parte de Scratch de Swift-Qwen4-35B-A3B y aplica un merge de dos LoRA: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (correccion de fuga de contexto, sobre 190 pesos del tronco con `scale=1.0`) y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (correccion multilingue, sobre el `lm_head` con rango 37 y `scale=0.80`). El merge se realiza en FP32 a partir del checkpoint BF16 de Swift-Qwen4-35B-A3B y despues se cuantiza una sola vez: los pesos del tronco y el `lm_head` a 8 bits (`gs=64`) y los expertos enrutados a 3 bits (`oQ3e-mtp`). La verificacion estatica reportada cubre 573 claves parcheadas en 191 modulos y 2.114 claves no objetivo byte a byte identicas, con un coseno minimo de 0,999943 en `trunk_q8` y 0,999883 en `mlx_trunk`.

La cuantizacion de 3 bits de los expertos enrutados, junto con la descarga del PLE a SSD, es la innovacion clave para hardware de consumo: reduce la huella residente a unos 17,1 GiB. El formato `mtp` habilita decodificacion especulativa mediante un modelo MTP y se recomienda emparejarlo con `RadixArk/Qwen4-35B-A3B-Dflash2` para decodificacion especulativa adicional. La model card tambien indica que el modelo integra un modo de razonamiento basado en etiquetas think y un modo de agente, con ajustes de muestreo distintos para cada uno (`temperature=0.75` y `0.70` respectivamente). No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Capacidad de vision: el pipeline declarado es `image-text-to-text` y la model card incluye el tag `vision`.
- Modo de razonamiento (thinking) con etiquetas think y modo de agente, con parametros de muestreo recomendados distintos para cada modo.
- Mejoras especificas en idioma coreano y en correccion multilingue por el merge de los LoRA correspondientes.
- Correccion de fuga de contexto (`langleak-fix`) en el tronco del modelo.
- Decodificacion especulativa con MTP y compatibilidad con el modelo draft DFlash2.
- Compatibilidad con motores Apple Silicon (oMLX y Splash) y con `trust_remote_code`.
- Soporte del formato de KV cache `int8` en Splash.
- No se menciona explicita ni detalladamente soporte de tool calling o function calling en la model card, aunque el modo de agente lo sugiere; no hay confirmacion textual.

## Casos de uso

- Inferencia local en Mac de 16 a 24 GB de memoria unificada: el modelo es el unico de su matriz disenado para ese rango gracias a la combinacion `oQ3e-mtp` + `qwen4_ple_ssd_offload`, con ~17,1 GiB residentes.
- Asistentes conversacionales en coreano: el merge de Multilingual-Fix sobre el `lm_head` y el tag `korean` lo orientan a conversaciones multi-turno en ese idioma.
- Analisis de imagenes y texto en local: el pipeline `image-text-to-text` permite alimentar imagenes y texto en un modelo cuantizado sin salir del equipo.
- Prototipado de agentes: el modo de agente con los parametros de muestreo recomendados (`temperature=0.75`, `top_p=0.90`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=0.7`) permite ejecutar tareas multi-paso en local.
- Generacion acelerada en Apple Silicon: al emparejar con `RadixArk/Qwen4-35B-A3B-Dflash2` y el soporte MTP, se reduce la latencia de generacion en el motor Splash.
- Investigacion sobre cuantizacion MoE en extremo bajo: el modelo documenta con verificacion estatica (`verification/mlx_oq3e_static_verify.json`) como a 3 bits los expertos enrutados mantienen fidelidad coseno minimo de 0,999883 en el tronco.
- Despliegue en pipelines de evaluacion de calidad de merge: la verificacion de 573 claves parcheadas y 2.114 claves identicas sirve como referencia reproducible de fidelidad de merge de LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta metricas de verificacion estatica del merge (`trunk_q8_min_cos = 0.999943`, `mlx_trunk_min_cos = 0.999883`, 573 claves parcheadas en 191 modulos, 2.114 claves no objetivo identicas byte a byte). No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput medidos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~17,1 GiB residentes con `qwen4_ple_ssd_offload: true`; ~29,1 GiB en disco (7 shards). Recomendado por el autor para Mac de 16 a 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon exclusivamente, dado que la libreria es MLX y los motores indicados son oMLX y Splash. No aplica a A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en Macs de memoria unificada de 16 a 24 GB (16-32 GB con la descarga del PLE activada). Para NVIDIA se ofrece la variante GGUF (`Multilingual-Fix-Unsloth-UD-GGUF`, 20-48 GB+ VRAM) y la variante ROCm en otro repositorio del autor.
- Opciones de despliegue: oMLX y Splash (`splash serve CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp --kv-format int8`), con `trust_remote_code: true`. No aplica a vLLM, llama.cpp, Ollama ni TGI en este repositorio MLX concreto.
- Latencia y throughput estimados: no disponibles. Se recomienda decodificacion especulativa con `RadixArk/Qwen4-35B-A3B-Dflash2` para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp | 35B totales / 3B activos (no verificado) | no disponible | 3-bit expertos, 8-bit tronco, 4-bit PLE | Apache 2.0 | 504 descargas, 0 likes, actualizado 2026-12-31 |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp | 35B / 3B | no disponible | 5-bit | Apache 2.0 | Repositorio hermano del mismo autor |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp | 35B / 3B | no disponible | 8-bit | Apache 2.0 | Repositorio hermano del mismo autor |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF | 35B / 3B | no disponible | UD-IQ4_XS a UD-Q8_K_XL | Apache 2.0 (licencia del base) | Repositorio hermano, orientado a 20-48 GB+ VRAM |

No hay datos de rendimiento publicados para ninguno de los variantes en la informacion disponible, por lo que la comparativa se limita a cuantizacion, licencia y disponibilidad.

## Limitaciones y advertencias

- El recuento de parametros (35B totales, 3B activos) no esta verificado y no debe usarse para inferir tamano de pesos ni requisitos de VRAM.
- El modelo esta cuantizado a 3 bits en los expertos enrutados; el propio autor documenta la fidelidad del merge pero no el impacto en calidad downstream, que en cuantizaciones de 3 bits puede ser apreciable.
- Al ser un merge de LoRA y cuantizaciones, la composicion exacta de capacidades del modelo base no esta detallada en la model card.
- Requiere `trust_remote_code: true`, lo que implica ejecutar codigo no auditado del repositorio; conviene revisarlo antes de uso en produccion.
- Solo disponible para Apple Silicon en este repositorio (MLX/Splash); no es directamente utilizable en servidores NVIDIA sin recurrir a las variantes GGUF del mismo autor.
- Los idiomas soportados no estan listados de forma oficial; solo hay tags (`korean`, `multilingual-fix`). El comportamiento fuera de coreano e ingles no esta documentado.
- No hay datos de benchmarks, latencia, throughput ni sesgos conocidos.
- La licencia Apache 2.0 del repositorio no garantiza que los pesos base subyacentes compartan exactamente la misma licencia; conviene verificar la cadena de modelos base (`ukisai/Swift-Qwen4-35B-A3B`, `mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp`, los dos LoRA).
- Riesgo de alucinacion no cuantificado; no hay datos de evaluacion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Repositorio hermano oQ5e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Repositorio hermano oQ6e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Repositorio hermano oQ8e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Unified oMLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Unified Radiance (ROCm): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- GSQ-RCO-GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Unsloth-UD-GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Heretic-GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Heretic-Cyber-GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Modelo base principal: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantizacion base MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Verificacion estatica: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp/blob/main/verification/mlx_oq3e_static_verify.json
- Modelo draft DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
