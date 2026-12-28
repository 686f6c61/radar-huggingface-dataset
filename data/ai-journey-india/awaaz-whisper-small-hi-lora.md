# ai-journey-india/awaaz-whisper-small-hi-lora

## Resumen

Awaaz-whisper-small-hi-lora es un adaptador LoRA de 14 MB (3,5 millones de parametros entrenables) que se acopla sobre openai/whisper-small (242 millones de parametros) para ensenar al modelo a transcribir voz en hindi en escritura devanagari con puntuacion. Lo desarrollan Raj Patil y Bhavesh Patil dentro del proyecto ai-journey, y se publica bajo licencia Apache 2.0 con el identificador ai-journey-india/awaaz-whisper-small-hi-lora.

El modelo resuelve un problema concreto: Whisper small sin ajustar apenas produce hindi legible, con tasas de error de palabras (WER) de 0,806 y una tendencia fuerte a generar texto en alfabeto latin o entrar en bucles. Con este adaptador, el WER en el split de test de FLEURS hindi baja a 0,261 y el error a nivel de caracter (CER) a 0,092. Es relevante ahora porque demuestra que un ajuste de bajo rango entrenado en una GPU de portatil de 4 GB (RTX 3050 Ti) en 27 minutos puede llevar un ASR multilingue pequeno a un uso practico para borradores de transcripcion en hindi.

La arquitectura subyacente es el encoder-decoder transformer de Whisper small (12 capas en encoder y 12 en decoder), con ventana de audio de hasta 30 segundos a 16 kHz mono. El adaptador aplica LoRA de rango 32 y alpha 64 sobre las matrices de query y value de cada capa de atencion. La entrada es audio de 16 kHz y la salida es texto hindi en devanagari con puntuacion; no es un modelo de traduccion fiable ni cubre otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (encoder-decoder transformer, 12 capas cada uno) con adaptador LoRA (rango 32, alpha 64) en matrices query y value de todas las capas de atencion |
| Parametros totales | 242 millones (Whisper small base) + 3,5 millones entrenables del adaptador LoRA (1,4% del total) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No aplica en el sentido de LLM: ventana de audio de hasta 30 segundos, 16 kHz, un canal |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; se hereda la cuantizacion que se aplique al modelo base Whisper small) |
| Idiomas soportados | Hindi (hi, devanagari); la traduccion a ingles existe pero degradada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 14 MB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre openai/whisper-small. Whisper small consta de un encoder que procesa espectrogramas de audio y un decoder autorregresivo que produce tokens de texto, con 12 capas en cada bloque. El adaptador LoRA, de rango 32 y alpha 64, se inserta junto a las matrices de query y value de todas las capas de atencion, sumando 3,5 millones de parametros entrenables sobre los 242 millones del modelo base. La entrada acepta hasta 30 segundos de voz a 16 kHz en mono y la salida es hindi en devanagari con puntuacion, aprendido a partir de las transcripciones con puntuacion (`raw_transcription`).

El entrenamiento se realizo con el subconjunto hindi (hi_in) de FLEURS de Google (Conneau y otros, 2022; arXiv:2205.12446; CC BY 4.0), compuesto por frases de Wikipedia leidas en voz alta: 2.115 clips (6,7 horas) de entrenamiento (excluyendo 5 clips de mas de 30 segundos), 239 de validacion y 418 de test. El entrenamiento se ejecuto en una unica GPU de portatil RTX 3050 Ti de 4 GB, en fp16 con gradient checkpointing y un pico de 2,2 GB de memoria, usando AdamW con tasa de aprendizaje 1e-3 (50 pasos de calentamiento y luego coseno), lotes de 8 con un paso cada dos lotes y SpecAugment. Se entrenaron cuatro epocas en 27 minutos y se conservo la tercera epoca por tener el menor WER en validacion. No se menciona RLHF ni DPO (no es un modelo de generacion de texto general).

## Capacidades

- Reconocimiento automatico de voz en hindi: transcribe hasta 30 segundos de audio a 16 kHz en mono a texto devanagari con puntuacion.
- Transcripcion de lectura en voz alta en entornos tranquilos, con tasas de error bajas frente al modelo base (WER 0,261 y CER 0,092).
- Manejo de nombres, palabras en ingles dentro del hindi y numeros (aunque con precisiones limitadas, entre 37% y 53% exactos).
- Traduccion a ingles mediante `task="translate"`, aunque con calidad degradada y bucles en 3 de cada 100 clips.
- Uso como adaptador PEFT cargable sobre openai/whisper-small sin modificar el modelo base, o como parte del modelo fusionado ai-journey-india/awaaz-whisper-small-hi.
- No soporta tool calling, agentes, vision, audio en tiempo real ni razonamiento multietapa; es un modelo exclusivamente de ASR.

## Casos de uso

- Borradores de subtitulos en hindi: transcribir videos del idioma con un paso automatizado que genere un borrador y luego correccion humana, dado que el WER de 0,261 obliga a revision antes de publicar.
- Actas y notas de reunion en hindi: procesar grabaciones cortas de discursos o clases en salas tranquilas, dividiendo el audio en segmentos de hasta 30 segundos y corrigiendo manualmente nombres y numeros.
- Prototipado y educacion en fine-tuning de ASR: sirve como ejemplo reproducible de ajuste LoRA sobre Whisper con hardware de consumo (GPU de 4 GB), util para cursos y experimentos.
- Integracion en pipelines de transcripcion de lectura: convertir audios de lectura de articulos o Wikipedia a texto hindi para alimentar buscadores o archivos documentales.
- Accesibilidad en aplicaciones de voz: transcripcion de dictados en hindi en aplicaciones donde el usuario revisa el texto antes de enviar.
- Evaluacion comparativa de modelos ASR: usar el adaptador junto al modelo fusionado como referencia en experimentos con el normalizador hindi del proyecto, util para benchmarking propio.
- Transcripcion de Hinglish con cautela: admite mezcla de hindi e ingles aunque la salida sera en devanagari y con faltas frecuentes, util solo como apoyo para revision manual.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card, evaluados sobre 418 clips del split de test de FLEURS hindi (`hi_in`) con decodificacion greedy y normalizador propio del proyecto:

| Modelo | WER | CER |
|---|---|---|
| Whisper tiny | 1,885 (IC 95%: 1,610-2,195) | 1,672 |
| Whisper base | 1,572 (IC 95%: 1,376-1,755) | 1,409 |
| Whisper small (sin adaptador) | 0,806 (IC 95%: 0,718-0,898) | 0,471 |
| Este modelo (awaaz-whisper-small-hi-lora) | 0,261 (IC 95%: 0,249-0,274) | 0,092 |

Precision por tipo de palabra (porcentaje escrito exactamente correcto):

| Categoria | Palabras | Antes | Este modelo |
|---|---|---|---|
| Nombres | 198 | 19% | 37% |
| Palabras en ingles dentro del hindi | 250 | 16% | 40% |
| Numeros | 99 | 12% | 53% |
| Resto de palabras | 9.768 | 48% | 78% |

Robustez frente a ruido (70 clips): WER 0,23 sin ruido, 0,31 con 10 dB de ruido y 0,55 con 0 dB (ruido comparable a la voz). En una GPU de portatil necesita 0,14 segundos por cada segundo de audio. El autor advierte de que estos numeros no deben compararse con otros papers porque el normalizador de Whisper separa palabras hindi en cada signo de vocal, mientras que el del proyecto las conserva.

## Requisitos de hardware

- VRAM para inferencia: el adaptador pesa 14 MB; el modelo base Whisper small (242 millones de parametros) ocupa unos 1-2 GB en fp16, mas memoria de activaciones segun la longitud del audio (hasta 30 segundos).
- Entrenamiento: el autor lo realizo en una RTX 3050 Ti de 4 GB con fp16 y gradient checkpointing, con un pico de 2,2 GB de VRAM.
- GPU recomendadas: cualquier GPU con 2 GB o mas para inferencia (RTX 3050 y superiores); para lotes y paralelismo, A10, A100 o H100, aunque el tamano del modelo no lo justifica.
- Cabe en GPU de consumo: si, desde GPU de portatil de 4 GB.
- Opciones de despliegue: la libreria oficial es PEFT (con Transformers), cargando el adaptador sobre openai/whisper-small o usando la version fusionada. No se proporcionan recetas especificas para vLLM, llama.cpp, Ollama ni TGI en la documentacion disponible; para esos entornos habria que exportar el modelo fusionado a GGUF u otro formato.
- Latencia y throughput: 0,14 segundos de computo por cada segundo de audio en una GPU de portatil, en inferencia con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | WER (FLEURS hi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| awaaz-whisper-small-hi-lora | 3,5 M entrenables sobre 242 M | 30 s, 16 kHz mono | 0,261 (CER 0,092) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| whisper-small (sin ajustar) | 242 M | 30 s, 16 kHz mono | 0,806 (CER 0,471) | MIT (modelo original) | Hugging Face |
| whisper-base | ~74 M | 30 s, 16 kHz mono | 1,572 (CER 1,409) | MIT | Hugging Face |
| whisper-tiny | ~39 M | 30 s, 16 kHz mono | 1,885 (CER 1,672) | MIT | Hugging Face |

Los valores de WER y CER de whisper tiny, base y small provienen de la misma evaluacion del autor con su normalizador hindi, por lo que son comparables entre si. No hay datos disponibles de otros modelos ASR hindi (por ejemplo, modelos de AI4Bharat) en la informacion proporcionada; no se pueden comparar sin esos resultados.

## Limitaciones y advertencias

- Solo se ha probado con lectura en voz alta en entornos silenciosos; no hay evaluacion con habla cotidiana, grabaciones telefonicas, dialectos ni voces ancianas.
- Tasa de error elevada: se calcula que aproximadamente una de cada cuatro palabras falla en hindi leido en voz alta, y los errores mas frecuentes son de un signo (por ejemplo, हैं frente a है). Nombres y numeros tienen precisiones bajas (37% y 53%).
- Riesgo de alucinacion: cuando no entiende el audio produce igualmente frases que parecen oraciones, lo que puede generar contenido que nadie dijo.
- Datos de entrenamiento escasos (6,7 horas) y centrados en temas enciclopedicos; palabras de granja o del hogar son raras.
- Hinglish: la mezcla de hindi e ingles se devuelve en devanagari y con faltas frequentemente.
- Traduccion al ingles: `task="translate"` funciona de forma degradada y se queda en bucles en 3 de cada 100 clips.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y aviso correspondientes, pero el modelo base Whisper small tiene su propia licencia MIT; hay que cumplir ambas.
- Advertencias de produccion: no apto para uso medico, legal o de emergencias, ni para subtitulos que nadie revise, ni para grabacion sin consentimiento, ni para identificar al hablante.
- No se especifican cuantizaciones ni formatos alternativos para despliegue en entornos no PEFT; habria que fusionar el adaptador y convertirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-journey-india/awaaz-whisper-small-hi-lora
- Modelo fusionado (sin PEFT): https://huggingface.co/ai-journey-india/awaaz-whisper-small-hi
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio del proyecto Awaaz: https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/07-awaaz
- Notebook de evaluacion: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/07-awaaz/notebooks/03_evaluation.ipynb
- Normalizador hindi: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/07-awaaz/src/normalize_hi.py
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Paper FLEURS: https://arxiv.org/abs/2205.12446
