# Hamzakhan27/duolect-hinglish-turbo-ct2

## Resumen

Duolect Hinglish Turbo CT2 es la version en formato CTranslate2 float16 de un ajuste fino de Whisper large-v3-turbo especializado en reconocimiento de voz con cambio de codigo hindi-ingles (Hinglish), es decir, habla en la que un mismo hablante alterna palabras en hindi y en ingles dentro de la misma frase. Lo desarrolla el usuario Hamzakhan27 y esta pensado para transcribir conversaciones reales de hablantes indios sin traducir, manteniendo las palabras hindi en escritura devanagari y las inglesas mayoritariamente en alfabeto latino dentro de una misma transcripcion.

El modelo parte de openai/whisper-large-v3-turbo (809 millones de parametros) y se distribuye como pesos CTranslate2 float16 de 1,6 GB, optimizados para faster-whisper. Su relevancia radica en que el Whisper turbo sin ajustar obtiene un WER de 31,96 en el conjunto ciego de MUCS 2021, mientras que esta version baja a 13,81, superando al mejor sistema publicado en el reto MUCS 2021 (16,43). Es por tanto una opcion practica para transcripcion de audio code-switched hindi-ingles en produccion con latencia reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 809 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; el autor recomienda trocear en segmentos de 15 s o menos) |
| Tipos de cuantizacion | float16 en CTranslate2; el autor menciona int8_float16 para GPU e int8 para CPU en faster-whisper |
| Idiomas soportados | hindi (hi) e ingles (en), con cambio de codigo entre ambos |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | CTranslate2 (float16); existe variante en safetensors fp16 para transformers en el repo Hamzakhan27/duolect-hinglish-turbo |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de openai/whisper-large-v3-turbo, un transformer encoder-decoder con 809 millones de parametros disenado para reconocimiento automatico del habla. La version de este repositorio se ha convertido a CTranslate2 en precision float16 para su uso con faster-whisper, lo que reduce el consumo de memoria y acelera la inferencia respecto a la version en transformers.

La model card no detalla el numero de tokens de audio utilizados en el ajuste fino, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documenta que el modelo se evalua sobre el conjunto ciego de MUCS 2021, IndicVoices Hindi y HiACC, y que en IndicVoices los hablantes de test no aparecen en entrenamiento. El autor indica que el modelo es 1,76 veces mas rapido que un modelo del doble de tamano con precision equivalente en habla casual, y recomienda anadir 0,2 s de silencio inicial al audio y fijar siempre `language="hi"` para evitar traducciones o transliteraciones no deseadas.

## Capacidades

- Transcripcion de voz con cambio de codigo hindi-ingles (Hinglish) en una sola pasada, sin traducir.
- Salida mixta: palabras hindi en devanagari y palabras inglesas mayoritariamente en alfabeto latino.
- Reconocimiento de habla leida y espontanea, con acentos variables (evaluado en HiACC con 44 hablantes).
- Procesamiento por lotes de audio largo mediante BatchedInferencePipeline de faster-whisper, con filtro VAD y troceado en segmentos de 15 s.
- Ejecucion en GPU (compute_type int8_float16 o float16) y en CPU (int8).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente ASR.
- No dispone de modo thinking ni capacidades de vision o audio generativo.

## Casos de uso

- Transcripcion de reuniones y llamadas de equipos indios: el modelo mantiene en una misma transcripcion las palabras hindi y las inglesas, lo que permite generar actas fieles sin post-edicion manual de traduccion.
- Subtitulado de contenido audiovisual para plataformas indias: con faster-whisper y BatchedInferencePipeline se pueden procesar horas de video troceando en segmentos de 15 s con VAD, obteniendo marcas de tiempo por segmento.
- Atencion al cliente en centros de llamadas: al fijar `language="hi"` y beam_size=5 se obtienen transcripciones estables de conversaciones multi-turno, utiles para analitica de calidad y busqueda en grabaciones.
- Generacion de datos de entrenamiento para modelos de lenguaje en hindi-ingles: las transcripciones con mezcla de escrituras sirven como corpus supervisado para ajustar modelos de texto code-switched.
- Accesibilidad y documentacion de clases o tutoriales: el conjunto ciego de MUCS 2021 esta compuesto mayoritariamente por clases de Spoken Tutorial, escenario donde el modelo obtiene 13,81 WER, por lo que es adecuado para transcribir material educativo.
- Investigacion en reconocimiento de habla code-switched: el modelo sirve como linea base fuerte (13,81 WER frente a 25,53 del baseline del reto) para comparar nuevos metodos en hindi-ingles.
- Sistemas de dictado para hablantes bilingues: integrado via faster-whisper en una aplicacion de escritorio, permite dictar frases mezcladas sin cambiar de idioma manualmente.

## Benchmarks y rendimiento

Conjunto ciego de MUCS 2021 (Subtask 2, evaluador oficial, 4.026 clips):

| Modelo | WER | T-WER |
|---|---|---|
| Duolect (todos los clips) | 13,81 | 13,14 |
| Mejor participante del reto 2021 (JHU-CLSP / GoVivace) | 16,43 | 15,51 |
| Baseline del reto | 25,53 | 23,80 |

Mismos 1.000 clips ciegos (uno de cada cuatro) para todos los modelos:

| Modelo | Tamano | WER | T-WER |
|---|---|---|---|
| Duolect | 809M | 13,85 | 13,27 |
| Trelis/whisper-hinglish-preview | 1,55B (large-v3) | 14,04 | 13,90 |
| DKube-asr-hinglish-v1-0.8B | 809M | 22,63 | 20,99 |
| Srota (Qwen3-ASR 0.6B Hinglish) | 0,6B | 24,91 | 23,48 |
| Whisper large-v3-turbo sin ajustar | 809M | 31,96 | 26,48 |

Habla conversacional casual (IndicVoices Hindi, 450 clips, 256 hablantes):

| Modelo | WER | WER ignorando escritura |
|---|---|---|
| Duolect | 19,6 | 18,7 |
| Trelis (large-v3) | 19,8 | 17,3 |
| Srota | 44,8 | 41,2 |
| DKube | 49,5 | 45,3 |
| Whisper large-v3-turbo sin ajustar | 46,9 | 40,7 |

HiACC (hindi-ingles con acento, 800 clips, 44 hablantes):

| Modelo | WER | WER ignorando escritura |
|---|---|---|
| Trelis (large-v3) | 12,0 | 10,8 |
| Duolect | 17,6 | 15,8 |
| DKube | 24,4 | 22,4 |
| Whisper large-v3-turbo sin ajustar | 32,1 | 28,4 |

El autor senala que la ventaja sobre Trelis en MUCS es pequena pero estadisticamente significativa (0,86 WER, intervalo de confianza al 95 % de 0,06 a 1,70), que en IndicVoices ambos modelos estan empatados en WER, y que en HiACC Trelis es claramente superior.

## Requisitos de hardware

- VRAM estimada: con CTranslate2 float16 el repo ocupa 1,6 GB, por lo que la inferencia requiere aproximadamente 2-3 GB de VRAM en GPU; con int8_float16 baja de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, incluidas RTX 3050, RTX 3060, RTX 4060 y superiores; en centros de datos, A100, H100 o L4 para procesamiento por lotes de alto volumen.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas.
- Opciones de despliegue: faster-whisper con CTranslate2 (recomendado por el autor), BatchedInferencePipeline para audio largo con VAD; la variante en safetensors se puede usar con transformers pipeline.
- Latencia y throughput: el autor afirma que es 1,76 veces mas rapido que un modelo del doble de tamano en habla casual; no se publican cifras absolutas de latencia ni de throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | WER MUCS (1.000 clips) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duolect Hinglish Turbo CT2 | 809M | Whisper large-v3-turbo ajustado | 13,85 | cc-by-sa-4.0 | Hugging Face (CTranslate2 y safetensors) |
| Trelis/whisper-hinglish-preview | 1,55B | Whisper large-v3 ajustado | 14,04 | no disponible en la informacion | Hugging Face |
| DKube-asr-hinglish-v1-0.8B | 809M | Whisper ajustado | 22,63 | no disponible en la informacion | Hugging Face |
| Srota (Qwen3-ASR 0.6B Hinglish) | 0,6B | Qwen3-ASR ajustado | 24,91 | no disponible en la informacion | Hugging Face |
| Whisper large-v3-turbo sin ajustar | 809M | Whisper original | 31,96 | MIT (Whisper original) | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion y de traduccion: si no se fija `language="hi"`, las frases con mucho ingles pueden traducirse o escribirse integramente en alfabeto latino.
- Sensibilidad al script: Trelis obtiene mejor WER ignorando escritura en IndicVoices e HiACC, lo que indica que Duolect elige la escritura correcta con algo menos de precision en habla casual y con acento.
- Rendimiento inferior a Trelis en HiACC (17,6 frente a 12,0 WER), por lo que no es la mejor opcion para habla hindi-ingles muy acentuada.
- Licencia cc-by-sa-4.0: permite uso comercial pero obliga a compartir obras derivadas bajo la misma licencia y a dar atribucion; conviene revisar implicaciones si se integra en productos propietarios.
- El modelo solo cubre hindi e ingles; no esta entrenado para otras lenguas indias ni para espanol.
- Requiere trocear audio en segmentos de 15 s o menos con VAD para obtener buen rendimiento en grabaciones largas.
- No se documentan sesgos especificos, pero al derivar de Whisper hereda los sesgos conocidos del modelo base en cuanto a acentos, genero y dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Repositorio CTranslate2: https://huggingface.co/Hamzakhan27/duolect-hinglish-turbo-ct2
- Repositorio en transformers (safetensors fp16): https://huggingface.co/Hamzakhan27/duolect-hinglish-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Reto MUCS 2021: https://www.openslr.org/104/
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset HiACC: https://zenodo.org/records/15551669
- Modelo comparable Trelis: https://huggingface.co/Trelis/whisper-hinglish-preview
- Modelo comparable DKube: https://huggingface.co/dkubeio/DKube-asr-hinglish-v1-0.8B
- Modelo comparable Srota: https://huggingface.co/moorlee/qwen3-asr-0.6b-hinglish
