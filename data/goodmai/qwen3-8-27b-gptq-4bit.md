# goodmai/Qwen3.8-27B-GPTQ-4bit

## Resumen

Qwen3.8-27B-GPTQ-4bit es una cuantizacion de 4 bits del modelo Qwen/Qwen3.8-27B, un transformer multimodal (image-text-to-text) de 27.356 millones de parametros desarrollado por Alibaba Qwen. Esta version concreta ha sido requantizada por el usuario sady4850 y redistribuida por goodmai en formato MLX affine 4-bit con group size 64, sustituyendo los codigos round-to-nearest del checkpoint de referencia por codigos GPTQ en las 497 capas Linears del modelo de lenguaje. El resultado es un reemplazo directo del checkpoint mlx-community/Qwen3.8-27B-4bit, con identico tamano (15 GB) y velocidad, pero con menor divergencia respecto al modelo bf16 original.

La relevancia de esta ficha reside en que demuestra una mejora medible de calidad en cuantizacion de 4 bits sin coste adicional de inferencia: el KLD medio frente a bf16 baja de 0.0562 a 0.0369 en wikitext-2 y de 0.1800 a 0.0975 en chat, y la tasa de flips top-1 cae del 9,57 % al 7,37 % en wiki y del 13,13 % al 9,05 % en chat. En una prueba independiente de agente de codigo sobre 78 turnos reales, la similitud de argumentos sube de 0.88 a 0.92 y las llamadas identicas de 31 % a 44 %.

El modelo esta pensado para ejecutarse en Apple Silicon mediante MLX (mlx-vlm, mlx-lm, Splash o Basalt), no en GPUs CUDA convencionales pese a la etiqueta GPTQ. La licencia es Apache 2.0 y el repo ocupa 16,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision; cuantizacion MLX affine 4-bit, group size 64, con escalas y sesgos en bf16 |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit GPTQ fitted a formato affine MLX (group size 64); el checkpoint de referencia usa 4-bit RTN; existe tambien Q8_0 en la comparativa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx; tamano del repo 16,1 GB, checkpoint ~15 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal que procesa imagen y texto (pipeline image-text-to-text), con una torre de vision y 64 capas en el modelo de lenguaje. Esta version cuantizada conserva la arquitectura, formas, dtypes y config del checkpoint mlx-community/Qwen3.8-27B-4bit, de modo que es un reemplazo directo en cualquier runtime que cargue la plantilla. La unica diferencia son los valores dentro de los tensores de 4 bits: 497 capas Linears (las 64 capas, incluida lm_head) fueron requantizadas con GPTQ, mientras que el embedding y la torre de vision se mantienen identicos a la plantilla.

El proceso de cuantizacion uso matrices de Hessian calculadas sobre el modelo bf16, una por entrada compartida, con damping 0.01 y block size 128. La calibracion consistio en 119 fragmentos de 2048 tokens: 64 trozos de conversaciones de entrenamiento de UltraChat (con chat template aplicada) y 55 trozos de calibration_v5 text. Cada grupo affine calcula su escala y sesgo a partir de los pesos actualizados por el error y los redondea a bf16 antes de codificar, de forma que el resultado se desquantiza exactamente como fue escrito. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, con calidad cercana a bf16 segun las metricas de perplexidad y KLD reportadas.
- Procesamiento de imagen y texto (image-text-to-text): la torre de vision se conserva intacta del checkpoint de referencia.
- Razonamiento y comprension de lenguaje evaluados indirectamente mediante wikitext-2 y UltraChat; no se documentan capacidades especificas de matematicas o codigo mas alla del agent replay.
- Tool calling y uso de herramientas: la prueba de agent replay sobre 78 turnos de una sesion real de agente de codigo mide llamadas identicas, herramientas identicas y similitud de argumentos, lo que confirma soporte practico de function calling.
- Razonamiento multi-paso en agentes: contextos de 32K a 124K tokens en la prueba de agente, con 0 llamadas rotas tanto en RTN como en GPTQ.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de codigo en local sobre Apple Silicon: el modelo mantiene el 83 % de herramientas identicas y 0.92 de similitud de argumentos frente a Q8_0 en turnos de 32K a 124K, por lo que sirve para sesiones de edicion asistida con contexto largo ejecutadas enteramente en un Mac.
- Asistente conversacional multimodal en escritorio: al conservar la torre de vision, puede responder preguntas sobre imagenes y mantener conversaciones multi-turno en una app nativa macOS mediante Basalt o Splash, sin Python.
- Sustitucion directa de un checkpoint 4-bit RTN en produccion: al compartir tensores, formas, dtypes y config con mlx-community/Qwen3.8-27B-4bit, se puede cambiar el repo id sin tocar codigo ni pipeline, obteniendo menor KLD y menos flips.
- Evaluacion de calidad de cuantizacion: util como referencia para comparar estrategias GPTQ frente a RTN en un mismo runtime, con metricas reproducibles de KLD, flips y perplexidad sobre wiki y chat.
- Prototipado de pipelines image-text-to-text en MLX: integrable en mlx-vlm para tareas de captioning, VQA o extraccion de informacion de documentos, con un coste de 15 GB de pesos.
- Despliegue de bajo consumo en estaciones de trabajo Apple: con velocidad identica al checkpoint de referencia (14,10 s de prefill por ventana de 2048 tokens y ~23 s por 127 ciclos de verificacion en M1 Pro), encaja en flujos interactivos donde no hay GPU dedicada.
- Reproduccion de sesiones de agente con temperatura 0: la comparativa turno a turno contra Q8_0 permite auditar regresiones de comportamiento introducidas por la cuantizacion antes de promover un modelo a un pipeline autonomo.

## Benchmarks y rendimiento

Calidad frente a bf16 en torch (A100), con ambos checkpoints desquantizados al mismo modelo bf16. KLD = KL(bf16 || quant) de la distribucion del siguiente token; flips = top-1 distinto de bf16.

| Texto | Modelo | KLD medio | KLD mediana | KLD p99 | Flips | PPL |
|---|---|---|---|---|---|---|
| wiki | bf16 | - | - | - | - | 6.370 |
| wiki | RTN (mlx-community) | 0.0562 | 0.0230 | 0.440 | 9.57 % | 6.486 |
| wiki | este repo (GPTQ) | 0.0369 | 0.0122 | 0.315 | 7.37 % | 6.475 |
| chat | bf16 | - | - | - | - | 8.692 |
| chat | RTN (mlx-community) | 0.1800 | 0.0312 | 3.233 | 13.13 % | 8.109 |
| chat | este repo (GPTQ) | 0.0975 | 0.0127 | 1.743 | 9.05 % | 8.752 |

Calidad medida con Splash (teacher-logits, KV int8, M1 Pro), logits del propio motor frente a log-probs bf16, cada 8 filas puntuadas, KL sobre el top-512 bf16 mas cota para el resto (dentro del 2 % del KL de vocab completo).

| Texto | Modelo | KLD medio | KLD mediana | KLD p99 | Flips | PPL |
|---|---|---|---|---|---|---|
| wiki | bf16 | - | - | - | - | 6.364 |
| wiki | RTN (mlx-community) | 0.0562 | 0.0221 | 0.469 | 9.58 % | 6.479 |
| wiki | este repo (GPTQ) | 0.0399 | 0.0119 | 0.326 | 7.49 % | 6.458 |
| chat | bf16 | - | - | - | - | 8.717 |
| chat | RTN (mlx-community) | 0.1906 | 0.0327 | 2.724 | 13.13 % | 8.141 |
| chat | este repo (GPTQ) | 0.1002 | 0.0128 | 1.577 | 9.05 % | 8.706 |

Agent replay independiente (78 turnos de una sesion real de agente de codigo, contexto 32K-124K, temperatura 0, Splash 1.4.0-m1 en M2 Max, comparado por turno contra Q8_0):

| Modelo | Llamadas identicas | Herramientas identicas | Similitud de argumentos | Llamadas rotas |
|---|---|---|---|---|
| RTN (mlx-community) | 31 % | 79 % | 0.88 | 0 |
| este repo (GPTQ) | 44 % | 83 % | 0.92 | 0 |

Referencia de escala: Q8_0 contra si mismo da 82 % de llamadas identicas. El autor advierte que 78 turnos es una muestra pequena. La velocidad en Splash es identica a la plantilla: 14,10 s de prefill por ventana de 2048 tokens en ambos, y 23,00 s frente a 23,05 s por 127 ciclos de verificacion. La PPL aislada es una mala medida de cercania en este caso: el checkpoint RTN tiene menor PPL de chat que el propio bf16.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: ~15 GB de pesos en 4 bits, mas overhead de KV cache (int8 en las pruebas de Splash) y estados de inferencia; el repo ocupa 16,1 GB en disco.
- Plataforma objetivo: Apple Silicon con MLX (mlx-vlm, mlx-lm, Splash, Basalt v0.11.0). Las pruebas reportadas se ejecutaron en M1 Pro y M2 Max.
- GPU CUDA: no es el destino de este checkpoint; la etiqueta GPTQ hace referencia al algoritmo de cuantizacion, no a un kernel CUDA. Para A100/H100 habria que usar el modelo base o una cuantizacion compatible con vLLM/TGI.
- Cabe en GPU de consumo Apple con memoria unificada de 16 GB o superior; no se documenta soporte para RTX 4090 ni otras GPU discretas en la informacion disponible.
- Opciones de despliegue: mlx-vlm (`python -m mlx_vlm.generate`), mlx-lm, Splash, Basalt (`basalt serve --model goodmai/Qwen3.8-27B-GPTQ-4bit --rest`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Splash sobre M1 Pro, 14,10 s de prefill por ventana de 2048 tokens y ~23 s por 127 ciclos de verificacion, identico al checkpoint RTN de referencia. No se dispone de tokens/s absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | KLD wiki (medio) | Flips chat | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| goodmai/Qwen3.8-27B-GPTQ-4bit | 27,36 B | no disponible | 4-bit GPTQ (MLX affine, g64) | 0.0369 | 9.05 % | Apache 2.0 | Hugging Face, MLX |
| mlx-community/Qwen3.8-27B-4bit | 27,36 B | no disponible | 4-bit RTN (MLX affine, g64) | 0.0562 | 13.13 % | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.8-27B (bf16) | 27,36 B | no disponible | bf16 | referencia | referencia | Apache 2.0 | Hugging Face |
| Q8_0 (referencia del agent replay) | 27,36 B | no disponible | 8-bit | no disponible | no disponible | no disponible | usada como baseline en la prueba de agente |

## Limitaciones y advertencias

- Solo ejecutable en el ecosistema MLX (Apple Silicon). Aunque la etiqueta diga GPTQ, no es un checkpoint para vLLM, TGI ni llama.cpp en CUDA.
- El proceso de cuantizacion introduce divergencia respecto a bf16: 7,37 % de flips top-1 en wiki y 9,05 % en chat con torch; en Splash, 7,49 % y 9,05 %. No es equivalente al modelo original.
- La calibracion de chat procede de UltraChat train, muy proxima al conjunto de test de chat usado en la evaluacion, por lo que las metricas en chat pueden estar optimistas; wiki es dominio fuera de distribucion y mas representativo.
- La PPL no es fiable como medida de fidelidad: el checkpoint RTN presenta menor PPL de chat que bf16, mientras su KLD es peor.
- El agent replay se basa en 78 turnos, muestra pequena segun el propio autor; no debe extrapolarse a todos los flujos de agente.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto en la informacion proporcionada; deben consultarse en la model card del modelo base Qwen/Qwen3.8-27B.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en colas de distribucion (KLD p99 de 1,577 en chat con Splash frente a valores mucho menores en mediana).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base y de los datos de calibracion (UltraChat, calibration_v5) antes de desplegar en produccion.
- El repo tiene 198 descargas y 0 likes en el momento de la consulta; es una publicacion de terceros, no oficial de Qwen ni de mlx-community, lo que reduce la garantia de mantenimiento.
- La model card incluye enlaces a herramientas de terceros (Basalt, Splash) y texto en ruso; no constituyen aval del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-GPTQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint de referencia (plantilla RTN): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Checkpoint upstream citado en la model card: https://huggingface.co/mlx-community/Qwen3.8-27B-GPTQ-4bit
- Perfil del cuantizador: https://huggingface.co/sady4850
- Basalt (releases v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt (web): https://bas-alt.vercel.app
- Basalt (demo estatica): https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-GPTQ-4bit&role=chat
- Splash (repositorio): https://github.com/paperniuk/splash
- Splash discussion #34 (agent replay): https://github.com/paperniuk/splash/discussions/34#discussioncomment-19226461
