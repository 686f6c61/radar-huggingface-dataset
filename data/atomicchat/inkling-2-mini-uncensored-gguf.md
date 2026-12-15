# AtomicChat/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es una version sin censura del modelo Thinking Machines Inkling 2 Mini, publicada por AtomicChat en formato GGUF para su uso con llama.cpp. El modelo base es un MoE de 26,4B parametros totales con 3,4B activos y una arquitectura de nucleo en bucle (looped core), con soporte de entrada de texto e imagen y licencia Apache-2.0.

El trabajo de AtomicChat consiste en un ajuste LoRA que elimina las restricciones de contenido del modelo original, distribuido tanto como adaptador independiente (0,04 GB) para aplicar sobre cualquier GGUF del modelo base, como en GGUF ya fusionados con la edicion incorporada. La relevancia actual radica en que permite ejecutar localmente un modelo multimodal de 26,4B con cuantizaciones agresivas (desde 8,67 GB en IQ2_M hasta 16,53 GB en Q4_K) manteniendo alta fidelidad respecto al BF16 original.

El repositorio acumula mas de 4,8 millones de descargas y 1.377 likes, lo que indica una adopcion significativa en la comunidad de inferencia local. El tamaño total del repo es de 222,2 GB, incluyendo multiples cuantizaciones y artefactos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con nucleo en bucle (looped core), multimodal texto-imagen |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B |
| Longitud de contexto | Hasta 185.000 tokens (configuracion de ejemplo con `-c 185000`) |
| Tipos de cuantizacion | AD-Q4_K, AD-IQ3_S, AD-IQ2_M, AD-IQ4_XS (mencionada en configuraciones), LoRA en GGUF, mmproj F16/BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), LoRA en GGUF |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE (Mixture of Experts) con 26,4B parametros totales y 3,4B activos por token, organizada sobre un nucleo en bucle (looped core). Esta arquitectura requiere soporte especifico en llama.cpp, introducido en el PR #32694, y exige llama.cpp b12600 o superior. La implementacion anterior (PR #32695) ya no es necesaria para los GGUF actualizados.

El ajuste de AtomicChat es un LoRA que se puede aplicar sobre cualquier cuantizacion del modelo base, desde BF16 hasta 1-bit, o bien usar los GGUF ya fusionados. La evaluacion se realizo sobre un corpus neutro de 87 fragmentos de 4096 tokens, midiendo KLD y top-1 frente al BF16 original. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO. El proyector de vision (mmproj) es el original del modelo base, sin cambios.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Entrada multimodal de texto e imagen (pipeline image-text-to-text).
- Modo de pensamiento (thinking) heredado del modelo base, con etiquetas think.
- Capacidad de contexto largo, con configuraciones de hasta 185.000 tokens documentadas.
- Ejecucion local en llama.cpp con soporte de offload selectivo de expertos FFN a CPU.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de codigo y matematicas: no disponibles de forma explicita en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en GPU de consumo: el modelo puede ejecutarse en una RTX 3060 o A10 con cuantizaciones IQ4_XS o IQ3_S, procesando imagenes y texto con el proyector mmproj F16, gracias a la posibilidad de descargar expertos FFN a CPU y reducir el pico de VRAM de 16,70 a 13,62 GiB.
- Analisis de documentos largos con contexto extendido: con ventanas de hasta 185.000 tokens, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada, manteniendo 19,2 tok/s de generacion en una A10 con la configuracion de split de expertos.
- Generacion de contenido sin restricciones editoriales: el ajuste LoRA elimina las restricciones de contenido del modelo original, siendo adecuado para aplicaciones de escritura creativa, roleplay o investigacion donde se requiere menor filtrado.
- Procesamiento de imagenes en pipelines locales: al soportar entrada image-text-to-text con el proyector mmproj, puede integrarse en flujos de descripcion de imagenes, extraccion de informacion de capturas o analisis visual sin depender de APIs externas.
- Despliegue en servidor con llama-server: el modelo se sirve mediante `llama-server` con `--jinja`, soporte de plantillas de chat y compatibilidad con endpoints, lo que facilita su integracion en aplicaciones web o backends internos.
- Evaluacion comparativa de cuantizaciones: los datos de KLD y top-1 publicados (AD-Q4_K con 0,0115 KLD y 95,6% top-1) permiten seleccionar el equilibrio entre tamano en disco y fidelidad para cada caso de uso.
- Investigacion sobre arquitecturas MoE con nucleo en bucle: el modelo sirve como referencia practica para estudiar el comportamiento de arquitecturas looped core en inferencia local con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Se publican metricas de fidelidad de cuantizacion frente al BF16 original:

| Archivo | Tamano en disco (GB) | KLD vs BF16 | Top-1 |
|---|---:|---:|---:|
| AD-Q4_K | 16,53 | 0,0115 | 95,6% |
| AD-IQ3_S | 13,34 | 0,0235 | 93,8% |
| AD-IQ2_M | 8,67 | 0,132 | 85,7% |
| LoRA (adaptador) | 0,04 | no disponible | no disponible |
| mmproj F16/BF16 | 0,64 | no disponible | no disponible |

Referencia del repositorio base: AD-Q4_K con 0,0080 KLD / 96,3% top-1; AD-IQ3_S con 0,0205 KLD / 94,2% top-1; AD-IQ2_M con 0,130 KLD / 85,7% top-1.

Rendimiento medido en NVIDIA A10 con llama.cpp b12600, archivo AD-IQ4_XS, 2.048 tokens de entrada y 64 generados:

| Ventana y microbatch | Offload de expertos | Pico VRAM (todo GPU → split) | Decode (todo GPU → split) |
|---|---|---:|---:|
| `-c 32000 -ub 336` | `blk.(1[89]\|2[0-3]).ffn_.*_exps=CPU` | 16,70 → 13,62 GiB | 44,1 → 39,3 tok/s |
| `-c 185000 -ub 128` | `blk.([0-5]\|1[89]\|2[0-3]).ffn_.*_exps=CPU` | 21,58 → 15,40 GiB | 43,6 → 35,3 tok/s |

Con 180.000 tokens de entrada reales, la configuracion de 185K proceso el prompt a 104,4 tok/s y genero a 19,2 tok/s en la A10.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,67 GB (IQ2_M) y 16,53 GB (Q4_K) segun cuantizacion; con offload de expertos a CPU en A10, el pico baja a 13,62 GiB (ventana 32K) o 15,40 GiB (ventana 185K).
- GPU recomendadas: NVIDIA A10 con llama.cpp b12600 (mediciones oficiales), RTX 3060 (configuracion compartida por el usuario rusinni), RTX 4090, A100, H100 (no se publican mediciones para estas ultimas).
- Cabe en GPU de consumo: si, con cuantizaciones IQ3_S o IQ4_XS y offload parcial de expertos FFN a CPU.
- Opciones de despliegue: llama.cpp b12600 o superior (obligatorio por la arquitectura looped core), llama-server con `--jinja`, y cualquier herramienta compatible con GGUF que soporte la arquitectura Inkling 2 loop.
- Latencia y throughput: 44,1 tok/s en A10 con AD-IQ4_XS, ventana 32K, todos los expertos en GPU; 39,3 tok/s con split de expertos; 19,2 tok/s con 180.000 tokens de entrada.
- Flags recomendados: `--no-mmproj-offload -ngl 99 --no-op-offload -b 2048 -fa on -ctk q8_0 -ctv q8_0 -np 1 --fit off --cache-ram 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-GGUF (este) | 26,4B MoE (3,4B activos) | hasta 185K | Apache-2.0 | GGUF, LoRA | Sin censura, multimodal |
| Inkling-2-Mini-GGUF (AtomicChat) | 26,4B MoE (3,4B activos) | no disponible | Apache-2.0 | GGUF | Version con censura original |
| Inkling-2-Mini-Base-GGUF (AtomicChat) | 26,4B MoE (3,4B activos) | no disponible | Apache-2.0 | GGUF | Completado sin instrucciones |
| thinkingmachines/Inkling-2-Mini | 26,4B MoE (3,4B activos) | no disponible | Apache-2.0 | BF16 | Modelo base original |

No se dispone de datos de benchmarks comparativos con modelos de otras familias (Qwen, Llama, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste elimina las restricciones de contenido del modelo original, por lo que puede generar contenido sensible o inapropiado; se recomienda evaluar su uso en produccion segun el contexto.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado tasas de error especificas.
- La cuantizacion IQ2_M presenta un KLD de 0,132 y un top-1 de 85,7%, lo que supone una perdida notable de fidelidad frente al BF16; no es recomendable para tareas sensibles a la precision.
- Requiere llama.cpp b12600 o superior con soporte de la arquitectura Inkling 2 loop; versiones anteriores no cargaran los GGUF actualizados.
- Los datos de idiomas soportados no estan disponibles, por lo que no se puede garantizar un rendimiento multilingue especifico.
- El modelo base tiene 26,4B parametros totales, lo que implica un consumo de memoria considerable incluso en cuantizaciones bajas; el offload a CPU reduce la VRAM pero degrada el throughput.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el adaptador deben cumplir las condiciones de sus respectivos repositorios.
- No se dispone de informacion sobre sesgos conocidos, ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Inkling 2 Mini GGUF (con censura): https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Inkling 2 Mini Base GGUF: https://huggingface.co/AtomicChat/Inkling-2-Mini-Base-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-inkling-2-mini-uncensored-locally
- Sitio de Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- API via AIML: https://aimlapi.com/inkling-2-mini-uncensored
- PR de llama.cpp con soporte de arquitectura: https://github.com/ggml-org/llama.cpp/pull/32694
- PR anterior (obsoleto para los GGUF actuales): https://github.com/ggml-org/llama.cpp/pull/32695
- Discusion con configuraciones de usuario: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/discussions/6#6b0b252a9e5243b50dd90142
