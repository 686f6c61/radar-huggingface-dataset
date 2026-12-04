# akcanca/hulhulu-1

## Resumen

hulhulu-1 es un ajuste fino de openai/whisper-large-v3 especializado en el reconocimiento automatico del habla (ASR) de directos en turco. Lo desarrolla Mustafa Akcanca (cuenta de Hugging Face akcanca) y resuelve un problema concreto: la transcripcion de habla rapida, informal, con jerga, tacos, musica y sonido de videojuego de fondo, y con varias personas hablando a la vez, tipica de los streams de gaming. Frente a whisper-large-v3 reduce el error por palabra en torno a un 30% relativo (21,6% frente a 30,6%) en clips mecanografiados de este dominio.

El modelo mantiene la arquitectura y el tamano del original: transformer encoder-decoder de aproximadamente 1.543 millones de parametros, con pesos en safetensors de media precision (3,1 GB). Se distribuye en dos repositorios: uno para transformers y otro en formato CTranslate2 para faster-whisper, que incluye un script de transcripcion optimizado para este modelo.

Es relevante ahora porque demuestra que un ajuste fino ligero (2,4 horas en una sola GPU de 96 GB) sobre un modelo abierto puede superar de forma clara a los mejores ajustes turcos publicados en el benchmark publico de ASR turco cuando el dominio es el habla espontanea de directos, un caso de uso muy extendido y mal cubierto por los modelos genericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), ajuste fino completo |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de hasta 30 s (limite nativo de Whisper) |
| Tipos de cuantizacion | float16 en safetensors; CTranslate2 (float16 en el ejemplo de faster-whisper); otras cuantizaciones no documentadas |
| Idiomas soportados | turco (tr); el turco es el idioma por defecto |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (transformers) y CTranslate2 (faster-whisper) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3 y entrena todos los pesos en dos pasadas, con tasa de aprendizaje 1e-5, tamano de lote 14 y un coste total de 2,4 horas en una unica GPU de 96 GB. El corpus de audio son unas 610 horas de clips extraidos de los directos de 65 streamers turcos, cortados en 79.870 ventanas de como maximo 30 segundos; el audio no se publica. No se usaron transcripciones humanas: cada ventana contaba con dos borradores automaticos generados por dos reconocedores distintos, y un modelo de lenguaje con capacidad de audio escuchaba el audio para supervisar o corregir esas etiquetas.

La innovacion practica no esta en la arquitectura, sino en el procedimiento de uso. El script transcribe.py construye ventanas a partir del propio audio, sin detector de voz ni tokens de marca temporal: corta en ventanas de 30 s que terminan en el momento mas silencioso de los ultimos 6 segundos y las decodifica por lotes, igual que se entreno el modelo. Ademas aplica una regla de silencio: antes de decodificar pregunta al modelo la probabilidad de terminar en el primer paso y, si es 0,5 o mayor, deja la ventana vacia, evitando que se inventen creditos de subtitulado sobre silencios o musica. En la copia para transformers el decodificador puede terminar en el primer paso, de modo que con decodificacion greedy las ventanas sin habla salen vacias (19 de 19 en las pruebas del autor).

## Capacidades

- Transcripcion de voz a texto en turco, con especial robustez ante habla rapida, informal y con jerga.
- Manejo de audio dificil: musica y sonido de videojuego bajo la voz, y solapamiento de varias voces.
- Transcripcion de silencios y musica sin generar texto espurio cuando se usa el script recomendado.
- Reproduccion fiel de tacos y lenguaje soez (escribio los 11 del conjunto de referencia, frente a 5 de whisper-large-v3).
- Salida con segmentos y marcas temporales por palabra en modo JSON (--json).
- Entrada de audio o video en cualquier formato que lea ffmpeg, incluidos directorios completos.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio mas alla del ASR.
- Capacidad multilingue limitada al turco como idioma de uso previsto.

## Casos de uso

- Subtitulado de directos de gaming en turco: el modelo esta entrenado exactamente con este tipo de audio, por lo que genera subtitulos utilizables sobre voces superpuestas y musica de fondo, donde whisper-large-v3 falla con frecuencia.
- Moderacion y busqueda de contenido en plataformas de streaming: transcribir emisiones en directo para indexar y buscar por texto, detectar lenguaje soez o generar resumenes posteriores, aprovechando que reproduce fielmente las palabras malsonantes.
- Archivado y documentacion de comunidades de creadores: transcripcion por lotes de carpetas de videos con transcribe.py, que en una RTX 3090 procesa unas 60 veces mas rapido que el tiempo real en grabaciones largas.
- Analisis de audiencia y clipping automatico: las marcas temporales por palabra permiten localizar momentos concretos (gritos, reacciones, frases virales) para generar clips.
- Investigacion en ASR sobre habla espontanea: sirve como referencia de ajuste fino con supervision debil (borradores automaticos mas un modelo de lenguaje con audio) en un dominio poco representado en los corpus publicos.
- Accesibilidad en comunidades de habla turca: generar subtitulos para directos en vivo de creadores pequenos que no pueden costear servicios de transcripcion comerciales.
- Evaluacion comparativa de modelos ASR turcos: el propio autor publica un protocolo de evaluacion con clips mecanografiados y un normalizador ortografico neutral para el turco hablado, reutilizable por otros equipos.

## Benchmarks y rendimiento

Resultados en 65 fragmentos de 30 segundos (32 minutos, 1.549 palabras) de directos de 12 streamers turcos, mecanografiados por un oyente nativo. WER tras un normalizador neutral para el turco hablado; "strict" solo aplica minusculas y puntuacion.

| Sistema | WER | WER strict |
|---|---|---|
| hulhulu-1 con transcribe.py | 21,6% | 24,8% |
| hulhulu-1 con llamada simple a faster-whisper | 22,5% | 25,7% |
| turkish-sa-asr/bitig-large-v1.0 | 29,9% | 32,4% |
| whisper-large-v3 | 30,6% | 32,8% |
| whisper-large-v3-turbo | 34,0% | 35,9% |
| RsGoksel/turkspeak-lv3-ITU_Mainframe | 34,6% | 36,6% |

La diferencia frente a whisper-large-v3 es de 9,0 puntos (intervalo del 95%: 5,6 a 12,7, bootstrap sobre clips). Frente a bitig-large-v1.0 es de 8,3 puntos (intervalo del 95%: 5,4 a 11,3).

Habla leida (FLEURS, conjunto de test en turco, 743 frases, 2,6 horas, 12.914 palabras), misma llamada simple a faster-whisper con beam 5 y mismo normalizador:

| Sistema | WER |
|---|---|
| hulhulu-1 | 5,7% |
| whisper-large-v3 | 5,5% |

La diferencia no es significativa (0,15 puntos; intervalo del 95% desde 0,28 a favor de este modelo hasta 0,58 en contra): el ajuste conserva la precision de Whisper en habla leida. Alrededor de una decima parte de los errores de ambos modelos son formatos numericos ("100" frente a "yuz").

## Requisitos de hardware

- Inferencia en float16: los pesos ocupan unos 3,1 GB, por lo que la VRAM necesaria ronda los 4-6 GB incluyendo activaciones y buffers de decodificacion.
- Cabe en GPU de consumo: cualquier tarjeta con 6 GB o mas (RTX 3060, RTX 4060, RTX 3090, RTX 4090); el autor cita pruebas en una RTX 3090.
- En CPU es posible con CTranslate2, pero sin datos publicados de latencia.
- Despliegue recomendado: faster-whisper 1.2.1 con el script transcribe.py del repositorio akcanca/hulhulu-1-ct2.
- Alternativas: llamada directa a faster-whisper (WhisperModel con device cuda y compute_type float16) o pipeline de transformers con torch_dtype float16 y chunk_length_s=30.
- Rendimiento: aproximadamente 60 veces mas rapido que el tiempo real en una RTX 3090 con transcribe.py sobre grabaciones largas. No hay cifras de throughput en otras GPU.
- El pipeline de transformers corta el audio en posiciones fijas, por lo que en grabaciones largas el texto difiere algo del obtenido con el script, sobre todo en zonas con musica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER en directos (turco) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hulhulu-1 | 1.543 M | ventanas de 30 s | 21,6% | CC BY-SA 4.0 | Hugging Face (transformers y CTranslate2) |
| openai/whisper-large-v3 | 1.543 M | ventanas de 30 s | 30,6% | MIT (modelo original de OpenAI) | Hugging Face |
| turkish-sa-asr/bitig-large-v1.0 | no disponible | ventanas de 30 s | 29,9% | no disponible | Hugging Face |
| RsGoksel/turkspeak-lv3-ITU_Mainframe | no disponible | ventanas de 30 s | 34,6% | no disponible | Hugging Face |

En habla leida los tres modelos turcos se mueven en el mismo orden (5,5-5,7% en FLEURS para hulhulu-1 y whisper-large-v3); la ventaja de hulhulu-1 aparece especificamente en habla espontanea de directos.

## Limitaciones y advertencias

- El modelo solo esta pensado para turco; no se han evaluado otros idiomas y el ajuste puede degradar el rendimiento multilingue del Whisper original.
- El WER absoluto sigue siendo alto (21,6%) porque el audio es dificil; no es adecuado para transcripcion de precision en entornos ruidosos sin revision humana.
- La licencia CC BY-SA 4.0 obliga a atribuir al autor y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos comerciales cerrados.
- El audio de entrenamiento no se publica y las etiquetas se generaron de forma automatica (dos borradores mas un modelo de lenguaje con audio), por lo que puede heredar sesgos y errores sistematicos de esos sistemas.
- Riesgo de alucinacion sobre silencios o musica si se usa una llamada simple a faster-whisper: en 180 clips de unos tres minutos, una llamada simple invento un credito de subtitulado en 1 clip; el script recomendado, en ninguno.
- Con decodificacion beam search en el pipeline de transformers, la regla de silencio es menos fiable (12 de 19 ventanas silenciosas quedaron vacias frente a 19 de 19 con greedy).
- El modelo reproduce tacos y lenguaje soez de forma literal, lo que exige filtrado posterior si el destino es un producto publico.
- No hay datos publicados sobre sesgos demograficos ni sobre el comportamiento con acentos regionales distintos de los 65 streamers del corpus.
- Los clips de evaluacion no se publican, lo que limita la reproducibilidad externa de los resultados.

## Enlaces

- Modelo en Hugging Face (transformers): https://huggingface.co/akcanca/hulhulu-1
- Modelo en Hugging Face (CTranslate2 y transcribe.py): https://huggingface.co/akcanca/hulhulu-1-ct2
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Repositorio de faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Modelo comparado bitig-large-v1.0: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0
- Modelo comparado turkspeak-lv3-ITU_Mainframe: https://huggingface.co/RsGoksel/turkspeak-lv3-ITU_Mainframe
- Conjunto de evaluacion FLEURS: https://huggingface.co/datasets/google/fleurs
