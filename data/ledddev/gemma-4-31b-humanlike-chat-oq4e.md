# ledddev/Gemma-4-31B-Humanlike-Chat-oQ4e

## Resumen

Gemma-4-31B-Humanlike-Chat-oQ4e es una cuantizacion en formato oQ4e (mixed precision, 4 bits por defecto) del fine-tune conversacional LessThanThreeAI/Gemma-4-31B-Humanlike-Chat, a su vez derivado de Gemma 4 31B IT de Google. La publica el usuario ledddev y esta empaquetada especificamente para oMLX sobre Apple Silicon, con pesos en safetensors (4 shards, 2.012 tensores) que suman 19,56 GB. El modelo acepta entrada de texto e imagen (pipeline image-text-to-text) e incluye el encoder de vision, el processor, el tokenizer y la plantilla de chat; no requiere un proyector separado en oMLX.

Su relevancia practica es acotada pero clara: permite ejecutar un modelo de 31B en un Mac con memoria unificada de 48 GB (probado en un M5 Max) manteniendo capacidades multimodales, con un peso descargable de 19,56 GB frente a los 21,85 GB de la variante Q5_K_M GGUF. La cuantizacion se hizo directamente desde el checkpoint BF16 completo con oMLX 0.8.7 usando calibracion de importancia sobre 128 muestras de 512 tokens.

No es un modelo nuevo ni un entrenamiento original: es un artefacto de distribucion y cuantizacion. La ficha describe, por tanto, el formato, el rendimiento medido y las condiciones de uso, no la arquitectura interna del modelo base, que no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + imagen), arquitectura interna no disponible; heredada de Gemma 4 31B IT |
| Parametros totales | 31B segun el nombre del modelo; recuento sin verificar y no disponible como dato oficial |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como maximo oficial; los ejemplos y la validacion usan ajuste de 32K |
| Tipos de cuantizacion | oQ4e: 4 bits affine por defecto, group size 64, capas seleccionadas en 5 o 6 bits; existe Q5_K_M GGUF del mismo checkpoint |
| Idiomas soportados | en, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 2.012 tensores), dtype BF16, libreria mlx |
| Tamano del repo | 19,6 GB |
| Hardware probado | Apple M5 Max, 48 GB de memoria unificada |
| Calibracion | oqe_code_multilingual, 128 muestras de 512 tokens; estimacion de sensibilidad por proxy automatico |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion del checkpoint BF16 completo de LessThanThreeAI/Gemma-4-31B-Humanlike-Chat, que a su vez es un fine-tune conversacional de Gemma 4 31B IT de Google. El proceso de cuantizacion emplea oMLX 0.8.7 con el esquema oQ4e: precision mixta con 4 bits affine y grupo de 64 como base, elevando a 5 o 6 bits las capas identificadas como sensibles mediante calibracion de importancia con el dataset oqe_code_multilingual (128 muestras de 512 tokens) y estimacion automatica por proxy.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el fine-tune original. Tampoco se detalla la arquitectura interna (atencion, capas, dimensiones) ni innovaciones tecnicas del modelo base. El paquete incluye el encoder de vision, la configuracion del processor, el tokenizer y la plantilla de chat, lo que permite inferencia multimodal sin proyector adicional en oMLX. El modelo base expone un parametro de plantilla de chat `enable_thinking` para activar o desactivar el modo de razonamiento.

## Capacidades

- Generacion de texto conversacional en ingles y ruso, con ajuste fino orientado a un estilo de chat "humanlike".
- Comprension de imagenes (image-text-to-text): lectura de codigos y texto en imagenes, descripcion visual y respuesta a preguntas sobre imagenes.
- Modo de razonamiento activable o desactivable mediante `enable_thinking` en la plantilla de chat.
- Conversaciones multi-turno con contexto de hasta 32K en los ajustes de validacion publicados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a los idiomas declarados (en, ru); no se declara soporte de espanol.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se sirve mediante oMLX en un servidor local compatible con la API de chat completions, lo que permite integrarlo en clientes de escritorio con una ventana de 32K y sin depender de la nube.
- Lectura de codigos y texto en capturas: el ejemplo oficial demuestra la extraccion de un codigo de dos caracteres impreso en una imagen; es aplicable a digitalizacion de etiquetas, tickets o capturas de pantalla en flujos internos.
- Prototipado de aplicaciones multimodales en Apple Silicon: al incluir encoder de vision, processor y tokenizer en un unico repositorio, sirve para validar pipelines image-text-to-text en local antes de llevarlos a produccion.
- Generacion de texto creativo y conversacional en ingles y ruso: el fine-tune Humanlike Chat esta orientado a respuestas con tono natural, util para asistentes de redaccion o chat de soporte en esos dos idiomas.
- Evaluacion comparativa de cuantizaciones: el repositorio publica `validation.json` con prompts, ajustes y mediciones, lo que permite reproducir la comparacion entre oQ4e en oMLX y Q5_K_M en llama.cpp en el mismo hardware.
- Despliegue en entornos con memoria unificada limitada: con 19,63 GiB de RSS maximo muestreado en la validacion, encaja en equipos Apple de 48 GB donde una version BF16 no cabria con contexto largo.
- Investigacion sobre cuantizacion de precision mixta: el esquema oQ4e (4 bits base con capas en 5 y 6 bits) y su calibracion con oqe_code_multilingual son un caso de estudio reproducible para comparar tecnicas de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que solo se evaluo texto y que las respuestas esperadas de los ejemplos de vision (K7 y M4) no son resultados medidos.

La unica medicion publicada es una ejecucion en caliente en un Apple M5 Max con 48 GB de memoria unificada, con siete peticiones cortas en ingles y ruso, contexto de 32K, temperatura 0, thinking desactivado y limite de 384 tokens de salida por peticion (ninguna respuesta alcanzo el limite):

| Modelo y runtime | Tokens de salida | Tiempo total | Tokens/s de salida | RSS maximo muestreado |
|---|---:|---:|---:|---:|
| Este oQ4e con oMLX | 507 | 62,32 s | 8,14 | 19,63 GiB |
| Q5_K_M GGUF con llama.cpp | 473 | 85,49 s | 5,53 | 24,74 GiB |

El throughput incluye el procesamiento del prompt y excluye la carga del modelo. El RSS se muestreo tras cada respuesta y no es una medida de la asignacion maxima de GPU. Los runtimes y las longitudes de salida difieren, por lo que no es una comparacion aislada de metodos de cuantizacion. Ambos modelos superaron tres de cuatro comprobaciones de respuesta exacta y fallaron la pregunta aritmetica; la muestra es demasiado pequena para establecer equivalencia de calidad.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 19,56 GB en pesos; en la validacion, el RSS maximo muestreado fue de 19,63 GiB con contexto de 32K. La memoria total necesaria para una longitud de contexto concreta no esta publicada.
- GPU recomendadas: Apple M5 Max con 48 GB de memoria unificada es el unico hardware probado. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: al estar en formato MLX, la inferencia esta pensada para Apple Silicon; no se indica compatibilidad con GPU NVIDIA ni AMD.
- Opciones de despliegue: oMLX (runtime oficial del artefacto) y llama.cpp mediante la variante Q5_K_M GGUF del mismo checkpoint. No se mencionan vLLM ni TGI.
- Latencia y throughput: 8,14 tokens/s de salida en oMLX y 5,53 tokens/s en llama.cpp con Q5_K_M, medidos en el M5 Max de 48 GB con las condiciones descritas arriba.
- Descarga: `hf download ledddev/Gemma-4-31B-Humanlike-Chat-oQ4e --local-dir "$HOME/.omlx/models/Gemma-4-31B-Humanlike-Chat-oQ4e"`; verificacion de integridad con `shasum -a 256 -c SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Gemma-4-31B-Humanlike-Chat-oQ4e (este) | 31B (sin verificar) | 32K en validacion | oQ4e MLX / oMLX | Apache 2.0 | 8,14 tokens/s en M5 Max 48 GB |
| Gemma-4-31B-Humanlike-Chat Q5_K_M GGUF | 31B (sin verificar) | 32K en validacion | GGUF / llama.cpp | Apache 2.0 | 5,53 tokens/s en M5 Max 48 GB |
| LessThanThreeAI/Gemma-4-31B-Humanlike-Chat (BF16) | 31B (sin verificar) | no disponible | safetensors BF16 | Apache 2.0 | no disponible |
| Gemma 4 31B IT (google/gemma-4-31B-it) | 31B (sin verificar) | no disponible | no disponible | no disponible en la informacion | no disponible |

Las dos primeras filas son cuantizaciones del mismo checkpoint y comparten calidad de referencia; la diferencia medida es de runtime y memoria (19,63 GiB frente a 24,74 GiB de RSS). El checkpoint BF16 y el modelo base de Google no tienen datos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros de 31B procede del nombre del modelo y no esta verificado; no debe usarse para inferir el tamano de los pesos ni la VRAM.
- La validacion se limita a siete peticiones cortas en ingles y ruso; no establece equivalencia de calidad con el checkpoint BF16 ni con la variante GGUF.
- Ambos modelos fallaron la unica pregunta aritmetica de la bateria de comprobaciones, lo que sugiere debilidad en calculo exacto con esta configuracion (thinking desactivado, temperatura 0).
- El RSS reportado es un muestreo tras cada respuesta, no el pico de asignacion de GPU; la memoria real con contextos largos puede ser mayor.
- Idiomas declarados: solo ingles y ruso. No hay soporte declarado de espanol.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento del modelo base; al ser un fine-tune conversacional, debe validarse antes de uso en produccion.
- La licencia Apache 2.0 cubre la redistribucion de este paquete; el modelo base de Google y el fine-tune tienen sus propios terminos, que deben revisarse en sus model cards.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y fue creado y actualizado el mismo dia (22 de diciembre de 2026): es un artefacto muy reciente y sin validacion externa.
- El formato MLX restringe el despliegue a Apple Silicon; para otros entornos hay que recurrir a la variante GGUF u otras cuantizaciones del mismo checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ledddev/Gemma-4-31B-Humanlike-Chat-oQ4e
- Modelo base del fine-tune: https://huggingface.co/LessThanThreeAI/Gemma-4-31B-Humanlike-Chat
- Checkpoint BF16 de origen: https://huggingface.co/LessThanThreeAI/Gemma-4-31B-Humanlike-Chat/tree/3ef86bf3f697c3a08bc39e57a58a0c824f617e1b
- Variante Q5_K_M GGUF: https://huggingface.co/LessThanThreeAI/Gemma-4-31B-Humanlike-Chat-GGUF
- Todas las cuantizaciones del checkpoint: https://huggingface.co/models?other=base_model%3Aquantized%3ALessThanThreeAI%2FGemma-4-31B-Humanlike-Chat
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Fichero de validacion: validation.json (incluido en el repositorio)
- Ejemplos de vision: examples/vision-1.png y examples/vision-2.png (incluidos en el repositorio)
