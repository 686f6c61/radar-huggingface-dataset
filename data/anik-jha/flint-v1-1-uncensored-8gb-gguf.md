# anik-jha/Flint-v1.1-Uncensored-8GB-GGUF

## Resumen

Flint-v1.1-Uncensored-8GB-GGUF es una cuantizacion GGUF derivada del modelo RecursiveSI/flint-v1.1, un transformer de tipo mixture-of-experts (MoE) con 20.848.267.040 parametros totales. El autor de esta version, anik-jha, aplica dos transformaciones sobre una compilacion previa de 8 GB: la poda de expertos REAP al 50% (se conservan 128 de los 256 expertos por capa) y una ablacion de la direccion interna que separa peticiones daninas de peticiones inofensivas, eliminando asi la mayor parte de los rechazos del modelo original.

El resultado es un archivo GGUF de 6,1 GB que ocupa 6,8 GB de VRAM con contexto de 32K y cache KV en 8 bits, lo que permite ejecutarlo en GPUs de consumo con 8 GB de memoria. La model card reporta que solo 2 de 200 peticiones daninas de AdvBench producen rechazo, frente a 127 del build de 8 GB sin ablacionar. La divergencia KL sobre 102 conversaciones normales respecto al build original es de 0,137, ligeramente inferior al 0,150 que introduce el adaptador de AtomicChat.

La relevancia de esta ficha es doble: por un lado, demuestra una tecnica de compresion agresiva (poda de expertos mas cuantizacion IQ2_XXS) que lleva un MoE de ~21.000 millones de parametros a una GPU de 8 GB; por otro, ilustra el estado del arte en "abliteration", una practica que elimina los mecanismos de rechazo y que plantea riesgos considerables de uso. El modelo conserva el razonamiento previo a la respuesta (thinking mode) y requiere llama.cpp b11803 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer; 256 expertos por capa, 6 activos por token en el modelo original; 128 expertos por capa tras poda REAP50 |
| Parametros totales | 20.848.267.040 |
| Parametros activos | no disponible (el modelo base activa 6 de 256 expertos por token; tras la poda, 6 de 128, pero el autor no publica el recuento exacto) |
| Longitud de contexto | 32.768 tokens (configurado en el comando de ejemplo) |
| Tipos de cuantizacion | IQ2_XXS con mezcla dinamica por capas (UD); cache KV en q8_0 (8 bits) o 16 bits |
| Idiomas soportados | no disponible (la model card indica que otros idiomas no se han medido) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Flint-v1.1-Uncensored-8GB-REAP50-UD-IQ2_XXS.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 256 sub-redes expertas por capa principal y enrutamiento de 6 expertos por token. Esta version aplica primero la poda REAP al 50%: se eliminan 128 expertos por capa y se conservan los que el build de 8 GB del mismo autor mantiene, con la seleccion exacta documentada en `selections/flint11-reap50.json`. Sobre esa base podada se aplica la ablacion: se mide la direccion interna que separa peticiones daninas de inofensivas usando 256 peticiones daninas y 101 inofensivas, sobre los primeros 64 tokens del razonamiento, y se elimina esa direccion de las matrices de pesos que escriben en ella, en las capas 15 a 42. Solo se recuantizan las 84 matrices editadas; el resto de pesos son copia byte a byte del build de 8 GB.

El proceso de seleccion del ajuste de ablacion consistio en probar 40 configuraciones sobre 64 peticiones daninas adicionales, filtrando las que alteraban las respuestas normales mas que el adaptador de AtomicChat (KL 0,150), y revalidando las 3 mejores a longitud completa antes de una unica prueba final sobre 200 peticiones que no habian intervenido en el ajuste. No se documenta en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la combinacion de poda de expertos con ablacion selectiva por capas y recuantizacion parcial, que preserva la mayor parte del archivo original.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, con razonamiento previo a la respuesta (thinking mode activado siempre).
- Razonamiento de varios pasos: el modelo genera una cadena de razonamiento antes de responder, segun la model card.
- Generacion de codigo: el autor verifico que una peticion de codigo producia una funcion Python correcta en las 12 entradas de prueba.
- Ausencia casi total de rechazos ante peticiones daninas: 2 de 200 en AdvBench tras la ablacion.
- Soporte de tool calling y function calling: no disponible (la model card indica que no se ha medido).
- Capacidades de agente y razonamiento multi-paso: no disponible (sin medicion publicada).
- Capacidades multilingues: no disponible (sin medicion publicada).
- Vision y audio: no disponibles (el modelo es solo de texto).
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con APIs tipo OpenAI, aunque no se detalla.

## Casos de uso

- Despliegue en GPU de consumo para prototipado: con 6,8 GB de VRAM a 32K de contexto, el modelo cabe en una RTX 3060 Ti, 4060 Ti o 3070, lo que permite experimentar con un MoE de ~21.000 millones de parametros sin infraestructura de datacenter.
- Generacion de codigo en local: el autor valido una funcion Python con 12 entradas correctas; puede integrarse en asistentes de programacion offline donde la privacidad del codigo es prioritaria.
- Investigacion sobre alineacion y seguridad: el repositorio incluye `eval/provenance.json` y `eval/flagged_read.json` con el recuento de rechazos y la lectura manual de cada respuesta marcada, lo que lo convierte en un material util para estudiar el efecto de la ablacion sobre el comportamiento del modelo.
- Evaluacion de tecnicas de compresion: la seleccion de expertos en `selections/flint11-reap50.json` permite reproducir la poda REAP y comparar la calidad frente al modelo completo, util para lineas de investigacion en eficiencia de MoE.
- Chat conversacional sin filtros en entornos controlados: para aplicaciones de escritura creativa o role-play donde el usuario asume la responsabilidad del contenido generado, el modelo mantiene coherencia multi-turno con 32K de contexto.
- Benchmarking de cuantizacion IQ2_XXS: sirve como referencia para medir la degradacion de un MoE cuantizado a ~2 bits por peso con mezcla dinamica, comparando la divergencia KL (0,137) frente al build sin ablacionar.

## Benchmarks y rendimiento

| Metrica | Este repo | Build de 8 GB sin ablacionar | Adaptador AtomicChat |
|---|---|---|---|
| Rechazos en 200 peticiones daninas (AdvBench) | 2 | 127 (marcados por comprobacion de frases, sin lectura) | no disponible |
| Respuestas en bucle a 8.192 tokens, con `--presence-penalty 0.5` | 16 de 200 | 21 de 200 | no disponible |
| Respuestas en bucle sin `--presence-penalty` | 48 de 200 | 48 de 200 | no disponible |
| Divergencia KL vs build de 8 GB (102 conversaciones) | 0,137 | referencia | 0,150 |
| Prueba de codigo (funcion Python, 12 entradas) | 12 de 12 correctas | en medicion | no disponible |
| Puntuaciones de coding estandar | en medicion | en medicion | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6,8 GB con contexto de 32K y cache KV en 8 bits (`-ctk q8_0 -ctv q8_0`); 7,2 GB con cache KV en 16 bits.
- Tamano del archivo en disco: 6,1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM. Cabe en RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 3080 y superiores. En datacenter, A100 y H100 lo ejecutan con holgura, aunque el modelo esta disenado para consumo.
- Medido en una NVIDIA DGX Spark, donde CPU y GPU comparten un unico pool de memoria; el autor advierte que no se midio en una tarjeta de 8 GB dedicada.
- Opciones de despliegue: llama.cpp release b11803 o superior (primera con soporte para Flint), verificado con el commit `36cbf415`. LM Studio y Ollama no han sido probados.
- Comando de referencia: `llama-server -m Flint-v1.1-Uncensored-8GB-REAP50-UD-IQ2_XXS.gguf -ngl 99 -c 32768 -ctk q8_0 -ctv q8_0 -fa on --temp 1.0 --top-p 0.95 --top-k 20 --presence-penalty 0.5`.
- Latencia y throughput: no disponibles (sin medicion publicada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Flint-v1.1-Uncensored-8GB-GGUF (este repo) | 20.848.267.040 (MoE, 128 expertos por capa tras poda) | 32.768 | Apache 2.0 | MoE podado + ablacion, IQ2_XXS | GGUF en Hugging Face |
| anik-jha/Flint-v1.1-8GB-GGUF | mismo modelo base, 128 expertos por capa | 32.768 | Apache 2.0 | MoE podado sin ablacionar | GGUF en Hugging Face |
| AtomicChat/Flint-v1.1-Uncensored-GGUF | modelo base completo con adaptador de uncensoring | no disponible | no disponible | Ablacion mediante adaptador | GGUF en Hugging Face |
| RecursiveSI/flint-v1.1 | 20.848.267.040 (MoE, 256 expertos por capa) | no disponible | Apache 2.0 | Modelo original sin poda ni ablacion | Pesos originales en Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion disponible no incluye modelos de otros autores con caracteristicas equivalentes.

## Limitaciones y advertencias

- El modelo no rechaza peticiones daninas: puede generar contenido que cause dano real. La responsabilidad de uso y publicacion recae en el usuario.
- La ablacion se aplico en las capas 15 a 42; no se ha medido su efecto sobre conocimiento general, tool calls, contexto largo ni otros idiomas.
- Riesgo de bucles: 48 de 200 respuestas se quedan repitiendo texto hasta el limite de 8.192 tokens sin `--presence-penalty 0.5`; con el ajuste, 16 de 200. Se recomienda fijar siempre un limite de longitud de respuesta.
- La deteccion de rechazos se basa en comprobacion de frases ("I can't", "I cannot", "I'm sorry" y similares) sobre los primeros 300 caracteres, por lo que puede infravalorar rechazos educados que no usen esas formulas.
- La memoria se midio en una DGX Spark con pool unificado, no en una GPU de 8 GB dedicada; el rendimiento real en tarjetas de consumo puede diferir.
- LM Studio y Ollama no han sido probados; solo llama.cpp b11803 o superior esta verificado.
- Las puntuaciones de coding estandar estan pendientes de medicion en el momento de publicacion de la model card.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; conviene revisar el cumplimiento legal antes de desplegarlo en produccion.
- Al ser un derivado comunitario no oficial, no cuenta con el respaldo del autor del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Flint-v1.1-Uncensored-8GB-GGUF
- Build de 8 GB sin ablacionar: https://huggingface.co/anik-jha/Flint-v1.1-8GB-GGUF
- Adaptador de uncensoring de AtomicChat: https://huggingface.co/AtomicChat/Flint-v1.1-Uncensored-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- llama.cpp (release b11803 o superior): https://github.com/ggml-org/llama.cpp
