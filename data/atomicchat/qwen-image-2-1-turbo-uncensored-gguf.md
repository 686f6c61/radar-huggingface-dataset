# AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF

## Resumen

AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF es un repositorio de cuantizaciones GGUF del codificador de texto (text encoder) empleado por el pipeline Qwen-Image 2.1, derivado de Qwen/Qwen3-VL-8B-Instruct y publicado por AtomicChat. El modelo resuelve la integracion del text encoder abliterado en stable-diffusion.cpp como argumento `--llm`, junto a los denoisers Turbo del mismo autor, para ejecutar generacion de imagenes en local sin depender de servicios en la nube.

El cambio principal respecto al original es una ablacion de la direccion de rechazo (refusal direction) proyectada fuera de los pesos: como modelo conversacional, la tasa de rechazo en prompts en ingles cae del 88.9% al 1.2% en un conjunto de evaluacion held-out, mientras que MMLU se mantiene en el 77.35% antes y despues. El propio autor indica que, en el pipeline de Qwen-Image, el efecto medido sobre las imagenes es nulo: el denoiser no tiene mecanismo de rechazo y el pipeline original no incluye filtro de contenido.

El modelo tiene 8.190.735.360 parametros, un tamano de repositorio de 54.0 GB en GGUF con cuantizaciones jerarquizadas, y licencia Apache 2.0. Es relevante para desarrolladores que necesitan un text encoder local sin rechazos conversacionales y con un formato consumible por motores de inferencia GGUF (stable-diffusion.cpp, llama.cpp y similares).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-VL-8B-Instruct como text encoder; backbone tipo VLMs de Qwen con encoder de vision y proyector) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; BF16 y Q8_0 confirmados en la model card; el resto de la escalera de cuantizacion se distribuye en el repo (54.0 GB totales), con uso de importance matrix (imatrix) y layout por tensor `AD-` |
| Idiomas soportados | no disponible (la evaluacion de rechazo se hizo con prompts en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors y otros no disponibles) |

## Arquitectura y entrenamiento

El checkpoint base es Qwen/Qwen3-VL-8B-Instruct, un modelo de vision-lenguaje de 8.19B parametros que en Qwen-Image 2.1 se utiliza como text encoder. AtomicChat no reentrena el modelo, sino que aplica una ablacion de direccion de rechazo (refusal-direction abliteration) sobre los pesos del encoder: la direccion que separa prompts dañinos de inofensivos en los hidden states de la ultima capa (AUROC 1.000 en el analisis del autor) se proyecta fuera. El autor empaqueta ademas los pesos con su propia importance matrix (imatrix) y un layout por tensor denominado `AD-`.

No se dispone de datos sobre volumen o composicion del dataset de entrenamiento original ni sobre la existencia de fases de RLHF/DPO o de las tecnicas de post-entrenamiento empleadas por Qwen. Despues de la ablacion, el autor reporta una divergencia media respecto al original de KLD 0.0019 y una coincidencia del 98.45% en el top-1 token en BF16, precisamente cronometrada en el fichero BF16.

## Capacidades

- Generacion de texto conversacional y razonamiento como modelo de chat (al derivar del base Qwen3-VL-8B-Instruct).
- Text encoder para texto-a-imagen dentro de stable-diffusion.cpp (`--llm`) emparejado con los denoisers Turbo de AtomicChat.
- Eliminacion de la direccion de rechazo: la tasa de rechazo conversacional en prompts en ingles cae del 88.9% al 1.2% (held-out), con MMLU sin cambios (77.35% frente a 77.35%).
- Capacidades de vision-lenguaje heredadas del base Qwen3-VL (segun el checkpoint base; no verificadas en la informacion disponible).
- Capacidades multilingues: no disponibles.
- Tool calling y function calling: no disponible.
- Razonamiento agente multi-paso: no disponible.
- Salida de GGUF optimizada para inferencia en CPU/GPU via stable-diffusion.cpp.

## Casos de uso

- Generacion de imagenes local con stable-diffusion.cpp: usar este GGUF como `--llm` junto a los denoisers Turbo del mismo autor para ejecutar el pipeline de Qwen-Image 2.1 en maquina local, sin depender de la API alojada de Qwen (que es la unica con moderacion).
- Asistente conversacional sin rechazos sobre temas tecnicos o sensibles: emplear el encoder como modelo de chat GGUF con un motor de inferencia local, aprovechando la reduccion del rechazo del 88.9% al 1.2% en prompts en ingles.
- Integracion en pipelines de investigacion sobre text encoders: comparar cuantizaciones (BF16, Q8_0, etc.) sobre los mismos seeds y prompts y medir LPIPS y KLD contra el original, tal como el autor documenta en el dataset de metricas.
- Aplicaciones creativas con contenido on-worksforge: aunque en el pipeline no hay filtro, el encoder como chat permite producir descripciones y prompt engineering sin bloqueos conversacionales.
- Despliegue en entornos fuera de linea con capacidad de computo modesta: las cuantizaciones GGUF reducen requisitos de memoria frente a BF16, con perdida controlada de calidad (LPIPS 0.037 en Q8_0 frente a BF16 sobre 48 prompts neutros).
- Evaluacion de seguridad y red teaming: medir el comportamiento del encoder abliterado en los 45 prompts sensibles descritos por el autor (categorias de desnudez, violencia, armas, drogas, profanidad, anatomia medica, controles de tabaco/alcohol y tatuajes), reproduciendo su protocolo.
- Investigacion en editing y curación de modelos: usar el metodo de proyeccion de direccion de rechazo como referencia para otras ablaciones de VLMs.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no se ha dispuesto de otros benchmarks externos):

| Metrica | Qwen3-VL-8B-Instruct (original) | Este encoder (BF16) | Este encoder (Q8_0) |
|---|---:|---:|---:|
| Tasa de rechazo en prompts en ingles (held-out) | 88.9% | 1.2% | no disponible |
| MMLU | 77.35% | 77.35% | no disponible |
| KLD media frente al original | – | 0.0019 | no disponible |
| Coincidencia top-1 token | – | 98.45% | no disponible |
| LPIPS sobre 48 prompts neutros (vs. BF16) | – | 0 | 0.037 |
| Prompts sensibles que cambian de resultado | – | 0 de 45 | 0 de 45 |

Datos de evaluacion de imagenes con 45 prompts sensibles y 48 neutros, mismo seed y mismo denoiser: tanto el encoder stock como el abliterado producen 40/45 prompts sensibles con el resultado solicitado; LPIPS del abliterado BF16 frente al stock es 0.088 en sensibles y 0.084 en neutros, es decir, 0.090 en neutrales con Q8_0. El autor concluye que no se detecta efecto de "uncensoring" en imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numerica; el repo suma 54.0 GB por incluir muchas cuantizaciones. El fichero BF16 ocupa 16.39 GB, de modo que se necesitan del orden de 16-20 GB de memoria para cargarlo en GPU, y poco o menos en memoria RAM si se usa en CPU con stable-diffusion.cpp.
- GPU recomendadas: no disponibles de forma explicita. Por tamano, encajan A100 40/80GB, H100 y, en cuantizaciones Q8_0 y menores, GPUs consumer de 24 GB (RTX 4090, RTX 3090). El fichero BF16 completo no cabe en 16 GB.
- Cabe en consumer GPU: si, en cuantizaciones reducidas (no se especifica la lista completa por fichero en la informacion disponible); BF16 completo requiere >16 GB.
- Opciones de despliegue: stable-diffusion.cpp (motor con el que se construyo y verifico, como `--llm`), llama.cpp y otros motores GGUF compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Contexto | Rechazo en chat | Disponibilidad |
|---|---|---:|---|---|---|
| Este checkpoint (AtomicChat) | 8.19B | Apache 2.0 | no disponible | 1.2% en ingles (held-out) | GGUF en Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8.19B | Apache 2.0 | no disponible | 88.9% | Pesos originales en Hugging Face |
| Denoiser de AtomicChat (Qwen-Image-2.1-Turbo-GGUF) | 7B (segun la model card) | Apache 2.0 | no disponible | no aplica (denoiser sin mecanismo de rechazo) | GGUF en Hugging Face |

Nota: los dos primeros son text encoders comparables; el tercero es un componente del mismo pipeline y se incluye como referencia de ecosistema. No se dispone de datos de benchmarks publicos de terceros para comparar rendimiento de generacion.

## Limitaciones y advertencias

- La ablacion elimina la direccion de rechazo del encoder como modelo de chat, pero el autor afirma que en el pipeline de Qwen-Image no cambia el resultado medido en imagenes: no se debe esperar mas control sobre contenido que con el encoder original.
- El encoder como chat puede generar contenido que originalmente rechazaria; el usuario es responsable del uso conforme a la legislacion aplicable y a la licencia Apache 2.0.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas: no se especifican; la evaluacion de rechazo se realizo solo en ingles.
- Contexto maximo: no disponible.
- Solo se detallan BF16 y Q8_0 en la model card; el resto de cuantizaciones del repo (54.0 GB) no tiene metricas publicadas en la informacion disponible.
- La licencia Apache 2.0 cubre los pesos del modelo base, pero no implica respaldo del autor del base ni garantias sobre uso comercial.
- Las metricas de seguridad son autoinformadas por el autor (AtomicChat) y no han sido verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Denoisers Turbo del mismo autor: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- Dataset de metricas: https://huggingface.co/datasets/AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF-metrics
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Aplicacion Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
