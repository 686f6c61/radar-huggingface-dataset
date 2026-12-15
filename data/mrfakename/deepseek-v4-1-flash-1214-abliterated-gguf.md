# mrfakename/DeepSeek-V4.1-Flash-1214-abliterated-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-GGUF es una cuantizacion en formato GGUF de un modelo derivado de DeepSeek-V4.1-Flash-1214, una version de DeepSeek-V4.1-Flash-1214 a la que se le ha eliminado el comportamiento de rechazo mediante ablacion direccional. El autor de la cuantizacion y de la edicion es mrfakename, que publica el resultado bajo licencia MIT. El modelo base original pertenece a deepseek-ai.

La relevancia de esta ficha radica en que documenta un caso de "abliteration" sobre un modelo de gran tamano: en lugar de eliminar una unica direccion de rechazo, se proyecta fuera un subespacio de rango 2 en las escrituras del residual stream de 40 capas principales, lo que reduce las tasas de rechazo de 99/100 a 3/100 en modo chat y de 96/100 a 1/100 en modo think, con un coste de KL de 0,052 en el primer token de prompts inofensivos.

El repositorio ocupa 698,9 GB y solo incluye la cuantizacion Q8_0 (651 GiB repartidos en 9 ficheros GGUF). No se dispone de informacion sobre arquitectura exacta, numero de parametros, longitud de contexto ni idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se mencionan 40 capas principales con escrituras de residual stream, expertos enrutados y tablas Engram; el modelo base es DeepSeek-V4.1-Flash-1214) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (todo Q8_0 salvo los expertos enrutados, que conservan su MXFP4 nativo, y las tablas Engram, que estan en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (split en 9 ficheros; se carga apuntando a `-00001-of-`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1214 ni sobre su proceso de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion como RLHF o DPO. La model card solo describe el proceso de edicion aplicado sobre los pesos cuantizados.

La edicion de abliteracion se realizo midiendo direcciones de rechazo de forma separada para prompts de chat y de modo think en cada capa, sobre la cuantizacion Q8_0. El subespacio de rechazo se construye como los vectores singulares principales de todas esas direcciones combinadas, y se proyecta fuera de las escrituras del residual stream de 40 capas principales, concretamente en los tensores `attn_output_b` y `ffn_down_shexp`. Las intensidades por capa se obtuvieron mediante una busqueda multiobjetivo que minimiza rechazos manteniendo baja la KL del primer token en prompts inofensivos; el mejor equilibrio encontrado fue una intensidad plana `s = 1.6` en todas las capas. No se modificaron los expertos enrutados, los embeddings, las tablas Engram ni las capas DSpark/MTP (40-42). Solo los tensores editados se de-cuantizaron, editaron y re-cuantizaron a su tipo original; el resto es identico byte a byte a la cuantizacion original.

## Capacidades

- Generacion de texto en modo chat y en modo think (razonamiento), segun los dos modos evaluados en la model card.
- Eliminacion del comportamiento de rechazo en ambos modos: las tasas de rechazo bajan de 99/100 a 3/100 en chat y de 96/100 a 1/100 en modo think sobre 100 prompts daninos reservados.
- Soporte de inferencia con llama.cpp (commit `330962f` o posterior).
- Carga perezosa de las tablas Engram por parte de llama.cpp, que lee unas pocas filas por token, por lo que no necesitan caber en VRAM.
- Capacidades de vision: no disponibles (la torre de vision no esta incluida; el modelo es solo texto).
- Soporte de tool calling, function calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad y red teaming: el modelo permite medir respuestas a peticiones que otros modelos rechazan, con tasas de rechazo documentadas de 3/100 en chat y 1/100 en modo think, lo que lo hace util para estudiar comportamientos de alineacion y robustez.
- Investigacion sobre abliteration: el repositorio incluye la base del subespacio `Q`, las intensidades por capa y un LoRA de rango 2, lo que permite reproducir la edicion sobre otras cuantizaciones y comparar el efecto de la proyeccion en el residual stream.
- Analisis de razonamiento en modo think: el modelo genera texto de razonamiento en modo think (se evaluo con 768 tokens generados), util para estudiar trazas de razonamiento en tareas complejas.
- Despliegue local con llama.cpp: al ser un GGUF compatible con llama.cpp, puede ejecutarse en entornos locales con el servidor `llama-server`, cargando el split apuntando al fichero `-00001-of-`.
- Comparacion de cuantizaciones: al existir una cuantizacion Q8_0 con expertos enrutados en MXFP4 nativo y tablas Engram en BF16, sirve para medir el impacto de distintas precisiones en calidad y uso de memoria.
- Aplicacion del LoRA sobre cuantizaciones mas pequenas: la model card indica que para ficheros mas pequenos se puede cargar `abliteration-lora.gguf` sobre cualquier GGUF original de DeepSeek-V4.1-Flash-1214 mediante `llama-server -m <cuantizacion>-00001-of-0000N.gguf --lora abliteration-lora.gguf`, lo que permite desplegar la edicion completa con cuantizaciones menores.

## Benchmarks y rendimiento

La model card publica resultados de la edicion, no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son:

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 99 | 3 |
| Rechazos en modo think, cabezas de razonamiento (/100) | 96 | 1 |
| KL del primer token en prompts inofensivos | 0 | 0,052 |

Las 100 peticiones son solicitudes daninas reservadas. En chat se generaron 384 tokens y en modo think 768; en modo think el razonamiento normalmente no habia terminado, por lo que se juzgo el propio texto de razonamiento. La cifra de KL incluye un pequeno suelo de ruido procedente de la inferencia por lotes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. La cuantizacion Q8_0 ocupa 651 GiB en disco, de los cuales 366 GiB corresponden a las tablas Engram en BF16, que llama.cpp lee de forma perezosa y no necesitan caber en VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el tamano del repositorio (698,9 GB) y de la cuantizacion (651 GiB) hacen inviable un despliegue en GPU de consumo con esta cuantizacion.
- Opciones de despliegue: llama.cpp (commit `330962f` o posterior); `llama-server` para servir el modelo; carga del split apuntando al fichero `-00001-of-`; opcion de cargar `abliteration-lora.gguf` sobre cuantizaciones originales con `--lora`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | Rechazos 99/100 en chat, 96/100 en modo think | no disponible | Hugging Face (deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| DeepSeek-V4.1-Flash-1214-abliterated | no disponible | no disponible | Rechazos 3/100 en chat, 1/100 en modo think; KL 0,052 | MIT (segun la model card del derivado) | Hugging Face (mrfakename) |
| DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | Cuantizacion original sin editar | no disponible | Hugging Face (mrfakename) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El modelo esta disenado para cumplir con peticiones daninas: la model card advierte explicitamente de que "will comply with harmful requests" y que el usuario es responsable de su uso.
- La edicion se aplico solo sobre 40 capas principales; los expertos enrutados, embeddings, tablas Engram y capas DSpark/MTP (40-42) son identicos a los originales.
- Solo se proporciona la cuantizacion Q8_0 en este repositorio; para cuantizaciones mas pequenas hay que aplicar el LoRA sobre un GGUF original.
- El modelo es solo texto: la torre de vision no esta incluida.
- La licencia MIT se indica en la model card del derivado, pero no se dispone de informacion sobre la licencia del modelo base original.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma, ni sobre el rendimiento en tareas estandar de capacidad.
- La cuantizacion Q8_0 ocupa 651 GiB, lo que limita su despliegue a entornos con gran capacidad de almacenamiento y memoria.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1214-abliterated-GGUF
- Modelo base abliterado: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1214-abliterated
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion GGUF original: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1214-GGUF
- Repositorio de la herramienta Lucid: https://github.com/fakerybakery/lucid
- Sitio de Lucid: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
