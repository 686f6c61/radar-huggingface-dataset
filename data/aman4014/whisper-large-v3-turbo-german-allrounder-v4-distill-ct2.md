# aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill-ct2

## Resumen

Whisper Large v3 Turbo (German) All-Rounder v4-distill es una adaptacion del modelo de reconocimiento automatico del habla Whisper Large v3 Turbo, desarrollada por el usuario aman4014 a partir del checkpoint primeline/whisper-large-v3-turbo-german. Se trata de un fine-tune multitarea que cubre cuatro tareas: transcripcion de aleman, transcripcion de ingles, traduccion de aleman a ingles y traduccion de ingles a aleman. Esta version concreta es una conversion a CTranslate2 con cuantizacion int8_float16, pensada para su uso con faster-whisper.

El modelo resuelve el problema de disponer de un unico checkpoint capaz de alternar entre cuatro tareas de voz con un solo conjunto de pesos, algo que Whisper original no ofrece de forma nativa (no existe el par ingles a aleman). Para ello se anade un token personalizado, en_to_de, con id 51866, que activa la traduccion inversa. La destilacion se realiza a partir de etiquetas generadas por Voxtral-Small-24B-2507, un modelo mayor, lo que permite aproximar su calidad con un coste de inferencia mucho menor.

La relevancia practica esta en el rendimiento: segun la model card, alcanza 62,99 veces tiempo real en una unica NVIDIA A30, con un WER de 8,13 en aleman y 9,25 en ingles sobre FLEURS, y BLEU de 30,99 en aleman-ingles y 27,01 en ingles-aleman. El repositorio ocupa 0,8 GB, la licencia es MIT y los idiomas declarados son aleman e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3 Turbo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por segmento (estandar Whisper); max_new_tokens configurado a 444 |
| Tipos de cuantizacion | int8_float16 (pesos int8, computo float16) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin, config.json, vocabulary.json) |
| Vocabulario | 51.867 tokens |
| Tamano del repositorio | 0,8 GB |
| Modelo base | primeline/whisper-large-v3-turbo-german |
| Tareas | DE ASR, EN ASR, DE→EN, EN→DE (token en_to_de, id 51866) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura estandar de Whisper Large v3 Turbo: un encoder que procesa espectrogramas Mel de 30 segundos y un decoder autorregresivo que genera tokens de texto condicionados por tokens de tarea. La innovacion respecto al checkpoint base es la incorporacion del token en_to_de, que no existe en el vocabulario original de Whisper, y el entrenamiento multitarea con prompts especificos para cada direccion.

El entrenamiento se realizo en dos fases. En la fase 1 se congelo el encoder y se entreno solo el decoder durante 15.000 pasos con learning rate 5e-5. En la fase 2 se entreno el modelo completo durante 80.000 pasos con learning rate 1e-5, seleccionando el checkpoint-65000 como mejor. Se uso batch efectivo de 32 sobre 4 GPU A30, precision bf16, schedule coseno, AdamW, label smoothing 0,1 y SpecAugment. El muestreo de tareas fue 40% DE→EN, 40% EN→DE, 10% DE ASR y 10% EN ASR. Los objetivos de entrenamiento proceden del dataset translated-german-english-asr-distill, con un 93,5% de etiquetas generadas por el profesor Voxtral-Small-24B-2507 y el resto de reserva. El modelo se entreno exclusivamente con el token notimestamps y sin startofprev, por lo que la decodificacion debe forzar without_timestamps=True y condition_on_previous_text=False.

## Capacidades

- Transcripcion de voz en aleman a texto aleman (tarea transcribe con language=de).
- Transcripcion de voz en ingles a texto ingles (tarea transcribe con language=en).
- Traduccion de voz en aleman a texto en ingles (tarea translate con language=de).
- Traduccion de voz en ingles a texto en aleman mediante el token personalizado en_to_de (id 51866).
- Procesamiento de audio en ventanas de 30 segundos con decodificacion por beam search (beam_size configurable, recomendado 5).
- Generacion sin marcas de tiempo (entrenado solo con notimestamps).
- Inferencia acelerada mediante CTranslate2 y faster-whisper con cuantizacion int8_float16.
- No soporta tool calling, function calling, agentes, vision ni audio mas alla de la transcripcion.
- Capacidad multilingue limitada a aleman e ingles, sin soporte declarado para otros idiomas.

## Casos de uso

- Transcripcion de reuniones y entrevistas en aleman: el modelo procesa audio de 30 segundos por segmento y puede encadenarse para grabaciones largas, con un WER de 8,13 sobre FLEURS que lo hace adecuado para actas y resumenes posteriores.
- Subtitulado de contenido audiovisual aleman a ingles: la tarea DE→EN con BLEU 30,99 permite generar subtitulos en ingles a partir de video en aleman, integrable en pipelines de postproduccion.
- Localizacion de contenido ingles a aleman: el token en_to_de habilita la traduccion inversa, util para doblaje o subtitulado de material original en ingles destinado al mercado germanoparlante.
- Atencion al cliente por voz en centros de habla alemana: la transcripcion en tiempo real con 62,99x tiempo real en una A30 permite procesar llamadas en streaming con baja latencia y derivar a texto para analisis.
- Generacion de actas y busqueda semantica sobre archivos de audio: al transcribir en aleman o ingles, el texto resultante puede indexarse en motores de busqueda o sistemas RAG para recuperacion posterior.
- Investigacion en ASR y destilacion: el modelo sirve como referencia para estudiar el efecto de la destilacion secuencial desde Voxtral-Small-24B sobre un Whisper Turbo, con metricas publicadas de WER, BLEU, chrF y COMET.
- Despliegue en entornos con GPU de gama media: la cuantizacion int8_float16 y el tamano de 0,8 GB permiten ejecutarlo en GPUs con compute capability 7.0 o superior, incluyendo tarjetas consumer, para prototipos y demos.

## Benchmarks y rendimiento

Resultados sobre FLEURS test (347 IDs compartidos, beam 5, max length 448):

| Tarea | v3 bf16 | v3 CT2 int8_float16 | distill_full bf16 | distill_full CT2 int8_float16 |
|---|---:|---:|---:|---:|
| DE ASR WER (menor es mejor) | 7,12 | 7,57 | 7,02 | 8,13 |
| EN ASR WER (menor es mejor) | 9,33 | 9,41 | 9,23 | 9,25 |
| DE→EN BLEU / chrF / COMET | 31,39 / 60,5 / 83,9 | 31,17 / 60,5 / 83,63 | 30,89 / 59,8 / no disponible | 30,99 / 59,9 / 83,39 |
| EN→DE BLEU / chrF / COMET | 26,50 / 57,7 / 78,0 | 26,86 / 57,7 / 77,56 | 27,24 / 58,3 / no disponible | 27,01 / 58,2 / 78,26 |

Rendimiento de inferencia en 1x NVIDIA A30 (35.318 s de audio total en 3.006 decodificaciones):

| Modelo | Tiempo total | Factor tiempo real |
|---|---:|---:|
| v3_ct2 | 557,3 s | 63,37x |
| distill_full_ct2 | 560,7 s | 62,99x |

Tasas de coincidencia exacta frente a predicciones bf16 del modelo distill_full_ct2: DE ASR 81,8% (705/862), EN ASR 71,6% (459/641), DE→EN 66,2% (571/862), EN→DE 49,9% (320/641).

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 0,8 GB en int8_float16; la inferencia requiere aproximadamente 1-2 GB de VRAM para el modelo, mas memoria para buffers de audio y beam search.
- GPU recomendadas: NVIDIA A30 (usada en la evaluacion), A100, H100 para produccion a gran escala; RTX 4090, RTX 3090 y otras GPUs con compute capability 7.0 o superior para desarrollo.
- Cabe en GPU consumer: si, siempre que soporten compute capability 7.0 o superior (Volta en adelante) para int8_float16; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes.
- Opciones de despliegue: faster-whisper (recomendado), CTranslate2 directamente; tambien puede cargarse via el ecosistema Whisper si se dispone de los ficheros Transformers originales.
- Throughput: 62,99x tiempo real en una A30 con int8_float16, es decir, aproximadamente 63 segundos de audio procesados por segundo de computo.
- Latencia: no se publican cifras de latencia por segmento; el throughput agregado indica procesamiento muy por encima del tiempo real en hardware de datacenter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | WER DE (FLEURS) |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-german-allrounder-v4-distill-ct2 | no disponible (Turbo) | 30 s/segmento | de, en | MIT | 8,13 |
| primeline/whisper-large-v3-turbo-german (base) | no disponible (Turbo) | 30 s/segmento | de | no disponible | no disponible |
| openai/whisper-large-v3-turbo | 809 M (aprox.) | 30 s/segmento | multilingue | MIT | no disponible en esta ficha |
| Voxtral-Small-24B-2507 (profesor) | 24 B | no disponible | multilingue | no disponible | no disponible |

La comparativa directa con Whisper Large v3 Turbo original no puede establecerse con los datos proporcionados, ya que la model card solo reporta metricas frente al checkpoint base primeline y frente a la variante bf16 del mismo fine-tune. El modelo destilado mejora al base en EN→DE (BLEU 27,24 frente a 26,50 en bf16) y en DE ASR (7,02 frente a 7,12), mientras que el base es ligeramente superior en DE→EN (31,39 frente a 30,89). La cuantizacion int8_float16 introduce una degradacion modesta en DE ASR (8,13 frente a 7,02).

## Limitaciones y advertencias

- Solo soporta aleman e ingles; no se declara soporte para otros idiomas y el vocabulario esta ajustado a estas dos lenguas.
- Entrenado exclusivamente sin marcas de tiempo y sin startofprev: forzar timestamps o condicionamiento sobre texto previo produce resultados fuera de distribucion.
- La cuantizacion int8_float16 degrada el WER en aleman de 7,02 a 8,13 respecto a bf16, y la coincidencia exacta con bf16 cae al 49,9% en EN→DE.
- Riesgo de alucinacion en segmentos de silencio o audio de baja calidad, comun en modelos Whisper; no se documentan mitigaciones especificas.
- El token en_to_de es personalizado (id 51866) y requiere parchear faster-whisper anadiendolo a _TASKS; sin ese parche la traduccion EN→DE no funciona.
- El modelo depende de etiquetas generadas por un profesor (Voxtral-Small-24B-2507) en un 93,5%, por lo que hereda sus sesgos y errores de traduccion.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni se documentan evaluaciones fuera de FLEURS.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.
- No dispone de soporte de tool calling, agentes ni vision; es exclusivamente un modelo ASR/traduccion de voz.

## Enlaces

- Hugging Face: https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill-ct2
- Modelo fuente (bf16): https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill
- Modelo base: https://huggingface.co/primeline/whisper-large-v3-turbo-german
- Dataset de destilacion: https://huggingface.co/datasets/aman4014/translated-german-english-asr-distill
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
