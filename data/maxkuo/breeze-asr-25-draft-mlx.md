# Maxkuo/Breeze-ASR-25-draft-mlx

## Resumen

Breeze-ASR-25-draft-mlx es un modelo borrador (draft model) de 47,5 millones de parámetros diseñado específicamente para acelerar la decodificación de MediaTek-Research/Breeze-ASR-25 mediante decodificación especulativa. No es un modelo de reconocimiento de voz autónomo: no puede transcribir por sí solo y funciona únicamente como complemento de Breeze-ASR-25, que valida cada token propuesto. El modelo lo publica el usuario Maxkuo en Hugging Face, con pesos en formato safetensors y definición de modelo para la librería MLX de Apple, orientado a ejecución en Mac con chip de la serie M.

La relevancia de esta pieza reside en que permite reducir el tiempo de decodificación de Breeze-ASR-25 entre un 1,63x y un 1,90x en ventanas de 30 segundos sobre un Apple M5, manteniendo transcripciones idénticas token a token en las pruebas publicadas. Su arquitectura es deliberadamente ligera: dos bloques con cross-attention al audio y capas feed-forward, sin self-attention, por lo que no mantiene caché entre rondas y consume los estados intermedios del decodificador de Breeze (capas 8, 16 y 24, más la LayerNorm final).

El modelo está orientado a idiomas chino e inglés y se distribuye bajo licencia CC BY-SA 4.0, heredada del modelo base. Existe una versión equivalente para PyTorch publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ligero con dos bloques de cross-attention al audio y feed-forward, sin self-attention |
| Parametros totales | 47,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio fija de 30 segundos heredada de Whisper) |
| Tipos de cuantizacion | Pesos en float16; el modelo base asociado se ofrece en 8 bits (Maxkuo/Breeze-ASR-25-mlx-q8) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (95.096.744 bytes, SHA-256 9b9d1122bed3d8515ccbf19e660d44ef2a84e639ec7180e1105a84e88f3acc1e) |

## Arquitectura y entrenamiento

El modelo actúa como borrador en un esquema de decodificación especulativa. Tras cada token aceptado por Breeze-ASR-25, recibe tres entradas: la salida de la LayerNorm final del decodificador de Breeze en esa posición junto con las salidas de las capas 8, 16 y 24 (índices 7, 15 y 23 contando desde cero), el token recién elegido por Breeze y la salida del codificador de Breeze para la ventana de 30 segundos actual. Con esas señales propone el siguiente token, que se selecciona utilizando la propia matriz de embeddings de Breeze.

La arquitectura consta de dos bloques, cada uno con cross-attention al audio y una capa feed-forward. Al carecer de self-attention, no almacena caché entre rondas, lo que simplifica el bucle de decodificación y reduce el coste por paso. El modelo genera las conjeturas de uno en uno y Breeze las verifica en una sola pasada, conservando únicamente las que coinciden con su propia predicción. El código de entrenamiento está publicado en el repositorio maxkuo-gc/whisper-draft, lo que permite entrenar un borrador equivalente para variantes de Whisper ajustadas por el usuario. No se han publicado detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO.

## Capacidades

- Predicción especulativa de tokens para acelerar la decodificación de Breeze-ASR-25 en MLX.
- Integración con el bucle de decodificación de Breeze-ASR-25 mediante el ejemplo `example.py`, que ejecuta la transcripción con y sin borrador y compara texto y tiempos.
- Soporte de audio en chino e inglés, incluyendo reuniones de campo lejano, discursos parlamentarios, llamadas de resultados financieros y cambio de código chino-inglés.
- No realiza transcripción autónoma ni reconocimiento de voz por sí solo.
- No es compatible con `mlx_whisper.transcribe`; requiere un bucle de decodificación propio basado en `decode()` de `example.py`.
- No dispone de tool calling, capacidades de agente, visión ni modo de razonamiento.

## Casos de uso

- Aceleración de transcripciones de reuniones en chino: en grabaciones de AliMeeting con micrófonos de campo lejano, el borrador reduce el tiempo de decodificación de 6,47 s a 3,98 s por ventana de 3 minutos con dos conjeturas, manteniendo el texto idéntico, lo que resulta adecuado para pipelines de actas automáticas en Mac.
- Procesamiento de discursos parlamentarios en inglés: en VoxPopuli se obtiene una aceleración de 1,90x (de 6,38 s a 3,36 s), útil para sistemas de indexación y búsqueda de transcripciones legislativas en equipos Apple.
- Análisis de llamadas de resultados financieros: en Earnings-22 la aceleración es de 1,70x, aplicable a plataformas de análisis de earnings calls que necesiten procesar lotes de audio en hardware de consumo.
- Transcripción de vídeo en línea en mandarín de Taiwán: con 5 conjeturas se alcanzan 4,39 tokens por ronda en el corpus YODAS, lo que favorece la subtitulación de contenido audiovisual en chino.
- Reconocimiento de cambio de código chino-inglés: en el corpus ASCEND se logran 4,17 tokens por ronda con 5 conjeturas, escenario habitual en reuniones bilingües de equipos técnicos en Asia.
- Evaluación comparativa de pipelines ASR: el script `example.py` permite medir el impacto del borrador sobre un mismo audio con y sin decodificación especulativa, útil para validar configuraciones antes de desplegar.
- Investigación en decodificación especulativa: el repositorio de entrenamiento permite reproducir y adaptar el método a otros modelos Whisper ajustados, sirviendo como referencia para experimentos académicos.

## Benchmarks y rendimiento

Tokens medios avanzados por ronda de Breeze (incluyendo el token que Breeze genera siempre), con 1, 2 y 5 conjeturas:

| Audio | 1 conjetura | 2 conjeturas | 5 conjeturas |
|---|---|---|---|
| Reuniones en mandarín, campo lejano, 4 grabaciones | 1,71–1,83 | 2,22–2,52 | 3,02–3,92 |
| Reuniones en inglés, 6 grabaciones (AMI) | 1,83 | 2,48 | 3,72 |
| Reunión en mandarín (AISHELL-4) | 1,82 | 2,49 | 3,79 |
| Vídeo en línea en mandarín, Taiwán (YODAS) | 1,88 | 2,64 | 4,39 |
| Cambio de código mandarín-inglés (ASCEND) | 1,87 | 2,59 | 4,17 |
| Inglés, frases leídas (Common Voice) | 1,74 | 2,27 | 3,14 |
| Llamadas de resultados en inglés (Earnings-22) | 1,85 | 2,54 | 3,97 |
| Discursos parlamentarios en inglés (VoxPopuli) | 1,88 | 2,66 | 4,48 |

Tiempos de decodificación en un Apple M5 MacBook Air (16 GB) con pesos de 8 bits de Maxkuo/Breeze-ASR-25-mlx-q8, una ventana a la vez, `example.py` y 2 conjeturas, clips de 3 minutos:

| Clip | Sin borrador | Con borrador | Aceleración |
|---|---|---|---|
| Reunión en mandarín, campo lejano (AliMeeting) | 6,47 s | 3,98 s | 1,63x |
| Mandarín, legislatura en Taiwán | 8,45 s | 5,06 s | 1,67x |
| Discurso parlamentario en inglés (VoxPopuli, reservado) | 6,38 s | 3,36 s | 1,90x |
| Llamada de resultados en inglés (Earnings-22, reservado) | 5,98 s | 3,51 s | 1,70x |

Las 24 ventanas evaluadas produjeron tokens idénticos con y sin borrador. En grabaciones completas con varias partes en paralelo (AliMeeting R8009, 27,6 min, dos micrófonos, dos pistas, 2 partes y 2 conjeturas), el tiempo total pasó de 87,2 s a 71,8 s; con 4 partes y 1 conjetura, de 74,0 s a 67,8 s. El beneficio disminuye a medida que aumenta el tamaño del lote.

## Requisitos de hardware

- VRAM estimada: el borrador ocupa 95 MB en float16; el modelo base Breeze-ASR-25 en 8 bits ocupa 1,6 GB, por lo que el conjunto requiere aproximadamente 2 GB de memoria unificada o VRAM.
- GPU recomendadas: Apple Silicon con MLX (pruebas publicadas en Apple M5 MacBook Air de 16 GB). No se han publicado pruebas en GPU NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip de la serie M y en GPU de consumo con al menos 4 GB de VRAM si se usa la versión PyTorch del modelo base.
- Opciones de despliegue: MLX (librería `mlx-whisper`, con `ffmpeg` instalado para leer audio); para PyTorch existe Maxkuo/Breeze-ASR-25-draft con los mismos pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en M5 con 2 conjeturas y una ventana a la vez, 3,36–5,06 s por clip de 3 minutos según el corpus; con 5 conjeturas se alcanzan hasta 4,48 tokens por ronda en VoxPopuli.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breeze-ASR-25-draft-mlx (este) | 47,5 M | Ventana de 30 s | Borrador especulativo para Breeze-ASR-25 en MLX | CC BY-SA 4.0 | Hugging Face, MLX |
| Maxkuo/Breeze-ASR-25-draft | 47,5 M | Ventana de 30 s | Borrador especulativo para Breeze-ASR-25 en PyTorch | CC BY-SA 4.0 | Hugging Face, PyTorch |
| MediaTek-Research/Breeze-ASR-25 | No disponible | Ventana de 30 s | Modelo ASR completo (base) | CC BY-SA 4.0 | Hugging Face |
| Maxkuo/Breeze-ASR-25-mlx-q8 | No disponible | Ventana de 30 s | Breeze-ASR-25 cuantizado a 8 bits para MLX | CC BY-SA 4.0 | Hugging Face, MLX |

No se han identificado otros modelos borrador comparables en la información disponible.

## Limitaciones y advertencias

- No es un modelo de reconocimiento de voz: no transcribe por sí solo y solo funciona con Breeze-ASR-25.
- Incompatible con `mlx_whisper.transcribe`; requiere un bucle de decodificación propio.
- El ejemplo incluido usa ventanas fijas de 30 segundos, decodificación voraz, sin marcas de tiempo y una ventana a la vez; no es un pipeline completo de transcripción.
- El beneficio de aceleración se reduce al aumentar el tamaño del lote (con 4 partes en paralelo y 1 conjetura, la mejora es menor que con 2 partes y 2 conjeturas).
- En grabaciones largas con dos partes en paralelo, el texto puede diferir ligeramente entre ejecuciones con y sin borrador.
- Limitado a chino e inglés; no se documenta soporte para otros idiomas.
- La licencia CC BY-SA 4.0 impone obligaciones de atribución y compartir bajo la misma licencia, lo que debe evaluarse antes de uso comercial.
- Los resultados de las filas individuales de benchmarks (YODAS, ASCEND, Common Voice, Earnings-22, VoxPopuli) proceden de una sola grabación reservada de cada corpus (como máximo 40 ventanas) y deben tratarse como aproximados.
- Riesgo de alucinación no evaluado específicamente en la información disponible; el modelo hereda el comportamiento del modelo base Breeze-ASR-25.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Breeze-ASR-25-draft-mlx
- Modelo base: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- Versión PyTorch del borrador: https://huggingface.co/Maxkuo/Breeze-ASR-25-draft
- Modelo base cuantizado para MLX: https://huggingface.co/Maxkuo/Breeze-ASR-25-mlx-q8
- Repositorio de entrenamiento: https://github.com/maxkuo-gc/whisper-draft
