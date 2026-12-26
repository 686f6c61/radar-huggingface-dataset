# blackorbs/whisper-hindi-ggml

## Resumen

`blackorbs/whisper-hindi-ggml` es un paquete de dos modelos de reconocimiento automático del habla (ASR) derivados de los Whisper en hindi de Collabora (`collabora/whisper-base-hindi` y `collabora/whisper-small-hindi`), convertidos al formato ggml de whisper.cpp y cuantizados a 8 bits (q8_0). Lo publica el usuario blackorbs y está pensado específicamente para AI Subtitle Video Player, una aplicación que genera subtítulos para vídeos en hindi.

No hay entrenamiento adicional: los pesos son los de Collabora y solo se han convertido con el script `convert-h5-to-ggml.py` de whisper.cpp (con los filtros mel copiados de los ficheros ggml propios de whisper.cpp) y cuantizado con `whisper-quantize ... q8_0`. La aportación práctica es el empaquetado listo para usar en entornos whisper.cpp, incluidos dispositivos móviles modestos, junto con mediciones de tasa de error de palabras (WER) en hindi.

Es relevante porque el hindi es un idioma con una cobertura históricamente peor en Whisper y porque el ajuste de los parámetros de decodificación (desactivar el prompt de contexto y el fallback por temperatura) reduce drásticamente tanto el error como el tiempo de cómputo en GPUs de gama baja. El repositorio ocupa unos 0,3 GB y contiene dos ficheros: el modelo Base (81.768.602 bytes) y el Small (264.464.624 bytes).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (modelos base y small) |
| Parámetros totales | No disponible en la información proporcionada (Whisper base ~74 M y small ~244 M según el tamaño de los modelos originales; no confirmado en la ficha) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos (característica estándar de Whisper; no se indica otro valor) |
| Tipos de cuantización | q8_0 (8 bits, formato ggml) |
| Idiomas soportados | Hindi (hi); solo escribe en hindi |
| Licencia | CC BY 4.0 |
| Formato de pesos | ggml (`.bin`) para whisper.cpp; los modelos originales en safetensors de Hugging Face |

## Arquitectura y entrenamiento

Ambos ficheros son modelos Whisper de OpenAI en su variante encoder-decoder transformer, en dos tamaños: «base» y «small». Los pesos proceden de Collabora: `collabora/whisper-base-hindi` (revisión `d2ec6a0cc6f6c2412391f0ddf7e50dddaa1d7a34`) y `collabora/whisper-small-hindi` (revisión `c7b7d2c9af0aadeddd655e0bc75652abe3d86822`), que son modelos Whisper ajustados adicionalmente en hindi. Los detalles del entrenamiento original están documentados en las model cards de Collabora.

La única transformación aplicada por el autor de este repositorio es la conversión de `model.safetensors` a ggml siguiendo el diseño de `models/convert-h5-to-ggml.py` de whisper.cpp y su posterior cuantización a q8_0. No se ha realizado entrenamiento, afine-tuning, RLHF ni ningún ajuste adicional. El resultado son dos ficheros `ggml-*.bin` listos para cargar en whisper.cpp (la medición de referencia se hizo con whisper.cpp v1.9.4).

## Capacidades

- Transcripción de voz a texto en hindi con detección de actividad de voz (las mediciones se hicieron con Silero VAD).
- Generación de marcas de tiempo por segmento (con caveats importantes; véase la sección de limitaciones).
- Funcionamiento en tiempos de audio arbitrarios mediante ventanas de 30 segundos.
- Ejecución con whisper.cpp, incluida la CLI (`whisper-cli`) y bibliotecas embebidas en aplicaciones.
- Inferencia en CPU y en dispositivos móviles de gama baja (probado en un Helio G85).
- No soporta traducción: se le puede pedir, pero sigue escribiendo en hindi.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio más allá de ASR ni modo de pensamiento.

## Casos de uso

- Subtitulado automático de vídeos en hindi: el caso de uso principal declarado. El modelo Small Hindi (q8_0) genera segmentos con marcas de tiempo que la aplicación AI Subtitle Video Player parchea cuando son defectuosas; con los parámetros adecuados (sin prompt de contexto) alcanza un 17,4 % de WER en FLEURS.
- Aplicaciones móviles o de escritorio offline de transcripción: el fichero Small ocupa ~252 MiB y el Base ~78 MiB, lo que permite empotrar whisper.cpp en un dispositivo con CPU modesta; en un Helio G85, Small Hindi procesó 150 s de audio en 148-169 s sin el fallback por temperatura.
- Generación de subtítulos para canales de contenido hindi en plataformas de vídeo, con un pipeline de VAD (Silero) más ventanas de 30 s y un postprocesado que una segmentos con marcas de tiempo anómalas.
- Anotación y búsqueda de archivos de audio en hindi en entornos con requisitos de baja latencia y sin GPU: el modelo Base resuelve 30 frases en unos 33 s en CPU móvil.
- Transcripción para análisis de llamadas o entrevistas en hindi donde el modelo Small es preferible por su menor WER (17,4 % frente a 24,8 % del Base en el mismo ajuste).
- Puntos de partida para ajuste posterior: los ficheros ggml se pueden usar como base de pruebas comparativas de decodificación (beam, prompt, temperatura) en whisper.cpp.
- Integración en herramientas de accesibilidad en hindi con hardware limitado, aprovechando la cuantización q8_0 para reducir memoria y ancho de banda.

## Benchmarks y rendimiento

Las únicas métricas publicadas son WER sobre 30 frases de test de FLEURS en hindi (idioma indicado, VAD de Silero). Se comparan con Whisper Base y Small originales cuantizados a q8_0 en los mismos ajustes:

| Modelo | whisper-cli (beam 5, con prompt) | App con prompt | App sin prompt |
|---|---|---|---|
| Whisper Base (q8_0) | 104 % | — | — |
| Whisper Small (q8_0) | 73,8 % | 76,5 % | 75,1 % |
| **Base Hindi (este, q8_0)** | 52,7 % | 40,5 % | **24,8 %** |
| **Small Hindi (este, q8_0)** | 44,6 % | 30,5 % | **17,4 %** |

Datos de tiempo de cómputo proporcionados: en un teléfono con Helio G85, Small Hindi tardó 890 s y 2675 s en procesar 150 s de audio con el fallback por temperatura activo, y 148 s y 169 s sin él. En la aplicación, sin prompt, 30 frases tardaron 89 s con Small Hindi (frente a 2100 s con el mismo 17,4 %) y 33 s con Base Hindi (frente a casi seis horas), con 28,6 % frente a 24,8 % de WER respectivamente.

No se han publicado resultados de benchmarks en la información disponible más allá de estos datos.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Base ocupa 81.768.602 bytes (~78 MiB) y el Small 264.464.624 bytes (~252 MiB) en disco; la memoria en ejecución es ligeramente superior. No se proporcionan cifras de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada; el autor documenta ejecución en CPU móvil (Helio G85).
- Cabe en GPU de consumo: sí para ambos ficheros en cualquier GPU con al menos 1 GB de memoria, dado el tamaño en q8_0; no se ofrecen recomendaciones concretas de modelos de GPU.
- Opciones de despliegue: whisper.cpp (CLI y biblioteca); no se mencionan vLLM, Ollama, llama.cpp ni TGI (son formatos ggml de whisper.cpp, no de LLM).
- Latencia y throughput conocidos: en Helio G85 con la app y sin prompt, Base Hindi procesó 30 frases en 33 s y Small Hindi en 89 s sin fallback por temperatura; Small Hindi procesó 150 s de audio en 148-169 s en CPU. Con fallback por temperatura los tiempos se disparan hasta 890-2675 s y casi seis horas.
- Ajustes críticos de rendimiento: sin prompt de contexto (`-mc 0` en whisper-cli) y sin fallback por temperatura (`-nf`).

## Comparativa con modelos similares

| Modelo | Tamaño del fichero | Formato | Idiomas | Licencia | WER FLEURS hindi (app sin prompt) |
|---|---|---|---|---|---|
| Whisper Base (q8_0) | ~78 MiB | ggml | 99 (multilingüe) | MIT (según el modelo original; no indicado en la ficha) | 104 % (whisper-cli) |
| Whisper Small (q8_0) | ~252 MiB | ggml | 99 (multilingüe) | MIT (según el modelo original; no indicado en la ficha) | 75,1 % |
| **Base Hindi (este)** | 81,8 MB | ggml q8_0 | hi | CC BY 4.0 | 24,8 % |
| **Small Hindi (este)** | 264,5 MB | ggml q8_0 | hi | CC BY 4.0 | 17,4 % |

La diferencia clave es la especialización en hindi: frente a los modelos Whisper originales del mismo tamaño, el WER en hindi cae de forma muy acusada (por ejemplo, 75,1 % a 17,4 % en el caso Small sin prompt), a cambio de perder el multilingüismo. No se dispone de comparaciones con otros modelos ASR especializados en hindi en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo escribe en hindi; no traduce aunque se le pida.
- El WER en hindi es sensible a los parámetros de decodificación: el prompt de contexto (valor por defecto en whisper-cli) y el fallback por temperatura penalizan fuertemente tanto la precisión como el tiempo de cómputo.
- Las marcas de tiempo fallan con más frecuencia que en Whisper: aproximadamente un segmento de cada diez aparece anotado con una décima de segundo, normalmente una primera versión corrupta de la frase siguiente. La aplicación las corrige usando el segmento posterior, pero un programa que muestre los segmentos al vuelo los mostrará fugazmente.
- La cuantización q8_0 es irreversible; no se ofrecen otros tipos de cuantizacion en el repositorio.
- La licencia CC BY 4.0 permite uso comercial con atribución obligatoria a Collabora y a los autores del empaquetado; hay que cumplir la atribución de los modelos originales cuyas model cards describen el entrenamiento.
- Modelo empaquetado y publicado por un usuario individual (blackorbs), con 0 descargas y 0 likes en el momento de la ficha; su soporte y mantenimiento no están garantizados.
- Las cifras de WER proceden de solo 30 frases de FLEURS; son medidas limitadas y no representativas de todas las condiciones de audio.
- No se documentan sesgos específicos ni riesgos de alucinación más allá de los inherentes a Whisper (p. ej., repeticiones o frases inventadas en silencios); se recomienda usar VAD (Silero) como hizo el autor.

## Enlaces

- Hugging Face: https://huggingface.co/blackorbs/whisper-hindi-ggml
- Modelo base Base Hindi: https://huggingface.co/collabora/whisper-base-hindi
- Modelo base Small Hindi: https://huggingface.co/collabora/whisper-small-hindi
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Collabora: https://www.collabora.com/
