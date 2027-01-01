# abysss2/whisper-tamil-small-mlx-8bit

## Resumen

`whisper-tamil-small-mlx-8bit` es una conversión cuantizada a 8 bits del modelo de reconocimiento automático del habla (ASR) en tamil `vasista22/whisper-tamil-small`, desarrollado originalmente por Vasista Sai Lodagala (Speech Lab, IIT Madras). La conversión a formato MLX y la cuantización INT8 las firma el usuario abysss2, y el resultado está pensado para ejecutarse en local en Macs con Apple Silicon, sin enviar audio a ningún servicio externo.

El modelo resuelve la transcripción de voz en tamil en entornos de escritorio: dictado y transcripción offline. Su interés práctico radica en el tamaño (0,26 GB, aproximadamente la mitad que la versión float16) y en una velocidad 1,26 veces superior, manteniendo una precisión prácticamente idéntica a la versión float16 (WER de 63,00 frente a 62,94 sobre el mismo conjunto de evaluación).

Está construido sobre la arquitectura Whisper Small (encoder-decoder transformer con espectrograma log-mel de entrada y ventanas de 30 segundos), con alrededor de 244 millones de parámetros en el modelo original. El contexto de audio está limitado a clips de hasta 30 segundos por ventana. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (encoder-decoder transformer con atención a espectrograma log-mel) |
| Parametros totales | ~244 millones (heredados de whisper-small; dato no confirmado por el autor en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos; 448 tokens de decoder como máximo (más 3 de prompt) |
| Tipos de cuantizacion | INT8 (8 bits); el autor menciona también una variante de 4 bits |
| Idiomas soportados | Tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors / formato MLX (fichero de pesos MLX, una entrada adicional con la tabla posicional del encoder) |

## Arquitectura y entrenamiento

El modelo es una cuantización a 8 bits, en formato MLX, del checkpoint `vasista22/whisper-tamil-small`, un ajuste fino sobre Whisper Small entrenado para tamil. Se mantiene la arquitectura original de Whisper Small: un encoder transformer que procesa espectrogramas log-mel y un decoder autorregresivo que genera tokens de texto. El proceso de cuantización lo realizó abysss2 a partir de una conversión previa a float16 (abysss2/whisper-tamil-small-mlx), y el autor indica que el rendimiento es el mismo que el de la versión de 16 bits (WER 63,00 frente a 62,94).

Los detalles del entrenamiento original (número de tokens, composición del corpus, técnicas de ajuste tipo RLHF/DPO) no están documentados en la información proporcionada; corresponden al trabajo de Vasista Sai Lodagala y el Speech Lab del IIT Madras, referenciado en la model card original del modelo base. Respecto a la conversión, la model card menciona que el fichero de pesos incluye una entrada extra (la tabla de posiciones entrenada del encoder) y que es compatible con `mlx-whisper` 0.4.3 sobre MLX 0.33.0. El autor documenta además la necesidad de ajustar la decodificación (`temperature=0.0`, `sample_len` acotado y `condition_on_previous_text=False`) para evitar bucles repetitivos y recortes de tokens, y describe una estrategia de limpieza posterior (`clean_transcript`) que reduce bucles, aunque apenas afecta al WER (63,22 a 62,94).

## Capacidades

- Transcripción automática de voz en tamil (ASR) sobre clips de audio de hasta 30 segundos.
- Decodificación greedy con control de longitud de salida y sin condicionamiento sobre ventanas previas, según los ajustes recomendados por el autor.
- Ejecución completamente local y offline en Apple Silicon mediante `mlx-whisper`.
- Rendimiento en tiempo real: latencia mediana de 0,29 s por clip en una M5 (500 clips, sesión de referencia del 2027-01-01).
- No incluye capacidades de visión, tool calling, agentes ni razonamiento multi-paso: es un modelo específicamente ASR.
- No hay etiquetas think ni modo de razonamiento en la model card.

## Casos de uso

- Dictado en Mac: aplicación de voz a texto en tamil completamente offline (el autor lo construyó para la app Pesu), sin enviar audio a ningún servidor y con un modelo de solo 0,26 GB.
- Transcripción de notas de voz y audios cortos: clips de hasta 30 segundos de conversación informal en tamil, con tiempos de proceso inferiores a 1 segundo en Apple Silicon.
- Subtitulado de clips breves: generación de transcripciones en tamil para vídeos o grabaciones de podcast divididas en segmentos de 30 segundos o menos.
- Investigación en ASR de bajo recurso: evaluación y comparación de cuantización (8 bits frente a 16 bits) sobre tamil con el conjunto de validación de IndicVoices.
- Procesamiento de audio sensible en entornos clínicos o legales: al no salir del dispositivo, es adecuado para material confidencial que no puede pasar por servicios en la nube.
- Aplicaciones integradas en macOS con restricciones de memoria: encaja en 1,1 GB de memoria en uso con la M5 de 24 GB, lo que permite ejecutarlo junto a otras aplicaciones de escritorio.
- Pipelines de evaluación de ASR en tamil: sirve como referencia rápida para medir WER y CER con datos de IndicVoices antes de optar por modelos más grandes como el Medium.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validación de IndicVoices en tamil (5.276 clips de habla cotidiana, fuera del entrenamiento; indicador `verified: false`):

| Metrica | Valor |
|---|---|
| WER | 63,00 |
| CER | 28,82 |

Comparativa con variantes del mismo modelo y con Whisper Large v3 Turbo (dataset IndicVoices tamil; tiempos medianos en una M5, sesión de 500 clips del 2027-01-01):

| Modelo | Tamano | Tiempo por clip (mediana) | Errores de palabra por 100 palabras |
|---|---|---|---|
| Small, 8 bits (este) | 0,26 GB | 0,29 s | 63,00 |
| Small, float16 | 0,48 GB | 0,35 s | 62,94 |
| Medium, 8 bits | 0,82 GB | 0,76 s | 59,35 |
| whisper-large-v3-turbo | 1,61 GB | 0,73 s | 89,35 |

## Requisitos de hardware

- Requiere Apple Silicon; el autor indica explícitamente que no está pensado para máquinas sin Apple Silicon (para esas recomienda el modelo original).
- Memoria: unos 1,1 GB de uso en una M5 de 24 GB durante la inferencia según la model card.
- Tamaño del modelo: 0,26 GB (repositorio de 0,3 GB).
- Cabe sin problema en cualquier Mac con Apple Silicon, incluidos modelos con poca memoria unificada.
- Despliegue: librería `mlx-whisper` 0.4.3 con MLX 0.33.0; requiere `ffmpeg` para leer ficheros de audio.
- Latencia: 0,29 s por clip (mediana) en Apple M5 con 500 clips.
- No consta soporte de vLLM, llama.cpp, Ollama ni TGI, dado que los pesos están en formato MLX y no GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Ventana de audio | WER en IndicVoices tamil | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tamil-small-mlx-8bit | ~244 M (whisper-small) | 30 s | 63,00 | Apache 2.0 | Hugging Face (MLX) |
| abysss2/whisper-tamil-small-mlx (float16) | ~244 M | 30 s | 62,94 | Apache 2.0 | Hugging Face (MLX) |
| abysss2/whisper-tamil-medium-mlx-8bit | Whisper Medium | 30 s | 59,35 | Apache 2.0 | Hugging Face (MLX) |
| vasista22/whisper-tamil-small (original) | ~244 M | 30 s | no disponible en esta ficha | Apache 2.0 | Hugging Face (PyTorch) |
| mlx-community/whisper-large-v3-turbo | Whisper Large v3 Turbo | 30 s | 89,35 | no disponible en esta ficha | Hugging Face (MLX) |

La comparativa muestra que la cuantización a 8 bits apenas sacrifica precisión (0,06 puntos de WER) a cambio de la mitad de tamaño y un tiempo por clip más bajo. El Medium de 8 bits reduce el error en unos 3,6 puntos por cada 100 palabras a costa de casi triplicar el tiempo de inferencia.

## Limitaciones y advertencias

- Clips muy cortos o silenciosos: el autor documenta que a veces inventa una frase con estilo de noticia que nadie ha pronunciado.
- Palabras en inglés escritas en alfabeto latino: el modelo las transcribe en escritura tamil, no en letras inglesas.
- Grabaciones de más de 30 segundos y tamil de Sri Lanka: no probados por el autor.
- Solo Apple Silicon: no funciona en máquinas sin chip de Apple; para el resto hay que usar el modelo original en PyTorch.
- Sobre ajustes de decodificación: sin `temperature=0.0`, `sample_len` y `condition_on_previous_text=False` la tasa de error empeora notablemente (en una muestra de 500 clips pasó de 62,65 a 70,15 de WER con decodificación por defecto).
- Las tasas de error son altas (63,00 de WER) porque la mayoría de clips son habla informal; deben interpretarse en comparación con otras filas de la tabla, no de forma aislada.
- Riesgo de bucles repetitivos en la generación; el autor recomienda una función de limpieza de transcripciones.
- No se han estudiado sesgos lingüísticos concretos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/abysss2/whisper-tamil-small-mlx-8bit
- Modelo base: https://huggingface.co/vasista22/whisper-tamil-small
- Version float16: https://huggingface.co/abysss2/whisper-tamil-small-mlx
- Version Medium 8 bits: https://huggingface.co/abysss2/whisper-tamil-medium-mlx-8bit
- Demo en Spaces: https://huggingface.co/spaces/abysss2/whisper-tamil-mlx-showcase
- Repositorio GitHub de la conversión: https://github.com/Abishek-V/whisper-tamil-small-mlx
- Aplicación Pesu: https://github.com/Abishek-V/pesu
- Paper Whisper: arxiv:2212.04356
