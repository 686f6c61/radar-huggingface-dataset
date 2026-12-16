# Maxkuo/Breeze-ASR-25-draft

## Resumen

Breeze-ASR-25-draft es un modelo borrador (draft model) de 47,5 millones de parametros disenado para acelerar la decodificacion de MediaTek-Research/Breeze-ASR-25, un sistema de reconocimiento automatico del habla (ASR) basado en Whisper, mediante decodificacion especulativa. Lo publica el usuario Maxkuo en Hugging Face bajo licencia CC BY-SA 4.0. No es un modelo de reconocimiento del habla: no puede transcribir por si solo y solo funciona acoplado a Breeze-ASR-25, que valida cada token propuesto.

El modelo predice el siguiente token a partir de estados intermedios del decodificador de Breeze (LayerNorm final y capas 8, 16 y 24), del token recien aceptado y de la salida del encoder para la ventana de audio de 30 segundos. Con 2 conjeturas por ronda, Breeze avanza entre 2,22 y 2,66 tokens por ronda segun el corpus, lo que se traduce en aceleraciones de 1,59x a 1,91x en una RTX 3060 Ti. Es relevante porque la decodificacion especulativa en modelos encoder-decoder como Whisper no esta soportada por vLLM (a diciembre de 2026) ni es compatible de forma directa con el `assistant_model` de transformers, por lo que este borrador cubre un hueco practico en inferencia ASR de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa: dos bloques con cross-attention al audio y feed-forward, sin self-attention ni cache entre rondas; lee estados del decodificador de Breeze-ASR-25 (LayerNorm final y capas 8, 16 y 24) |
| Parametros totales | 47.546.880 (47,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas fijas de 30 segundos en el ejemplo) |
| Tipos de cuantizacion | No disponible (pesos publicados en float16) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (float16, 95.096.744 bytes, SHA-256 `9b9d1122bed3d8515ccbf19e660d44ef2a84e639ec7180e1105a84e88f3acc1e`) |

## Arquitectura y entrenamiento

El borrador consta de dos bloques, cada uno con cross-attention hacia la salida del encoder de Breeze y una capa feed-forward. No tiene self-attention, por lo que no mantiene cache entre rondas: en cada ronda recibe la salida de la LayerNorm final del decodificador de Breeze en la posicion del ultimo token aceptado, las salidas de las capas 8, 16 y 24 del decodificador (7, 15 y 23 contando desde 0), el token que Breeze acaba de elegir y la salida del encoder para la ventana de 30 segundos. Predice un token cada vez y selecciona tokens con la propia matriz de embeddings de Breeze.

Durante el entrenamiento Breeze permanecio congelado y solo se entreno el borrador, durante 10 epocas, para predecir los tokens que Breeze producia por si mismo; no se usaron transcripciones humanas. Ambos bloques se inicializaron con los pesos de cross-attention y feed-forward de las dos ultimas capas del decodificador de Breeze. Entre los corpus citados figura AISHELL-4 (16,8 horas, CC BY-SA 4.0, parte del conjunto de entrenamiento) y YODAS; la informacion disponible se corta en la tabla de corpus, por lo que no se detalla la composicion completa del dataset de entrenamiento.

## Capacidades

- Prediccion de tokens candidatos para decodificacion especulativa sobre Breeze-ASR-25; Breeze valida cada propuesta en una sola pasada y conserva solo las que coinciden.
- Reconocimiento del habla en chino e ingles a traves del modelo base (el borrador no transcribe por si solo).
- Soporte de audio en ventanas de 30 segundos, con cross-attention a la salida del encoder de Breeze.
- Decodificacion voraz (greedy) en el ejemplo incluido; no se documentan otras estrategias de muestreo.
- No soporta tool calling, function calling ni agentes: es un componente de inferencia ASR, no un modelo de proposito general.
- No dispone de modo de razonamiento (thinking), vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones en tiempo casi real: el borrador reduce el tiempo de decodificacion de Breeze entre un 1,59x y un 1,91x en clips de 3 minutos, lo que ayuda a mantener la latencia baja en reuniones lejanas (far-field) en chino.
- Subtitulado de videos en linea en chino (Taiwan): con 5 conjeturas por ronda se alcanzan 4,39 tokens por ronda en el corpus YODAS, util para procesar grabaciones de video con plazos ajustados.
- Actas de sesiones parlamentarias o legislativas: en VoxPopuli (ingles, retenido) se obtiene 1,91x de aceleracion con 2 conjeturas, adecuado para transcripciones largas por lotes pequenos.
- Analisis de llamadas de resultados financieros (earnings calls): con 2 conjeturas se logra 1,87x en Earnings-22, util en pipelines que transcriben horas de audio en una GPU de 8 GB.
- Conversaciones con cambio de codigo chino-ingles (ASCEND): el borrador mantiene 2,59 tokens por ronda con 2 conjeturas, lo que resulta practico en entornos bilingues de atencion al cliente o soporte.
- Despliegue en Apple Silicon: existe una version MLX con los mismos pesos que acelera reuniones completas un 18-22% con dos partes decodificadas a la vez, orientada a estaciones de trabajo Mac.
- Integracion en pipelines de investigacion ASR: el bucle de `decode()` en `example.py` sirve de punto de partida para experimentar con decodificacion especulativa en modelos encoder-decoder de Whisper.

## Benchmarks y rendimiento

Tokens que avanza Breeze por ronda (media, incluido el token que siempre produce Breeze; sin borrador = 1):

| Audio | 1 conjetura | 2 conjeturas | 5 conjeturas |
|---|---|---|---|
| Reuniones en mandarin, far-field, 4 grabaciones | 1,71-1,83 | 2,22-2,52 | 3,02-3,92 |
| Reunion en mandarin (AISHELL-4) | 1,82 | 2,49 | 3,79 |
| Video en linea en mandarin, Taiwan (YODAS) | 1,88 | 2,64 | 4,39 |
| Cambio de codigo mandarin-ingles (ASCEND) | 1,87 | 2,59 | 4,17 |
| Ingles, frases leidas (Common Voice) | 1,74 | 2,27 | 3,14 |
| Llamadas de resultados en ingles (Earnings-22) | 1,85 | 2,54 | 3,97 |
| Discursos parlamentarios en ingles (VoxPopuli) | 1,88 | 2,66 | 4,48 |

Velocidad en una NVIDIA GeForce RTX 3060 Ti (8 GB), float16, PyTorch 2.9.1 y transformers 4.57.6, 2 conjeturas, un clip de 3 minutos, una ejecucion, solo tiempo de decodificacion:

| Clip | Sin borrador | Con borrador | Aceleracion |
|---|---|---|---|
| Reunion en mandarin, far-field (AliMeeting) | 9,38 s | 5,56 s | 1,69x |
| Mandarin, legislatura en Taiwan | 11,83 s | 7,46 s | 1,59x |
| Discurso parlamentario en ingles (VoxPopuli, retenido) | 9,35 s | 4,90 s | 1,91x |
| Llamada de resultados en ingles (Earnings-22, retenido) | 8,64 s | 4,63 s | 1,87x |

Ejemplo de salida del script con un clip de ingles parlamentario: sin borrador 9,35 s, 519 tokens, 525 rondas, 1,00 tokens por ronda; con borrador 4,90 s, 519 tokens, 198 rondas, 2,65 tokens por ronda; ventanas con tokens identicos: 6 de 6.

## Requisitos de hardware

- VRAM estimada para inferencia: el borrador ocupa 95,1 MB en float16; el consumo dominante es el de Breeze-ASR-25, que cabe en una GPU de 8 GB junto con el borrador.
- GPU recomendadas: el autor midio en una NVIDIA GeForce RTX 3060 Ti (8 GB); no se publican mediciones en A100, H100 ni otras GPUs.
- Cabe en GPUs de consumo: si, al menos en la RTX 3060 Ti de 8 GB (medicion del autor); tambien existe version MLX para Apple Silicon.
- Opciones de despliegue: PyTorch con transformers y accelerate (script `example.py`); no es compatible como `assistant_model` de transformers; vLLM no soporta decodificacion especulativa para modelos encoder-decoder como Breeze (a diciembre de 2026); version MLX para Apple Silicon.
- Latencia y throughput: en RTX 3060 Ti, clips de 3 minutos en 4,63-7,46 s con borrador frente a 8,64-11,83 s sin el; el tiempo del encoder de audio es identico en ambos casos.
- Advertencia de batching: con lotes grandes el beneficio baja; en Apple Silicon, reuniones completas mejoran un 18-22% con dos partes y un 8-9% con cuatro. No hay mediciones de batching en GPU.

## Comparativa con modelos similares

No se dispone de datos de otros modelos borrador para Breeze-ASR-25 ni de comparativas publicadas en la informacion proporcionada. La unica alternativa documentada es la version MLX del mismo modelo, con los mismos pesos:

| Modelo | Parametros | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|
| Maxkuo/Breeze-ASR-25-draft | 47,5 M | PyTorch (GPU) | CC BY-SA 4.0 | Hugging Face, 0 descargas, 0 likes |
| Maxkuo/Breeze-ASR-25-draft-mlx | 47,5 M (mismos pesos) | MLX (Apple Silicon) | CC BY-SA 4.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo ASR: no puede transcribir por si solo y solo funciona con Breeze-ASR-25.
- No es un `assistant_model` directo para transformers; vLLM no soporta decodificacion especulativa para modelos encoder-decoder como Breeze a diciembre de 2026.
- El texto puede diferir ligeramente: 23 de 24 ventanas dieron tokens identicos con y sin borrador; una ventana del primer clip difirio en un token, porque leer varios tokens a la vez redondea de forma distinta en float16.
- El beneficio se reduce con batching: verificar tokens extra cuesta mas cuando se decodifican varias ventanas a la vez.
- El ejemplo incluido es minimo: ventanas fijas de 30 segundos, decodificacion voraz, sin timestamps y una ventana cada vez; no es un pipeline completo de transcripcion.
- Los resultados de Common Voice, Earnings-22, VoxPopuli, YODAS y ASCEND provienen de una sola grabacion retenida por corpus (maximo 40 ventanas), por lo que son aproximados.
- Solo se documentan chino e ingles; no hay datos de otros idiomas.
- Licencia CC BY-SA 4.0: obliga a compartir bajo la misma licencia y a dar atribucion; revisar implicaciones para uso comercial derivado. El modelo base Breeze-ASR-25 incluye una licencia Apache 2.0 adicional en el repositorio.
- El modelo tiene 0 descargas y 0 likes, y se creo en diciembre de 2026: no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Breeze-ASR-25-draft
- Modelo base: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- Version MLX: https://huggingface.co/Maxkuo/Breeze-ASR-25-draft-mlx
- AISHELL-4: https://www.openslr.org/111/
- YODAS: referencia en la model card, URL no disponible en la informacion proporcionada
