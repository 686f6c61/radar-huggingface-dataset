# AtomicChat/GLM-5.4-GSQ-RCO-GGUF

## Resumen

GLM-5.4-GSQ-RCO-GGUF es una cuantizacion experimental en formato GGUF del checkpoint GLM-5.4-BF16 de Z.ai, publicada por AtomicChat el 23 de diciembre de 2026. Se trata de un modelo de lenguajes de arquitectura MoE (mixture of experts) con 743,38 mil millones de parametros totales en pesos completos, orientado a generacion de texto conversacional y distribuido en dos variantes de baja precision pensadas para inferencia local en hardware de gran capacidad de memoria.

La publicacion es relevante porque ofrece una via practica de ejecutar un modelo de escala 700B+ en equipos con multiples GPU de 40 GB (se reportan pruebas en ocho A100 de 40 GB) mediante las tecnicas GSQ (refinado de cuantizacion) y RCO (asignacion coherente de tipos entre proyecciones gate y up por bloque), junto con soporte en llama.cpp mediante un port especifico de GLM Loop (PR #35707). No se ha aplicado ningun adaptador ni edicion de rechazos: es una cuantizacion fiel del checkpoint base.

Las variantes disponibles son IQ1_M (185,00 GB en cinco ficheros GGUF) e IQ2_XXS (211,42 GB en seis ficheros GGUF). La licencia es la del modelo original (glm-5.4), denominada "other" en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer con bloques GLM Loop |
| Parametros totales | 743.377.032.194 (pesos completos del checkpoint BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ejemplos de despliegue con `-c 4096`) |
| Tipos de cuantizacion | IQ1_M e IQ2_XXS (GSQ-RCO), con cabecera de salida Q5_K refinada por GSQ |
| Idiomas soportados | no disponible |
| Licencia | glm-5.4 (`other`, enlazada al repositorio `zai-org/GLM-5.4-BF16`) |
| Formato de pesos | GGUF (multi-parte: 5 shards en IQ1_M, 6 shards en IQ2_XXS) |

Datos adicionales de distribucion:

| Dato | Valor |
|---|---|
| Tamano del repositorio | 396,4 GB |
| Tamano de IQ1_M | 185,00 GB (5 ficheros) |
| Tamano de IQ2_XXS | 211,42 GB (6 ficheros) |
| Modelo base | zai-org/GLM-5.4-BF16 |
| Descargas | 9.793 |
| Likes | 30 |
| Fecha de creacion | 2026-12-23 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

Segun la model card del cuantizador, el modelo base es un MoE con 78 bloques de pesos, de los cuales 28 se ejecutan dos veces con entradas de KV cache separadas (mecanismo GLM Loop). La cuantizacion GSQ-RCO aplica los mismos tipos no-expertos en ambas variantes y una cabecera de salida Q5_K refinada con GSQ; RCO asigna el mismo tipo a las proyecciones gate y up dentro de cada bloque.

En cuanto al presupuesto de pesos expertos, la variante IQ1_M comparte un presupuesto de 167,98 GB y recuantiza 88 tensores enrutados desde BF16; la variante IQ2_XXS comparte 194,41 GB y recuantiza 75 tensores enrutados desde BF16. No se dispone de informacion sobre datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, RLHF/DPO) ni sobre innovaciones de decodificacion especulativa o atencion lineal distintas del bucle de bloques descrito.

La validacion numerica reportada por el autor es CPU: ocho entradas cortas produjeron logits identicos con el commit 24cc58d de su fork de llama.cpp; en GPU (2f8813f) se observo que llama-server puede cambiar la colocacion de GPU al recargar cuando el buffer de computo CUDA no cabe en el intento de pipeline paralelo, con pequenos desplazamientos en la distribucion del primer token.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation) con soporte declarado de `--jinja` para plantillas de chat.
- Razonamiento de multiples pasos y seguimiento de instrucciones, inherente al modelo base GLM-5.4 (sin cuantificar capacidades especificas en la informacion disponible).
- Capacidad de ejecucion en llama.cpp con `llama-server`, exponible mediante API local.
- Compatibilidad declarada con `endpoints_compatible` en los tags del Hub.
- Capacidades multilingues: no disponible.
- Vision, audio, tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local de gran escala: el modelo puede servir entrevistas y dialogos multi-turno mediante `llama-server` con plantilla Jinja y contexto configurable (`-c 4096` en los ejemplos del autor), lo que permite experimentar con un 743B sin salida a la nube.
- Investigacion sobre cuantizacion extrema: sirve como referencia experimental para comparar IQ1_M (185 GB) frente a IQ2_XXS (211,42 GB) en el mismo checkpoint, evaluando el desplazamiento de la distribucion del primer token entre variantes y colocaciones de GPU.
- Laboratorios de investigacion con clusteres de GPU A100 40 GB: el caso validado por el autor (ocho A100 de 40 GB) es aplicable a evaluacion de modelos de gran escala y generacion de datos sinteticos con modelos open weight.
- Despliegue on-premise con memoria de clase servidor: para organizaciones con 200-260 GB de memoria combinada que necesiten un modelo de escala 700B sin transferir datos a terceros.
- Validacion de ports de llama.cpp: los ficheros sirven para probar el soporte GLM Loop (PR #35707) y la paridad numerica entre ejecuciones CPU y GPU.
- Base para slicing de capacidades: al no incluir edicion de rechazos ni adaptadores, es un punto de partida reproducible para estudiar el comportamiento base del modelo frente a versiones editadas.
- Evaluacion de precision numerica con multiscript shards: los SHA-256 publicados permiten integrar el modelo en pipelines internos de verificacion de artefactos de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento cualitativo explicitos son: los tests de generacion en ocho A100 de 40 GB; paridad de logits en CPU con ocho entradas cortas; y una prueba de estabilidad de carga de IQ2_XXS en 15 prompts de validacion, donde 14 de 15 produjeron distribuciones identicas y una recarga difirio en 2 de 15 prompts (KL top-50 media 0,056; maxima 0,417; cambio de token top en 1 de 15).

## Requisitos de hardware

- VRAM estimada: 185,00 GB para IQ1_M y 211,42 GB para IQ2_XXS en pesos; el autor indica que el tamano de descarga excluye KV cache y buffers de runtime, por lo que la memorencia efectiva es mayor.
- GPUs recomendadas: ocho A100 de 40 GB (320 GB agregados), escenario en el que el autor ha validado la generacion; configuraciones equivalentes con H100/A800 de 80 GB son razonables por memoria, aunque no se han publicado tests.
- Consumer GPU: no cabe de forma practica en una unica GPU consumer; la combinacion propuesta de 12 GB de GPU con 32 o 64 GB de RAM y offload a NVMe mediante Atomic Engine figura explicitamente como no verificada.
- Opciones de despliegue: llama.cpp (build con soporte GLM Loop del PR #35707, commit 2f8813f para GPU), con `llama-server -ngl 999 -c 4096 -np 1 --jinja`; vLLM, TGI y Ollama no se mencionan en la informacion.
- Latencia y throughput: no disponibles; la model card advierte que los contextos largos, tool calls y el escenario de offload NVMe no estan verificados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GLM-5.4-GSQ-RCO-GGUF (este) | 743,38B totales | no disponible | GGUF (IQ1_M, IQ2_XXS) | glm-5.4 (other) | Cuantizacion experimental de AtomicChat, 185-211 GB |
| zai-org/GLM-5.4-BF16 | 743,38B totales | no disponible | BF16 (safetensors) | glm-5.4 (other) | Checkpoint original en BF16; mayor huella de memoria |
| AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF | 743,38B totales (base) | no disponible | GGUF | glm-5.4 (other) | Variante editada para eliminar rechazos, mismo metodo GSQ-RCO |
| Otros modelos GGUF de escala comparable | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Cuantizacion experimental: el propio autor la etiqueta como experimental; IQ1_M e IQ2_XXS operan por debajo de 2,5 bits por peso, con riesgo de degradacion en tareas de alta precision.
- Estabilidad de las cargas: llama-server puede cambiar la colocacion de GPU al recargar cuando el buffer CUDA no cabe en pipeline paralelo, lo que altera ligeramente las distribuciones del primer token (KL top-50 media 0,056 en la recarga discrepante).
- Requiere un build especifico de llama.cpp (PR #35707) con soporte GLM Loop; los builds estandar pueden no cargar correctamente los bloques que se ejecutan dos veces.
- Verificacion obligatoria de integridad: los shards deben mantenerse juntos en el mismo directorio y validarse con SHA256SUMS; mezclar IQ1_M e IQ2_XXS en un mismo directorio no es correcto.
- Capacidades no verificadas: contextos largos, tool calls y el despliegue con offload a NVMe y 12 GB de GPU no han sido probados segun el autor.
- Licencia: aunque el tag del Hub dice `other`, el nombre es `glm-5.4` con enlace al LICENSE del repositorio base; no consta en la informacion si permite uso comercial.
- No se han publicado benchmarks, parametros activos, idiomas soportados ni datos de entrenamiento, por lo que la evaluacion de calidad frente a alternativas debe hacerse por medicion propia.
- No se ha aplicado edicion de rechazos ni adaptador: el comportamiento sigue el del checkpoint original y, por tanto, cualquier restriccion de seguridad o de uso es la del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/GLM-5.4-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16/blob/cc29741e07738f2658a64edb0279031cff54cac4/LICENSE
- Variante sin edicion de rechazos: https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF
- Port de llama.cpp (PR #35707): https://github.com/ggml-org/llama.cpp/pull/35707
- Commit de referencia GPU: https://github.com/AtomicBot-ai/llama.cpp/commit/2f8813fff5d54c2c8fbf736daddb16d0b0650890
- Commit de referencia CPU: https://github.com/AtomicBot-ai/llama.cpp/commit/24cc58d7fc4d439bc5a736f8c1813ef7aefece57
- Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_glm_5_4_gsq_rco&utm_content=btn_atomic
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API no censurada de AIMLAPI: https://aimlapi.com/uncensored-ai
