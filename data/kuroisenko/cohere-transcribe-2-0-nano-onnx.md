# KuroiSenko/cohere-transcribe-2.0-nano-onnx

## Resumen

Cohere Transcribe 2.0 Nano ONNX es una conversión a formato ONNX del modelo de reconocimiento automático de voz (ASR) CohereLabs/cohere-transcribe-2.0-nano, publicado por el usuario KuroiSenko. Se trata de un modelo encoder-decoder de tipo transformer diseñado para transcribir audio en 14 idiomas, exportado a tres grafos ONNX independientes (encoder, decoder_cross_kv y decoder_step) en precisión fp16 y cuantización dinámica int8 (q8), sin reentrenamiento.

La relevancia de esta conversión radica en que permite ejecutar el modelo con ONNX Runtime en CPU o en entornos donde PyTorch no está disponible, con un tamaño de repositorio de 1,5 GB y pesos que van desde 491 MB (encoder q8) hasta 718 MB (encoder fp16). El modelo base mantiene la licencia Apache 2.0 y soporta 14 idiomas, lo que lo hace adecuado para despliegues de transcripción multilingüe en producción con requisitos de hardware moderados.

La conversión preserva las interfaces de los grafos con tipos de E/S en fp32 (con casts internos a fp16 o cuantización dinámica de activaciones en q8), y el bucle de decodificación es greedy argmax con una longitud máxima de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (ASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de generacion maxima; audio de hasta 35 s por clip (chunking para audio mayor) |
| Tipos de cuantizacion | fp16 y q8 (int8 dinamico) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (tres grafos: encoder, decoder_cross_kv, decoder_step) |

## Arquitectura y entrenamiento

El modelo base es un sistema encoder-decoder de tipo transformer para reconocimiento automático de voz. El encoder procesa características log-mel de 128 bandas extraídas de audio a 16 kHz mono, con tres convoluciones stride-2 que submuestrean la secuencia temporal (por ejemplo, 1057 frames de entrada se reducen a S=133 estados). La salida del encoder tiene dimensión 1024 y se proyecta mediante un multi_modal_projector lineal. El decoder es autorregresivo con 4 capas, 4 cabezas de self-attention y 8 cabezas de cross-attention, con dimensión de cabeza 128 y vocabulario de 16384 tokens.

La conversión a ONNX no implica reentrenamiento: se exportaron tres grafos (encoder, decoder_cross_kv para precomputar K/V de cross-attention y decoder_step para la generación token a token con caché KV de self-attention). La cuantización q8 es dinámica sobre activaciones, manteniendo los tipos de E/S en fp32. El proceso de extracción de características incluye preénfasis 0.97, STFT con n_fft 512, win_length 400, hop 160, ventana Hann simétrica centrada, 128 filtros mel Slaney de 0 a 8 kHz, log(mel + 2^-24) y normalización por banda sobre frames válidos. Para audio superior a 35 segundos, el extractor de referencia divide en chunks en puntos de silencio basados en energía (overlap de 5 s, ventana mínima de 1600 muestras).

## Capacidades

- Transcripción automática de voz (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Decodificación greedy autorregresiva con longitud máxima de 512 tokens.
- Soporte de prompt de contexto con identificadores de idioma específicos (por ejemplo, `<|en|>` con id 62 o `<|ja|>` con id 98) y tokens de control como `<|startoftranscript|>`, `<|pnc|>` y `<|verbatim|>`.
- Procesamiento de audio de hasta 35 segundos por clip; para audio más largo se requiere chunking previo en puntos de silencio.
- Ejecución en ONNX Runtime, incluyendo CPU, sin dependencia de PyTorch.
- No se mencionan capacidades de tool calling, agentes, visión, audio generativo ni modo thinking en la información disponible.

## Casos de uso

- Transcripción de reuniones y llamadas multilingües: el modelo puede procesar clips de hasta 35 segundos en 14 idiomas, integrándose en pipelines que dividen el audio en segmentos y concatenan las transcripciones resultantes.
- Subtitulado automático de vídeo: la exportación ONNX permite ejecutar la transcripción en servidores sin GPU mediante ONNX Runtime en CPU, reduciendo costes de infraestructura para lotes de vídeo.
- Atención al cliente con grabaciones: transcripción de llamadas en español, inglés, francés y otros idiomas soportados para su posterior análisis de sentimiento o indexación en bases de datos.
- Archivado y búsqueda de contenido audiovisual: conversión de grabaciones históricas a texto indexable, aprovechando la cuantización q8 (491 MB en encoder) para despliegues con memoria limitada.
- Aplicaciones de accesibilidad: generación de transcripciones en tiempo casi real en dispositivos con CPU, usando el grafo fp16 o q8 según los requisitos de latencia y precisión.
- Investigación en ASR: validación de pipelines de conversión ONNX y comparación de precisión entre fp16 y q8 (el autor reporta WER de 4,87 % en inglés para ambos y CER de 5,74 % vs 8,35 % en japonés).
- Procesamiento en edge computing: el tamaño reducido de los grafos q8 (491 MB encoder, 8 MB decoder_cross_kv, 93 MB decoder_step) facilita el despliegue en entornos con recursos restringidos.

## Benchmarks y rendimiento

El autor reporta una validación sobre 10 clips de FLEURS en inglés y 10 en japonés, ejecutando ONNX Runtime en CPU:

| Version | English WER | Japanese CER | Same tokens as PyTorch |
|---|---:|---:|---|
| PyTorch float32 | 4.87% | 5.74% | — |
| ONNX fp16 | 4.87% | 5.74% | 20 de 20 clips |
| ONNX q8 | 4.87% | 8.35% | 13 de 20 clips |

El autor advierte que esta muestra es pequeña y sirve para verificar la conversión, no para evaluar el modelo. Solo se probaron inglés y japonés. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de los grafos q8 suma aproximadamente 592 MB (491 + 8 + 93 MB) y el fp16 aproximadamente 920 MB (718 + 17 + 185 MB), más el estado de la caché KV y las activaciones.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU consumer: no confirmada; el autor validó en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (validado en CPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base es CohereLabs/cohere-transcribe-2.0-nano, pero no se incluyen métricas de alternativas de la misma categoría (ASR multilingüe) para establecer una comparativa cuantitativa. No disponible.

## Limitaciones y advertencias

- La validación se realizó solo con 10 clips de inglés y 10 de japonés; el rendimiento en los otros 12 idiomas no está verificado en esta conversión.
- La cuantización q8 degrada la precisión en japonés (CER 8,35 % frente a 5,74 % en fp16) y produce tokens distintos a PyTorch en 7 de 20 clips.
- El audio superior a 35 segundos requiere chunking previo en puntos de silencio; no se gestiona automáticamente en los grafos ONNX.
- El bucle de decodificación es greedy argmax con batch 1 en el bucle de referencia; no se soportan beam search ni batch mayor en la implementación documentada.
- La extracción de características debe replicar exactamente la configuración (dither 0, preénfasis 0.97, ventana Hann centrada, normalización por banda) para evitar divergencias.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, pero son inherentes a modelos ASR entrenados con datos no especificados.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar la licencia del modelo base y las condiciones de atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/KuroiSenko/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
