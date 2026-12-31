# mesmertech/MAGI-2-NVFP4

## Resumen

MAGI-2 NVFP4 es una version cuantizada en formato NVFP4 (8 bits, FP4 emulado sobre tensor cores NVFP4) del modelo de generacion de video y audio MAGI-2 de Sand AI, convertida de forma no oficial por el usuario mesmertech y publicada en Hugging Face. El modelo original es un transformer de tipo mixture-of-experts de 271.395.324.752 parametros totales que genera video con audio estereo a partir de texto (text-to-video) o de una imagen (image-to-video). Esta variante permite ejecutar el transformer cuantizado en GPUs Blackwell con soporte NVFP4, reduciendo de forma sustancial los requisitos de memoria frente a los pesos en BF16.

La relevancia de esta ficha radica en que MAGI-2 es un modelo multimodal de generacion de video de gran escala, y su conversion a NVFP4 lo acerca a entornos de escritorio con una sola GPU (por ejemplo, RTX PRO 6000 Blackwell de 96 GB) con tiempos de generacion en el rango de 8 a 13 minutos para clips de 5 a 10 segundos a 848 x 480 y 12,5 fps con 16 pasos de denoising. La variante se distribuye con la MAGI Model Community License Agreement v1.0, que restringe el uso a fines no comerciales salvo acuerdo escrito con Sand AI.

El repositorio ocupa 272,3 GB (el transformer pesa 272,25 GB / 253,55 GiB en disco), incluye los shards safetensors cuantizados con sus escalas y los indices de pesos correspondientes, y se integra con ComfyUI mediante el wrapper ComfyUI-MAGI2Wrapper. No se han publicado datos especificos sobre longitud de contexto, idiomas soportados ni benchmarks numericos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), modelo de generacion de video con audio |
| Parametros totales | 271.395.324.752 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (8 bits, FP4); el autor publica tambien INT4 ConvRot, W4A8 ConvRot e INT8 ConvRot como variantes separadas |
| Idiomas soportados | No disponible (ver etiqueta "Idiomas: no disponibles") |
| Licencia | MAGI Model Community License Agreement v1.0 (licencia "other", uso no comercial) |
| Formato de pesos | safetensors (shards cuantizados con escalas e indices) |

## Arquitectura y entrenamiento

MAGI-2 es un transformer de tipo mixture-of-experts orientado a la generacion conjunta de video y audio. Su pipeline declarado en el Hub es text-to-video, aunque el modelo soporta tambien image-to-video y generacion de audio. El modelo base sand-ai/MAGI-2 se distribuye con canal de texto asociado a un text encoder Qwen3.5-27B (en BF16 o en cuantizacion Q4_K_M GGUF de 16,74 GB en los ejemplos del autor), lo que indica un flujo de dos etapas: codificacion del prompt textual y denoising del video en el transformer MoE.

Esta variante concreta es una modificacion no oficial de los pesos de Sand AI, en la que los shards del transformer contienen pesos cuantizados y sus escalas; los indices de pesos describen los tensores convertidos. El autor indica que la cuantizacion se preparo para acelerar la inferencia en hardware Blackwell (NVFP4) y menciona comparativas con INT4 ConvRot, W4A8 ConvRot e INT8 ConvRot. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se empleo RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio estereo integrado en la salida.
- Generacion de video a partir de una imagen (image-to-video).
- Generacion de audio asociada al video generado (audio-generation segun las etiquetas del Hub).
- Generacion de clips de duracion variable; los ejemplos publicados cubren clips de 5,2 s y de 10,0 s a 848 x 480 y 12,5 fps con 16 pasos de denoising.
- Integracion con ComfyUI mediante flujos de trabajo t2v e i2v documentados por el autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni un modo de pensamiento (thinking) para este modelo de generacion de video.

## Casos de uso

- Prototipado de escenas cinematograficas: el modelo genera clips de 5 a 10 segundos con audio estereo a 848 x 480 y 12,5 fps, lo que permite a estudios y creadores independientes probar storyboards animados con locucion o ambiente sin equipos de sintesis separados.
- Previsualizacion de anuncios y videoclips: la conversion NVFP4 reduce la huella de memoria del transformer hasta un rango ejecutable en una unica GPU RTX PRO 6000 Blackwell de 96 GB, con tiempos de 8 a 13 minutos por clip, adecuado para iterar variantes creativas.
- Generacion de imagenes en movimiento (image-to-video): los flujos i2v del wrapper ComfyUI-MAGI2Wrapper permiten animar ilustraciones o fotografias fijas, util en contenidos educativos y presentaciones de producto.
- Creacion de material audiovisual con audio generado: al producir audio estereo junto al video, el modelo evita una fase de post-produccion de sonido en piezas cortas como cortinillas, fondos animados o intros.
- Investigacion sobre cuantizacion de modelos MoE de gran escala: el repositorio publica de forma explicita la cuantizacion NVFP4 junto a alternativas INT4, W4A8 e INT8 con pesos y escalas, lo que sirve como material de comparacion de estrategias de cuantizacion en generacion de video.
- Pruebas de concepto en entornos de escritorio con ComfyUI: el wrapper y los flujos listos para importar permiten ejecutar text-to-video e image-to-video en local con un text encoder Qwen3.5-27B en cuantizacion Q4_K_M de 16,74 GB.

## Benchmarks y rendimiento

El autor no publica metricas de benchmarks de calidad (por ejemplo MMLU, FVD o metricas de sincronia audio-video) en la informacion disponible. Si se publican mediciones de tiempo de generacion por clip en hardware concreto. La siguiente tabla recoge los datos de rendimiento reportados en la model card:

| Ejemplo | Configuracion | Hardware | Resolucion / fps / pasos | Tiempo total | Denoising |
|---|---|---|---|---|---|
| Museum escape (10,0 s) | NVFP4, text-to-video | RTX PRO 6000 Blackwell 96 GB | 848 x 480, 12,5 fps, 16 pasos | 13m 29s | 12m 49s |
| Train-roof chase (5,2 s) | NVFP4, text-to-video | RTX PRO 6000 Blackwell 96 GB | 848 x 480, 12,5 fps, 16 pasos | 8m 47s | 8m 04s |
| Rain courtyard duel (5,2 s) | W4A8 ConvRot (comparativa) | RTX PRO 6000 Blackwell 96 GB | 848 x 480, 12,5 fps, 16 pasos | 8m 53s | 8m 24s |
| Leviathan (5,2 s) | INT4 ConvRot (comparativa) | RTX PRO 6000 Blackwell 96 GB | 848 x 480, 12,5 fps, 16 pasos | 11m 57s | 10m 12s |

Los tiempos cubren la ejecucion en ComfyUI y excluyen la cola. El autor enlaza ademas benchmarks de escritorio en RTX 4090 y RTX 5090 en el archivo BENCHMARKS.md del wrapper, no incluidos en esta informacion.

## Requisitos de hardware

- VRAM estimada: el transformer cuantizado ocupa 272,25 GB (253,55 GiB) en disco, de modo que no cabe en GPU de consumo sin descarga por streaming; el wrapper ComfyUI-MAGI2Wrapper ofrece un cargador con streaming de pesos.
- GPU recomendadas: las mediciones publicadas se realizaron en RTX PRO 6000 Blackwell de 96 GB. El autor menciona ejecuciones en RTX 4090 y RTX 5090 en su documento de benchmarks, aunque no se han detallado en la informacion disponible.
- GPU de consumo: no se puede confirmar que quepa en GPU de consumo de 24 a 48 GB; la interpretacion de los datos disponibles es que requiere streaming o configuraciones de cache reducidas, segun el enlace a los benchmarks de escritorio del wrapper.
- Text encoder: Qwen3.5-27B en BF16 o en cuantizacion Q4_K_M GGUF (16,74 GB), descargable con la opcion `--text-encoder q4_k_m` del wrapper.
- Opciones de despliegue: ComfyUI con ComfyUI-MAGI2Wrapper y sus flujos t2v e i2v. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, dado que se trata de un modelo de difusion de video.
- Latencia y throughput: 8m 04s a 12m 49s de denoising para clips de 5,2 a 10,0 s a 848 x 480, 12,5 fps y 16 pasos sobre RTX PRO 6000 Blackwell de 96 GB.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria con los que contrastar parametros, contexto, rendimiento o licencia. La unica comparativa disponible es interna al propio autor, entre sus variantes de cuantizacion del mismo modelo base:

| Variante | Precision / metodo | Licencia | Uso |
|---|---|---|---|
| MAGI-2-NVFP4 | NVFP4 (8 bits, FP4) | MAGI Model Community License v1.0 | No comercial |
| MAGI-2-W4A8-ConvRot | W4A8 con ConvRot | MAGI Model Community License v1.0 | No comercial |
| MAGI-2-INT4-ConvRot | INT4 con ConvRot | MAGI Model Community License v1.0 | No comercial |
| MAGI-2-INT8-ConvRot | INT8 con ConvRot | MAGI Model Community License v1.0 | No comercial |

## Limitaciones y advertencias

- Licencia: el uso es exclusivamente no comercial. Cualquier uso por parte de una organizacion con animo de lucro o la prestacion de inferencia alojada para terceros, incluso de forma gratuita, requiere una licencia escrita aparte de Sand AI (opensource@sand.ai).
- La clausula V.2 prohibe usar el modelo o sus salidas para desarrollar o mejorar otros modelos de IA sin autorizacion previa escrita; la excepcion cubre derivados no comerciales basados en pesos de MAGI-2.
- Redistribucion: solo bajo la clausula IV, conservando la licencia, el aviso de atribucion, identificando las modificaciones e informando a los receptores de las mismas restricciones.
- Es una modificacion no oficial de los pesos de Sand AI; el autor aclara que las referencias a Sand AI no implican su aval.
- Requisitos de memoria: 272,25 GB en disco para el transformer cuantizado y un text encoder de 27B, lo que descarta el despliegue en una GPU de consumo sin tecnicas de streaming o cache reducida.
- Riesgo de alucinacion y sesgos: no se ha publicado informacion especifica sobre sesgos, calidad de salida en dominios concretos ni tasas de fallo en la informacion disponible.
- Idiomas y contexto: no disponibles; no hay datos publicados sobre cobertura linguistica de los prompts ni longitud de contexto del text encoder en esta ficha.
- Restriccion de hardware: la cuantizacion NVFP4 esta pensada para GPUs Blackwell con soporte NVFP4; su ejecucion en generaciones anteriores no esta documentada en la informacion disponible.
- Caveat de reproduccion: los ejemplos publicados por el autor no corresponden todos a esta variante; algunas clips de la galeria se generaron con W4A8 ConvRot o INT4 ConvRot.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mesmertech/MAGI-2-NVFP4
- Modelo base: https://huggingface.co/sand-ai/MAGI-2/tree/43a3c128df8df62625dde2742306ce401c3cef34
- Galeria de ejemplos en MesmerTools: https://mesmer.tools/blog/magi-2
- Clip Avalanche (NVFP4): https://mesmer.tools/blog/magi-2#clip-rtx4090-avalanche
- Wrapper ComfyUI: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper
- Flujo text-to-video: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/t2v.json
- Flujo image-to-video: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/i2v.json
- Benchmarks RTX 4090 y RTX 5090: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/BENCHMARKS.md
- Text encoder Qwen3.5-27B Q4_K_M GGUF: https://huggingface.co/unsloth/Qwen3.5-27B-GGUF/blob/main/Qwen3.5-27B-Q4_K_M.gguf
- Ejemplo MP4 Museum escape: https://huggingface.co/mesmertech/MAGI-2-NVFP4/resolve/main/examples/escape.mp4
- Ejemplo MP4 Train-roof chase: https://huggingface.co/mesmertech/MAGI-2-NVFP4/resolve/main/examples/skybridge.mp4
- Ejemplo MP4 Rain courtyard duel: https://huggingface.co/mesmertech/MAGI-2-NVFP4/resolve/main/examples/duel.mp4
- Ejemplo MP4 Leviathan: https://huggingface.co/mesmertech/MAGI-2-NVFP4/resolve/main/examples/leviathan.mp4
- Contacto de licencias comerciales: opensource@sand.ai
