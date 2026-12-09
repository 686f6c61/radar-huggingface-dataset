# mmahdi-sz/cohere-transcribe-2.0-nano-GGUF

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) de tipo encoder-decoder con 456 millones de parametros, desarrollado originalmente por Cohere y Cohere Labs bajo licencia Apache-2.0. Esta ficha corresponde a la version GGUF cuantizada publicada por el usuario mmahdi-sz, que convierte el checkpoint oficial en bfloat16 a multiples niveles de cuantizacion (desde BF16 hasta IQ4_NL) para facilitar su despliegue en entornos con recursos limitados.

El modelo combina un encoder Conformer de 24 capas con un decoder Transformer de 4 capas, y anade dos cabeceras auxiliares: una CTC para alineamiento a nivel de palabra y otra de convolucion dilatada para deteccion de limites de palabra. Esta arquitectura le permite transcribir audio en 14 idiomas y generar marcas de tiempo por palabra, ademas de soportar alineamiento forzado (forced alignment).

La relevancia de esta version GGUF radica en que reduce el peso del modelo desde los aproximadamente 875 MiB en BF16 hasta unos 270 MiB en cuantizaciones de 4 bits, lo que lo hace viable en CPU, dispositivos de borde y GPUs de consumo. El contexto del decoder esta limitado a 4096 posiciones con una longitud maxima de generacion de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: Conformer (encoder) + Transformer (decoder) con cabeceras auxiliares CTC y de limites de palabra |
| Parametros totales | 456.018.823 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 posiciones (max_position_embeddings); longitud maxima de generacion 512 tokens |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_0, Q4_K-down-Q5_K, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (alineamiento de 32 bytes, 915 tensores, 64 entradas de metadatos) |

## Arquitectura y entrenamiento

El encoder es un Conformer de 24 capas con hidden_size de 768, 8 cabezas de atencion (head_dim 96), intermediate_size de 2304, activacion SiLU, QK-Norm con rms_norm_eps de 2.44140625e-10, RoPE con theta 10000.0, kernel de convolucion de 9 y escala residual FFN de 0.5x. La entrada de audio se procesa con un subsampling convolucional de stride 2 y factor 8x (256 canales, kernel 3). El decoder es un Transformer de 4 capas con hidden_size de 1024, intermediate_size de 3072, 8 cabezas de consulta y 4 cabezas KV (GQA con head_dim 128), embeddings atados y vocabulario de 16384 tokens.

El modelo incorpora una cabecera CTC auxiliar en la capa 8 del encoder (14.965 clases de alineamiento) y una cabecera de limites de palabra basada en convolucion dilatada en la capa 18 (hidden_size 256, kernel 5, dilataciones [1, 2, 4, 8], window_frames 48, penalty 0.05, min_duration_frames 6). El frontend de audio opera a 16.000 Hz con 128 bins log-mel, n_fft 512, win_length 400 (25 ms), hop_length 160 (10 ms), preemphasis 0.97, dither 1e-5, clip maximo de 35 s y solapamiento de chunks de 5 s. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla multilingue en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino).
- Deteccion de idioma hablado mediante el token especial de idioma desconocido.
- Control de formato de transcripcion: modo verbatim frente a clean, y activacion o desactivacion de puntuacion mediante el token de control correspondiente.
- Generacion de marcas de tiempo a nivel de palabra gracias a la cabecera CTC auxiliar y a la cabecera de limites de palabra.
- Soporte de alineamiento forzado (forced alignment) con el tokenizador de alineamiento incluido.
- Procesamiento de audio con ventana de hasta 35 segundos por clip y solapamiento de 5 segundos entre chunks.
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio mas alla del propio ASR.

## Casos de uso

- Transcripcion de reuniones y videoconferencias: el modelo puede procesar clips de hasta 35 segundos con solapamiento de 5 segundos para cubrir grabaciones largas, generando transcripciones con puntuacion y marcas de tiempo por palabra que facilitan la navegacion posterior.
- Subtitulado automatico de video: las marcas de tiempo a nivel de palabra y el modo de transcripcion verbatim permiten generar subtitulos sincronizados en cualquiera de los 14 idiomas soportados, con la opcion de activar o desactivar puntuacion segun el formato de destino.
- Analisis de llamadas de atencion al cliente: la deteccion de idioma hablado y la transcripcion multilingue permiten procesar conversaciones en distintos idiomas dentro de un mismo sistema, y las marcas de tiempo facilitan la auditoria de segmentos concretos.
- Generacion de actas y notas de voz: en entornos de productividad personal, el modelo puede transcribir notas de voz en movil o escritorio gracias a las cuantizaciones de 4 bits (aproximadamente 270 MiB), que caben en dispositivos con recursos limitados.
- Alineamiento forzado para corpus linguisticos: la cabecera CTC y el tokenizador de alineamiento incluido permiten alinear transcripciones existentes con el audio para construir datasets de entrenamiento o evaluar sistemas TTS.
- Investigacion en ASR multilingue: al ser un modelo abierto de 456 millones de parametros con licencia Apache-2.0, sirve como linea base reproducible para experimentos de reconocimiento de habla en 14 idiomas y para estudiar el efecto de la cuantizacion en la calidad de transcripcion.
- Despliegue en dispositivos de borde: las versiones Q4_K_M e IQ4_NL (alrededor de 270 MiB) permiten ejecutar transcripcion en tiempo casi real en CPUs modernas o en GPUs integradas, sin necesidad de infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en BF16/F16, 0,5 GB en Q8_0, 0,38 GB en Q6_K, 0,34 GB en Q5_K_M, 0,32 GB en Q5_K_S/Q5_0, 0,28 GB en Q4_K_M/Q4_K-down-Q5_K y 0,27 GB en Q4_K_S/Q4_0/IQ4_NL (solo pesos; anadir overhead de activaciones y buffers de audio).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para las cuantizaciones de 4 bits; A100, H100 o RTX 4090 no son necesarias para este tamano, pero pueden usarse para procesamiento por lotes de alto throughput.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo moderna (GTX 1050 Ti o superior) e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) para ejecucion en CPU/GPU; el formato GGUF v3 es compatible con el ecosistema llama.cpp. Para despliegue en servidor con mayor throughput, se puede usar el checkpoint original en safetensors con frameworks como vLLM o TGI, aunque la informacion proporcionada no confirma soporte explicito.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (esta ficha, GGUF) | 456 M | 4096 | 14 | Apache-2.0 | GGUF v3 |
| Whisper large-v3 (referencia de la categoria) | 1550 M | 448 tokens de decoder | ~99 | MIT | Safetensors, GGUF, etc. |
| Whisper small | 244 M | 448 tokens de decoder | ~99 | MIT | Safetensors, GGUF, etc. |
| Cohere Transcribe 2.0 Nano (original) | 456 M | 4096 | 14 | Apache-2.0 | Safetensors (bfloat16) |

La comparativa con Whisper se ofrece como referencia de categoria, ya que no se dispone de datos de rendimiento del modelo de Cohere en la informacion proporcionada. Whisper large-v3 triplica en parametros al modelo de Cohere y cubre mas idiomas, mientras que las versiones cuantizadas de Cohere Transcribe 2.0 Nano ofrecen un tamano en disco notablemente menor (270-875 MiB frente a varios GB de Whisper large-v3) y un contexto de decoder mayor (4096 frente a 448).

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo en la documentacion proporcionada; se recomienda evaluar el rendimiento por idioma y por variedad dialectal antes de usarlo en produccion.
- Riesgo de alucinacion: como todo modelo generativo de ASR, puede producir transcripciones plausibles pero incorrectas en audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento.
- Limitacion de contexto: el decoder tiene una longitud maxima de 512 tokens y el audio se procesa en clips de hasta 35 segundos con solapamiento de 5 segundos, lo que puede introducir errores en las fronteras entre chunks.
- Cobertura limitada a 14 idiomas; no se mencionan idiomas adicionales ni variedades regionales.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de Cohere Labs y esta version GGUF es una conversion de terceros (mmahdi-sz); conviene verificar la integridad de los pesos antes de desplegarlos en produccion.
- Las cuantizaciones de 4 bits pueden degradar la precision de las marcas de tiempo y del alineamiento forzado; se recomienda validar con Q5_K_M o superior si la exactitud temporal es critica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mmahdi-sz/cohere-transcribe-2.0-nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
