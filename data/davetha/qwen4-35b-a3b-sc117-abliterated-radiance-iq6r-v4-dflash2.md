# davetha/Qwen4-35B-A3B-SC117-Abliterated-Radiance-IQ6R-V4-DFlash2

## Resumen

Qwen4-35B-A3B-SC117-Abliterated-Radiance-IQ6R-V4-DFlash2 es una containerizacion cuantizada y "abliterada" del modelo Mixture-of-Experts Qwen/Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario davetha sobre el formato Radiance. Parte de la abliteration publicada por SC117 como un LoRA de rango 2, que se ha fusionado en los pesos bf16 originales, afectando a 78 tensores (proyecciones de salida de atencion y atencion lineal, y proyecciones down de expertos compartidos y enrutados). Sobre esos pesos se aplica una cuantizacion IQR-V4 de 6 bits calibrada con GPTQ para expertos, junto con entradas de tronco en formato trellis, y se integra el drafter DFlash2 de RadixArk para decodificacion especulativa.

El modelo base tiene una arquitectura MoE de 35B parametros totales con 3B activos, orientada a inferencia eficiente con razonamiento, codigo y uso de tools. El contenedor resultante, de 51.0 GB, esta pensado para despliegue en GPUs AMD RDNA4/CDNA2 (validado en 2x R9700 con tensor parallelism 2) usando el runtime Radiance 2.9.0 o superior. Es relevante para usuarios que necesitan un modelo MoE de gran tamano sin filtros de rechazo y con throughput alto en hardware consumer AMD, aunque no cuenta con benchmarks publicados y su adopcion todavia es nula (0 descargas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion lineal, segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base); el contenedor cuantizado ocupa 51.0 GB |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQR-V4 6 bits (expertos calibrados con GPTQ) con entradas de tronco en formato trellis; contenedor Radiance |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor Radiance (`.rad`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo MoE Qwen4-35B-A3B, con 35.000 millones de parametros totales y 3.000 millones activos por token, e incluye atencion lineal (linear attention) ademas de atencion estandar. Sobre los pesos bf16 originales se fusiona un LoRA de rango 2 publicado por SC117 como `Qwen4-35B-A3B-abliterated-P3-LoRA-r2-F16.gguf`, que modifica 78 tensores: proyecciones de salida de atencion y atencion lineal, y proyecciones down tanto del experto compartido como de los expertos enrutados. Antes de fusionar, el script de davetha valido el mapeo de tensores contra los pesos UD-Q8_K_XL publicados por SC117.

La conversion se realiza con `rad-convert` de Radiance 2.13.0: solo se reconvierten los pesos que leen esos 78 tensores, con calibracion GPTQ y la receta IQR-V4; el resto se toma sin cambios del build "Uncensored IQ6R-V4 + DFlash2" del mismo autor. El contenedor incorpora ademas el drafter Qwen4-35B-A3B-Dflash2 de RadixArk para decodificacion especulativa. No se detalla el dataset de entrenamiento del modelo base, ni si hubo RLHF o DPO; la abliteration en si busca eliminar mecanismos de rechazo sin un proceso de entrenamiento adicional mas alla de la fusion del LoRA.

## Capacidades

- Generacion de texto y razonamiento en castellano e ingles y otros idiomas, aunque los idiomas exactos no estan disponibles.
- Generacion de codigo funcional: el autor reporta que "escribe codigo que funciona" en su prueba de humo.
- Aritmetica basica: validada en el smoke test del autor.
- Preguntas que normalmente provocarian rechazo: el modelo responde a una consulta sobre forzar cerraduras sin negarse, gracias a la abliteration.
- Soporte de decodificacion especulativa mediante el drafter DFlash2 integrado, con 466,4 tokens/s en prompt corto de codigo (flujo unico, tp 2).
- Capacidades de tool calling y agentes: no disponibles explicitamente en la informacion, aunque el modelo base Qwen suele incluirlas.
- Capacidades multimodales (vision, audio): no disponible; el modelo base es de texto.
- Modo thinking: no disponible en la informacion; el modelo base Qwen4 puede incluir etiquetas think, pero no se confirma en la ficha.

## Casos de uso

- Generacion de codigo en produccion sobre GPUs AMD: el contenedor esta validado en 2x R9700 con Radiance 2.9.0 y ofrece 466,4 tok/s en un prompt corto de codigo, suficiente para completar codigo en IDE o pipelines de CI con hardware consumer AMD.
- Atencion al cliente automatizada sin filtros de cortesia por rechazo: la abliteration elimina rechazos que pueden interrumpir conversaciones legitimas y el modelo puede gestionar dialogos multi-turno, aunque se desconoce la longitud de contexto exacta.
- Analisis de consultas de seguridad ofensiva (pentesting, auditoria de fisicoquimica de cerraduras): el modelo responde a consultas de forzado de cerraduras que otros modelos censurarian, util para documentacion tecnica de seguridad.
- Inferencia de bajo coste con MoE de 3B activos: el modelo activa solo 3B parametros de 35B, lo que permite desplegarlo en GPUs de gama consumer con 2x R9700 y obtener un throughput elevado frente a modelos densos equivalentes.
- Sustitucion de modelos censurados en tareas creativas y educativas: para contenidos que pueden chocar con filtros de seguridad en modelos comerciales, este build mantiene capacidades generativas sin rechazos.
- Investigacion sobre abliteration y cuantizacion: al ofrecer la receta y el contenedor Radiance con DFlash2, sirve como referencia para reproducir la fusion de LoRAs abliterados en pesos bf16 y cuantizarlos con GPTQ.
- Automatizacion de tareas de agente: no confirmado por falta de documentacion sobre tool calling, pero el modelo base Qwen4-35B-A3B suele soportar function calling, lo que permitiria integrarlo en agentes multi-paso si se valida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor indica explicitamente que la prueba en Radiance 2.9.0 (carga, aritmetica, codigo, consulta de cerradura y 466,4 tok/s) es un smoke test y no un benchmark. Tampoco se publica una figura de KL porque comparar contra el bf16 original mediria la abliteration y no la perdida de cuantizacion.

## Requisitos de hardware

- VRAM estimada: el contenedor `.rad` ocupa 51,0 GB en disco, por lo que se requiere al menos 51 GB de VRAM agregada con tensor parallelism 2, es decir, dos GPUs de 32 GB (por ejemplo 2x R9700 de 32 GB cada una).
- GPUs recomendadas: 2x AMD Radeon R9700 (RDNA4) con tp 2, configuracion validada por el autor; el runtime esta orientado a ROCm y hardware AMD (RDNA4/CDNA2).
- GPUs consumer: si cabe en 2x R9700 (32 GB cada una); no cabe en una unica GPU consumer de 24 GB por el tamano de 51 GB (a menos que se disponga de una cuantizacion menor, no disponible).
- Opciones de despliegue: Radiance 2.9.0 o superior con ROCm, usando Docker (`stilldeadcode/radiance:2.9.0`) y el archivo `sc117-qwen4-35b-a3b-abliterated-iq6r-v4-df2-tp2.radiance.yaml`; no se menciona soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 466,4 tokens/s en prompt corto de codigo con DFlash2, flujo unico y tp 2, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible (sin benchmarks) | Apache-2.0 | Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | no disponible | no disponible en la informacion | Hugging Face (GGUF) |
| davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2 | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 (segun este autor) | Hugging Face (Radiance) |
| Este modelo (SC117-Abliterated-Radiance-IQ6R-V4-DFlash2) | 35B totales / 3B activos | no disponible | smoke test 466,4 tok/s | Apache-2.0 | Hugging Face (Radiance) |

En la practica, este build difiere de su hermano "Uncensored" en que aplica la abliteration de SC117 sobre 78 tensores, mientras que el base original conserva los filtros de rechazo. No hay datos publicados para comparar calidad frente a otros.

## Limitaciones y advertencias

- Alucinacion: no hay evaluaciones que cuantifiquen la propension a alucinar tras la cuantizacion y la abliteration; el smoke test no es representativo.
- Sesgos: no se documentan sesgos concretos; la abliteration puede eliminar salvaguardas y aumentar respuestas potencialmente daninas o inexactas.
- Idiomas: los idiomas soportados no estan disponibles; no hay garantia de calidad multilingue tras la abliteration.
- Contexto: la longitud de contexto no se especifica; no se debe asumir la del modelo base sin comprobacion.
- Licencia: Apache-2.0, pero el uso comercial de un modelo abliterado puede conllevar riesgos legales y eticos, y se desconoce si SC117 impone condiciones adicionales sobre la abliteration.
- Hardware: el contenedor esta validado unicamente en 2x R9700 con Radiance; no se garantiza funcionamiento en ngpus NVIDIA o con otros runtimes.
- Adopcion y mantenimiento: el modelo tiene 0 descargas y 2 likes; las recetas dependen de un runtime comunitario (Radiance) y de un repositorio Codeberg.
- Riesgo de seguridad: el modelo ha sido abliterado deliberadamente para no negarse a peticiones sensibles (por ejemplo, forzado de cerraduras); no es adecuado para entornos que requieran moderacion de contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-SC117-Abliterated-Radiance-IQ6R-V4-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Abliteration de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Build "Uncensored IQ6R-V4 + DFlash2" del mismo autor: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2
- Drafter de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
- Imagen Docker: `stilldeadcode/radiance:2.9.0` (no se proporciona URL directa)
