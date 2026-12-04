# akcanca/hulhulu-1-ct2

## Resumen

hulhulu-1-ct2 es la version en formato CTranslate2 del modelo hulhulu-1, un ajuste fino de openai/whisper-large-v3 especializado en transcribir directos (live streams) en turco. Lo desarrolla Mustafa Akcanca y esta pensado para un dominio concreto y dificil: habla rapida e informal con jerga y tacos, musica y sonido de videojuegos por debajo de la voz, y varias personas hablando a la vez. Frente a whisper-large-v3 sin ajustar, reduce la tasa de error de palabras (WER) en estos clips de unos 30,6% a 21,6%, una mejora de 9,0 puntos con un intervalo de confianza del 95% de 5,6 a 12,7.

El modelo mantiene la arquitectura encoder-decoder de Whisper large-v3 (1550 millones de parametros) y conserva su precision en habla leida: en el test set turco de FLEURS obtiene 5,7% de WER frente al 5,5% del modelo base, una diferencia no significativa. Se distribuye en dos repositorios: akcanca/hulhulu-1 para transformers y akcanca/hulhulu-1-ct2 para faster-whisper, ambos de 3,1 GB en media precision.

Es relevante porque demuestra que un ajuste fino dirigido, con unas 610 horas de audio de dominio y sin transcripciones humanas, puede superar de forma clara a los mejores fine-tunes turcos publicos en habla de directos, un escenario que los ASR genericos manejan mal. La licencia es CC BY-SA 4.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1550 millones (whisper-large-v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de hasta 30 s |
| Tipos de cuantizacion | float16 en los pesos distribuidos; CTranslate2 permite otras cuantizaciones en runtime (int8, int8_float16) |
| Idiomas soportados | turco (tr); el modelo base soporta multilingue, pero el ajuste esta orientado a turco |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | CTranslate2 (repositorio ct2); safetensors/transformers en akcanca/hulhulu-1 |

## Arquitectura y entrenamiento

Se parte de openai/whisper-large-v3 y se entrenan todos los pesos en dos pasadas, con learning rate 1e-5 y tamano de lote 14, durante 2,4 horas en una unica GPU de 96 GB. El corpus de audio son aproximadamente 610 horas de clips extraidos de los directos de 65 streamers turcos, cortados en 79.870 ventanas de como maximo 30 segundos. El audio no se publica.

El texto de entrenamiento no usa transcripciones humanas: cada ventana conto con dos borradores automaticos generados por dos reconocedores de voz distintos, y un modelo de lenguaje con capacidad de audio escucho el audio (la model card se interrumpe en este punto, por lo que el procedimiento exacto de seleccion o correccion de etiquetas no esta disponible). La innovacion practica mas destacable esta en el script transcribe.py, que adapta la inferencia al modelo de dos formas: construye ventanas a partir del audio sin detector de voz ni tokens de marca temporal, cortando en el momento mas silencioso de los ultimos 6 segundos, y aplica una regla de silencio que consulta al modelo la probabilidad de terminar en el primer paso antes de decodificar, evitando que se escriba texto sobre silencios o musica.

## Capacidades

- Transcripcion de voz a texto en turco, con especial robustez ante habla rapida, informal, con jerga y tacos.
- Manejo de audio con musica y efectos de sonido de fondo, y de solapamiento de voces.
- Deteccion implicita de silencio: puede devolver una ventana vacia cuando nadie habla (19 de 19 ventanas silenciosas en la version transformers con decodificacion greedy).
- Salida con segmentos y marcas temporales a nivel de palabra mediante la opcion --json de transcribe.py.
- Procesamiento por lotes de archivos de audio o video (cualquier formato que lea ffmpeg) y de carpetas completas.
- Alto rendimiento en grabaciones largas: unas 60 veces mas rapido que el tiempo real en una RTX 3090.
- No dispone de tool calling, razonamiento multi-paso, vision ni modo thinking; es un modelo puramente ASR.

## Casos de uso

- Moderacion y busqueda en directos de gaming: transcribir emisiones en turco para indexar el contenido, detectar palabras prohibidas o generar subtitulos buscables, aprovechando su tolerancia a musica y sonido de juego.
- Generacion de subtitulos para plataformas de streaming: procesar VODs largos con transcribe.py, que rinde a unas 60 veces el tiempo real en una RTX 3090 y produce marcas temporales por palabra.
- Analisis de comunidades de creadores turcos: transcribir cientos de horas de directos de varios canales para estudios de audiencia o extraccion de temas, gracias al procesamiento por lotes de carpetas.
- Clipado automatico: combinar las marcas temporales y el texto para localizar momentos con ciertas palabras o frases y cortar clips.
- Archivado y accesibilidad: convertir el catalogo historico de directos en texto para personas con discapacidad auditiva, con la ventaja de que el modelo no inventa texto sobre silencios.
- Investigacion en ASR de dominio: servir de punto de partida o referencia para experimentos sobre habla espontanea, solapamiento de hablantes y ruido de fondo en turco.
- Transcripcion de habla leida: aunque no es su objetivo, mantiene un WER de 5,7% en FLEURS turco, por lo que puede usarse en dictado o reuniones con audio limpio.

## Benchmarks y rendimiento

Clips de directos transcritos a mano: 65 fragmentos de 30 segundos (32 minutos, 1.549 palabras) de 12 streamers turcos. WER tras normalizacion ortografica neutra para turco hablado; "strict" solo con minusculas y puntuacion.

| Sistema | WER | strict WER |
|---|---|---|
| este modelo, transcribe.py | 21,6% | 24,8% |
| este modelo, llamada simple a faster-whisper | 22,5% | 25,7% |
| turkish-sa-asr/bitig-large-v1.0 (con su detector de voz) | 29,9% | 32,4% |
| whisper-large-v3 (con su detector de voz) | 30,6% | 32,8% |
| whisper-large-v3-turbo (con su detector de voz) | 34,0% | 35,9% |
| RsGoksel/turkspeak-lv3-ITU_Mainframe (con su detector de voz) | 34,6% | 36,6% |

Habla leida (FLEURS, test turco, 743 frases, 2,6 horas, 12.914 palabras; misma llamada simple a faster-whisper con beam 5 y mismo normalizador):

| Sistema | WER |
|---|---|
| este modelo | 5,7% |
| whisper-large-v3 | 5,5% |

La diferencia en FLEURS no es significativa (0,15 puntos; intervalo del 95% de 0,28 a favor de este modelo a 0,58 en contra). En tacos, la referencia contiene 11 y este modelo escribio los 11, frente a 5 de whisper-large-v3, 4 de turkspeak-lv3 y 3 de bitig-large-v1.0.

## Requisitos de hardware

- VRAM estimada: unos 3,1 GB en float16 para los pesos; con CTranslate2 en int8 puede reducirse aproximadamente a la mitad. Hay que sumar memoria para el audio y los lotes.
- GPU recomendadas: RTX 3090 (medicion oficial: unas 60 veces mas rapido que el tiempo real en grabaciones largas), A100 y H100 para mayor throughput; cualquier GPU con al menos 6-8 GB de VRAM deberia poder ejecutar la version float16.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores; en 8 GB es probable con cuantizacion int8.
- Opciones de despliegue: faster-whisper 1.2.1 (recomendado, con transcribe.py), CTranslate2 directamente, y transformers con el repositorio akcanca/hulhulu-1. No se mencionan integraciones con vLLM, Ollama o TGI.
- Latencia y throughput: no se publican cifras de latencia por clip; el unico dato disponible es la relacion de 60x tiempo real en RTX 3090 con transcribe.py.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER en directos | WER FLEURS tr | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hulhulu-1-ct2 | 1550 M | ventanas de 30 s | 21,6% | 5,7% | CC BY-SA 4.0 | HF (ct2 y transformers) |
| whisper-large-v3 | 1550 M | ventanas de 30 s | 30,6% | 5,5% | MIT (modelo base de OpenAI) | HF, ampliamente desplegado |
| bitig-large-v1.0 | no disponible | ventanas de 30 s | 29,9% | no disponible | no disponible | HF |
| whisper-large-v3-turbo | no disponible | ventanas de 30 s | 34,0% | no disponible | MIT (modelo base de OpenAI) | HF |

bitig-large-v1.0 y turkspeak-lv3 figuran entre los mejores fine-tunes turcos de Whisper en el benchmark publico Turkish ASR Benchmark (diciembre de 2026), ambos por encima de whisper-large-v3 en su vista por defecto, pero en habla de directos rinden al nivel del modelo base.

## Limitaciones y advertencias

- El WER absoluto sigue siendo alto (21,6%) por la dificultad del audio: musica, sonido de juego y voces solapadas. No es adecuado para transcripcion de precision en esos entornos sin revision humana.
- Sobre silencio o musica, la llamada simple a faster-whisper puede inventar texto (un credito de subtitulos en 1 de 180 clips de prueba); el script transcribe.py lo evita, pero conviene usarlo como via recomendada.
- La regla de silencio es menos fiable con beam search en la version transformers (12 de 19 ventanas silenciosas frente a 19 de 19 con greedy).
- El pipeline de transformers corta el audio en posiciones fijas, por lo que el texto en grabaciones largas difiere del de transcribe.py, sobre todo cerca de musica.
- Esta ajustado exclusivamente para turco; su comportamiento en otros idiomas no esta documentado.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse con directos de gaming puede reproducir jerga, tacos y expresiones coloquiales; la model card no detalla analisis de sesgo.
- Riesgo de alucinacion en pasajes con ruido fuerte o voces ininteligibles; el entrenamiento sin transcripciones humanas (etiquetas generadas por dos ASR y filtradas por un modelo de audio) puede propagar errores sistematicos.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- El audio de entrenamiento no se publica, lo que limita la reproducibilidad del ajuste.

## Enlaces

- Modelo en Hugging Face (CTranslate2): https://huggingface.co/akcanca/hulhulu-1-ct2
- Modelo en Hugging Face (transformers): https://huggingface.co/akcanca/hulhulu-1
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- bitig-large-v1.0: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0
- turkspeak-lv3-ITU_Mainframe: https://huggingface.co/RsGoksel/turkspeak-lv3-ITU_Mainframe
- Turkish ASR Benchmark: no disponible (no se proporciona URL en la informacion)
