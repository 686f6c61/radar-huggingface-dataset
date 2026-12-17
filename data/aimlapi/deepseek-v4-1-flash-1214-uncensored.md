# aimlapi/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es una variante "abliterated" (sin direccion de rechazo) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por aimlapi y cuantizada en GGUF por AtomicChat. El modelo base es un transformer de arquitectura MoE (mixture of experts) con 748.494.643.824 parametros totales segun los metadatos del Hub, y esta orientado a tareas multimodales de tipo image-text-to-text, aunque la model card advierte que la entrada de imagen no esta verificada en estas builds editadas.

La edicion consiste en una fusion parcial de un adaptador LoRA de direccion de rechazo: AtomicChat fusiono 82 de los 122 pares de tensores del adaptador a escala 2.0 en los 40 bloques, dejando los 40 tensores de expertos enrutados con sus pesos originales. El resultado se distribuye en seis builds GGUF de entre 222,88 GB y 303,70 GB, cada una dividida en siete shards, con tablas Engram cuantizadas de forma independiente.

Su relevancia practica es doble: por un lado ofrece pesos locales de un modelo MoE de gran tamano para llama.cpp y motores compatibles; por otro, aimlapi comercializa un endpoint alojado compatible con OpenAI con el ID `aimlapi/deepseek-v4.1-flash-uncensored`, que evita la necesidad de GPU propia. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | 748.494.643.824 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de arranque usa `-c 8192` |
| Tipos de cuantizacion | IQ2_XXS, IQ1_M, IQ2_XS, Q2_K-Fast, IQ2_XXS-Engram-Q3_K, IQ2_XS-Engram-Q2_K; tablas Engram en Q2_K, Q3_K, IQ4_NL |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards por build); proyector de vision opcional en BF16 GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con 748.494.643.824 parametros totales, segun los metadatos del Hub. La model card no detalla el numero de parametros activos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO. Tampoco se documenta la longitud de contexto nativa del modelo base.

La innovacion principal de esta publicacion es la edicion de rechazo: se aplico un adaptador LoRA de direccion de rechazo con una fusion parcial (82 de 122 pares de tensores, escala 2.0, en los 40 bloques), mientras que los 40 tensores de expertos enrutados conservan los pesos originales. La model card advierte explicitamente que esta fusion parcial puede comportarse de forma distinta a cargar el adaptador completo y que no se deben volver a aplicar LoRA sobre estas builds. Las cuantizaciones incluyen tablas Engram con precisiones propias (Q2_K, Q3_K, IQ4_NL) y un proyector de vision opcional en BF16.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla Jinja (`--jinja` en llama.cpp).
- Razonamiento y respuesta a preguntas de proposito general; la unica comprobacion de generacion reportada respondio correctamente a una pregunta.
- Capacidad multimodal image-text-to-text declarada en el pipeline, con proyector de vision BF16 opcional, aunque la model card indica que la entrada de imagen no esta verificada en estas builds editadas.
- Edicion de direccion de rechazo ("abliterated") orientada a reducir rechazos, sin tasas de rechazo medidas ni equivalencia establecida con la API alojada.
- Despliegue via llama.cpp y via endpoint alojado compatible con OpenAI.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explicito ni capacidades de audio.

## Casos de uso

- Inferencia local de un MoE de gran escala en infraestructura propia: las builds GGUF de 222,88 GB a 303,70 GB permiten servir el modelo con llama.cpp en servidores con varios aceleradores, usando `llama-server` con offload de GPU y contexto configurable.
- Evaluacion de ediciones de rechazo en investigacion: la fusion parcial documentada (82 de 122 pares de tensores, escala 2.0) permite estudiar como afecta una edicion de direccion de rechazo al comportamiento del modelo frente a la carga del adaptador completo.
- Integracion rapida mediante API compatible con OpenAI: el endpoint `aimlapi/deepseek-v4.1-flash-uncensored` permite sustituir llamadas a la API de OpenAI sin gestionar GPU, util para prototipos y pruebas de integracion.
- Experimentos de cuantizacion extrema: las builds IQ1_M e IQ2_XXS (231,47 GB y 248,99 GB) sirven para medir el impacto de cuantizaciones agresivas en un MoE de 748.000 millones de parametros.
- Procesamiento de documentos e imagenes en pipelines image-text-to-text: el proyector BF16 opcional habilita entrada de imagen, aunque requiere validacion propia porque el autor no la ha verificado en estas builds.
- Comparativas de rendimiento entre tablas Engram: las variantes con Engram en Q2_K, Q3_K e IQ4_NL permiten evaluar el compromiso entre tamano de descarga y calidad de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica comprobacion de generacion reportada por AtomicChat cubrio solo la build IQ2_XXS en Atomic Engine r7 con una A100 y offload de CPU: respondio correctamente a una pregunta, pero cambio al ingles y se repitio ante un prompt en ruso. Las otras cinco builds no tienen comprobacion de generacion reportada en esta revision.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Los ficheros descargables ocupan entre 222,88 GB (IQ2_XXS-Engram-Q3_K) y 303,70 GB (Q2_K-Fast), por lo que la inferencia requiere memoria agregada del orden de cientos de GB, repartida entre GPU y CPU.
- GPU recomendadas: la unica configuracion reportada usa una A100 con offload de CPU en Atomic Engine r7. No hay datos publicados para H100, RTX 4090 ni otras GPU.
- GPU de consumo: no cabe en ninguna GPU consumer actual; el modelo exige memoria muy superior a los 24 GB de una RTX 4090.
- Opciones de despliegue: llama.cpp (recomendado para las builds compactas con tablas Engram Q2_K o Q3_K), Atomic Engine r7 (solo admite IQ4_NL), y endpoint alojado de aimlapi compatible con OpenAI. El arranque de ejemplo usa `llama-server -ngl 99 -fa on -c 8192 -np 1 --jinja`.
- Latencia y throughput: no disponibles. La model card no publica mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- La edicion "Uncensored" es una fusion parcial de LoRA (82 de 122 pares de tensores a escala 2.0); puede comportarse de forma distinta a cargar el adaptador completo y no se han establecido tasas de rechazo ni equivalencia con la API alojada.
- No se deben volver a aplicar LoRA sobre estas builds.
- La entrada de imagen no esta verificada en estas builds editadas, pese a que el pipeline declarado es image-text-to-text.
- Solo se declara soporte de ingles; en la unica prueba reportada el modelo cambio al ingles y se repitio ante un prompt en ruso.
- La cuantizacion extrema (IQ1_M, IQ2_XXS) degrada la calidad; la model card recomienda llama.cpp para las builds con tablas Engram Q2_K o Q3_K y Atomic Engine r7 solo con IQ4_NL.
- Si se actualiza una descarga anterior de IQ2_XXS o Q2_K-Fast, hay que reemplazar los shards 4 a 7 y verificar los siete con el SHA256SUMS nuevo; los shards 1 a 3 son identicos.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion disponible.
- Licencia MIT declarada, sin restricciones comerciales explicitas en la model card, pero el uso de una variante abliterated conlleva responsabilidad legal y etica sobre el contenido generado.
- El endpoint alojado es un servicio separado de los pesos locales; no se garantiza equivalencia entre ambos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1214-Uncensored
- Builds GGUF de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/tree/e16033bb865f15aa492b7ab4a8d97c23ed5d88a3
- Informe de fusion (merge.json): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/e16033bb865f15aa492b7ab4a8d97c23ed5d88a3/cards/merge.json
- Comprobacion de generacion de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/e16033bb865f15aa492b7ab4a8d97c23ed5d88a3/README.md
- Proyector de vision BF16: https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1214-Uncensored/resolve/main/mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf?download=true
- API alojada: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- Documentacion de la API: https://docs.aimlapi.com
- Discord: https://discord.gg/pnv9K7D3Dg
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
