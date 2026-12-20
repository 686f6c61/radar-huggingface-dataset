# Maxkuo/Breeze-ASR-25-draft

## Resumen

Breeze-ASR-25-draft es un modelo borrador (draft model) de 47,5 millones de parámetros desarrollado por Maxkuo para acelerar la decodificación de MediaTek-Research/Breeze-ASR-25 mediante decodificación especulativa. No es un modelo de reconocimiento de voz autónomo: no transcribe audio por sí solo y funciona exclusivamente emparejado con Breeze-ASR-25, que valida cada token propuesto.

Su relevancia radica en que reduce la latencia de decodificación de un modelo encoder-decoder de tipo Whisper sin alterar la salida. Según los datos del autor, en una RTX 3060 Ti el tiempo de decodificación se reduce aproximadamente 2,4 veces (de 35,6 s a 16,0 s para diez minutos de audio de reunión), manteniendo salidas idénticas en 18 de 20 ventanas de 30 segundos.

El modelo se distribuye en formato PyTorch safetensors en float16 (95 MB), con licencia CC BY-SA 4.0, y soporta los idiomas chino e inglés, los mismos que su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder auxiliar (borrador) con dos bloques de cross-attention al audio y feed-forward; sin self-attention |
| Parametros totales | 47.546.880 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre ventanas de audio de 30 segundos del modelo base) |
| Tipos de cuantizacion | No disponible (pesos publicados en float16) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (float16, 95.096.744 bytes) |

## Arquitectura y entrenamiento

El modelo es un borrador ligero diseñado para decodificación especulativa sobre Breeze-ASR-25 (derivado de Whisper). Tras cada token aceptado por Breeze, el borrador recibe: la salida del LayerNorm final del decodificador de Breeze en esa posición, las salidas de las capas 8, 16 y 24 del decodificador (índices 7, 15 y 23 desde cero), el token recién elegido por Breeze y la salida del encoder de Breeze para la ventana de 30 segundos actual.

El borrador consta de dos bloques, cada uno con cross-attention al audio y una capa feed-forward. No incluye self-attention, por lo que no mantiene caché entre rondas. Predice un token cada vez utilizando la propia matriz de embeddings de Breeze. El bucle de decodificación pide varias hipótesis al borrador, ejecuta Breeze una vez sobre el último token más las hipótesis, conserva las que coinciden con la elección de Breeze y añade un token propio, descartando el resto de la caché.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica que el código de entrenamiento está disponible en el repositorio maxkuo-gc/whisper-draft y que el modelo puede entrenarse para cualquier Whisper ajustado.

## Capacidades

- Predicción especulativa de tokens para acelerar la decodificación de Breeze-ASR-25.
- Cross-attention a las representaciones del encoder de audio de Breeze.
- Uso de la matriz de embeddings del modelo base para seleccionar tokens.
- Funcionamiento sin caché persistente entre rondas (sin self-attention).
- Compatibilidad con el bucle de decodificación de ejemplo (`example.py`) y con el repositorio whisper-draft.
- No realiza transcripción autónoma ni generación de texto independiente.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No es un `assistant_model` directo para transformers y vLLM no soporta decodificación especulativa para modelos encoder-decoder como Breeze (a diciembre de 2026).

## Casos de uso

- Aceleración de transcripción de reuniones en tiempo real: el borrador permite decodificar audio de reuniones multihablante (AliMeeting, AMI, AISHELL-4) con una reducción de latencia de aproximadamente 2,4 veces en decodificación, lo que facilita pipelines de transcripción casi en directo en GPUs de gama media.
- Subtitulado y transcripción de vídeo en chino e inglés: al mantener la salida idéntica a Breeze-ASR-25 en la mayoría de ventanas, se puede integrar en sistemas de subtitulado donde la latencia de decodificación es el cuello de botella.
- Procesamiento por lotes de corpus de voz: en tareas offline sobre grandes volúmenes de audio (Common Voice, VoxPopuli, Earnings-22), el borrador reduce el tiempo total de decodificación manteniendo la calidad del modelo base.
- Reconocimiento de voz con cambio de código chino-inglés: en dominios como ASCEND, el borrador mantiene tasas de aceptación altas (hasta 4,17 tokens por ronda con 5 hipótesis), útil en aplicaciones bilingües.
- Despliegue en hardware de consumo: con 47,5 M de parámetros en float16 y un consumo energético reducido (0,67 Wh frente a 1,29 Wh en el ejemplo con RTX 3060 Ti), es adecuado para estaciones de trabajo con GPUs de 8 GB.
- Investigación en decodificación especulativa: sirve como caso de estudio reproducible para experimentar con borradores ligeros en arquitecturas encoder-decoder, con código de entrenamiento y evaluación disponible.
- Integración en pipelines de transcripción personalizados: mediante `example.py` y el repositorio whisper-draft, los desarrolladores pueden adaptar el bucle de decodificación a sus propias ventanas, idiomas o modelos Whisper ajustados.

## Benchmarks y rendimiento

Número medio de tokens que Breeze avanza por ronda (incluyendo el que produce siempre por sí mismo). Sin borrador, el valor es 1.

| Audio | 1 hipótesis | 2 hipótesis | 5 hipótesis |
|---|---|---|---|
| Reuniones en mandarín, campo lejano, 4 grabaciones | 1,71–1,83 | 2,22–2,52 | 3,02–3,92 |
| Reuniones en inglés, 6 grabaciones (AMI) | 1,83 | 2,48 | 3,72 |
| Reunión en mandarín (AISHELL-4) | 1,82 | 2,49 | 3,79 |
| Vídeo online en mandarín, Taiwán (YODAS) | 1,88 | 2,64 | 4,39 |
| Cambio de código mandarín-inglés (ASCEND) | 1,87 | 2,59 | 4,17 |
| Inglés, frases leídas (Common Voice) | 1,74 | 2,27 | 3,14 |
| Llamadas de resultados en inglés (Earnings-22) | 1,85 | 2,54 | 3,97 |
| Discursos parlamentarios en inglés (VoxPopuli) | 1,88 | 2,66 | 4,48 |

Datos de velocidad en una NVIDIA GeForce RTX 3060 Ti (8 GB), float16, PyTorch 2.9.1 y transformers 4.57.6, una ventana cada vez, clips de 3 minutos, solo tiempo de decodificación:

- Sin borrador: 8,29 s, 514 tokens, 520 rondas, 1,00 tokens por ronda.
- Con borrador (5 hipótesis): 2,35 s, 514 tokens, 122 rondas, 4,26 tokens por ronda.
- Ventanas con tokens idénticos: 6 de 6.
- Diez minutos de reunión de AliMeeting: 35,6 s sin borrador frente a 16,0 s con 5 hipótesis; 1,29 Wh frente a 0,67 Wh; 18 de 20 ventanas con salida idéntica.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,1 GB para el borrador en float16 (95 MB de pesos), más la memoria necesaria para el modelo base Breeze-ASR-25.
- GPU recomendadas: RTX 3060 Ti (8 GB) validada por el autor; cualquier GPU con al menos 8 GB debería ser suficiente para el borrador junto con el modelo base.
- Cabe en GPU de consumo: sí, el borrador por sí solo ocupa menos de 100 MB; el requisito real lo marca Breeze-ASR-25.
- Opciones de despliegue: bucle personalizado con PyTorch y transformers (véase `example.py`); vLLM no soporta decodificación especulativa para modelos encoder-decoder como Breeze a diciembre de 2026; para Apple Silicon existe la versión MLX en Maxkuo/Breeze-ASR-25-draft-mlx.
- Latencia y throughput: en RTX 3060 Ti, decodificación de una ventana de 3 minutos en 2,35 s con 5 hipótesis frente a 8,29 s sin borrador (2,4 veces más rápido en decodificación); el encoder de audio añade aproximadamente 1,8 s en ambos casos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breeze-ASR-25-draft | 47,5 M | Ventanas de 30 s (modelo base) | Borrador para decodificación especulativa | CC BY-SA 4.0 | Hugging Face (PyTorch) |
| Breeze-ASR-25-draft-mlx | No disponible | No disponible | Borrador para decodificación especulativa en Apple Silicon | No disponible | Hugging Face (MLX) |
| MediaTek-Research/Breeze-ASR-25 | No disponible | No disponible | ASR encoder-decoder (modelo base) | Apache 2.0 (según LICENSE-APACHE-2.0 en el repo) | Hugging Face |

No se dispone de información sobre otros borradores comparables para modelos Whisper en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de reconocimiento de voz: no puede transcribir por sí solo y solo funciona con Breeze-ASR-25.
- No es un `assistant_model` directo para transformers; requiere un bucle de decodificación personalizado como el de `example.py`.
- vLLM no soporta decodificación especulativa para modelos encoder-decoder como Breeze (a diciembre de 2026).
- El ejemplo incluido usa ventanas fijas de 30 segundos, decodificación greedy, sin timestamps y una ventana cada vez; no es un pipeline completo de transcripción.
- En el ejemplo con RTX 3060 Ti, 2 de 20 ventanas presentaron diferencias de uno a tres caracteres respecto a la salida sin borrador.
- Las métricas de aceptación de tokens en corpus distintos de AliMeeting, AISHELL-4 y AMI provienen de una sola grabación retenida (como máximo 40 ventanas), por lo que deben tratarse como aproximadas.
- Licencia CC BY-SA 4.0: impone atribución y compartir bajo la misma licencia; revisar compatibilidad para uso comercial.
- El modelo base tiene licencia Apache 2.0 según el archivo LICENSE-APACHE-2.0 incluido en el repositorio.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.
- Limitaciones de idioma: solo chino e inglés, heredadas del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Breeze-ASR-25-draft
- Modelo base: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- Versión MLX para Apple Silicon: https://huggingface.co/Maxkuo/Breeze-ASR-25-draft-mlx
- Repositorio de entrenamiento: https://github.com/maxkuo-gc/whisper-draft
- Demo en vídeo: https://huggingface.co/Maxkuo/Breeze-ASR-25-draft/resolve/main/demo-rtx3060ti-k5.mp4
