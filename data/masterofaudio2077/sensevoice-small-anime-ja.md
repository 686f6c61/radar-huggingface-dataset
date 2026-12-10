# masterofaudio2077/sensevoice-small-anime-ja

## Resumen

SenseVoiceSmall adapted to anime Japanese es un modelo de reconocimiento automatico del habla (ASR) especializado en japones de anime, obtenido mediante fine-tuning del modelo SenseVoiceSmall de FunAudioLLM. Lo desarrolla el usuario masterofaudio2077 y resuelve un problema concreto: el rendimiento degradado de los sistemas ASR genericos cuando se enfrentan a las particularidades acusticas y lexicas del doblaje de anime japones, especialmente en presencia de musica de fondo o efectos sonoros.

El modelo parte de la arquitectura SenseVoiceSmall, un encoder no autorregresivo con cabeza CTC, y se ha reentrenado exclusivamente con la cabeza CTC sobre 92,28 horas de clips de anime japones extraidos de ANIM-400K, con mezcla de musica MUSAN durante el entrenamiento para mejorar la robustez ante ruido musical. El resultado es una mejora medible del CER (Character Error Rate) tanto en audio limpio como en condiciones con musica superpuesta.

Es relevante para desarrolladores que necesiten transcribir contenido de anime, generar subtitulos automaticos o construir pipelines de procesamiento de audio japones donde los modelos ASR convencionales fallan por el vocabulario especifico, la entonacion exagerada y la presencia constante de bandas sonoras. El modelo se distribuye bajo licencia Apache 2.0 y un tamano de repositorio de 1,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con cabeza CTC (SenseVoiceSmall) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | model.pt, model_final.pt (PyTorch, libreria FunASR) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de FunAudioLLM/SenseVoiceSmall, un sistema ASR no autorregresivo basado en encoder transformer con decodificacion CTC (Connectionist Temporal Classification). En este fine-tuning se ha conservado unicamente la cabeza CTC, descartando otras cabezas del modelo original, y se ha reentrenado sobre audio japones de anime.

El entrenamiento utilizo 92,28 horas de clips de anime japones procedentes de ANIM-400K. Se aplico un filtrado previo: se descartaron los clips cuya transcripcion obtenia un CER superior a 0,8 con el CTC preentrenado, eliminando 14.596 de los 66.722 clips originales. Durante el entrenamiento se mezclo musica del dataset MUSAN en el audio para mejorar la robustez frente a bandas sonoras y ruido musical. El proceso duro 8.000 pasos. Se publican dos checkpoints: `model.pt` (mejor CER medio de validacion sobre condiciones limpias y con musica, en el paso 8.000) y `model_final.pt` (ultimo paso). La carga se realiza como en el modelo original, por ejemplo con `AutoModel(model=<carpeta local>)`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset mas alla de las horas indicadas, ni sobre el uso de RLHF o DPO (no aplicable en un modelo ASR).

## Capacidades

- Reconocimiento automatico del habla en japones, con salida de texto sin puntuacion ni ITN (inverse text normalization) en la evaluacion reportada.
- Transcripcion robusta en presencia de musica de fondo, gracias a la mezcla de MUSAN durante el entrenamiento.
- Especializacion en registro de anime: vocabulario, entonacion y expresiones propias del doblaje japones de animacion.
- Decodificacion CTC greedy a traves de FunASR.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR puro).
- No dispone de capacidades de vision, audio generativo ni modo thinking.
- Multilingue limitado: solo japones.

## Casos de uso

- Generacion de subtitulos para anime: el modelo transcribe el audio de episodios y genera subtitulos en japones con un CER notablemente inferior al de SenseVoiceSmall original (0,175 frente a 0,286 en audio limpio), lo que reduce la correccion manual posterior.
- Transcripcion de contenido con banda sonora: en escenas con musica de fondo a 10 dB, 5 dB o 0 dB, el modelo mantiene un CER de 0,180, 0,189 y 0,209 respectivamente, frente a 0,280, 0,291 y 0,319 del modelo base, lo que lo hace adecuado para material donde la musica es constante.
- Archivado y busqueda de catalogo de anime: transcripcion masiva de episodios para indexar dialogos y permitir busquedas por texto dentro de una plataforma de streaming o archivo.
- Extraccion de dialogos para doblaje y localizacion: obtencion de transcripciones base que los traductores y adaptadores pueden revisar antes de generar guiones localizados.
- Analisis de sentimiento y mineria de dialogos en series: transcripcion previa para pipelines de NLP que analicen tramas, personajes o temas a partir del texto.
- Creacion de datasets de audio etiquetados: uso del modelo para preetiquetar clips de anime y acelerar la anotacion de nuevos corpus de habla japonesa.
- Investigacion en ASR robusto: punto de partida para experimentos de fine-tuning con mezcla de musica y filtrado por CER en otros dominios.

## Benchmarks y rendimiento

Resultados de CER greedy CTC frente a la anotacion del dataset, sobre 4 series no vistas en entrenamiento:

| Condicion | Zero-shot (SenseVoiceSmall) | Este modelo |
|---|---|---|
| Audio limpio | 0,286 | 0,175 |
| Musica reservada a 10 dB | 0,280 | 0,180 |
| Musica a 5 dB | 0,291 | 0,189 |
| Musica a 0 dB | 0,319 | 0,209 |

Ejemplos de transcripcion sobre clips de prueba (CER con puntuacion ignorada):

| Clip | Referencia | SenseVoiceSmall original (CER) | Este modelo (CER) |
|---|---|---|---|
| sample1 | はじめまして。せりなバブルと申します。 | はじめましてスセリーナバーグと申します (0,412) | はめまして。セリナバグと申します。 (0,353) |
| sample2 | 満足が牛乳脈へ干渉したせいで。魔物が引き寄せられているんだ。 | 魔族が牛脈へ干渉したせいで魔物が引き寄せられているんだ (0,107) | 満族が牛脈へ干渉したせいで。魔物が引き寄せられているんだ。 (0,071) |
| sample3 | ずっとそばにいさせてください。 | 二人の様どうかずっとそばにいさせてください (0,500) | どうかずっとそばにいさせてください。 (0,214) |
| sample4 | わがままかもしれないけど。気持ちに嘘はつけないから。 | 幸せになりたいわがままかもしれないけど気持ちに嘘はつけないから (0,292) | わがままかもしれないけど。気持ちに。嘘はつけないから。 (0,000) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 1,9 GB y el modelo base SenseVoiceSmall es de tamano reducido, por lo que es probable que quepa en GPUs consumer, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible.
- Opciones de despliegue: libreria FunASR, cargando con `AutoModel(model=<carpeta local>)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR CTC de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER limpio (japones anime) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (sensevoice-small-anime-ja) | no disponible | no disponible | 0,175 | Apache 2.0 | Hugging Face (15 descargas) |
| FunAudioLLM/SenseVoiceSmall (base) | no disponible | no disponible | 0,286 | Apache 2.0 | Hugging Face |
| Whisper (variantes) | no disponible | no disponible | no disponible | MIT | Hugging Face / OpenAI |

No se dispone de datos de benchmarks de otros modelos ASR japoneses en la informacion proporcionada para establecer una comparativa cuantitativa mas amplia.

## Limitaciones y advertencias

- Especializado exclusivamente en japones; no soporta otros idiomas.
- Entrenado solo con audio de anime, por lo que puede degradarse en habla japonesa espontanea, conversacional o de otros dominios (noticias, podcasts, llamadas).
- El CER sigue siendo relativamente alto en audio limpio (0,175) y en algunas muestras concretas (hasta 0,353), lo que implica que la transcripcion requiere revision humana en produccion.
- La salida CTC greedy no incluye puntuacion ni normalizacion de texto (ITN); la puntuacion observada en los ejemplos proviene del propio modelo y no de un postprocesado.
- Riesgo de alucinacion o sustitucion de palabras en pasajes con solapamiento musical intenso (CER 0,209 a 0 dB).
- Sesgos potenciales derivados del corpus ANIM-400K: vocabulario, personajes y estilos de habla propios del anime, con posible infrarrepresentacion de otros registros.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al anime.
- Modelo con muy pocas descargas (15) y sin likes, lo que sugiere escasa validacion por parte de la comunidad; conviene evaluar con datos propios antes de desplegarlo.
- No se han publicado datos sobre cuantizacion ni sobre el numero de parametros, lo que dificulta estimar requisitos de hardware con precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/sensevoice-small-anime-ja
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Muestras de audio: https://huggingface.co/masterofaudio2077/sensevoice-small-anime-ja/resolve/main/samples/sample1.mp3 (y sample2.mp3, sample3.mp3, sample4.mp3 en la misma ruta)
- Libreria FunASR: no disponible en la informacion proporcionada
- Dataset ANIM-400K: no disponible en la informacion proporcionada
- Dataset MUSAN: no disponible en la informacion proporcionada
