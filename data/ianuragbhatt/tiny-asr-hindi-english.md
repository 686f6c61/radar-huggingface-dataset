# ianuragbhatt/tiny-asr-hindi-english

## Resumen

`ianuragbhatt/tiny-asr-hindi-english` es un repositorio de Hugging Face destinado a alojar un fine-tune de TinyASR (modelo base de TelegramMessenger) para reconocimiento automatico del habla en hindi y en conversaciones code-switching hindi-ingles (hinglish), orientado especificamente a reuniones. El autor, ianuragbhatt, lo plantea como un espacio de trabajo experimental: la model card indica explicitamente que todavia no contiene ningun modelo entrenado, sino que recogera los checkpoints y pesos resultantes de sus experimentos.

El proyecto parte del modelo publicado `hi-mr-ur` de TinyASR como linea base y define un conjunto de benchmarks publicos (MUCS 2021, FLEURS Hindi, Common Voice Hindi y Kathbath Hindi) con metricas WER "exact" y "forgiving" que el fine-tune debe superar. La relevancia actual es limitada: al no existir pesos descargables, su interes es principalmente como registro reproducible de un plan de experimentacion para ASR en hinglish, un nicho con pocos recursos abiertos.

La licencia declarada es Apache 2.0, heredada del modelo base, con la advertencia de que los datasets empleados mantienen sus propias licencias y pueden restringir el uso del modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyASR (arquitectura del modelo base TelegramMessenger/TinyASR; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi), ingles (en), con foco en code-switching hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tzf.gz` (formato del motor TinyASR) y checkpoints `.pt` (PyTorch); ninguno publicado aun |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna del modelo base TinyASR en la documentacion proporcionada; se trata de un sistema de reconocimiento automatico del habla, no de un modelo de lenguaje. El repositorio hereda la arquitectura del modelo base de TelegramMessenger y se limita a documentar el plan de fine-tuning.

El entrenamiento aun no se ha realizado: la model card afirma que los datos de entrenamiento "no estan elegidos todavia". Lo que si esta documentado es el protocolo de evaluacion: cuatro conjuntos de test (MUCS 2021 blind test con hindi e ingles, FLEURS Hindi, Common Voice Hindi y Kathbath Hindi) con dos metricas, WER exacto y WER "forgiving" que acepta variantes ortograficas del hindi y palabras inglesas escritas en caracteres devanagari. El autor advierte que la metrica forgiving tambien acepta algunas palabras incorrectas (ver experimento 004) y que ninguno de los conjuntos de test contiene reuniones reales.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hindi y en habla mixta hindi-ingles.
- Manejo de code-switching hinglish, el objetivo declarado del fine-tune.
- Orientado a transcripcion de reuniones, aunque los benchmarks disponibles no incluyen audio de reuniones reales.
- Ejecucion mediante el motor TinyASR con la variable de entorno `TINYASR_MODELS` y el comando `stt`.
- No disponible: generacion de texto, razonamiento, codigo, vision, tool calling, agentes o modo thinking (no es un modelo de lenguaje).

## Casos de uso

- Transcripcion de reuniones bilingues hindi-ingles: el fine-tune busca reducir el WER en audio donde los hablantes alternan hindi e ingles dentro de la misma frase, un escenario habitual en equipos tecnicos de India. La idoneidad es potencial, ya que el modelo aun no existe.
- Subtitulado de contenido audiovisual hinglish: el modelo podria generar transcripciones para videos o podcasts con mezcla de idiomas, partiendo de la linea base `hi-mr-ur` (19,4 % WER exacto en MUCS 2021 con hindi e ingles).
- Investigacion reproducible en ASR code-switching: el repositorio publica checkpoints, codigo y registro de experimentos, lo que permite a otros grupos repetir o extender el trabajo.
- Evaluacion comparativa de modelos ASR en hindi: los scripts de benchmark del repositorio permiten medir cualquier modelo TinyASR contra MUCS, FLEURS, Common Voice y Kathbath con metricas exact y forgiving.
- Integracion en pipelines de transcripcion en local: el formato `.tzf.gz` y el motor TinyASR estan pensados para ejecutarse en un portatil, lo que facilitaria el despliegue sin GPU en entornos con requisitos de privacidad.
- Base para fine-tunes adicionales: los checkpoints `.pt` permitirian continuar el entrenamiento hacia otros dominios o idiomas relacionados (marathi, urdu, segun el nombre `hi-mr-ur` del modelo base).

## Benchmarks y rendimiento

No hay resultados del fine-tune porque no existe modelo entrenado. La model card publica las puntuaciones de la linea base (modelo `hi-mr-ur` de TinyASR sin fine-tuning) que el proyecto pretende superar:

| Conjunto de test | WER exacto | WER forgiving |
|---|---|---|
| MUCS 2021 blind test, hindi con ingles | 19,4 % | 14,9 % |
| FLEURS Hindi | 12,2 % | 7,5 % |
| Common Voice Hindi | 15,3 % | 9,1 % |
| Kathbath Hindi | 12,6 % | 7,1 % |

## Requisitos de hardware

- VRAM estimada: no disponible (no hay pesos publicados ni numero de parametros).
- GPU recomendadas: no disponible. El proyecto menciona ejecucion en portatil mediante el motor TinyASR, lo que sugiere que el modelo base esta disenado para hardware modesto, pero no se aportan cifras.
- Compatibilidad con GPU de consumo: no confirmada; el flujo documentado (`uv run stt file talk.mp3 -l hi`) apunta a inferencia en CPU en un portatil.
- Opciones de despliegue: motor TinyASR desde el repositorio de codigo del autor, configurando `TINYASR_MODELS` con la carpeta que contenga `hi-mr-ur.tzf.gz`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de referencia es el propio modelo base `TelegramMessenger/TinyASR` (`hi-mr-ur`), cuyas puntuaciones se recogen en la seccion de benchmarks. Otros sistemas ASR abiertos para hindi (por ejemplo, variantes de Whisper) no aparecen en la documentacion y no se comparan con cifras.

## Limitaciones y advertencias

- El repositorio no contiene ningun modelo entrenado; no es utilizable en produccion.
- Los datos de entrenamiento no estan seleccionados, por lo que no hay garantia de que el fine-tune llegue a publicarse.
- Ninguno de los conjuntos de test incluye reuniones reales, que son el dominio objetivo declarado.
- La metrica WER "forgiving" acepta variantes ortograficas y palabras inglesas en devanagari, pero tambien admite algunas palabras incorrectas, lo que puede inflar la mejora aparente.
- Las licencias de los datasets de entrenamiento pueden limitar el uso comercial del modelo resultante, aunque el codigo y los modelos propios se publican bajo Apache 2.0.
- El modelo base es de TelegramMessenger; su calidad, sesgos y cobertura linguistica fuera de hindi, marathi y urdu no estan documentados aqui.
- Riesgo de alucinacion en transcripcion: no evaluado; el WER de la linea base en MUCS (19,4 % exacto) indica un margen de error considerable en audio code-switching.

## Enlaces

- Hugging Face: https://huggingface.co/ianuragbhatt/tiny-asr-hindi-english
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio de codigo y registro de experimentos: https://github.com/ianuragbhatt/tiny_asr
- Pagina de benchmarks: https://github.com/ianuragbhatt/tiny_asr/blob/main/bench/README.md
- Experimento 001 (lineas base publicas): https://github.com/ianuragbhatt/tiny_asr/blob/main/docs/experiments/001-public-baselines.md
- Experimento 004 (validacion de la linea base): https://github.com/ianuragbhatt/tiny_asr/blob/main/docs/experiments/004-baseline-validation.md
- Pagina de ejecucion en portatil: https://github.com/ianuragbhatt/tiny_asr/blob/main/laptop/README.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
