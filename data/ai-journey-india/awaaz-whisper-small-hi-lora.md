# ai-journey-india/awaaz-whisper-small-hi-lora

## Resumen

Awaaz Whisper Small Hindi LoRA es un adaptador PEFT (LoRA) de 14 MB que se monta sobre `openai/whisper-small` (242 millones de parametros) para mejorar el reconocimiento automatico del habla en hindi y emitir la transcripcion en escritura devanagari con puntuacion. Lo desarrollan Raj y Bhavesh Patil dentro del proyecto `ai-journey`, y su proposito declarado es tanto didactico (aprender a ajustar modelos de voz) como practico para borradores de grabaciones cortas en hindi que despues revisa una persona.

El adaptador entrena 3,5 millones de parametros (el 1,4 % del total) con rango 32 y alpha 64 sobre las matrices query y value de las 12 capas de atencion del decodificador, usando el subconjunto hindi (`hi_in`) de FLEURS: 2.115 clips (6,7 horas) para entrenamiento, 239 para seleccion de epoca y 418 para test. La entrada esta limitada a 30 segundos de audio a 16 kHz mono, la misma restriccion que el Whisper original.

Su relevancia radica en que demuestra que con una GPU de portatil de 4 GB (RTX 3050 Ti) y 27 minutos de entrenamiento se puede reducir el WER en hindi de 0,806 a 0,261 y el CER de 0,471 a 0,092 frente a Whisper small sin ajustar, aunque con la advertencia explicita del autor de que aproximadamente una de cada cuatro palabras sigue siendo incorrecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (encoder-decoder transformer, 12 capas cada uno) con adaptador LoRA (r=32, alpha=64) en matrices query y value de cada capa de atencion |
| Parametros totales | 242 millones (modelo base) + 3,5 millones entrenados en el adaptador (1,4 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto textual; entrada de audio de hasta 30 segundos a 16 kHz mono |
| Tipos de cuantizacion | No disponible en la model card (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Whisper) |
| Idiomas soportados | Hindi (`hi`); el modelo base Whisper small es multilingue, pero el adaptador solo se ha entrenado y evaluado en hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); existe una version fusionada en `ai-journey-india/awaaz-whisper-small-hi` |

## Arquitectura y entrenamiento

El modelo base es Whisper small de OpenAI: un transformer encoder-decoder con 12 capas en cada bloque, disenado para transcripcion y traduccion de voz. Sobre el se aplica un adaptador LoRA de rango 32 y alpha 64 en las matrices query y value de todas las capas de atencion, lo que permite ajustar el modelo con muy poca memoria. La salida es texto en devanagari con puntuacion, y la entrada son hasta 30 segundos de audio a 16 kHz en un solo canal.

El entrenamiento uso el split hindi de FLEURS (Conneau et al., Google, 2022, arXiv:2205.12446, CC BY 4.0), formado por frases de Wikipedia leidas en voz alta: 2.115 clips (6,7 horas) de entrenamiento tras descartar 5 clips de mas de 30 segundos, 239 clips de validacion y 418 de test. Se entreno durante 4 epocas en una RTX 3050 Ti de 4 GB con fp16, gradient checkpointing (maximo 2,2 GB de VRAM), AdamW con learning rate 1e-3 (50 pasos de calentamiento y decaimiento coseno), batches de 8 con acumulacion cada dos batches y SpecAugment. Se conservo la tercera epoca por tener el menor WER en validacion. El objetivo de entrenamiento fue `raw_transcription`, es decir, texto con puntuacion.

## Capacidades

- Transcripcion de voz a texto en hindi con escritura devanagari y puntuacion.
- Reconocimiento de habla para clips de hasta 30 segundos a 16 kHz mono.
- Traduccion de hindi a ingles mediante `task="translate"`, aunque el autor indica que funciona "aproximadamente igual de mal que antes" y se queda en bucle en 3 de cada 100 clips.
- Gestion de numeros, nombres propios y palabras inglesas intercaladas en hindi, con tasas de acierto del 53 %, 37 % y 40 % respectivamente (frente al 12 %, 19 % y 16 % del modelo base).
- No dispone de tool calling, modo de razonamiento, vision ni capacidades de agente: es exclusivamente un modelo ASR.

## Casos de uso

- Borradores de subtitulos para videos en hindi: el modelo transcribe clips cortos con puntuacion y devanagari, y un editor humano corrige el texto antes de publicar. Es adecuado porque el WER de 0,261 sobre lectura en voz alta es manejable para revision humana, aunque no para publicacion automatica.
- Prototipado y docencia sobre fine-tuning de modelos de voz: el adaptador de 14 MB y el entrenamiento en 27 minutos con una GPU de 4 GB lo convierten en un ejemplo reproducible para aprender LoRA aplicado a ASR.
- Transcripcion de notas de voz cortas en entornos controlados (oficina, aula, grabaciones de estudio): el rendimiento es bueno en audio limpio (WER 0,23 sin ruido) y se degrada de forma predecible con ruido (0,31 a 10 dB, 0,55 a 0 dB).
- Indexacion y busqueda de contenido hablado en hindi: transcribir grabaciones de lectura (articulos, documentacion, podcasts de tematica enciclopedica) para generar indices de texto consultables, asumiendo revision posterior.
- Generacion de conjuntos de datos de voz etiquetados: usar el modelo como etiquetador preliminar de audio hindi para entrenar o evaluar otros sistemas, filtrando por confianza.
- Evaluacion comparativa de adaptadores ASR: servir como linea base reproducible (con el script `normalize_hi.py` incluido) para medir mejoras de otros fine-tunings en hindi.
- Transcripcion asistida en flujos de accesibilidad: convertir avisos o mensajes de voz cortos en hindi a texto para personas con discapacidad auditiva, siempre con supervision humana.

## Benchmarks y rendimiento

Evaluacion sobre los 418 clips de test de FLEURS Hindi con decodificacion greedy:

| Modelo | WER | CER |
|---|---|---|
| Whisper tiny | 1,885 (1,610-2,195) | 1,672 |
| Whisper base | 1,572 (1,376-1,755) | 1,409 |
| Whisper small (sin ajustar) | 0,806 (0,718-0,898) | 0,471 |
| Awaaz Whisper Small Hindi LoRA | 0,261 (0,249-0,274) | 0,092 |

Entre parentesis, el intervalo donde cae el 95 % de las puntuaciones al remuestrear los clips. Un WER superior a 1 indica mas errores que palabras: tiny y base escriben hindi mayoritariamente en caracteres latinos y entran en bucles.

Precision por tipo de palabra (porcentaje de palabras escritas exactamente bien):

| Tipo | Palabras | Antes | Este modelo |
|---|---|---|---|
| Nombres | 198 | 19 % | 37 % |
| Palabras inglesas en hindi | 250 | 16 % | 40 % |
| Numeros | 99 | 12 % | 53 % |
| Resto de palabras | 9.768 | 48 % | 78 % |

Robustez al ruido (70 clips): WER 0,23 sin ruido, 0,31 con ruido a 10 dB y 0,55 con ruido a 0 dB (ruido tan fuerte como la voz). El autor advierte de que estas cifras no son comparables con las de otros papers porque su normalizador (`normalize_hi.py`) preserva las palabras hindi enteras en lugar de partirlas en cada signo de vocal, y unifica puntuacion, digitos (१२ y 12), nukta opcional (ज़ y ज) y espacios.

## Requisitos de hardware

- VRAM estimada: el entrenamiento cupo en 2,2 GB con fp16 y gradient checkpointing en una RTX 3050 Ti de 4 GB. La inferencia del modelo base (242 M de parametros) en fp16 ronda los 1-2 GB de VRAM; el adaptador anade solo 14 MB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050 Ti, RTX 3060, RTX 4060, RTX 4090) es suficiente; en servidor, A100 o H100 no aportan ventaja significativa por el tamano reducido del modelo.
- Cabe en GPU consumer: si, desde GPUs de portatil de 4 GB; tambien en CPU con llama.cpp/whisper.cpp si se fusiona el adaptador.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card), la version fusionada `awaaz-whisper-small-hi` para usar sin PEFT, y herramientas basadas en Whisper como `faster-whisper` o `whisper.cpp` tras convertir los pesos.
- Latencia y throughput: 0,14 segundos de computo por cada segundo de audio en una GPU de portatil (factor de tiempo real aproximado de 0,14x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER hindi (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Awaaz Whisper Small Hindi LoRA | 242 M + 3,5 M (LoRA) | 30 s | 0,261 (normalizador propio) | Apache 2.0 | Hugging Face (adaptador y fusionado) |
| openai/whisper-small | 242 M | 30 s | 0,806 (normalizador propio) | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74 M | 30 s | 1,572 (normalizador propio) | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | 39 M | 30 s | 1,885 (normalizador propio) | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos con otros modelos ASR especificos para hindi (por ejemplo, modelos de AI4Bharat) en la informacion proporcionada.

## Limitaciones y advertencias

- Aproximadamente una de cada cuatro palabras sigue siendo incorrecta en lectura en voz alta; los nombres y los numeros son los mas debiles (37 % y 53 % de acierto exacto).
- Solo se ha probado con lectura en voz alta en salas silenciosas; no se ha evaluado con habla cotidiana, grabaciones telefonicas, dialectos ni voces mayores, donde se espera un rendimiento peor.
- Riesgo de alucinacion: cuando no entiende el audio, el modelo sigue generando texto con apariencia de frase.
- Los datos de entrenamiento son escasos (6,7 horas) y de tematica enciclopedica; el vocabulario de granja y hogar es raro.
- El Hinglish se transcribe en devanagari y a menudo con errores ortograficos.
- La traduccion a ingles (`task="translate"`) funciona mal y entra en bucle en 3 de cada 100 clips.
- Uso no recomendado por el autor: ambito medico, legal o de emergencias, subtitulos sin revision, grabacion de personas sin consentimiento ni identificacion de hablantes.
- Las cifras de WER/CER no son comparables con las de otros papers por el normalizador propio.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones de precision hacen necesaria la supervision humana en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-journey-india/awaaz-whisper-small-hi-lora
- Version fusionada sin PEFT: https://huggingface.co/ai-journey-india/awaaz-whisper-small-hi
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Paper FLEURS: https://arxiv.org/abs/2205.12446
- Repositorio del proyecto: https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/07-awaaz
- Notebook de evaluacion: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/07-awaaz/notebooks/03_evaluation.ipynb
- Script de normalizacion: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/07-awaaz/src/normalize_hi.py
