# AMAImediacom/ZONOS3-Small-MLX-fp16

## Resumen

ZONOS3-Small-MLX-fp16 es una publicacion derivada del modelo Zyphra/ZONOS3-Small, un sistema text-to-speech y any-to-any de tipo mixtura de expertos con unos 61 000 millones de parametros totales y 3 900 millones activos por token. La publicacion, realizada por AMAImediacom el 23 de diciembre de 2026, reproduce el conjunto completo de pesos en FP16 en formato safetensors troceado en ficheros de como maximo 5 GB, de modo que pueda subirse al Hub de Hugging Face sin superar el limite por fichero.

El modelo original esta disenado para sintesis de voz multilingue en 128 idiomas con diez libros de codigos de audio, lo que lo situa en la categoria de sistemas de locucion neural de gran escala. La relevancia de esta publicacion concreta es la de disponer de los pesos completos en FP16 con trazabilidad verificada (SHA-256 por shard, contabilidad de desbordes BF16 a FP16 y mapa de indice para los 94 tensores de expertos), aunque no se ejecuto inferencia durante su preparacion.

Conviene advertir de entrada que esta publicacion no es un reemplazo directo del esquema de sharding original: los seis componentes funcionales (lm_dense, wave_encoder, refcomp, codec_decoder, codec_encoder y teacher) se mantienen como ficheros independientes y los expertos se reparten en 32 shards, por lo que los cargadores MLX/zonos3 deben leer esa estructura especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zonos3SmallForConditionalGeneration (model_type `zonos3_small`), 48 capas, MoE con 256 expertos y 8 activos por token, 2560 de dimension oculta |
| Parametros totales | Aproximadamente 61 000 millones |
| Parametros activos | 3 900 millones (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Publicacion en FP16 (float16); el autor del modelo original ofrece gguf, nvfp4 y q8, no incluidos en este repositorio |
| Idiomas soportados | Multilingue, 128 idiomas segun la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (100 % F16, 3204 tensores en componentes y 94 claves de expertos en 32 shards; payload total del repo 17,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es una mixtura de expertos (MoE) de 48 capas con 256 expertos por capa y 8 activos por token, con una dimension oculta de 2560, lo que da lugar a unos 61 000 millones de parametros totales y 3 900 millones activos durante la inferencia. El modelo cuenta con un tronco denso (lm_dense) y un bloque de expertos distribuido en 94 tensores (`l1.w13/l1.w2` hasta `l47.w13/l1.w2`), ademas de modulos de codificacion y decodificacion de audio: wave_encoder, codec_encoder, codec_decoder, refcomp (copia de referencia para clonacion de voz) y teacher.

Esta publicacion no aporta informacion sobre el conjunto de entrenamiento, el numero de tokens, la composicion del corpus ni el uso de RLHF, DPO u otras tecnicas de alineacion. El trabajo realizado por AMAImediacom es de conversion y troceado: los ficheros de expertos se generaron convirtiendo en streaming el fichero original `zonos3/lm_experts_bf16.safetensors` (118 279 381 344 bytes, SHA-256 `b8511a73f4fecd5b7c34635e0068d6e57ff30a240a7d42f26693c90b72c5cc3e`), y los valores BF16 raros que excedian el maximo de FP16 (65504), por ejemplo en `l1.w13`, saturados a +/-65504 para que todos los pesos publicados resultaran finitos. La verificacion se realizo shard a shard (parseo de cabecera JSON, limite estricto de 5 000 000 000 bytes, offsets contiguos, distribucion de dtypes F16, conjunto esperado de claves y SHA-256). Los codec_decoder y codec_encoder comparten 693 nombres de clave, por lo que no se fusionaron en un unico mapa de pesos.

## Capacidades

- Sintesis de voz (text-to-speech) multilingue en 128 idiomas con diez libros de codigos de audio.
- Generacion any-to-any de audio con decodificacion mediante codec neural.
- Clonacion de voz mediante el componente `refcomp` (copia de referencia).
- Codificacion de audio via codec_encoder y decodificacion via codec_decoder.
- Soporte de etiquetas think no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades de vision: no disponible.

## Casos de uso

- Doblaje y locucion automatizada multilingue: el modelo cubre 128 idiomas y dispone de codificador y decodificador de audio, por lo que se puede emplear en cadenas de doblaje de video donde se sintetiza la locucion en varios idiomas a partir del mismo guion.
- Clonacion de voz para lectura de audiolibros: el componente `refcomp` permite condicionar la sintesis con una muestra de referencia del locutor, lo que resulta adecuado para producir horas de audio con una voz consistente.
- Sistemas de atencion al cliente con respuestas habladas: la sintesis de voz se puede integrar detras de un front-end de dialogo en turnos, generando locuciones naturales que se reproducen al usuario en lugar de mensajes de texto.
- Asistentes accesibles y lectores de pantalla: la generacion de voz multilingue permite convertir documentos, notificaciones y contenido web en audio para usuarios con discapacidad visual.
- Personajes y contenido interactivo: la capacidad de codificar audio (`codec_encoder`) y sintetizar con una referencia resulta util en videojuegos, doblaje de avatares y contenido generado por usuarios.
- Investigacion sobre sistemas MoE de audio: los pesos FP16 verificados con trazabilidad SHA-256 y el indice de expertos documentado facilitan experimentos reproducibles sobre eficiencia de expertos, compresion y cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con los ~61 000 millones de parametros totales en FP16 (16 bits por parametro), los pesos ocupan del orden de 122 GB, mas la memoria correspondiente a los codecs y al contexto de generacion.
- En consumer GPU no cabe en solitario: una RTX 4090 (24 GB) o una RTX 3060 Laptop de 6 GB no pueden alojar el conjunto en FP16 sin tecnicas de descarga a RAM o cuantizacion no incluida en este repositorio.
- Para inferencia comoda se recomienda un nodo con H200 o Blackwell de 141 GB o una combinacion de H100 de 80 GB con descarga parcial; el propio autor de la conversion menciona alquiler de H200/Blackwell para modelos de esta clase.
- Opciones de despliegue: los cargadores `zonos3` y el backend MLX, leyendo los seis ficheros de componentes y los 32 shards de expertos segun `model.safetensors.index.json`. La model card advierte que los cargadores no son compatibles con el esquema de sharding original `model-*.safetensors`.
- No se incluyen variantes GGUF, nvfp4 ni q8 en este repositorio, aunque el autor indica que existen en el conjunto upstream de 144 ficheros.
- Latencia y throughput: no disponible, la inferencia no se ejecuto durante la publicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZONOS3-Small-MLX-fp16 (esta publicacion) | ~61 000 M totales / ~3 900 M activos | No disponible | Sin benchmarks en la informacion disponible | Apache-2.0 | Hugging Face, repo de 17,1 GB en 38 safetensors |
| Zyphra/ZONOS3-Small (original) | ~61 000 M totales / ~3 900 M activos | No disponible | Sin benchmarks en la informacion disponible | Apache-2.0 | Hugging Face, 144 ficheros con gguf, nvfp4 y q8 |
| Otros TTS multilingues de referencia | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa fiable con la informacion disponible es con el modelo original del que deriva: misma arquitectura y licencia, pero el original ofrece esquema de sharding estandar y variantes cuantizadas, mientras esta publicacion ofrece FP16 completo verificado con troceado propio y sin inferencia probada.

## Limitaciones y advertencias

- La publicacion no es un reemplazo directo del conjunto original: los seis componentes (lm_dense, wave_encoder, refcomp, codec_decoder, codec_encoder y teacher) se mantienen separados y los expertos se reparten en 32 shards, por lo que los cargadores estandar no funcionaran sin adaptacion.
- Los codec_decoder y codec_encoder comparten 693 claves, lo que impide fusionarlos en un mapa unico de pesos; cualquier pipeline que espere un solo safetensors unificado fallara.
- Los valores BF16 que superaban 65504 se saturaron a +/-65504 al convertir a FP16; aunque el informe registra `overflow_to_inf = 0`, hay parametros en el limite que podrian afectar a capas concretas (por ejemplo `l1.w13`).
- No se ejecuto inferencia durante la publicacion, por lo que no hay evidencia empirica de que el modelo cargue y genere audio correctamente en todos los backends.
- No se dispone de informacion sobre sesgos, calidad de la voz por idioma ni riesgo de alucinacion; los sistemas TTS pueden producir prosodia o pronunciaciones incorrectas y no deben presentarse como transcripciones literales.
- No se aportan datos del corpus de entrenamiento, por lo que no se puede auditar la procedencia de las voces ni el consentimiento de los hablantes empleados en las referencias.
- Licencia Apache-2.0 permite uso comercial, siempre que se mantenga el aviso de licencia y la atribucion; el repositorio incluye el fichero LICENSE del origen.

## Enlaces

- Publicacion en Hugging Face: https://huggingface.co/AMAImediacom/ZONOS3-Small-MLX-fp16
- Modelo original citado en la model card: Zyphra/ZONOS3-Small (commit 39209811e793187767dc8cd633aee2314c5b44ae)
- Sitio del autor de la conversion: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- Telegram: https://t.me/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Repositorio de licencia del origen: fichero `LICENSE` incluido en el propio repositorio
