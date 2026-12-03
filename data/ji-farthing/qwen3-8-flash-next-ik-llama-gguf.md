# ji-farthing/Qwen3.8-Flash-Next-ik-llama-GGUF

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de gran escala desarrollado por Alibaba Qwen, publicado bajo la licencia comunitaria qwen-community-license-1.0. La ficha presente documenta una familia de cuantizaciones GGUF del modelo original, preparadas por el usuario ji-farthing para su uso con el motor ik_llama.cpp. El modelo base cuenta con 179.551.124.096 parámetros totales, lo que lo sitúa en la categoría de modelos densos de gran tamaño orientados a generación de texto y cargas agénticas.

El repositorio ofrece cuatro recetas de cuantización distintas: dos versiones de la receta KT (IQ4_KT e IQ3_KT, en su iteración v3), una versión anterior IQ4_KT_v2 y una conversión a GGUF del checkpoint NVFP4 de NVIDIA. Las recetas KT emplean una importance matrix calibrada específicamente para coding agéntico, junto con una cabeza MTP (multi-token prediction) cuantizada por separado que habilita decodificación especulativa. Esta orientación hacia el trabajo agéntico y de generación de código es el rasgo diferencial del paquete.

La relevancia actual del repositorio radica en que permite ejecutar un modelo de 179.000 millones de parámetros en configuraciones de hardware modestas, manteniendo los expertos enrutados en RAM mientras los tensores principales residen en la GPU. Con 7.381 descargas y 20 likes en el momento de la consulta, es una opción consolidada dentro del ecosistema ik_llama.cpp para despliegues de código agéntico con requisitos de memoria ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con cabeza MTP (multi-token prediction) para decodificacion especulativa; el modelo base es de tipo MoE segun la nomenclatura de expertos enrutados que emplea la model card |
| Parametros totales | 179.551.124.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (segun el ejemplo de cache KV documentado en la model card) |
| Tipos de cuantizacion | IQ4_KT (v3), IQ3_KT (v3), IQ4_KT_v2, NVFP4 + FP8, IQ4_KT para la cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | GGUF (multishard para las recetas KT; archivo unico para NVFP4-FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de 179.551 millones de parametros con una cabeza MTP (multi-token prediction) que actua como modelo borrador para decodificacion especulativa. La model card del repositorio de cuantizaciones describe el uso de "expertos enrutados" (routed experts), lo que indica una arquitectura de mezcla de expertos (MoE) en la que solo una fraccion de los parametros se activa por token; sin embargo, no se especifica el numero de expertos ni la cantidad de parametros activos. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal del paquete de cuantizaciones es el uso de una importance matrix (`qwen4exp-agentic-v3.imatrix`) calibrada especificamente para coding agentico, que guia la asignacion de bits durante la cuantizacion para minimizar la divergencia en tareas de codigo. Las recetas KT incorporan ademas una cabeza MTP cuantizada de forma independiente (`Qwen3.8-Flash-Next-MTP-ik_llama-IQ4_KT.gguf`, 2,21 GiB) que permite decodificacion especulativa. La version NVFP4-FP8 es una conversion directa del checkpoint NVFP4 de NVIDIA, sin recuantizar, realizada con ik_llama.cpp en el commit `02bc41b`.

## Capacidades

- Generacion de texto conversacional y completado de instrucciones, con pipeline text-generation.
- Generacion y comprension de codigo, con cuantizacion calibrada especificamente para coding agentico mediante importance matrix.
- Razonamiento multi-paso y flujos agenticos, segun la orientacion declarada del calibrado de la importance matrix.
- Decodificacion especulativa mediante cabeza MTP, que acelera la generacion al predecir multiples tokens por paso.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque la orientacion agentica del calibrado lo sugiere.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Vision y audio: no soportados (el repositorio se etiqueta como text-only).

## Casos de uso

- Asistente de coding agentico en produccion: el modelo puede integrarse en pipelines de generacion y revision de codigo, aprovechando la importance matrix calibrada para coding agentico que reduce la divergencia en tareas de programacion (KLD medio de 0,056 en codigo para IQ4_KT v3).
- Despliegue en servidores con GPU de memoria limitada: gracias a la estrategia de mantener los expertos enrutados en RAM (52,6 GiB para IQ4_KT v3) y solo 4,5 GiB de tensores en GPU, es viable ejecutar un modelo de 179.000 millones de parametros en estaciones de trabajo con GPU de 8-24 GB y suficiente RAM.
- Generacion de codigo con baja latencia: la cabeza MTP habilita decodificacion especulativa, lo que reduce el tiempo por token en tareas de completado y generacion de codigo, adecuado para asistentes interactivos en IDE.
- Procesamiento de contextos largos: con 256K tokens de contexto, el modelo puede analizar repositorios completos, documentacion extensa o conversaciones multi-turno largas en tareas de revision y refactorizacion.
- Evaluacion y experimentacion en investigacion: las distintas recetas de cuantizacion (IQ4_KT, IQ3_KT, IQ4_KT_v2, NVFP4-FP8) con sus respectivas metricas KLD permiten estudiar el impacto de la cuantizacion en la calidad del modelo con referencias cuantitativas.
- Despliegue en hardware Blackwell con NVFP4: la version NVFP4-FP8, con todos los tensores en GPU (74,4 GiB) y 9,2 GiB de memoria host, esta pensada para GPUs Blackwell con memoria suficiente, como la GB10.
- Servicio conversacional de texto: el modelo base es de tipo conversacional y puede emplearse en atencion al cliente o asistentes virtuales, aunque la licencia qwen-community-license-1.0 debe revisarse antes de un uso comercial.

## Benchmarks y rendimiento

La model card proporciona metricas de divergencia KL (KLD) frente a la referencia BF16, que miden la perdida de calidad introducida por la cuantizacion, no el rendimiento absoluto del modelo en tareas:

| Cuantizacion | KLD medio ingles | KLD medio codigo | Peso total | Tensores en GPU | Expertos enrutados |
|---|---|---|---|---|---|
| v3 IQ4_KT | 0,058 | 0,056 | 82,75 GiB | 4,5 GiB | 52,6 GiB en RAM o VRAM |
| v3 IQ3_KT | 0,085 | 0,078 | 72,52 GiB | 4,5 GiB | 47,2 GiB en RAM o VRAM |
| IQ4_KT_v2 | 0,133 | 0,125 | 80,72 GiB | 2,4 GiB | 52,6 GiB en RAM o VRAM |
| NVFP4-FP8 | n/a | n/a | 128,02 GiB | 74,4 GiB (todas las capas) | en GPU |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card advierte explicitamente que un KLD menor no establece la correccion de la generacion.

## Requisitos de hardware

- VRAM para IQ4_KT v3: 4,5 GiB de tensores del modelo en GPU, mas cache KV y buffers de computo (unos 7,5 GiB adicionales a 256K de contexto con `-ub 1024`). Los 52,6 GiB de expertos enrutados pueden residir en RAM o VRAM.
- VRAM para IQ3_KT v3: 4,5 GiB de tensores en GPU y 47,2 GiB de expertos enrutados en RAM o VRAM.
- VRAM para IQ4_KT_v2: 2,4 GiB de tensores en GPU y 52,6 GiB de expertos enrutados en RAM o VRAM.
- VRAM para NVFP4-FP8: 74,4 GiB con todas las capas en GPU, mas 9,2 GiB de memoria host. Probado unicamente en GB10 (Blackwell).
- GPU recomendadas: para las recetas KT, cualquier GPU con 8-24 GB de VRAM y suficiente RAM del sistema (64 GB o mas recomendable para los expertos enrutados); para NVFP4-FP8, una GPU Blackwell con al menos 74,4 GiB de VRAM utilizable.
- Cabe en GPU de consumo: si, las recetas KT estan disenadas precisamente para ello, manteniendo los expertos enrutados en RAM del sistema.
- Opciones de despliegue: ik_llama.cpp en el commit `cb860a9` o posterior (merge del PR #2481) para las recetas KT; commit `832cfca` o posterior para NVFP4-FP8. No se mencionan otros motores como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles de forma numerica. La model card indica que reducir `-c` disminuye el contexto, reducir `-ub` reduce la velocidad de procesamiento de prompt y mover tensores a CPU con `-ot` reduce la velocidad de decodificacion.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo base Qwen3.8-Flash-Next es la referencia directa, disponible en BF16 en el repositorio oficial de Qwen, pero no se han facilitado datos de rendimiento de terceros para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen3.8-Flash-Next (base) | 179,55 B | no disponible | qwen-community-license-1.0 | safetensors (BF16) |
| Qwen3.8-Flash-Next ik-llama GGUF (este repo) | 179,55 B | 256K | qwen-community-license-1.0 | GGUF cuantizado |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia qwen-community-license-1.0 es una licencia "other" que debe revisarse integramente antes de cualquier uso comercial; la model card enlaza al texto de la licencia en el repositorio oficial de Qwen.
- Las recetas KT requieren una version concreta de ik_llama.cpp (`cb860a9` o posterior); versiones anteriores no leen correctamente las colas de fila KT y producen resultados incorrectos.
- NVFP4-FP8 requiere `832cfca` o posterior y solo se ha probado en GB10; su uso en otras GPUs Blackwell no esta validado en la informacion disponible.
- Las metricas KLD miden divergencia frente a la referencia BF16 en las muestras documentadas, pero un KLD bajo no garantiza la correccion de la generacion; el modelo puede alucinar.
- No se dispone de informacion sobre sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- Los idiomas soportados no estan documentados; no se puede asumir un rendimiento multilingue uniforme.
- El widget de descarga de Hugging Face no reconoce los archivos `_KT` ni `NVFP4_KS`, por lo que es necesario usar los enlaces directos de la tabla de la model card.
- El tamano total del archivo no equivale al requisito de RAM cuando `--defer-ple` mantiene la tabla PLE en disco.
- El modelo es text-only; no soporta vision ni audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ji-farthing/Qwen3.8-Flash-Next-ik-llama-GGUF
- Repositorio de la version v2: https://huggingface.co/ji-farthing/Qwen3.8-Flash-Next-ik-llama-GGUF_v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
- PR #2481 de ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp/pull/2481
