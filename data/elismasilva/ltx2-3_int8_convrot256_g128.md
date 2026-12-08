# elismasilva/ltx2.3_int8_convrot256_g128

## Resumen

LTX 2.3 INT8 (ConvRot 256, grupo 128) es una conversión experimental del transformer del modelo de generación de vídeo LTX-2.3 de Lightricks, publicada por el usuario elismasilva. El modelo original es un sistema image-to-video que combina atención de vídeo, atención de audio y cross-attention audio-vídeo, y esta versión cuantiza a INT8 únicamente el transformer para reducir requisitos de memoria y acelerar la inferencia en GPUs de consumo. La conversión parte del checkpoint destilado OzzyGT/LTX-2.3-Distilled-1.1 y no es una publicación oficial de Lightricks.

El repositorio contiene exclusivamente el transformer convertido (20,0 GB en 4 shards), con 19.133.541.632 parámetros, y requiere cargar el resto de componentes (text encoder, VAEs, vocoder, scheduler) desde el modelo de origen. La cuantización emplea una transformada de Hadamard regular por grupos de 256 (ConvRot) seguida de cuantización simétrica INT8 con una escala float32 por canal de salida y 128 columnas de entrada, aplicada a 1.344 tensores; los 2.842 tensores restantes se copian sin modificar.

Su relevancia práctica es que permite ejecutar un modelo de generación de vídeo de 19.000 millones de parámetros en una GPU de 8 GB, como demuestra el benchmark del autor en una RTX 3060 Ti, con una reducción de tiempo de inferencia de entre el 15,9 % y el 22,1 % según el método de self-attention, a costa de una pérdida de fidelidad frente a BF16 (PSNR Y entre 33,44 y 36,16 dB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para generacion de video con atencion de video, atencion de audio y cross-attention audio-video (48 bloques) |
| Parametros totales | 19.133.541.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 simetrico con ConvRot (Hadamard grupo 256), escala float32 por canal de salida y 128 columnas de entrada; resto de tensores en precision original |
| Idiomas soportados | no disponible |
| Licencia | LTX-2 Community License Agreement |
| Formato de pesos | safetensors (4 shards, 20,0 GB), estructura diffusers |
| Modelo base | OzzyGT/LTX-2.3-Distilled-1.1 (revision f070fb11c2af41e90ad9012d1f495b5131753a4d) |
| Modelo original | Lightricks/LTX-2.3 |
| Tensores cuantizados | 1.344 |
| Tensores sin modificar | 2.842 |

## Arquitectura y entrenamiento

El transformer consta de 48 bloques con seis modulos de atencion cada uno: self-attention de video, self-attention de audio, cross-attention de texto y dos cross-attentions audio-video. La conversion cuantiza las proyecciones query, key, value y output de esos seis modulos, ademas de las dos capas lineales de las redes feed-forward de video y audio. Cada tensor se rota con una transformada de Hadamard regular por grupos de 256 (ConvRot) y se cuantiza a INT8 simetrico con una escala float32 por canal de salida y 128 columnas de entrada. Los gates, tablas de modulacion, proyecciones de entrada y salida y normalizaciones se mantienen en su precision original.

Las activaciones se cuantizan en tiempo de ejecucion por bloques de 128 columnas y los productos se ejecutan con los kernels Triton INT8 de ddo-examples. El archivo `transformer/int8_quantization.json` documenta el formato exacto, los objetivos y los recuentos. No se dispone de informacion sobre el dataset de entrenamiento del modelo original, el numero de tokens, ni si hubo RLHF o DPO; el checkpoint base es una variante destilada, lo que implica un proceso de destilacion sobre el modelo LTX-2.3 original.

## Capacidades

- Generacion de video a partir de una imagen de entrada (image-to-video) con audio y prompt de texto.
- Generacion de audio sincronizado mediante el componente vocoder del modelo de origen.
- Control de duracion y resolucion: el benchmark del autor emplea 1280x704, 193 frames (ocho segundos) y ocho pasos de muestreo.
- Soporte de distintos metodos de self-attention: SDPA por defecto, FlashAttention 2 y Sol-Attn (sparse).
- Inferencia en GPUs de consumo gracias a la cuantizacion INT8 del transformer.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo generativo de video, no un LLM conversacional.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado de video generativo en hardware de consumo: el modelo permite generar clips de ocho segundos a 1280x704 en una RTX 3060 Ti de 8 GB, lo que facilita la experimentacion sin acceso a GPUs de datacenter.
- Animacion de imagenes fijas para marketing: a partir de una fotografia de producto se puede generar un clip corto con audio y prompt, adecuado para anuncios y redes sociales.
- Generacion de video con audio sincronizado: la presencia de atencion de audio y vocoder permite producir clips con pista sonora en un solo pipeline, util para demos y contenido educativo.
- Investigacion en cuantizacion de modelos de difusion: el repositorio documenta el proceso completo de conversion INT8 con ConvRot, lo que sirve como referencia para estudiar el impacto de la cuantizacion en calidad (PSNR/SSIM) y velocidad.
- Evaluacion comparativa de metodos de atencion: al soportar SDPA, FlashAttention 2 y Sol-Attn, permite medir el equilibrio entre velocidad y fidelidad en un mismo modelo y hardware.
- Integracion en pipelines de postproduccion ligera: con los kernels Triton y el runner de ddo-examples se puede automatizar la generacion de clips borrador antes de un render final de mayor calidad.
- Despliegue en estaciones de trabajo con una sola GPU: el pico de memoria de proceso medido es de aproximadamente 27,1 GiB de RAM y 7,75 GiB de VRAM, lo que encaja en equipos modestos.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 3060 Ti (8 GB) bajo Windows, a 1280x704, 193 frames, ocho pasos, con una imagen, audio y prompt. Cada cifra es una ejecucion cronometrada comparada con BF16 en la misma build:

| Self-attention | BF16 total (s) | INT8 total (s) | Cambio | PSNR Y / SSIM Y vs BF16 |
|---|---:|---:|---:|---|
| SDPA por defecto | 388,46 | 326,75 | -15,9% | 33,44 dB / 0,940 |
| FlashAttention 2 | 337,25 | 275,04 | -18,4% | 34,94 dB / 0,954 |
| Sol-Attn (sparse) | 281,74 | 219,38 | -22,1% | 36,16 dB / 0,963 |

El pico de RAM del proceso baja de aproximadamente 33,0 GiB a 27,1 GiB; el pico absoluto de GPU se mantiene en torno a 7,75 GiB. La salida INT8 no es identica bit a bit a la de BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,75 GiB de pico absoluto de GPU en el benchmark del autor; el transformer INT8 ocupa 20,0 GB en disco y se ejecuta en su suelo estructural de memoria sin perfil de capacidad.
- RAM del sistema: alrededor de 27,1 GiB de pico de proceso segun la medicion.
- GPU recomendadas: RTX 3060 Ti (8 GB) validada por el autor; se requiere soporte de BF16, por lo que GPUs sin BF16 no son compatibles.
- Cabe en GPU de consumo: si, al menos en RTX 3060 Ti de 8 GB.
- Opciones de despliegue: exclusivamente el runner nativo VMM de LTX video de ddo-examples con los kernels Triton INT8 (`kernels/int8_quant`); no carga en Diffusers estandar.
- Latencia y throughput: entre 219,38 s (Sol-Attn) y 326,75 s (SDPA) para un clip de 193 frames en RTX 3060 Ti; la primera ejecucion en una maquina es mas lenta porque sintoniza los kernels por forma de peso y los cachea en disco.
- Validado solo en RTX 3060 Ti bajo Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| elismasilva/ltx2.3_int8_convrot256_g128 | 19,13 B (INT8) | no disponible | LTX-2 Community License | Hugging Face, requiere ddo-examples | Conversion experimental, solo transformer |
| OzzyGT/LTX-2.3-Distilled-1.1 | no disponible | no disponible | no disponible | Hugging Face | Modelo base destilado en BF16 |
| Lightricks/LTX-2.3 | no disponible | no disponible | LTX-2 Community License | Hugging Face | Modelo oficial de referencia |

No se dispone de datos de rendimiento de los modelos base en la informacion proporcionada, por lo que la comparacion cuantitativa se limita a las cifras BF16 frente a INT8 del propio autor.

## Limitaciones y advertencias

- La salida INT8 no es identica bit a bit a la de BF16; el autor recomienda revisar los resultados antes de confiar en ellos.
- Perdida de fidelidad medible: PSNR Y de 33,44 a 36,16 dB y SSIM Y de 0,940 a 0,963 frente a BF16, con mayor degradacion en SDPA.
- Solo se ha validado en una RTX 3060 Ti bajo Windows; el comportamiento en otras GPUs o sistemas operativos no esta documentado.
- No es compatible con Diffusers estandar: requiere los kernels Triton INT8 y el runner nativo VMM de ddo-examples.
- No es una publicacion oficial de Lightricks ni esta afiliada o respaldada por la empresa.
- El repositorio solo contiene el transformer; hay que obtener text encoder, VAEs, vocoder y scheduler del modelo de origen y mantener juntos config, indice de shards, registro de conversion y los cuatro shards.
- La licencia LTX-2 Community License Agreement incluye restricciones de uso y condiciones de licencia comercial; esta conversion no concede derechos adicionales.
- Riesgo de sesgos y alucinaciones visuales inherente a los modelos generativos de video; no se documentan evaluaciones de sesgo.
- Idiomas soportados no disponibles; no se documenta cobertura multilingue del prompt de texto.
- La primera ejecucion sintoniza kernels y es mas lenta; conviene planificar el calentamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elismasilva/ltx2.3_int8_convrot256_g128
- Modelo base destilado: https://huggingface.co/OzzyGT/LTX-2.3-Distilled-1.1
- Modelo original: https://huggingface.co/Lightricks/LTX-2.3
- Repositorio ddo-examples: https://github.com/DEVAIEXP/ddo-examples
- Repositorio diffusers-dynamic-offloader: https://github.com/DEVAIEXP/diffusers-dynamic-offloader
- Guia de video LTX (seccion INT8): https://github.com/DEVAIEXP/ddo-examples/blob/main/docs/user/ltx2-video.md#int8-transformer-experimental
- Pagina de benchmarks: https://github.com/DEVAIEXP/ddo-examples/blob/main/docs/benchmarks/ltx23-video.md#windows-int8
