# KSAISARAN270702/nppe2-hindi-disfluency-whisper-small

## Resumen

El modelo `nppe2-hindi-disfluency-whisper-small` es un ajuste fino de `openai/whisper-small` (241,7 millones de parametros) desarrollado por el usuario KSAISARAN270702 para la tarea NPPE-2 del curso DLP 26T3 del IIT Madras. Su objetivo no es la transcripcion ASR convencional, sino la restauracion de disfluencias: insertar en una transcripcion limpia de hindi oral los marcadores de duda y relleno (hamm, umm, ah, haan) que el hablante emitio realmente, utilizando la senal de audio como evidencia. El modelo se emplea como scorer de verosimilitud dentro de una busqueda restringida a transcripciones candidatas generadas por el sistema de texto limpio de la competicion.

Se trata de un modelo de nicho, con 26 descargas y ningun like en el momento de la consulta, entrenado exclusivamente con los 900 clips de entrenamiento de la competicion (aproximadamente 2,4 horas de hindi conversacional) y sin datos externos. La relevancia practica es limitada fuera del contexto academico del que surge, pero resulta un ejemplo interesante de uso de un modelo de voz como componente de un sistema de noisy-channel search para una tarea de normalizacion de transcripciones.

El ajuste es un fine-tune completo sobre la arquitectura Whisper-small original, con licencia MIT y pesos en formato safetensors. El autor reporta que la estrategia seleccionada (`A-ft`, scorer ajustado con sesgo de insercion lambda = -1,5) obtiene un WER de corpus de 0,0697 y un WER medio de 0,1944 en la validacion fold 0, frente al 0,0895 de corpus del transcript limpio como prediccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small de OpenAI) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 448 tokens de decoder (limite nativo de Whisper); audios de 30 s por ventana |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones) |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder con 12 capas en cada torre, atencion multi-cabeza estandar y representaciones de audio en espectrograma log-Mel de 80 canales. Whisper procesa ventanas de 30 segundos y genera tokens de texto con un vocabulario multilingue; en este ajuste el modelo conserva esa arquitectura sin modificaciones estructurales, limitandose a especializar los pesos hacia el hindi conversacional con disfluencias.

El entrenamiento consistio en un fine-tune completo con AdamW, learning rate 2e-05, batch efectivo de 16, 3 epocas seleccionadas por perdida de validacion y aumento de datos SpecAugment. El corpus son los 900 clips de entrenamiento de la competicion con sus transcripciones verbatim, sin datos externos, lo que supone unas 2,4 horas de audio. El autor no documenta el uso de RLHF ni DPO. La innovacion tecnica no reside en el modelo en si, sino en su uso: el modelo actua como scorer de verosimilitud dentro de una busqueda restringida a transcripciones que el generador de texto limpio de la competicion podria haber producido, con un sesgo de insercion lambda = -1,5 y poda de propuestas. El repositorio incluye `text_restorer.json` y `restoration_config.json`, necesarios para el cuaderno de inferencia.

## Capacidades

- Reconocimiento automatico del habla en hindi (ASR verbatim) mediante `generate`.
- Scoring de verosimilitud audio-texto para seleccionar entre transcripciones candidatas.
- Restauracion de disfluencias (marcadores de relleno como hamm, umm, ah, haan) en transcripciones limpias de hindi oral.
- Integracion en un pipeline de noisy-channel search con restricciones sobre el generador de texto.
- Manejo de conversaciones multi-turno en el sentido de audio conversacional continuo, limitado a ventanas de 30 s.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio generativo ni modo de razonamiento extendido documentados.

## Casos de uso

- Restauracion de transcripciones limpias en corpus de hindi conversacional: dado un transcript normalizado y el audio original, el modelo puntua candidatos con disfluencias insertadas y permite reconstruir la version verbatim para anotacion linguistica.
- Investigacion en normalizacion de ASR: util como scorer de referencia en experimentos de noisy-channel search aplicados a la restauracion de rellenos en lenguas de bajos recursos.
- Evaluacion de sistemas ASR en hindi: permite medir la discrepancia entre transcripcion limpia y verbatim en un conjunto controlado, aislando el efecto de las disfluencias en el WER.
- Prototipado de pipelines de anotacion: combinado con el cuaderno `inference.ipynb`, sirve como base para generar anotaciones verbatim asistidas en hindi hablado.
- Docencia y reproduccion de experimentos: el modelo y sus artefactos (`text_restorer.json`, `restoration_config.json`) permiten reproducir la tabla de validacion del autor en entornos academicos.
- Transcripcion verbatim de audio corto en hindi: uso directo con `generate` para clips de hasta 30 s cuando se necesita la forma literal con rellenos, aceptando el WER mas alto del decodificado libre (0,4557 de corpus en la validacion del autor).

## Benchmarks y rendimiento

Resultados de validacion reportados por el autor en fold 0 (WER de corpus y WER medio sobre todos los resultados del generador):

| Id | Sistema | WER corpus | WER medio |
|---|---|---|---|
| B0 | Transcript limpio como prediccion | 0,0895 | 0,2454 |
| B2 | Restauracion solo texto | 0,0748 | 0,2297 |
| B3-zs | ASR zero-shot solo audio | 2,6277 | 6,6517 |
| B4-zs | ASR zero-shot + restauracion por alineamiento | 0,0754 | 0,2302 |
| A-zs | Busqueda restringida con scorer preentrenado | 0,0684 | 0,2237 |
| B3-ft | ASR ajustado con decodificado libre | 0,4557 | 0,5890 |
| B4-ft | ASR ajustado + restauracion por alineamiento | 0,1262 | 0,2954 |
| A-ft | Scorer ajustado + busqueda noisy-channel restringida | 0,0697 | 0,1944 |
| A-ft-exhaustive | Ablacion: scoring exhaustivo de huecos | 0,0596 | 0,1925 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que la tarea es de ASR y restauracion de disfluencias.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB de pesos mas overhead de activaciones; en fp16 alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo cabe en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en GPU consumer y en CPU para inferencia puntual, aunque la latencia en CPU sera notablemente mayor.
- Opciones de despliegue: transformers (referencia del autor), potencialmente vLLM no aplica por tratarse de un modelo de voz; llama.cpp y Ollama no soportan Whisper de forma nativa; alternativas razonables son faster-whisper o whisper.cpp previa conversion de pesos, no documentadas por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nppe2-hindi-disfluency-whisper-small | 241,7 M | 448 tokens decoder / 30 s audio | Restauracion de disfluencias en hindi | MIT | Hugging Face |
| openai/whisper-small | 241,7 M | 448 tokens decoder / 30 s audio | ASR multilingue | MIT | Hugging Face, ampliamente desplegado |
| openai/whisper-base | 74 M | 448 tokens decoder / 30 s audio | ASR multilingue | MIT | Hugging Face |
| Modelos ASR en hindi de la familia IndicWhisper | no disponible | no disponible | ASR en lenguas indias | no disponible | no disponible |

La comparativa directa con alternativas de restauracion de disfluencias en hindi no esta disponible en la informacion proporcionada; el modelo es una especializacion muy concreta sobre Whisper-small sin equivalentes publicos documentados.

## Limitaciones y advertencias

- Entrenado con solo 900 clips (unas 2,4 horas) de hindi conversacional, sin datos externos; la generalizacion a otros dominios o acentos es incierta.
- Los transcripts de mas de 448 tokens de decoder recaen en el modelo de texto, segun indica el autor.
- El uso como ASR libre (`generate`) presenta un WER de corpus de 0,4557 en la validacion del autor, muy superior al de la busqueda restringida; no es un modelo ASR de proposito general.
- El modelo esta disenado para operar dentro de un pipeline especifico (busqueda restringida con `text_restorer.json` y `restoration_config.json`); su uso aislado sin esos artefactos no reproduce los resultados reportados.
- Riesgo de alucinacion en el decodificado libre de Whisper, especialmente en audio ruidoso o fuera de dominio.
- Sesgos conocidos: no documentados por el autor; al entrenarse solo con hindi, no se espera transferencia a otras lenguas.
- Licencia MIT permite uso comercial, pero el modelo base Whisper-small tambien es MIT, por lo que no hay restricciones adicionales conocidas.
- El autor no documenta cuantizaciones ni recetas de despliegue en produccion; la madurez del modelo es baja (26 descargas, sin likes) y no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KSAISARAN270702/nppe2-hindi-disfluency-whisper-small
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de Whisper de OpenAI: https://github.com/openai/whisper
- Cuaderno de inferencia `inference.ipynb` y artefactos `text_restorer.json` y `restoration_config.json`: incluidos en el repositorio del modelo en Hugging Face
- Contexto de la tarea NPPE-2 del IIT Madras DLP 26T3: no disponible como enlace publico en la informacion proporcionada
