# fsn007/bayan-asr

## Resumen

BAYAN (بَيَان) es una capa de decodificacion para el modelo de reconocimiento automatico del habla Cohere Transcribe 2.0 Nano, publicado por el usuario fsn007 en Hugging Face. No anade pesos ni realiza entrenamiento: modifica unicamente la forma en que se buscan y ensamblan las salidas del modelo base congelado. Su objetivo es mejorar la transcripcion de arabe dialectal saudita, un dominio donde los modelos ASR genericos suelen degradarse de forma notable.

La propuesta combina tres tecnicas: busqueda dinamica con beam-2 que colapsa a una sola hipotesis cuando el modelo muestra confianza, re-decodificacion por ventanas deslizantes de 20 segundos con salto de 10 segundos para grabaciones largas, y una guarda de dano que compara la puntuacion de ambas versiones sobre las palabras discrepantes antes de aceptar la ventana. Sobre el conjunto de prueba saudita SADA reduce el WER del modelo Nano del 33,0 % al 28,0 %, lo que situa al modelo pequeno por delante del modelo de 2B con decodificacion estandar (29,7 %).

Es relevante porque demuestra que mejoras de decodificacion sin reentrenamiento pueden cerrar parte de la brecha entre modelos de distinto tamano en dialectos de bajos recursos, con un coste computacional moderado y licencia Apache-2.0 tanto para el codigo como para el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa de decodificacion sobre Cohere Transcribe 2.0 Nano (modelo ASR base congelado, revision `5c711e69`) |
| Parametros totales | No disponible (BAYAN no anade pesos; depende del modelo base Nano) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventanas de audio de 20 s con salto de 10 s en modo completo) |
| Tipos de cuantizacion | No disponible (float32 en CPU, bfloat16 en GPU) |
| Idiomas soportados | Arabe (incluido dialecto saudita) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (capa de codigo Python sobre el modelo base; requiere `torchaudio` y `transformers` fijado a un commit concreto) |

## Arquitectura y entrenamiento

BAYAN no es un modelo entrenado sino un procedimiento de decodificacion en tres etapas aplicado sobre Cohere Transcribe 2.0 Nano congelado. La primera etapa, que se ejecuta en todos los clips, es una busqueda beam-2 dinamica: mantiene dos hipotesis cuando el modelo es incierto y colapsa a una cuando la confianza es alta. La segunda etapa, aplicable solo cuando se dispone de la grabacion completa, re-decodifica la grabacion con ventanas deslizantes de 20 segundos y salto de 10 segundos, de modo que cada segmento se decodifica con el audio circundante; cada palabra se temporiza y se mapea de vuelta a su segmento. La tercera etapa es una guarda de dano: para cada segmento donde las dos versiones difieren, Nano puntua ambas sobre el audio del segmento y la version con ventana sustituye a la version por segmento solo si su puntuacion en las palabras discrepantes no empeora en mas de 0,1.

El umbral de la guarda (0,1) se selecciono sobre un conjunto de desarrollo privado de conversacion saudita y se confirmo en una particion reservada distinta, sin ajustarse sobre ningun conjunto de prueba. El modelo base de 2B usado como referencia esta en la revision `48365bd7`. No hay datos publicados sobre el numero de tokens de entrenamiento ni sobre el dataset del modelo base en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla en arabe (con enfasis en dialecto saudita) e ingles.
- Transcripcion de clips cortos aislados mediante el modo ligero (solo etapa 1).
- Transcripcion de grabaciones largas y conversacionales mediante el modo completo con ventanas deslizantes.
- Temporizacion de palabras (`torchaudio` es obligatorio para que el mapeo de palabras a segmentos funcione).
- Deteccion de actividad de voz basica por energia cuando no se proporcionan segmentos (senalada por el autor como comodidad, no como parte del metodo evaluado).
- Ejecucion en CPU y GPU con seleccion automatica de dispositivo (float32 en CPU, bfloat16 en GPU).
- No dispone de tool calling, capacidades de agente, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de conversaciones telefonicas o de atencion al cliente en arabe saudita: el modo completo re-decodiifica con contexto circundante, lo que reduce errores en audio conversacional largo donde el modo por segmentos pierde coherencia.
- Archivado de reuniones y entrevistas en dialecto arabe: las ventanas de 20 s con salto de 10 s permiten procesar grabaciones extensas manteniendo el contexto entre segmentos y con temporizacion de palabras.
- Subtitulado y generacion de transcripciones con marcas de tiempo: la temporizacion por palabra permite alinear texto y audio en herramientas de post-produccion.
- Procesamiento por lotes en servidores sin GPU: BAYAN funciona en CPU con float32; en un portatil con Intel Core Ultra 7 155H procesa 10 segmentos de SADA (30,6 s de habla) en 4-10 s en modo ligero y 20-25 s en modo completo.
- Evaluacion comparativa de sistemas ASR en arabe: la implementacion reproduce el protocolo del Open Universal Arabic ASR Leaderboard y sirve como referencia reproducible para medir mejoras de decodificacion.
- Integracion en pipelines de transcripcion existentes: al ser una capa de codigo sobre un modelo de Hugging Face, se puede invocar desde Python (`Bayan.transcribe_clip` y `Bayan.transcribe_recording`) sin cambiar el modelo base.
- Transcripcion de audio en ingles con verificacion de no regresion: en los conjuntos ingleses evaluados no hay regresiones significativas y hay mejoras en SPGISpeech y VoxPopuli.

## Benchmarks y rendimiento

Resultados en arabe (WER %, menor es mejor; listas de prueba oficiales y normalizador oficial):

| Sistema | SADA | MASC clean | MASC noisy | Casablanca | Media (4) |
|---|---|---|---|---|---|
| Nano, ajustes de Cohere (ejecucion propia) | 33,01 | 15,85 | 24,82 | 50,69 | 31,09 |
| Nano + BAYAN | 28,02 | 15,91 | 24,50 | 48,48 | 29,23 |
| 2B, decodificacion estandar (ejecucion propia) | 29,70 | 15,11 | 22,81 | 44,33 | 27,99 |
| Nano, publicado por Cohere | 30,61 | 15,61 | 24,35 | 47,53 | 29,53 |
| 2B, publicado por Cohere | 26,89 | 14,98 | 22,75 | 42,42 | 26,76 |

- Ganancia en SADA frente a la decodificacion greedy de Nano con el mismo prompt arabe/limpio que usa BAYAN (36,21 WER): 7020 errores de palabra menos, IC del 95 % [4980, 9230] con bootstrap agrupado por episodio.
- Ganancia en Casablanca: 1688 errores menos, IC del 95 % [724, 2875]. En MASC no hay cambio significativo.
- No se ejecutaron MGB-2 ni Common Voice 18 por no estar disponibles para el autor.
- Brecha de reproduccion: la ejecucion propia de Nano con ajustes de Cohere coincide con las cifras publicadas en MASC dentro de 0,5 puntos, pero es 2,4 puntos peor en SADA y 3,2 puntos peor en Casablanca por razones no identificadas. Las comparaciones dentro de la tabla propia son homogeneas; frente a cifras publicadas arrastran esa brecha.

Resultados en ingles (conjuntos del Open ASR Leaderboard, unas 2000 locuciones por conjunto, muestreo deterministico, ajustes de Cohere y normalizador oficial; todos los clips son cortos y aislados, por lo que BAYAN aqui es solo la etapa 1):

| Sistema | SPGISpeech | VoxPopuli | URGENT24 | GigaSpeech | AMI | Earnings22 | Media |
|---|---|---|---|---|---|---|---|
| Nano | 2,23 | 6,51 | 8,83 | 7,78 | 8,41 | 8,61 | 7,06 |
| Nano + BAYAN | 2,14 | 6,47 | 8,73 | 7,78 | 8,42 | 8,63 | 7,03 |
| 2B | 1,98 | 6,36 | 6,74 | 7,47 | 7,42 | 8,35 | 6,39 |

- Mejoras significativas en SPGISpeech y VoxPopuli; sin cambios en los otros cuatro conjuntos; sin regresiones significativas en ninguno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Nano y del modo (float32 en CPU, bfloat16 en GPU).
- GPU recomendadas: no se especifican modelos concretos; el autor indica que funciona en CPU y GPU con seleccion automatica de dispositivo.
- Cabe en GPU de consumo: no hay datos especificos, pero el modelo base es la variante Nano y el autor reporta ejecucion en portatil con CPU Intel Core Ultra 7 155H.
- Opciones de despliegue: paquete Python `bayan` con interfaz de linea de comandos (`python -m bayan recording.wav --segments segments.json --out result.json` y `python -m bayan clip.wav --light`) y API Python (`Bayan(device="auto")`, `transcribe_clip`, `transcribe_recording`). Requiere `torchaudio` y `transformers` fijado a un commit concreto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU Intel Core Ultra 7 155H, 10 segmentos de SADA (30,6 s de habla): Nano 4-7 s, BAYAN ligero 4-10 s, BAYAN completo 20-25 s, 2B 12-22 s. Los tiempos en portatil variaron hasta 2x entre ejecuciones. El modo completo pasa la mayor parte del tiempo en la re-decodificacion por ventanas. Es necesario cargar el modelo una vez por proceso; la primera llamada paga un coste de calentamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER SADA | WER medio arabe (4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano + BAYAN | No disponible (base Nano) | No disponible | 28,02 | 29,23 | Apache-2.0 | Hugging Face (capa de codigo) |
| Cohere Transcribe 2.0 Nano (ajustes Cohere) | No disponible | No disponible | 33,01 | 31,09 | Apache-2.0 | Hugging Face |
| Cohere Transcribe 2.0 2B (decodificacion estandar) | 2B | No disponible | 29,70 | 27,99 | Apache-2.0 | Hugging Face |

BAYAN no supera al modelo de 2B en la media de los cuatro conjuntos arabes (29,23 frente a 27,99), pero si lo supera en SADA (28,02 frente a 29,70), el conjunto de dialecto saudita que motiva el proyecto. En ingles, el 2B mantiene ventaja en todos los conjuntos (media 6,39 frente a 7,03).

## Limitaciones y advertencias

- BAYAN ayuda sobre todo en grabaciones largas y conversacionales en dialecto; en clips aislados de lectura o difusion las ganancias son pequenas o nulas.
- `torchaudio` es obligatorio: sin el, la temporizacion de palabras falla en silencio y las palabras de las ventanas se asignan a segmentos incorrectos.
- `transformers` esta fijado a un commit concreto usado en la evaluacion, lo que puede complicar la integracion con entornos actualizados.
- Existe una brecha de reproduccion no explicada de 2,4 puntos en SADA y 3,2 en Casablanca frente a las cifras publicadas por Cohere; las comparaciones contra numeros publicados deben interpretarse con cautela.
- El detector de actividad de voz por energia es una comodidad y no forma parte del metodo evaluado; su calidad puede afectar a la segmentacion en produccion.
- El modelo base puede presentar sesgos propios de los datos de entrenamiento en arabe dialectal e ingles; no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion propio de los modelos ASR en audio ruidoso o con solapamiento de hablantes; no se reportan tasas de insercion.
- No se han evaluado MGB-2 ni Common Voice 18, por lo que el comportamiento en esos dominios es desconocido.
- La licencia Apache-2.0 permite uso comercial tanto del codigo como del modelo base, pero conviene verificar las condiciones del modelo base Cohere Transcribe 2.0 Nano en su propia model card.
- El rendimiento en CPU puede variar hasta 2x entre ejecuciones y el modo completo es aproximadamente 5 veces mas lento que el ligero en el hardware de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fsn007/bayan-asr
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
