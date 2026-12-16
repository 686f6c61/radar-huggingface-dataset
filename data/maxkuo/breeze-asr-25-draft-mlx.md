# Maxkuo/Breeze-ASR-25-draft-mlx

## Resumen

Breeze-ASR-25-draft-mlx es un modelo borrador (draft model) de 47,5 millones de parámetros, desarrollado por Maxkuo, diseñado para acelerar la decodificación de MediaTek-Research/Breeze-ASR-25 mediante decodificación especulativa en Apple MLX. No es un modelo de reconocimiento automático del habla (ASR) autónomo: no puede transcribir por sí solo y solo funciona emparejado con Breeze-ASR-25. El borrador propone tokens candidatos y Breeze los verifica en una sola pasada, conservando únicamente los que coinciden con su propia predicción, de modo que Breeze sigue decidiendo cada token.

El modelo resuelve el cuello de botella de la decodificación autoregresiva en la transcripción de audio con Whisper: en lugar de generar un token por pasada del decodificador, permite avanzar varios tokens por ronda cuando las propuestas del borrador aciertan. Su arquitectura es ligera (dos bloques con cross-attention al audio y feed-forward, sin self-attention, por lo que no mantiene caché entre rondas) y reutiliza la matriz de embeddings de Breeze para seleccionar tokens.

Es relevante para desarrolladores que ejecutan Breeze-ASR-25 en Macs con Apple Silicon y necesitan reducir la latencia de decodificación sin sacrificar la fidelidad de la transcripción. En las pruebas publicadas por el autor se observan aceleraciones de 1,63x a 1,90x en decodificación de una ventana cada vez, con transcripciones idénticas en las 24 ventanas evaluadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dos bloques con cross-attention al audio y feed-forward, sin self-attention; lee estados del decodificador de Breeze (LayerNorm final y capas 8, 16 y 24) |
| Parámetros totales | 47,5 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas fijas de 30 s en el ejemplo; depende de Breeze-ASR-25) |
| Tipos de cuantización | float16 (pesos publicados); el modelo base asociado se ofrece en 8 bits (Maxkuo/Breeze-ASR-25-mlx-q8) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | CC BY-SA 4.0 (el modelo base incluye LICENSE-APACHE-2.0) |
| Formato de pesos | safetensors (float16, 95.096.744 bytes, SHA-256 9b9d1122bed3d8515ccbf19e660d44ef2a84e639ec7180e1105a84e88f3acc1e) |

## Arquitectura y entrenamiento

El borrador recibe, tras cada token aceptado por Breeze: la salida de la LayerNorm final del decodificador de Breeze en esa posición, las salidas de las capas 8, 16 y 24 (7, 15 y 23 contando desde 0), el token que Breeze acaba de elegir y la salida del encoder de Breeze para la ventana actual de 30 segundos. Con esas entradas, dos bloques con cross-attention al audio y capa feed-forward generan las propuestas, una cada vez, seleccionando tokens con la propia matriz de embeddings de Breeze. Al no tener self-attention, no conserva caché entre rondas.

Durante el entrenamiento, Breeze permaneció congelado y solo se entrenó el borrador durante 10 épocas para predecir los tokens que Breeze producía. No se usaron transcripciones humanas. Ambos bloques partieron de los pesos de cross-attention y feed-forward de Breeze (la model card se corta en ese punto). El mecanismo de decodificación especulativa consiste en que el borrador proponga varios tokens, Breeze los verifique en una sola pasada, se conserven las coincidencias, se añada un token propio de Breeze y se descarte el resto de la caché.

## Capacidades

- Predicción de tokens candidatos para decodificación especulativa sobre Breeze-ASR-25 en MLX.
- Aceleración de la decodificación autoregresiva de transcripciones de audio en chino e inglés.
- Integración en bucles de decodificación personalizados (el repositorio incluye `decode()` en `example.py` como punto de partida).
- Compatibilidad con ventanas de 30 segundos y decodificación greedy en el ejemplo proporcionado.
- No soporta transcripción autónoma; no es utilizable con `mlx_whisper.transcribe`.
- No dispone de tool calling, modo de razonamiento, visión, audio de entrada directa ni capacidades de agente.

## Casos de uso

- Transcripción acelerada de reuniones en chino en Macs con Apple Silicon: el borrador reduce el tiempo de decodificación de 6,47 s a 3,98 s en clips de 3 minutos de AliMeeting (1,63x), manteniendo tokens idénticos.
- Procesamiento de discursos parlamentarios en inglés: en VoxPopuli se obtiene una aceleración de 1,90x (de 6,38 s a 3,36 s) con transcripciones idénticas, adecuado para pipelines de subtitulado o indexación de archivo.
- Análisis de llamadas de resultados financieros (Earnings-22): la aceleración de 1,70x permite procesar lotes de grabaciones en menos tiempo sin cambiar el texto resultante.
- Transcripción de vídeo online en taiwanés/mandarín (YODAS): con 5 conjeturas se alcanzan 4,39 tokens por ronda, útil para pipelines de subtitulado donde prima el throughput.
- Reconocimiento de habla con cambio de código chino-inglés (ASCEND): 4,17 tokens por ronda con 5 conjeturas, aplicable a contenido bilingüe de formación o atención al cliente.
- Evaluación comparativa de técnicas de decodificación especulativa: el repositorio incluye `example.py`, que ejecuta Breeze con y sin borrador sobre un mismo archivo y compara texto y tiempos, útil para investigación en optimización de inferencia.
- Integración en un pipeline propio de transcripción con diarización de hablantes: el autor reporta reducciones de tiempo total (de 87,2 s a 71,8 s en AliMeeting R8009 de 27,6 minutos con dos pistas y dos partes en paralelo).

## Benchmarks y rendimiento

Tokens medios avanzados por ronda (incluyendo el token propio de Breeze; sin borrador el valor es 1):

| Audio | 1 conjetura | 2 conjeturas | 5 conjeturas |
|---|---|---|---|
| Reuniones en mandarín, campo lejano, 4 grabaciones | 1,71–1,83 | 2,22–2,52 | 3,02–3,92 |
| Reunión en mandarín (AISHELL-4) | 1,82 | 2,49 | 3,79 |
| Vídeo online en mandarín, Taiwán (YODAS) | 1,88 | 2,64 | 4,39 |
| Cambio de código mandarín-inglés (ASCEND) | 1,87 | 2,59 | 4,17 |
| Inglés, frases leídas (Common Voice) | 1,74 | 2,27 | 3,14 |
| Llamadas de resultados en inglés (Earnings-22) | 1,85 | 2,54 | 3,97 |
| Discursos parlamentarios en inglés (VoxPopuli) | 1,88 | 2,66 | 4,48 |

Tiempos en Apple M5 MacBook Air (16 GB) con pesos de 8 bits de Maxkuo/Breeze-ASR-25-mlx-q8, una ventana cada vez, `example.py` con 2 conjeturas, clips de 3 minutos (solo tiempo de decodificación):

| Clip | Sin borrador | Con borrador | Aceleración |
|---|---|---|---|
| Reunión en mandarín, campo lejano (AliMeeting) | 6,47 s | 3,98 s | 1,63x |
| Mandarín, legislatura de Taiwán | 8,45 s | 5,06 s | 1,67x |
| Discurso parlamentario en inglés (VoxPopuli, held out) | 6,38 s | 3,36 s | 1,90x |
| Llamada de resultados en inglés (Earnings-22, held out) | 5,98 s | 3,51 s | 1,70x |

Las 24 ventanas evaluadas produjeron tokens idénticos con y sin borrador. En procesamiento de grabaciones completas con varias partes en paralelo (AliMeeting R8009, 27,6 minutos): de 87,2 s a 71,8 s con dos pistas y dos partes; de 75,2 s a 58,8 s con una pista de campo lejano y dos partes; de 74,0 s a 67,8 s y de 59,2 s a 54,0 s con cuatro partes y una conjetura.

## Requisitos de hardware

- VRAM estimada: el borrador ocupa unos 95 MB en float16; el modelo base Breeze-ASR-25-mlx-q8 requiere 1,6 GB adicionales.
- Hardware de referencia del autor: Apple M5 MacBook Air con 16 GB de memoria unificada.
- No hay datos publicados para GPU NVIDIA (A100, H100, RTX 4090); la librería MLX está orientada a Apple Silicon.
- Despliegue: MLX (`mlx-whisper`) y el bucle de decodificación de `example.py`; no es compatible con `mlx_whisper.transcribe` directamente.
- Latencia y throughput: 1,63x–1,90x de aceleración en decodificación de una ventana cada vez; la aceleración disminuye al aumentar el batching (con 4 partes en paralelo la mejora es menor).
- El encoder de audio consume el mismo tiempo con o sin borrador.

## Comparativa con modelos similares

No se dispone de información sobre otros modelos borrador publicados para Breeze-ASR-25 en la documentación proporcionada. La comparación relevante es frente a la ejecución sin borrador del propio Breeze-ASR-25, donde se obtienen las aceleraciones de 1,63x a 1,90x descritas arriba con transcripciones idénticas en las pruebas del autor.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Breeze-ASR-25-draft-mlx | 47,5 M | No disponible | CC BY-SA 4.0 | Hugging Face (MLX) |
| Breeze-ASR-25 (base) | No disponible en la información | No disponible | Apache 2.0 (según LICENSE-APACHE-2.0) | Hugging Face |
| Breeze-ASR-25-mlx-q8 | No disponible en la información | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de ASR: no puede transcribir por sí solo y solo funciona con Breeze-ASR-25.
- No es utilizable con `mlx_whisper.transcribe`; requiere un bucle de decodificación propio como el de `example.py`.
- El ejemplo incluido es mínimo: ventanas fijas de 30 s, decodificación greedy, sin timestamps y una ventana cada vez; no es un pipeline de transcripción completo.
- La aceleración se reduce al aumentar el batching: verificar tokens extra cuesta más cuando se decodifican varias ventanas a la vez.
- En grabaciones largas el texto puede diferir ligeramente: con dos partes en paralelo, una transcripción difirió en unos pocos caracteres cerca del final; con tres conjeturas cambió más texto y el autor desconoce la causa, por lo que recomienda empezar con una o dos conjeturas.
- Las métricas de tokens por ronda distintas de las cuatro reuniones provienen de una única grabación reservada de un corpus de entrenamiento (máximo 40 ventanas) y deben tratarse como aproximadas.
- Los resultados de velocidad son de una sola ejecución en un Apple M5 MacBook Air con 16 GB; no hay datos para otras plataformas.
- Licencia CC BY-SA 4.0: impone atribución y compartir bajo la misma licencia las obras derivadas; revisar compatibilidad para uso comercial.
- El modelo base tiene licencia Apache 2.0 y el borrador incluye ambos archivos de licencia; verificar las obligaciones combinadas.
- El borrador solo cubre chino e inglés, heredados del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Breeze-ASR-25-draft-mlx
- Modelo base: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- Pesos cuantizados en 8 bits de Breeze: https://huggingface.co/Maxkuo/Breeze-ASR-25-mlx-q8
