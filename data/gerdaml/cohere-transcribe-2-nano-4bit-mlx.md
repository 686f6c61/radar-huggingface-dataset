# GerdaML/Cohere-Transcribe-2-Nano-4bit-MLX

## Resumen

Cohere-Transcribe-2-Nano-4bit-MLX es una cuantización de 4 bits en formato MLX del modelo de reconocimiento automático del habla Cohere Transcribe 2 Nano (450 millones de parámetros), desarrollado originalmente por CohereLabs y adaptado por GerdaML para su uso en Macs con Apple Silicon. El modelo resuelve la transcripción de audio a texto en local, sin depender de servicios en la nube, con un peso de solo 365 MB y un pico de memoria de 555 MB.

La relevancia de esta versión radica en que reduce el peso de los pesos de 912 MB (BF16) a 365 MB y la memoria de proceso de 1.079 MB a 555 MB, manteniendo una tasa de error de palabras (WER) de 7,27 % en inglés, ligeramente mejor que la del modelo original (7,47 %). Soporta 14 idiomas, selección automática de idioma, transcripción literal o limpia y marcas de tiempo por palabra.

Está pensada para desarrolladores que necesitan transcripción local en portátiles Apple Silicon, con integración directa en la librería `mlx-audio` y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automático del habla (ASR) Cohere Transcribe 2 Nano, cuantizado en MLX; arquitectura interna del modelo base no disponible |
| Parametros totales | 450 millones (según model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits affine, group size 64 (también existen builds de 8, 6 y 4 bits con group size 32 del mismo autor) |
| Idiomas soportados | 14: inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, chino, japonés, coreano, vietnamita y árabe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX), librería `mlx` |

## Arquitectura y entrenamiento

La ficha no detalla la arquitectura interna del modelo base (Cohere Transcribe 2 Nano); se trata de un modelo de transcripción de audio a texto de 450 millones de parámetros. Esta versión concreta se generó a partir del checkpoint original en BF16 mediante `mlx_audio.convert` de la librería `mlx-audio` 0.6.11 (MLX 0.32.5), aplicando cuantización affine de 4 bits con group size 64. No se modificó ningún otro aspecto del modelo: conserva todas las funcionalidades del original, incluido el tokenizador de alineación (`alignment_tokenizer/`) para marcas de tiempo por palabra.

No se han proporcionado datos sobre el conjunto de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en 14 idiomas (inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, chino, japonés, coreano, vietnamita y árabe).
- Selección automática de idioma o especificación manual mediante el parámetro `language`.
- Dos modos de transcripción: literal (`verbatim`) o limpia (`clean`).
- Marcas de tiempo por palabra mediante el tokenizador de alineación incluido.
- Decodificación greedily (greedy decoding) en las pruebas publicadas.
- Gestión de audio largo: el handler de referencia divide el audio de más de 20 s en puntos de silencio.
- Inferencia local en Apple Silicon mediante MLX y `mlx-audio`.

## Casos de uso

- Transcripción de reuniones en local en un Mac: el modelo procesa audio en tiempo real o en diferido con un peso de 365 MB y sin salir del dispositivo, lo que evita enviar grabaciones confidenciales a servicios externos.
- Subtitulado de vídeo con marcas de tiempo: el tokenizador de alineación incluido permite generar subtítulos sincronizados por palabra en 14 idiomas, útil para contenido multilingüe.
- Atención al cliente con grabaciones: transcribir llamadas o mensajes de voz en español, inglés, francés, etc., con selección automática de idioma y modo `clean` para eliminar muletillas.
- Notas de voz dictadas: integración en aplicaciones de productividad en macOS que convierten dictados en texto, con un pico de memoria de 555 MB que cabe en equipos con 8 GB de RAM unificada.
- Investigación lingüística y evaluación de ASR: el bajo coste computacional y la licencia Apache 2.0 permiten ejecutar experimentos reproducibles en portátiles, comparando el rendimiento entre idiomas.
- Accesibilidad: transcripción en tiempo real de audio para personas con discapacidad auditiva en entornos locales, sin latencia de red.
- Procesamiento por lotes de archivos de audio: el handler de referencia con `mx.set_cache_limit(256 MB)` y `mx.clear_cache()` mantiene un pico de 650 MB en series de grabaciones de 10 a 120 s, adecuado para pipelines de transcripción masiva en un único Mac.

## Benchmarks y rendimiento

Datos publicados por el autor (200 clips en inglés, 40 filas consecutivas de cinco conjuntos del Open ASR Leaderboard, 11,5 minutos y 2.049 palabras de referencia; normalizador simple que no expande números, por lo que solo es válida la comparación relativa):

| Build | Pesos | WER (todas las palabras) | WER (media de 5 conjuntos) | RAM pico | RAM en reposo | Velocidad |
|---|---:|---:|---:|---:|---:|---:|
| Original BF16 | 912 MB | 7,47 % | 9,58 % | 1.079 MB | 1.064 MB | 88× |
| 8 bits, group 64 | 565 MB | 7,47 % | 9,58 % | 746 MB | 733 MB | 104× |
| 6 bits, group 64 | 465 MB | 7,27 % | 9,20 % | 660 MB | 638 MB | 108× |
| 4 bits, group 64 (este repo) | 365 MB | 7,27 % | 9,29 % | 555 MB | 543 MB | 113× |
| 4 bits, group 32 | 390 MB | 7,47 % | 9,57 % | 580 MB | 567 MB | 111× |

WER por conjunto, BF16 → 4 bits: AMI 8,00 % → 7,06 %; Earnings-22 19,42 % → 18,71 %; LibriSpeech test-clean 1,25 % → 1,25 %; test-other 3,43 % → 3,64 %; GigaSpeech 15,81 % → 15,81 %.

La diferencia entre builds es de 4 palabras (153 frente a 149 errores), dentro del ruido para un conjunto de este tamaño. Medido en un MacBook Pro con M5 Pro (64 GB de memoria unificada, macOS 27.3), una ejecución por build y carga de fondo variable. La velocidad se expresa en segundos de audio por segundo de cómputo. No se han publicado resultados de benchmarks en la información disponible más allá de estos datos.

## Requisitos de hardware

- VRAM estimada: 365 MB de pesos; pico de memoria de proceso de 555 MB en la prueba de referencia (4 bits, group 64).
- GPU recomendadas: Apple Silicon (M-series). La medición publicada se realizó en un M5 Pro con 64 GB de memoria unificada; no se han publicado mediciones en modelos concretos de M1, M2, M3 o M4.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con memoria unificada; no se ha publicado soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: `mlx-audio` 0.6.11 (carga con `mlx_audio.stt.load`), línea de comandos `python -m mlx_audio.stt.generate` y descarga con `huggingface_hub` (`hf download`).
- Latencia y throughput: velocidad de 113× (segundos de audio por segundo de cómputo) en el M5 Pro de referencia, con decodificación greedily. No se ha publicado latencia absoluta por clip.
- Memoria adicional relevante: sin `mx.set_cache_limit(256 MB)` y `mx.clear_cache()`, la memoria crece con la duración de la grabación; en una serie de diez grabaciones de 10 a 120 s, el modelo BF16 alcanzó 1.762 MB sin estas ajustes frente a 1.183 MB con ellas. El build de 4 bits alcanzó 650 MB en la misma serie.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2-Nano-4bit-MLX (este) | 450 M | No disponible | WER 7,27 % en inglés (200 clips) | Apache 2.0 | Hugging Face, formato MLX |
| Cohere Transcribe 2 Nano BF16 (base) | 450 M | No disponible | WER 7,47 % en inglés (mismos clips) | Apache 2.0 | Hugging Face |
| Cohere-Transcribe-2-Nano 8bit group 64 (mismo autor) | 450 M | No disponible | WER 7,47 %; 746 MB pico | Apache 2.0 | Hugging Face |
| Cohere-Transcribe-2-Nano 6bit group 64 (mismo autor) | 450 M | No disponible | WER 7,27 %; 660 MB pico | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos ASR comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se han publicado análisis de sesgo por idioma, acento o género.
- Riesgo de alucinación: no se ha documentado específicamente para transcripción; el WER varía notablemente por dominio (Earnings-22 con 18,71 % frente a LibriSpeech test-clean con 1,25 %), lo que indica mayor error en audio financiero y de conversación espontánea.
- Limitaciones de contexto o idioma: no se ha publicado la longitud de contexto; la evaluación de precisión se realizó solo en inglés, por lo que el rendimiento en los otros 13 idiomas no está cuantificado. El modelo Original puede degradar en audio largo sin la división por silencios del handler de referencia.
- Restricciones de licencia: Apache 2.0, permite uso comercial; el repositorio incluye un archivo `USAGE.md` con detalles adicionales de licencia.
- Caveat para producción: el uso de `mx.set_cache_limit(256 MB)` y `mx.clear_cache()` después de cada petición es recomendable para evitar el crecimiento de memoria con audios largos. Las mediciones de precisión se hicieron con un normalizador simple que no expande números, por lo que los valores absolutos de WER no son comparables directamente con el Open ASR Leaderboard.
- Alcance del recuento de parámetros sin verificar según la ficha de Hugging Face; el tamaño de 450 M proviene de la model card del modelo base.
- El modelo está empaquetado para MLX y Apple Silicon; no se ha publicado compatibilidad con otras plataformas (CUDA, CPU x86, ONNX).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GerdaML/Cohere-Transcribe-2-Nano-4bit-MLX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revisión concreta del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/d99838e261282b5198596c33d7a106ca66230ff0
- Librería mlx-audio: https://github.com/Neywa-Labs/mlx-audio
- Perfil del autor: https://huggingface.co/GerdaML
- Dataset de evaluación: https://huggingface.co/datasets/hf-audio/open-asr-leaderboard
- Uso detallado del modelo: archivo `USAGE.md` dentro del repositorio del modelo
