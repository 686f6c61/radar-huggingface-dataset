# mmahdi-sz/cohere-transcribe-2.0-GGUF

## Resumen

Cohere Transcribe 2.0 GGUF es la conversión cuantizada al formato GGUF del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, desarrollado originalmente por Cohere y Cohere Labs bajo licencia Apache-2.0. Se trata de un modelo encoder-decoder de aproximadamente 2.147 millones de parámetros (2B) que combina un encoder Conformer de 48 capas con un decoder Transformer de 8 capas, diseñado específicamente para transcripción multilingüe de audio.

El modelo resuelve el problema de la transcripción automática de voz en 14 idiomas, incluyendo árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino. Además de la transcripción básica, incorpora capacidades avanzadas como detección de idioma hablado, control de formato mediante tokens de modo de transcripción (verbatim frente a clean), timestamps a nivel de palabra y soporte de alineación forzada.

Esta versión GGUF es relevante porque permite ejecutar el modelo en entornos con recursos limitados mediante cuantización, ofreciendo desde pesos de 16 bits (4.01 GiB) hasta cuantizaciones de 4 bits (1.10-1.23 GiB), lo que facilita su despliegue en hardware de consumo y pipelines de producción sin necesidad de GPUs de gama alta. La conversión preserva el tokenizer, la arquitectura y los metadatos de alineación del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: Conformer (encoder) + Transformer (decoder) |
| Parametros totales | 2.147.302.279 (aproximadamente 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 posiciones maximas en el decoder; max_length de 512; audio maximo de 35 s por clip con solapamiento de 5 s |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_0, Q4_K-down-Q5_K, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (con alineacion de 32 bytes, 1779 tensores, 64 entradas de metadatos embebidos) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura encoder-decoder especializada en ASR. El encoder es un Conformer de 48 capas con hidden_size de 1280, 8 cabezas de atencion (head_dim de 160), intermediate_size de 3840, activacion SiLU, QK-Norm con rms_norm_eps de 2.44140625e-10, RoPE con theta de 10000.0, conv_kernel_size de 9, escala residual FFN de 0.5x y subsampling convolucional stride-2 de 8x con 256 canales y kernel_size de 3. El decoder es un Transformer de 8 capas con hidden_size de 1024, intermediate_size de 3072, 8 cabezas de query y 4 cabezas KV (GQA con head_dim de 128), max_position_embeddings de 4096, max_length de 512 y embeddings atados con vocab_size de 16384.

El modelo incorpora dos componentes auxiliares para alineacion: una cabeza CTC auxiliar en la capa 8 del encoder con 14.965 clases de alineacion, y una cabeza de frontera de palabra basada en convolucion dilatada en la capa 24 del encoder con hidden_size de 256, kernel_size de 5, dilataciones [1, 2, 4, 8], window_frames de 48, penalty de 0.05 y min_duration_frames de 6. El frontend de audio opera a 16.000 Hz con 128 bins log-mel, n_fft de 512, win_length de 400 (25 ms), hop_length de 160 (10 ms), preemphasis de 0.97, dither de 1e-5, clip maximo de 35 s y solapamiento de chunks de 5 s. El formato de prompt utiliza los tokens ["▁", "<|startofcontext|>", "<|startoftranscript|>", "<|pnc|>", "<|{transcript_mode}|>", "<|{language}|>"] con bos de 4, eos de 3, pad de 2 y decoder_start_token_id de 13764. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla multilingue en 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh).
- Deteccion de idioma hablado mediante el token `<|unklang|>`.
- Control de formato de transcripcion mediante tokens de modo de transcripcion (verbatim frente a clean) y toggle de puntuacion `<|pnc|>`.
- Generacion de timestamps a nivel de palabra mediante alineacion CTC auxiliar y cabeza de frontera de palabra dilatada.
- Soporte de alineacion forzada mediante el tokenizer de alineacion incluido (`alignment_tokenizer/`).
- Procesamiento de audio con frontend log-mel configurable y soporte de clips de hasta 35 s con solapamiento de 5 s.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones y videoconferencias: el modelo puede procesar audio de hasta 35 s por clip con solapamiento de 5 s, permitiendo transcribir reuniones completas por chunks con timestamps a nivel de palabra para generar actas con marcas temporales precisas.
- Subtitulado automatico multilingue: gracias a sus 14 idiomas y timestamps por palabra, es adecuado para generar subtitulos sincronizados en plataformas de video, usando el modo verbatim para preservar el habla original y el modo clean para mejorar la legibilidad.
- Generacion de actas judiciales o medicas: el modo verbatim y la puntuacion controlable permiten producir transcripciones literales con marcas de tiempo, utiles en entornos donde la fidelidad textual es critica.
- Analisis de llamadas de atencion al cliente: la deteccion de idioma hablado y la transcripcion multilingue permiten enrutar y analizar llamadas en centros de contacto que operan en varios idiomas, con timestamps para localizar momentos concretos.
- Alineacion forzada para corpus linguisticos: el soporte de alineacion forzada mediante el tokenizer incluido permite alinear transcripciones existentes con audio para construir corpus anotados o entrenar otros modelos.
- Despliegue en edge o hardware de consumo: las cuantizaciones de 4 bits (1.10-1.23 GiB) permiten ejecutar el modelo en GPUs de consumo o incluso en CPU mediante llama.cpp, facilitando aplicaciones de transcripcion local sin conexion.
- Investigacion en ASR multilingue: la disponibilidad de pesos en multiples cuantizaciones y la licencia Apache-2.0 facilitan su uso como baseline o componente en experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4.01 GiB para BF16/F16, 2.15 GiB para Q8_0, 1.68 GiB para Q6_K, 1.41-1.49 GiB para Q5, 1.10-1.23 GiB para Q4.
- GPU recomendadas: cualquier GPU con al menos 2-4 GiB de VRAM para cuantizaciones bajas; GPUs de gama alta (A100, H100) no son necesarias para este tamano de modelo.
- Cabe en GPUs de consumo: si, practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp y derivados (Ollama, etc.) al estar en formato GGUF; no se dispone de informacion sobre soporte en vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 GGUF | ~2B | 4096 (decoder) | 14 | Apache-2.0 | GGUF |
| Whisper large-v3 | ~1.55B | 448 tokens | ~99 | MIT | Safetensors, GGUF |
| Whisper large-v3-turbo | ~809M | 448 tokens | ~99 | MIT | Safetensors, GGUF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, contexto, idiomas y licencia.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion: no se dispone de informacion especifica; como todo modelo generativo de ASR, puede producir transcripciones incorrectas en audio con ruido o acentos no representados.
- Limitacion de contexto de audio: los clips se limitan a 35 s con solapamiento de 5 s, lo que requiere segmentacion para audio largo.
- Limitacion de idiomas: solo 14 idiomas; no cubre lenguas minoritarias ni variantes dialectales no representadas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion.
- Caveat para produccion: esta es una conversion GGUF no oficial realizada por un tercero (mmahdi-sz); se recomienda validar la calidad de la cuantizacion frente al modelo original en bfloat16 antes de desplegar en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face (esta version GGUF): https://huggingface.co/mmahdi-sz/cohere-transcribe-2.0-GGUF
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
