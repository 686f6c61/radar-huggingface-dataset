# medyas/cohere-transcribe-2.0-tunisian

## Resumen

Cohere Transcribe 2.0 tunisian es un modelo de reconocimiento automático del habla (ASR) para arabe tunecino desarrollado por el usuario medyas como un fine-tuning de CohereLabs/cohere-transcribe-2.0, un modelo seq2seq de aproximadamente 2,15 mil millones de parametros. El ajuste se realizo sobre unas 90 horas de audio tunecino con transcripciones humanas, incluyendo habla que mezcla frances e ingles (code-switching), un fenomeno habitual en Tunez. El modelo se publica como experimento abierto bajo licencia Apache 2.0.

Su relevancia radica en cubrir una variante dialectal del arabe poco representada en los sistemas ASR comerciales, con soporte explicito para tres convenciones ortograficas distintas seleccionables mediante tokens especiales. El autor advierte que no alcanzo los objetivos fijados antes del entrenamiento y publica las cifras reales obtenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2seq tipo encoder-decoder (cohere_asr_v2) |
| Parametros totales | 2.147.268.983 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | arabe (variante tunecina, con code-switching frances/ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de CohereLabs/cohere-transcribe-2.0, un sistema ASR seq2seq de 2B parametros. El entrenamiento adicional utilizo aproximadamente 90 horas de audio tunecino con transcripciones tecleadas por personas, sin etiquetas generadas por maquina. La composicion por conjunto fue: NADI 2026 train 35,9 h; Omnilingual ASR corpus (parte tunecina) 19,9 h; TunSwitch 13,3 h (10,0 h mixto y 3,3 h solo tunecino); otros conjuntos de LinTO 13,6 h; TARIC 7,9 h; y SLURP-TN 3,5 h.

El entrenamiento se detuvo alrededor de dos tercios del plan previsto por una regla de parada propia tras un bucle en un clip, y se publican pesos promediados. El modelo permite elegir entre tres estilos ortograficos mediante el ultimo token del prompt: `<|ar|>` (id 28) para palabras francesas en alfabeto latino, `<|spltoken20|>` (id 241) segun NADI 2026 y SLURP-TN, y `<|spltoken21|>` (id 242) para palabras francesas en letras arabes. La inferencia se realizo con `transformers` 5.27.1, audio de 16 kHz mono y `num_beams=5`.

## Capacidades

- Transcripcion de voz a texto en arabe tunecino, con soporte de code-switching hacia frances e ingles.
- Salida configurable en tres convenciones ortograficas mediante tokens especiales de prompt.
- Funcionamiento offline, sin dependencia de servicios externos.
- Integracion con el pipeline `automatic-speech-recognition` de `transformers`.
- Generacion condicionada a idioma mediante `language="ar"`.
- No hay evidencia de tool calling, agentes, vision, audio de entrada mas alla del ASR ni modo de razonamiento.

## Casos de uso

- Transcripcion de contenido audiovisual tunecino: el modelo puede convertir entrevistas, podcasts o videos en texto escrito en la ortografia elegida, adecuado para archivos o subtitulados cuando se validan manualmente.
- Analisis de conversaciones con code-switching: al soportar mezcla de arabe tunecino y frances, resulta util para extraer automaticamente notas de reuniones o llamadas grabadas en entornos bilingues.
- Generacion de datos etiquetados para investigacion dialectal: permite obtener transcripciones preliminares de corpus tunecinos que luego se revisan manualmente, aunque el autor advierte del riesgo de errores en nombres, numeros y palabras francesas.
- Normalizacion ortografica en pipelines academicos: el selector de tokens permite alinear la salida con las convenciones de NADI 2026 o SLURP-TN para comparaciones reproducibles.
- Prototipado de asistentes de voz locales: al ser un modelo abierto y offline, puede embeberse en aplicaciones que necesiten reconocimiento de voz tunecino sin enviar audio a terceros.
- Filtrado y busqueda de audio: transcribir archivos de audio para indexar busquedas por texto en conjuntos de grabaciones tunecinas.

## Benchmarks y rendimiento

El autor publica tasas de error por palabra (WER, en porcentaje) sobre clips de desarrollo:

| Conjunto | Numero de clips | WER |
|---|---:|---:|
| TunSwitch, solo tunecino | 110 | 22,60 |
| TunSwitch, mixto con frances o ingles | 77 | 22,04 |
| TunSwitch, todos | 187 | 22,31 |
| TunSwitch, mitad nunca usada para seleccion | - | 22,01 |
| NADI 2026 desarrollo, token propio | 50 | 17,11 |

Notas del autor: la diferencia de uno o dos puntos en estos conjuntos pequenos es poco significativa; una mezcla de modelos propios mas pequenos obtuvo 20,24 frente a 22,31 en TunSwitch; en NADI, frente a un modelo especifico, la brecha se debe en gran medida a la ortografia y, perdonando sonidos de titubeo y articulos divididos, la comparacion queda en 17,11 frente a 17,96, indistinguible con 50 clips. No se han medido llamadas telefonicas, microfonos lejanos, ruido, grabaciones largas ni streaming.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,15 mil millones de parametros en safetensors, en FP16 rondaria los 4,3 GB de pesos, mas memoria para activaciones y procesamiento de audio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable en tarjetas con al menos 8-12 GB de VRAM en precision media, aunque el autor no aporta mediciones.
- Opciones de despliegue: pipeline de `transformers` (probado con version 5.27.1); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medyas/cohere-transcribe-2.0-tunisian | 2,15 B | no disponible | WER 22,31 en TunSwitch | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0 | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face |
| Mezcla de modelos propios del autor | menores | no disponible | WER 20,24 en TunSwitch | no disponible | no disponible |

No se dispone de mas modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo memorizo los clips de entrenamiento: el error en clips TunSwitch vistos durante el entrenamiento es del 3 al 6 por ciento frente al 22 por ciento en datos nuevos.
- El entrenamiento se detuvo a los dos tercios del plan; pueden aparecer bucles con palabras repetidas y se recomienda usar beam search.
- Como otros modelos de este tipo, puede inventar palabras donde no hay habla; el autor recomienda recortar silencios antes de transcribir.
- Errores frecuentes en nombres propios, numeros y palabras francesas poco comunes; no debe usarse sin revision en contextos donde un error tenga consecuencias dañinas.
- No se han evaluado llamadas telefonicas, microfonos lejanos, ruido, grabaciones largas ni streaming.
- No se han medido los otros 13 idiomas del modelo base, la deteccion automatica de idioma ni las marcas temporales por palabra tras el ajuste, y se espera que hayan cambiado.
- Los conjuntos de evaluacion son pequenos; diferencias de uno o dos puntos no son concluyentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medyas/cohere-transcribe-2.0-tunisian
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Datasets referenciados: fbougares/NADI_TUN_ASR_2026, Elyadata/SLURP-TN, KathleenKunLiu/omnilingual-asr-corpus
