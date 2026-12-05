# groxaxo/chatterbox-multilingual-MLX-Q8-G64

## Resumen

Chatterbox Multilingual MLX Q8 G64 es una cuantización de 8 bits en formato MLX affine con grupos de 64 elementos del modelo de síntesis de voz mlx-community/chatterbox-multilingual-v3, publicada por el usuario groxaxo. El objetivo es reducir el peso del checkpoint principal de 2.711,11 MB en FP32 a 877,79 MB manteniendo la fidelidad del audio generado, de modo que el modelo pueda ejecutarse en hardware Apple Silicon con un consumo de memoria notablemente menor. El checkpoint contiene 677.696.431 parámetros y ocupa 0,9 GB en el repositorio.

El modelo resuelve el problema del coste de memoria y de almacenamiento en la inferencia local de text-to-speech multilingüe con clonación de voz: es una arquitectura de síntesis (no un transformer de lenguaje) que acepta una grabación de referencia del usuario para condicionar la voz generada. Soporta 23 idiomas, entre ellos español, inglés, alemán, francés, chino, japonés, árabe o hindi, y se distribuye con licencia MIT, lo que permite uso comercial sin restricciones adicionales.

La relevancia actual del checkpoint reside en su política de cuantización selectiva: 651 matrices principales se almacenan en Q8 y el loader convierte además 37 matrices externas del S3Tokenizer a Q8 en tiempo de carga, alcanzando 688 matrices cuantizadas en ejecución, mientras que 1.836 tensores no soportados (incluidas las convoluciones) permanecen en FP32. El autor publica un paquete de evaluación con métricas derivadas de fidelidad, latencia y ediciones ASR que permite comparar Q8 frente a Q6 y FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arquitectura de síntesis de voz Multilingual V3 con decodificador HiFT V3 y tokenizador S3TokenizerV2; no es un transformer de lenguaje |
| Parametros totales | 677.696.431 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-speech, no de contexto textual) |
| Tipos de cuantizacion | MLX affine 8-bit con grupos de 64 (Q8 G64); se compara con Q6 G64 y FP32 en la evaluación |
| Idiomas soportados | ar, da, de, el, en, es, fi, fr, he, hi, it, ja, ko, ms, nl, no, pl, pt, ru, sv, sw, tr, zh (23 idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); librería mlx-audio |

## Arquitectura y entrenamiento

El checkpoint deriva de mlx-community/chatterbox-multilingual-v3, un modelo de síntesis de voz con arquitectura Multilingual V3. La cuantización se aplica sobre los pesos originales en FP32: 651 matrices principales compatibles se almacenan como Q8 y el loader incluido convierte 37 matrices externas del S3Tokenizer a Q8 en el momento de la carga, sumando 688 matrices Q8 en ejecución. Los 1.836 tensores no soportados, incluidas las convoluciones, se mantienen en FP32. El S3TokenizerV2 externo sigue siendo una descarga separada de aproximadamente 494,87 MB y sus pesos en disco no se reemplazan.

La model card advierte de una consideración de compatibilidad del runtime: en las builds de MLX-Audio cuyo decodificador HiFT V3 aplica una pendiente negativa final de LeakyReLU de 0,1 antes de `conv_post`, la fuente oficial V3 usa 0,01 en esa posición; conviene verificar la implementación del runtime o emplear una versión con el decodificador V3 corregido. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, por lo que esos datos deben considerarse no disponibles. La evaluación publicada incluye 72 clips primarios (seis frases en inglés y español por dos semillas), 12 autocontroles FP32 y 24 renders de temporización.

## Capacidades

- Síntesis de voz multilingüe en 23 idiomas, incluidos español, inglés, alemán, francés, italiano, portugués, ruso, chino, japonés, coreano, árabe, hindi y turco.
- Clonación de voz a partir de una grabación de referencia proporcionada por el usuario; el checkpoint no contiene voces privadas pregrabadas.
- Generación con decodificador nativo de 10 pasos, según la evaluación publicada.
- Inferencia en hardware Apple Silicon mediante la librería mlx-audio.
- Ejecución con menor huella de memoria que el modelo FP32 (checkpoint principal de 877,79 MB frente a 2.711,11 MB).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada o modo de razonamiento, al tratarse de un modelo text-to-speech.

## Casos de uso

- Audiolibros y narración automatizada: el modelo convierte texto largo en voz con una referencia de locutor concreta, y su ventana de memoria reducida permite mantener sesiones de síntesis en un Mac sin agotar la RAM.
- Doblaje y localización de contenidos: al soportar 23 idiomas, se puede generar una misma locución en español, inglés, francés o alemán clonando la voz del actor original a partir de una muestra de referencia.
- Asistentes de voz locales: integrado en una aplicación de escritorio para macOS mediante mlx-audio, permite sintetizar respuestas sin enviar texto a servicios en la nube, con licencia MIT para distribución comercial.
- Accesibilidad: generación de voz personalizada para personas con dificultades del habla, clonando una voz de referencia y manteniendo el procesamiento en el dispositivo.
- Prototipado de videojuegos y contenido interactivo: síntesis de diálogos de personajes en varios idiomas con un coste de memoria de aproximadamente 1,5 GiB de RSS en el proceso completo, según la evaluación del autor.
- Evaluación comparativa de cuantizaciones: el paquete de evaluación incluido (CSV por clip, transcripciones y figuras) sirve para replicar la comparación Q8 frente a Q6 y FP32 en un pipeline de investigación de compresión de modelos de voz.
- Generación de avisos y locuciones para sistemas de megafonía o atención telefónica: la latencia medida de generación en caliente es de 5,569 segundos de mediana para Q8, adecuada para síntesis por lotes más que para conversación en tiempo real estricto.

## Benchmarks y rendimiento

La model card publica una comparación controlada FP32 frente a Q8 G64 y Q6 G64 sobre 12 clips (media):

| Metrica (comparacion FP32, media sobre 12 clips) | Q8 G64 | Q6 G64 |
|---|---:|---:|
| Similitud de locutor con decodificador controlado (coseno, mayor es mejor) | 0,999778 | 0,998462 |
| Error RMS log-mel controlado (dB, menor es mejor) | 0,332138 | 1,000980 |
| Coseno de magnitud mel controlado (mayor es mejor) | 0,999722 | 0,997190 |
| Convergencia espectral controlada (menor es mejor) | 0,034758 | 0,111073 |
| Coseno de forma de onda alineada controlada (mayor es mejor) | 0,978470 | 0,878268 |
| Similitud de locutor en generación completa (coseno) | 0,954568 | 0,917357 |
| Ediciones de palabra ASR estricto en generación completa | 29/216 (13,43%) | 43/216 (19,91%) |
| Mediana de generación en caliente (segundos) | 5,569 | 5,839 |
| RSS máximo del proceso completo (GiB) | 1,510 | 1,362 |

El autor señala que FP32 presenta por sí mismo 18/216 ediciones ASR en generación completa, que la similitud coseno es un proxy de identidad de VoiceEncoder y no una medida MOS, y que tres frases por idioma son insuficientes para establecer equivalencia o un ranking universal. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de síntesis de voz.

## Requisitos de hardware

- VRAM/RAM estimada: el checkpoint principal ocupa 877,79 MB en Q8; el proceso completo alcanzó un RSS máximo de 1,510 GiB en la evaluación del autor, incluyendo el S3TokenizerV2 externo de aproximadamente 494,87 MB.
- Hardware objetivo: Apple Silicon con MLX (la librería es mlx-audio); no se documenta soporte para GPU NVIDIA en esta ficha.
- Cabe en equipos de consumo con memoria unificada de 8 GB o superior, dado el reducido tamaño del checkpoint y del tokenizador.
- Opciones de despliegue: mlx-audio con el loader estándar (cuantiza solo el checkpoint principal) o el script `load_q8.py` incluido para reproducir la configuración completa evaluada con las 37 matrices externas en Q8.
- Latencia: mediana de generación en caliente de 5,569 segundos para Q8 y 5,839 segundos para Q6; una recheck de Q6 dio una mediana de 5,941 segundos. Las mediciones se realizaron con batería y actividad de escritorio, por lo que la temporización es orientativa.
- No se documentan throughput, soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| groxaxo/chatterbox-multilingual-MLX-Q8-G64 | 677.696.431 | no disponible | safetensors MLX, Q8 G64 | MIT | Hugging Face |
| mlx-community/chatterbox-multilingual-v3 (base) | no disponible en la informacion | no disponible | MLX, presumiblemente FP32 | no disponible en la informacion | Hugging Face |
| groxaxo/Chatterbox-Turbo-MLX-oQ6-G64 | no disponible en la informacion | no disponible | MLX, Q6 G64 | no disponible en la informacion | Hugging Face |
| groxaxo/Chatterbox-Multilingual-es-mx-latam-MLX-8bit | no disponible en la informacion | no disponible | MLX, 8-bit | no disponible en la informacion | Hugging Face |

La comparación se limita a variantes del mismo modelo base y de la misma familia de cuantizaciones MLX publicadas por el mismo autor; no se dispone de datos de benchmarks frente a otros sistemas TTS como XTTS, Bark o F5-TTS en la información proporcionada.

## Limitaciones y advertencias

- La evaluación de fidelidad se basa en seis frases (tres en inglés, tres en español) y dos semillas; el propio autor advierte que es insuficiente para establecer equivalencia entre cuantizaciones o un ranking universal.
- La generación completa puede divergir del original: se observaron omisiones de frases en algunas transcripciones ASR y un valor atípico de ritmo en Q6 de 400 tokens y 16 segundos.
- La similitud coseno de locutor es un proxy de identidad de VoiceEncoder, no una medida MOS ni un porcentaje perceptual; no se realizaron nuevas mediciones de MOS, tono ni potencia en el seguimiento de fidelidad.
- Las mediciones de temporización se hicieron con batería y actividad de escritorio, y las asignaciones de memoria de MLX y el RSS se solapan, por lo que las cifras de latencia y memoria deben tomarse como orientativas.
- El decodificador HiFT V3 requiere verificar la pendiente negativa de LeakyReLU antes de `conv_post` (0,01 en la fuente oficial frente a 0,1 en algunas builds de MLX-Audio); usar un runtime incorrecto puede degradar el audio sin necesidad de recuantizar.
- El S3TokenizerV2 externo no se incluye en el repositorio y debe descargarse por separado (aproximadamente 494,87 MB); el loader estándar de mlx-audio no aplica la cuantización completa evaluada.
- Los resultados de la release LatAm no certifican este checkpoint; deben validarse con audio generado en el runtime propio.
- No se documentan sesgos lingüísticos o de locutor específicos, riesgos de alucinación textual (no aplica a un modelo TTS) ni restricciones comerciales adicionales más allá de la licencia MIT.
- El uso de clonación de voz exige consentimiento del locutor de referencia y cumplimiento de la normativa aplicable sobre síntesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/groxaxo/chatterbox-multilingual-MLX-Q8-G64
- Modelo base: https://huggingface.co/mlx-community/chatterbox-multilingual-v3
- Tokenizador externo S3TokenizerV2: https://huggingface.co/mlx-community/S3TokenizerV2
- Release LatAm Q8: https://huggingface.co/groxaxo/Chatterbox-Multilingual-es-mx-latam-MLX-8bit
- Evaluación Turbo de referencia: https://huggingface.co/groxaxo/Chatterbox-Turbo-MLX-oQ6-G64/tree/7a7622c467c1d8aafb05fb93af739f84804c2093/evaluation
- Repositorio de experimentos: https://github.com/groxaxo/experimentos/tree/bb217a2779e39b1d583df286e1c00bac4092df46/chatterbox-multilingual/fidelity-2026-10-10
