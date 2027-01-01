# abysss2/whisper-tamil-small-mlx

## Resumen

whisper-tamil-small-mlx es una conversión al formato MLX (Apple Silicon) del modelo Whisper small ajustado para tamil por Vasista Sai Lodagala (Speech Lab, IIT Madras), publicada por el usuario abysss2. Resuelve la transcripción de voz en tamil totalmente offline en ordenadores Mac con chip Apple Silicon, eliminando la necesidad de enviar audio a servicios externos. Está disponible en versión float16 (0,48 GB) y en variantes cuantizadas de 8 bits (0,26 GB) y 4 bits en el mismo espacio de nombres.

La arquitectura es la de Whisper small (transformer encoder-decoder con decodificación autorregresiva), con una ventana de contexto de audio de 30 segundos y 448 tokens de salida. El modelo está orientado a dictado y transcripción de clips cortos, con un compromiso explícito entre velocidad, consumo de memoria y precisión: la variante float16 obtiene un WER de 62,94 sobre el split de validación de IndicVoices (tamil), con un tiempo mediano de 0,35 s por clip y unos 1,2 GB de memoria en un Mac M5 de 24 GB.

Es relevante ahora porque demuestra que los modelos ASR ajustados a idiomas de bajos recursos pueden ejecutarse localmente en hardware de consumo Apple con la librería mlx-whisper, y porque el autor documenta de forma transparente los parámetros de decodificación recomendados (temperatura 0,0, `sample_len` adaptativo y `condition_on_previous_text=False`) que reducen el WER en 7,49 puntos frente a la decodificación por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (transformer encoder-decoder, decodificacion autorregresiva) |
| Parametros totales | no disponible (modelo base: whisper-small; cifra exacta no declarada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s; 448 tokens en el decodificador (3 reservados al prompt) |
| Tipos de cuantizacion | float16 (este repo, 0,48 GB); 8 bits (0,26 GB) y 4 bits en repos hermanos |
| Idiomas soportados | tamil (ta) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (pesos propios de la libreria mlx; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una conversión directa a MLX de vasista22/whisper-tamil-small, un ajuste de Whisper small para tamil. Whisper utiliza un encoder convolucional seguido de transformer y un decoder transformer con atención cruzada, con hasta 448 tokens de salida por ventana de 30 segundos de audio. Los pesos float16 ocupan 0,48 GB y el archivo contiene una entrada adicional: la tabla de posiciones entrenada del encoder, necesaria para que mlx-whisper 0.4.3 cargue el modelo y reproduzca las transcripciones del original.

El entrenamiento original y los datos empleados son obra de Vasista Sai Lodagala (Speech Lab, IIT Madras); el autor de esta conversión no aporta detalles sobre número de tokens, composición del dataset ni uso de RLHF/DPO, por lo que esos datos no están disponibles. El único dato de evaluación propio es el conjunto de 5.276 clips de habla tamil cotidiana de IndicVoices (validación, tamil), ninguno presente en el entrenamiento original. El modelo se evaluó con una configuración de decodificación documentada: temperatura 0,0, límite de tokens `sample_len = min(445, 24 + 25 × min(segundos, 30))`, `condition_on_previous_text=False` y una función de limpieza posterior que colapsa repeticiones de más de dos veces y elimina caracteres de scripts distintos del tamil y el latino.

## Capacidades

- Transcripción de voz a texto en tamil (pipeline automatic-speech-recognition).
- Ejecución completamente offline en Mac con Apple Silicon mediante mlx-whisper (0.4.3) y MLX (0.33.0).
- Procesamiento de clips de audio de hasta 30 segundos por ventana.
- Decodificación greedy determinista con temperatura 0,0 y límite de tokens configurable.
- Conversión en variantes cuantizadas de 8 y 4 bits para reducir memoria y aumentar velocidad.
- Manejo de habla tamil cotidiana y conversacional con normalización de transcripción.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo ASR puro.

## Casos de uso

- Dictado en tamil en Mac: el modelo sirve como motor de una aplicación de escritura por voz local (el autor lo creó para la app Pesu), donde la privacidad exige que el audio no salga del dispositivo y la latencia de 0,35 s por clip resulta imperceptible en frases cortas.
- Transcripción de entrevistas y notas de voz de menos de 30 segundos: se divide el audio en ventanas de 30 s y se procesa con mlx-whisper; ideal en equipos de periodistas o investigadores que trabajan con material en tamil sin conexión.
- Subtitulado de clips cortos para redes sociales: la velocidad de 0,35 s mediana por clip y el bajo uso de memoria (1,2 GB) permiten procesar lotes de cientos de audios en un portátil.
- Investigación sobre ASR para tamil: el modelo y los scripts de evaluación están publicados en GitHub con resultados por clip, lo que permite reproducir el benchmark sobre IndicVoices y comparar configuraciones de decodificación.
- Aplicaciones educativas para transcripción y corrección de pronunciación en tamil: la salida en escritura tamil sin mezclar caracteres de otros scripts () facilita su integración en interfaces de evaluación.
- Pipelines locales con requisitos de soberanía de datos: al ejecutarse sin red en Apple Silicon, encaja en entornos sanitarios o administrativos que procesan audio sensible y no permiten servicios en la nube.
- Transcripción en tiempo cuasi real para dictado en editores de texto: según la prueba en 500 clips, ningún clip superó los 10 s (el más lento tardó 8,3 s con decodificación por defecto; con temperatura 0,0 el tiempo mediano es 0,35 s), lo que hace viable la respuesta interactiva en frases cortas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`). Conjunto: IndicVoices (tamil, split `valid`, 5.276 clips). La tabla compara las variantes MLX y un modelo de referencia sobre el mismo ejemplo, según la model card.

| Modelo | Tamano en disco | Tiempo mediano por clip | Errores por cada 100 palabras (WER) |
|---|---|---|---|
| whisper-tamil-small-mlx-8bit | 0,26 GB | 0,29 s | 63,00 |
| whisper-tamil-small-mlx (este, float16) | 0,48 GB | 0,35 s | 62,94 |
| whisper-tamil-medium-mlx-8bit | 0,82 GB | 0,76 s | 59,35 |
| whisper-large-v3-turbo (mlx-community) | 1,61 GB | 0,73 s | 89,35 |

| Metrica sobre IndicVoices (tamil, valid) | Valor |
|---|---|
| WER | 62,94 |
| CER | 28,76 |
| WER con decodificacion por defecto (muestra de 500 clips) | 70,15 |
| WER con ajustes recomendados (misma muestra) | 62,65 |
| Diferencia (95 % CI) | +7,49 puntos (+5,28 a +9,86) |
| WER antes de la limpieza posterior | 63,22 |

Tiempos medianos medidos en una sesion de 500 clips con un Mac M5 (2027-01-01). El autor advierte de que los WER son altos porque la mayoria de los clips son habla casual y recomienda comparar filas en lugar de leer un valor aislado.

## Requisitos de hardware

- VRAM/memoria estimada durante la inferencia: aproximadamente 1,2 GB en un M5 con 24 GB (float16). La variante de 8 bits pesa 0,26 GB en disco, por lo que se espera un uso de memoria sustancialmente menor.
- GPU recomendadas: Apple Silicon (medido en Mac con M5 y 24 GB). No esta diseñado para GPU NVIDIA ni AMD.
- Cabe en hardware de consumo: si, en cualquier Mac con chip de la serie M (Apple Silicon). No es ejecutable en máquinas sin Apple Silicon con esta conversión (para x86 o CUDA usar el modelo original).
- Opciones de despliegue: mlx-whisper (0.4.3) sobre MLX (0.33.0). Requiere ffmpeg para leer archivos de audio. No hay soporte GGUF, vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: 0,35 s medianos por clip (float16), 0,29 s (8 bits), 0,76 s (medium 8 bits), 0,73 s (large-v3-turbo) en el mismo equipo y sesion. La variante 8 bits es 1,26 veces más rápida que esta, con la misma precisión. Con la decodificación por defecto, el clip más lento de la muestra tardó 8,3 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER IndicVoices (tamil) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tamil-small-mlx (este) | whisper-small (cifra exacta no disponible) | 30 s de audio / 448 tokens | 62,94 | apache-2.0 | Hugging Face, conversion MLX |
| whisper-tamil-small-mlx-8bit | whisper-small | 30 s / 448 tokens | 63,00 | apache-2.0 | Hugging Face, variante 8 bits |
| vasista22/whisper-tamil-small | whisper-small | 30 s / 448 tokens | no disponible en la informacion | no indicada | Hugging Face, modelo base original (formato estandar) |
| whisper-tamil-medium-mlx-8bit | whisper-medium (cifra exacta no disponible) | 30 s / 448 tokens | 59,35 | no disponible en la informacion | Hugging Face, variante 8 bits |
| mlx-community/whisper-large-v3-turbo | whisper-large-v3-turbo (cifra exacta no disponible) | 30 s / 448 tokens | 89,35 | no disponible en la informacion | Hugging Face, MLX |

La conversión de 8 bits ofrece el mejor compromiso entre tamano (0,26 GB), velocidad (0,29 s/clip) y precision (63,00); la variante medium de 8 bits reduce el error (59,35) a costa de ocupar el triple (0,82 GB) y tardar 2,6 veces mas (0,76 s); whisper-large-v3-turbo, pese a ser de mayor tamano general, obtiene un WER de 89,35 en tamil segun el autor, lo que lo hace peor opcion para este caso concreto.

## Limitaciones y advertencias

- Riesgo de alucinacion en clips muy cortos o silenciosos: el modelo a veces inventa frases de estilo informativo que nadie ha dicho.
- No escribe palabras en ingles en alfabeto latino: transcribe "school" como "ஸ்கூல்".
- Ventana de 30 s: los audios mas largos requieren segmentacion; no probado con grabaciones de mas de 30 s.
- Tamil de Sri Lanka no evaluado (solo tamil indio de IndicVoices).
- La decodificacion por defecto de mlx-whisper perjudica seriamente la calidad en este modelo: empeora el WER en 7,49 puntos y a menudo hace peor un clip en el reintento (77 peores frente a 13 mejores en la muestra de 500). Es imprescindible forzar temperatura 0,0.
- Sin `sample_len`, mlx-whisper corta cada ventana en 224 tokens, lo que habria truncado 134 clips del benchmark.
- Los WER son altos en habla casual (62,94): para aplicaciones con requisitos estrictos de precision puede ser necesario pasar a la variante medium u otro modelo ajustado.
- Solo funciona en Apple Silicon: no hay pesos disponibles para GPU NVIDIA o entornos x86/CPU con otros runtimes.
- No hay soporte de vLLM, Ollama, llama.cpp ni TGI; la dependencia de MLX limita el despliegue en servidores.
- La licencia apache-2.0 permite uso comercial, pero no se indica la licencia del modelo base original en la informacion proporcionada: conviene verificar vasista22/whisper-tamil-small antes de artefactos derivados.
- Los resultados de benchmark estan declarados por el autor y marcados como no verificados (`verified: false`).
- Las salidas en scripts distintos del tamil solo se evitan si se aplica la funcion de limpieza posterior (`clean_transcript`); sin ella, pueden aparecer caracteres de otros alfabetos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abysss2/whisper-tamil-small-mlx
- Variante 8 bits: https://huggingface.co/abysss2/whisper-tamil-small-mlx-8bit
- Variante medium 8 bits: https://huggingface.co/abysss2/whisper-tamil-medium-mlx-8bit
- Modelo base original: https://huggingface.co/vasista22/whisper-tamil-small
- Demo con 40 clips en tamil: https://huggingface.co/spaces/abysss2/whisper-tamil-mlx-showcase
- Prueba en Mac (instrucciones): https://github.com/Abishek-V/whisper-tamil-mlx-showcase#try-it-on-your-mac
- Codigo, scripts y resultados por clip: https://github.com/Abishek-V/whisper-tamil-small-mlx
- App Pesu (dictado en tamil para Mac): https://github.com/Abishek-V/pesu
- Whisper large-v3-turbo en MLX (comparativa): https://huggingface.co/mlx-community/whisper-large-v3-turbo
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
